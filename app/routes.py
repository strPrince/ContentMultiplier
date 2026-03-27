from flask import Blueprint, render_template, request, jsonify, redirect, url_for, session,send_from_directory
from . import mongo
from bson.objectid import ObjectId
from datetime import datetime
from .services.ai import (
    generate_content as ai_generate_content,
    analyze_content,
    refine_content,
    train_brand_voice,
    translate_content,
    generate_image_prompt,
    generate_optimized_content
)
from .services.scraping import scrape_url_content
from .utils import validate_input, PLATFORM_PROMPTS
import os
import logging

# Configure logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

main_bp = Blueprint('main', __name__)

@main_bp.route("/")
def landing():
    if session.get('user'):
        return redirect(url_for('main.home'))
    return render_template("landing.html")

@main_bp.route("/home")
def home():
    user = session.get('user')
    return render_template("home.html", user=user)

@main_bp.route("/about")
def about():
    user = session.get('user')
    return render_template("about.html", user=user)

@main_bp.route("/contact")
def contact():
    user = session.get('user')
    return render_template("contact.html", user=user)

@main_bp.route("/features")
def features():
    return render_template("landing.html")

@main_bp.route("/why")
def why():
    return render_template("landing.html")

@main_bp.route("/generate", methods=["POST"])
def generate_content():
    try:
        # Accept both JSON and multipart form data
        if request.content_type and request.content_type.startswith('multipart/form-data'):
            data = {
                'topic': request.form.get('topic'),
                'platforms': request.form.getlist('platforms'),
                'length': request.form.get('length'),
                'webscrape_url': request.form.get('webscrape_url'),
                'tone': request.form.get('tone'),
                'audience': request.form.get('audience'),
                'cta': request.form.get('cta'),
                'keywords': request.form.get('keywords'),
                'description': request.form.get('description')  # NEW: Content description
            }
            image = request.files.get('image')
        else:
            data = validate_input(request.get_json())
            image = None

        # Validate input (for multipart, do minimal validation here)
        if not data.get('topic') or not data.get('platforms'):
            return jsonify({'success': False, 'error': 'Missing required fields: topic and platforms'}), 400
        if isinstance(data['platforms'], str):
            data['platforms'] = [data['platforms']]
        if not data.get('length'):
            data['length'] = 150
        if not data.get('tone'):
            data['tone'] = 'neutral'
        if not data.get('audience'):
            data['audience'] = ''
        if not data.get('cta'):
            data['cta'] = ''
        if not data.get('keywords'):
            data['keywords'] = ''
        if not data.get('description'):
            data['description'] = ''

        # Scrape content if URL provided
        scraped_content = ""
        if data.get("webscrape_url"):
            scraped_content = scrape_url_content(data["webscrape_url"])
            if scraped_content:
                scraped_content = f"\n\nAdditional context from {data['webscrape_url']}:\n{scraped_content}"

        # Save image if present and get filename
        image_filename = None
        if image:
            from werkzeug.utils import secure_filename
            import os
            upload_dir = os.path.join(os.getcwd(), 'uploads')
            os.makedirs(upload_dir, exist_ok=True)
            image_filename = secure_filename(image.filename)
            image_path = os.path.join(upload_dir, image_filename)
            image.save(image_path)

        results = {}
        image_hint = f"\nReference image is available at: uploads/{image_filename}" if image_filename else ""
        image_path = os.path.join(os.getcwd(), 'uploads', image_filename) if image_filename else None
        for platform in data["platforms"]:
            prompt = PLATFORM_PROMPTS[platform].format(
                topic=data["topic"],
                length=data["length"],
                image_hint=image_hint
            )
            if data["tone"]:
                prompt += f"\n\nTone: {data['tone']}"
            if data["audience"]:
                prompt += f"\nTarget Audience: {data['audience']}"
            if data["cta"]:
                prompt += f"\nCall to Action: {data['cta']}"
            if data["keywords"]:
                prompt += f"\nSEO Keywords to include: {data['keywords']}"
            if data["description"]:
                prompt += f"\n\n**USER'S VISION FOR THIS CONTENT:**\n{data['description']}\n\nPlease follow the above instructions carefully when creating the content."
            prompt += scraped_content
            
            # Add formatting instruction for cleaner output
            prompt += "\n\nIMPORTANT FORMATTING: Use clear sections with headings. Use bullet points for lists. Add line breaks between paragraphs. Make it scannable and well-structured."
            try:
                # Log generation attempt
                logger.info(f"Generating content for platform: {platform}")
                logger.info(f"Image path: {image_path}")
                
                # Verify function signature (for debugging)
                import inspect
                sig = inspect.signature(ai_generate_content)
                logger.info(f"ai_generate_content signature: {sig}")
                
                # Use new reliable generation with automatic retry and fallback
                content = ai_generate_content(prompt, image_path=image_path, use_fallback=True)
                results[platform] = content
                logger.info(f"Successfully generated content for {platform}")
            except Exception as e:
                error_msg = f"Error generating {platform} content: {str(e)}"
                logger.error(error_msg)
                logger.error(f"Exception type: {type(e).__name__}")
                logger.error(f"Full traceback:", exc_info=True)
                results[platform] = error_msg
        doc = {
            "topic": data["topic"],
            "platforms": data["platforms"],
            "length": int(data["length"]),
            "tone": data["tone"],
            "audience": data["audience"],
            "cta": data["cta"],
            "keywords": data["keywords"],
            "description": data["description"],  # NEW: Content description
            "results": results,
            "created_at": datetime.utcnow()
        }
        if image_filename:
            doc['image_filename'] = image_filename
        inserted = mongo.db.generations.insert_one(doc)
        request_id = str(inserted.inserted_id)
        user = session.get('user')
        if user:
            mongo.db.users.update_one({'_id': ObjectId(user['_id'])}, {'$push': {'results': inserted.inserted_id}})
        return jsonify({
            "success": True,
            "request_id": request_id,
            "results_available_at": f"/results?id={request_id}"
        }), 200
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": f"Server error: {str(e)}"}), 500

@main_bp.route("/results")
def results():
    request_id = request.args.get("id")
    if not request_id:
        return render_template("error.html", error="Missing request ID"), 400
    try:
        doc = mongo.db.generations.find_one({"_id": ObjectId(request_id)})
        if not doc:
            return render_template("error.html", error="Request not found"), 404
        return render_template("results.html", 
                            topic=doc["topic"],
                            platforms=doc["platforms"],
                            results=doc["results"],
                            generation=doc)
    except Exception as e:
        return render_template("error.html", error=f"Invalid request: {str(e)}"), 400

@main_bp.route("/api/results/<request_id>")
def get_results(request_id):
    try:
        doc = mongo.db.generations.find_one({"_id": ObjectId(request_id)})
        if not doc:
            return jsonify({"error": "Request not found"}), 404
        return jsonify({
            "topic": doc["topic"],
            "results": doc["results"],
            "created_at": doc["created_at"].isoformat()
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@main_bp.route('/past-generations')
def past_generations():
    user = session.get('user')
    if not user:
        return redirect(url_for('auth.login'))
    user_doc = mongo.db.users.find_one({'_id': ObjectId(user['_id'])})
    if not user_doc:
        return redirect(url_for('auth.logout'))
    # Fetch all results for this user, most recent first
    generations = list(mongo.db.generations.find({'_id': {'$in': [ObjectId(rid) for rid in user_doc.get('results', [])]}}).sort('created_at', -1))
    return render_template('past_generations.html', generations=generations, user=user_doc)

@main_bp.route('/analyze-content', methods=['POST'])
def analyze_content_api():
    """Analyze content for engagement, readability, SEO, and sentiment"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        
        if not content:
            return jsonify({'success': False, 'error': 'Content is required'}), 400
            
        analysis = analyze_content(content)
        return jsonify({'success': True, 'analysis': analysis}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/refine-content', methods=['POST'])
def refine_content_api():
    """Refine content - rewrite, shorten, expand, or paraphrase"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        action = data.get('action', 'rewrite')
        tone = data.get('tone', 'neutral')
        
        if not content:
            return jsonify({'success': False, 'error': 'Content is required'}), 400
            
        refined_content = refine_content(content, action, tone)
        return jsonify({'success': True, 'content': refined_content}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/train-brand-voice', methods=['POST'])
def train_brand_voice_api():
    """Train brand voice from user's past content"""
    try:
        user = session.get('user')
        if not user:
            return jsonify({'success': False, 'error': 'Unauthorized'}), 401
            
        user_doc = mongo.db.users.find_one({'_id': ObjectId(user['_id'])})
        if not user_doc:
            return jsonify({'success': False, 'error': 'User not found'}), 404
            
        # Get user's past generations
        generations = list(mongo.db.generations.find({
            '_id': {'$in': [ObjectId(rid) for rid in user_doc.get('results', [])]}
        }))
        
        user_content = ''
        for gen in generations:
            for platform, content in gen.get('results', {}).items():
                user_content += f"\n\nPlatform: {platform}\nContent: {content}"
        
        if not user_content:
            return jsonify({'success': False, 'error': 'No past content available'}), 400
            
        brand_voice = train_brand_voice(user_content)
        
        # Save brand voice to user document
        mongo.db.users.update_one(
            {'_id': ObjectId(user['_id'])},
            {'$set': {'brand_voice': brand_voice}}
        )
        
        return jsonify({'success': True, 'brand_voice': brand_voice}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/translate-content', methods=['POST'])
def translate_content_api():
    """Translate content to target language"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        target_language = data.get('target_language', 'es')
        
        if not content:
            return jsonify({'success': False, 'error': 'Content is required'}), 400
            
        translated_content = translate_content(content, target_language)
        return jsonify({'success': True, 'content': translated_content}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/generate-image-prompt', methods=['POST'])
def generate_image_prompt_api():
    """Generate image prompts for content"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        
        if not content:
            return jsonify({'success': False, 'error': 'Content is required'}), 400
            
        image_prompt = generate_image_prompt(content)
        return jsonify({'success': True, 'image_prompt': image_prompt}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/generate-optimized', methods=['POST'])
def generate_optimized_content_api():
    """Generate optimized content with all AI improvements"""
    try:
        user = session.get('user')
        user_context = None
        
        if user:
            user_doc = mongo.db.users.find_one({'_id': ObjectId(user['_id'])})
            user_context = user_doc.get('brand_voice', None)
        
        data = request.get_json()
        topic = data.get('topic', '')
        platforms = data.get('platforms', [])
        
        if not topic or not platforms:
            return jsonify({'success': False, 'error': 'Topic and platforms are required'}), 400
            
        results = generate_optimized_content(topic, platforms, user_context, **data)
        
        # Save to database
        doc = {
            'topic': topic,
            'platforms': platforms,
            'results': results,
            'created_at': datetime.utcnow(),
            'is_optimized': True
        }
        
        inserted = mongo.db.generations.insert_one(doc)
        
        if user:
            mongo.db.users.update_one(
                {'_id': ObjectId(user['_id'])},
                {'$push': {'results': inserted.inserted_id}}
            )
        
        return jsonify({
            'success': True,
            'request_id': str(inserted.inserted_id),
            'results_available_at': f'/results?id={str(inserted.inserted_id)}'
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@main_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    upload_dir = os.path.join(os.getcwd(), 'uploads')
    return send_from_directory(upload_dir, filename)

@main_bp.app_errorhandler(404)
def not_found(e):
    return render_template("error.html", error="Page not found"), 404

@main_bp.app_errorhandler(500)
def server_error(e):
    return render_template("error.html", error="Internal server error"), 500
