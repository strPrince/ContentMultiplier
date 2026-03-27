from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from . import mongo
from bson.objectid import ObjectId

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username').strip()
        email = request.form.get('email').strip().lower()
        password = request.form.get('password')
        if not username or not email or not password:
            return render_template('register.html', error='All fields are required.')
        if mongo.db.users.find_one({'email': email}):
            return render_template('register.html', error='Email already registered.')
        user = {
            'username': username,
            'email': email,
            'password_hash': generate_password_hash(password),
            'results': []
        }
        mongo.db.users.insert_one(user)
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email').strip().lower()
        password = request.form.get('password')
        user = mongo.db.users.find_one({'email': email})
        if not user or not check_password_hash(user['password_hash'], password):
            return render_template('login.html', error='Invalid email or password.')
        session['user'] = {'_id': str(user['_id']), 'username': user['username'], 'email': user['email']}
        return redirect(url_for('main.home'))
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('auth.login'))

@auth_bp.route('/settings', methods=['GET', 'POST'])
def settings():
    user = session.get('user')
    if not user:
        return redirect(url_for('auth.login'))
    if request.method == 'POST':
        new_password = request.form.get('new_password')
        if new_password:
            mongo.db.users.update_one({'_id': ObjectId(user['_id'])}, {'$set': {'password_hash': generate_password_hash(new_password)}})
            return render_template('settings.html', success='Password updated!')
    return render_template('settings.html')
