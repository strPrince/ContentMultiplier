from flask import Flask
from flask_cors import CORS
from flask_pymongo import PyMongo
from dotenv import load_dotenv
import os

mongo = PyMongo()

def create_app():
    load_dotenv()
    # Explicitly set template_folder to the root-level 'templates' directory
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates'))
    
    # Security: Fail if secrets are not set
    app.secret_key = os.getenv("SECRET_KEY")
    if not app.secret_key:
        raise ValueError("No SECRET_KEY set for Flask application")
        
    CORS(app)
    
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")
    if not app.config["MONGO_URI"]:
        raise ValueError("No MONGO_URI set for Flask application")
        
    mongo.init_app(app)

    # Register blueprints
    from .auth import auth_bp
    from .routes import main_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    return app
