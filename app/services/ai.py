import os
import requests
import google.generativeai as genai
import time
import logging
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from ..utils import clean_markdown_formatting

# Download NLTK resources if not already downloaded
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('vader_lexicon')

# Version marker to verify correct file is loaded
AI_MODULE_VERSION = "v3_with_ai_improvements"

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info(f"AI module loaded: {AI_MODULE_VERSION}")

# Configuration
MAX_RETRIES = 3
INITIAL_RETRY_DELAY = 5  # seconds
MAX_RETRY_DELAY = 30  # seconds
REQUEST_TIMEOUT = 45  # increased from 15s

# Language support
SUPPORTED_LANGUAGES = {
    'en': 'English',
    'es': 'Spanish',
    'fr': 'French',
    'de': 'German',
    'it': 'Italian',
    'pt': 'Portuguese',
    'ru': 'Russian',
    'zh': 'Chinese',
    'ja': 'Japanese',
    'ko': 'Korean'
}

# Content analysis metrics
CONTENT_METRICS = {
    'engagement_score': 0,
    'readability_score': 0,
    'seo_score': 0,
    'sentiment_score': 0
}


def analyze_content(content):
    """Analyze content for engagement potential, readability, SEO, and sentiment"""
    metrics = CONTENT_METRICS.copy()
    
    # Sentiment analysis
    sia = SentimentIntensityAnalyzer()
    sentiment = sia.polarity_scores(content)
    metrics['sentiment_score'] = sentiment['compound']
    
    # Engagement score (based on readability, sentiment, and structure)
    words = word_tokenize(content)
    sentences = nltk.sent_tokenize(content)
    unique_words = set(words)
    
    # Readability score (simplified Flesch-Kincaid)
    avg_sentence_length = len(words) / len(sentences) if sentences else 0
    avg_word_length = sum(len(word) for word in words) / len(words) if words else 0
    readability_score = 206.835 - 1.015 * avg_sentence_length - 84.6 * (avg_word_length / 5)
    metrics['readability_score'] = max(0, min(100, readability_score))
    
    # SEO score (based on keyword density and structure)
    stop_words = set(stopwords.words('english'))
    content_words = [word.lower() for word in words if word.isalnum() and word.lower() not in stop_words]
    word_frequency = nltk.FreqDist(content_words)
    if content_words:
        metrics['seo_score'] = min(100, max(0, 30 + 20 * len(word_frequency) / len(content_words)))
    
    # Engagement score (combined metric)
    metrics['engagement_score'] = (
        metrics['readability_score'] * 0.4 +
        metrics['seo_score'] * 0.3 +
        (metrics['sentiment_score'] + 1) * 50 * 0.3  # Convert -1 to 1 range to 0-100
    )
    
    return metrics


def refine_content(content, action='rewrite', tone='neutral'):
    """Refine existing content - rewrite, shorten, expand, or paraphrase"""
    prompt = f"""
    Please {action} the following content with a {tone} tone:
    "{content}"
    """
    
    try:
        return generate_with_fallback(prompt)
    except Exception as e:
        logger.error(f"Content refinement failed: {str(e)}")
        return content


def train_brand_voice(user_content):
    """Train brand voice from user's past content"""
    if not user_content:
        return None
        
    prompt = f"""
    Analyze the following pieces of content to identify the brand voice, tone, and writing style:
    {user_content}
    
    Provide a detailed description of the brand voice including:
    1. Overall tone (professional, casual, humorous, etc.)
    2. Writing style (simple, complex, conversational, etc.)
    3. Key characteristics and patterns
    4. Suggestions for maintaining consistency
    """
    
    try:
        return generate_with_fallback(prompt)
    except Exception as e:
        logger.error(f"Brand voice training failed: {str(e)}")
        return None


def translate_content(content, target_language='en'):
    """Translate content to target language using free APIs"""
    prompt = f"""
    Translate the following content to {SUPPORTED_LANGUAGES.get(target_language, 'English')}
    while maintaining the original tone and context:
    "{content}"
    """
    
    try:
        return generate_with_fallback(prompt)
    except Exception as e:
        logger.error(f"Translation failed: {str(e)}")
        return content


def generate_image_prompt(content):
    """Generate image prompts for content using AI"""
    prompt = f"""
    Generate 3 creative image prompts for social media based on the following content:
    "{content}"
    
    Each prompt should be:
    1. Specific and detailed
    2. Include style (photographic, illustration, minimalist, etc.)
    3. Include lighting and colors
    4. Focus on visual engagement
    
    Format each prompt as "Prompt X: [description]"
    """
    
    try:
        return generate_with_fallback(prompt)
    except Exception as e:
        logger.error(f"Image prompt generation failed: {str(e)}")
        return None


def optimize_prompt(prompt, user_context=None, platform=None):
    """Dynamic prompt optimization based on user data and platform requirements"""
    optimized_prompt = prompt
    
    if user_context:
        optimized_prompt = f"""
        {user_context}
        
        {prompt}
        """
    
    if platform:
        platform_specific_rules = {
            'twitter': 'Keep responses concise and engaging. Use hashtags. Max length: 280 characters per tweet.',
            'instagram': 'Use engaging language with emojis. Include calls to action. Max length: 2200 characters.',
            'linkedin': 'Maintain professional tone. Highlight expertise. Include relevant hashtags.',
            'facebook': 'Use conversational tone. Include questions for engagement.',
            'tiktok': 'Use energetic, casual tone. Include trending references.',
            'reddit': 'Use authentic, community-focused tone. Avoid self-promotion.',
            'pinterest': 'Use inspiring, aspirational language. Include keywords.',
            'youtube': 'Use SEO-optimized language. Include timestamps and links.',
            'blog': 'Use comprehensive, informative tone. Include headings and structure.'
        }
        
        if platform in platform_specific_rules:
            optimized_prompt = f"""
            {platform_specific_rules[platform]}
            
            {optimized_prompt}
            """
    
    return optimized_prompt


def exponential_backoff(attempt):
    """Calculate exponential backoff delay"""
    delay = min(INITIAL_RETRY_DELAY * (2 ** attempt), MAX_RETRY_DELAY)
    return delay


def validate_content_quality(content):
    """Validate that generated content meets minimum quality standards"""
    if not content or len(content.strip()) < 10:
        return False, "Content too short"
    
    # Check for common error patterns
    error_indicators = [
        "error", "failed", "unable to", "cannot generate",
        "sorry", "i cannot", "i apologize"
    ]
    content_lower = content.lower()
    if any(indicator in content_lower[:100] for indicator in error_indicators):
        return False, "Content appears to be an error message"
    
    return True, "OK"


def generate_with_mistral(prompt, image_path=None):
    """Generate content using Mistral API (text-only, image_path is ignored)"""
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        raise RuntimeError("Mistral API key not configured")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "mistral-tiny",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
        "max_tokens": 1500  # increased from 1000
    }
    
    try:
        response = requests.post(
            "https://api.mistral.ai/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
        return clean_markdown_formatting(content)
    except Exception as e:
        raise RuntimeError(f"Mistral API error: {str(e)}")


def generate_with_gemini(prompt, image_path=None):
    """Generate content using Gemini API (supports text and images)"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Gemini API key not configured")
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        safety_settings = [
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_ONLY_HIGH"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_ONLY_HIGH"}
        ]
        
        if image_path:
            with open(image_path, "rb") as img_file:
                image_bytes = img_file.read()
            response = model.generate_content(
                [
                    {"text": prompt},
                    {"inline_data": {"mime_type": "image/jpeg", "data": image_bytes}}
                ],
                safety_settings=safety_settings,
                generation_config={
                    "max_output_tokens": 1500,
                    "temperature": 0.7
                }
            )
        else:
            response = model.generate_content(
                prompt,
                safety_settings=safety_settings,
                generation_config={
                    "max_output_tokens": 1500,
                    "temperature": 0.7
                }
            )
        return clean_markdown_formatting(response.text)
    except Exception as e:
        raise RuntimeError(f"Gemini API error: {str(e)}")


def generate_with_retry(api_func, prompt, image_path=None, max_retries=MAX_RETRIES):
    """
    Wrapper function that adds retry logic with exponential backoff
    
    Args:
        api_func: The API function to call (generate_with_mistral or generate_with_gemini)
        prompt: The prompt to generate content for
        image_path: Optional path to image
        max_retries: Maximum number of retry attempts
    
    Returns:
        Generated content string
    """
    last_error = None
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Attempt {attempt + 1}/{max_retries} for {api_func.__name__}")
            content = api_func(prompt, image_path)
            
            # Validate content quality
            is_valid, validation_msg = validate_content_quality(content)
            if not is_valid:
                logger.warning(f"Content validation failed: {validation_msg}")
                if attempt < max_retries - 1:
                    time.sleep(exponential_backoff(attempt))
                    continue
                else:
                    raise RuntimeError(f"Content quality validation failed: {validation_msg}")
            
            logger.info(f"Successfully generated content with {api_func.__name__}")
            return content
            
        except Exception as e:
            last_error = e
            logger.warning(f"Attempt {attempt + 1} failed: {str(e)}")
            
            # Don't retry on configuration errors
            if "not configured" in str(e).lower():
                raise
            
            # Wait before retrying (except on last attempt)
            if attempt < max_retries - 1:
                delay = exponential_backoff(attempt)
                logger.info(f"Retrying in {delay} seconds...")
                time.sleep(delay)
    
    # All retries exhausted
    raise RuntimeError(f"All {max_retries} attempts failed. Last error: {str(last_error)}")


def generate_with_fallback(prompt, image_path=None):
    """
    Intelligent fallback mechanism: tries Gemini first (if image), then Mistral, then Gemini again
    
    Args:
        prompt: The prompt to generate content for
        image_path: Optional path to image
    
    Returns:
        Generated content string
    """
    errors = []
    
    # Strategy 1: If image is present, try Gemini first (supports multimodal)
    if image_path:
        try:
            logger.info("Attempting generation with Gemini (image present)")
            return generate_with_retry(generate_with_gemini, prompt, image_path)
        except Exception as e:
            error_msg = f"Gemini failed: {str(e)}"
            logger.warning(error_msg)
            errors.append(error_msg)
    
    # Strategy 2: Try Mistral (text-only, but often faster)
    try:
        logger.info("Attempting generation with Mistral")
        return generate_with_retry(generate_with_mistral, prompt, None)
    except Exception as e:
        error_msg = f"Mistral failed: {str(e)}"
        logger.warning(error_msg)
        errors.append(error_msg)
    
    # Strategy 3: Final fallback to Gemini (if not already tried with image)
    if not image_path:
        try:
            logger.info("Final fallback: attempting generation with Gemini")
            return generate_with_retry(generate_with_gemini, prompt, None)
        except Exception as e:
            error_msg = f"Gemini fallback failed: {str(e)}"
            logger.warning(error_msg)
            errors.append(error_msg)
    
    # All strategies failed
    error_summary = " | ".join(errors)
    raise RuntimeError(f"All generation strategies failed: {error_summary}")


def generate_content(prompt, image_path=None, use_fallback=True, user_context=None, platform=None):
    """
    Main entry point for content generation with reliability features and dynamic prompt optimization
    
    Args:
        prompt: The prompt to generate content for
        image_path: Optional path to image
        use_fallback: Whether to use fallback mechanism (recommended)
        user_context: Optional user-specific context for personalization
        platform: Optional platform name for platform-specific optimization
    
    Returns:
        Generated content string
    """
    # Optimize prompt based on user context and platform
    optimized_prompt = optimize_prompt(prompt, user_context, platform)
    
    if use_fallback:
        return generate_with_fallback(optimized_prompt, image_path)
    else:
        # Direct generation with retry (for backwards compatibility)
        if image_path:
            return generate_with_retry(generate_with_gemini, optimized_prompt, image_path)
        else:
            return generate_with_retry(generate_with_mistral, optimized_prompt, None)


def generate_with_image_prompt(content, platform=None):
    """Generate content with image prompt suggestions"""
    image_prompt = generate_image_prompt(content)
    return {
        'content': content,
        'image_prompt': image_prompt,
        'analysis': analyze_content(content)
    }


def process_multilingual_content(content, languages=['en', 'es', 'fr']):
    """Generate content in multiple languages"""
    translations = {}
    for lang in languages:
        if lang == 'en':
            translations[lang] = content
        else:
            translations[lang] = translate_content(content, lang)
    return translations


def generate_optimized_content(topic, platforms, user_context=None, **kwargs):
    """Generate platform-optimized content with AI improvements"""
    from ..utils import PLATFORM_PROMPTS
    
    results = {}
    
    for platform in platforms:
        if platform not in PLATFORM_PROMPTS:
            continue
            
        # Generate base content for platform
        base_prompt = PLATFORM_PROMPTS[platform].format(
            topic=topic,
            length=kwargs.get('length', 150),
            image_hint=''
        )
        
        # Add additional context
        if kwargs.get('tone'):
            base_prompt += f"\n\nTone: {kwargs['tone']}"
        if kwargs.get('audience'):
            base_prompt += f"\nTarget Audience: {kwargs['audience']}"
        if kwargs.get('cta'):
            base_prompt += f"\nCall to Action: {kwargs['cta']}"
        if kwargs.get('keywords'):
            base_prompt += f"\nSEO Keywords to include: {kwargs['keywords']}"
        if kwargs.get('description'):
            base_prompt += f"\n\n**USER'S VISION FOR THIS CONTENT:**\n{kwargs['description']}"
        
        # Generate content with dynamic optimization
        try:
            content = generate_content(
                base_prompt,
                user_context=user_context,
                platform=platform,
                use_fallback=True
            )
            
            # Analyze content
            analysis = analyze_content(content)
            
            # Generate image prompts
            image_prompt = generate_image_prompt(content)
            
            # Process multilingual if requested
            if kwargs.get('languages'):
                translations = process_multilingual_content(content, kwargs['languages'])
            else:
                translations = None
                
            results[platform] = {
                'content': content,
                'analysis': analysis,
                'image_prompt': image_prompt,
                'translations': translations
            }
            
        except Exception as e:
            logger.error(f"Error generating content for {platform}: {str(e)}")
            results[platform] = {
                'content': f"Error generating content: {str(e)}",
                'analysis': None,
                'image_prompt': None,
                'translations': None
            }
    
    return results
