DEFAULT_LENGTH = 50
MAX_SCRAPE_LENGTH = 1500

# Professional-grade platform prompts using proven copywriting frameworks
PLATFORM_PROMPTS = {
    "twitter": (
        "Create a high-engagement Twitter/X thread about '{topic}' using the AIDA framework (Attention, Interest, Desire, Action):\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HOOK TWEET (max 280 chars): Start with a bold statement, surprising stat, or provocative question that stops scrolling. Include 1-2 relevant emojis.\\n"
        "2. MAIN CONTENT ({length} words across 2-4 tweets): Break down your message into digestible insights. Each tweet should provide value.\\n"
        "3. ENGAGEMENT: Include a question or controversial take to spark replies\\n"
        "4. HASHTAGS: Add 2-3 trending, relevant hashtags (research current trends)\\n"
        "5. CTA: End with a clear call-to-action (follow, retweet, reply, visit link)\\n\\n"
        "TONE: Conversational, punchy, authentic. Use short sentences. Avoid corporate speak.\\n"
        "FORMATTING: Use line breaks for readability. Number key points (1/, 2/, 3/).\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Must be shareable, quotable, and drive engagement. Think viral potential."
    ),
    "instagram": (
        "Create a scroll-stopping Instagram post about '{topic}' using the PAS framework (Problem, Agitate, Solution):\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. OPENING HOOK (first 2 lines): Grab attention immediately. This shows in feed preview - make it count!\\n"
        "2. MAIN CAPTION ({length} words): Tell a story or share valuable insights. Use short paragraphs (2-3 lines max).\\n"
        "3. EMOTIONAL CONNECTION: Include personal anecdote, relatable struggle, or inspiring message\\n"
        "4. VALUE DELIVERY: Provide actionable tips, insights, or entertainment\\n"
        "5. CALL-TO-ACTION: Clear next step (save this, tag a friend, share your thoughts, click link in bio)\\n"
        "6. HASHTAGS: 8-12 mix of popular and niche hashtags (separate from caption with line breaks)\\n"
        "7. EMOJIS: Strategic placement for visual breaks and emphasis (don't overdo it)\\n\\n"
        "TONE: Authentic, relatable, inspiring. Write like you're talking to a friend.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Must encourage saves and shares. Think: 'I need to send this to someone.'"
    ),
    "medium": (
        "Write a comprehensive, publication-worthy Medium article about '{topic}' using professional journalism standards:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HEADLINE: Compelling, specific, promise-driven (consider: 'How to...', 'Why...', 'The Ultimate Guide to...')\\n"
        "2. SUBTITLE: Expand on headline, set expectations (1 sentence)\\n"
        "3. HOOK (first 2-3 paragraphs): Start with a story, surprising fact, or bold statement. Make readers want to continue.\\n"
        "4. MAIN CONTENT ({length} words minimum):\\n"
        "   - Use H2 and H3 headings to organize sections\\n"
        "   - Include specific examples, data, or case studies\\n"
        "   - Use bullet points and numbered lists for scannability\\n"
        "   - Add pull quotes for emphasis\\n"
        "5. CONCLUSION: Summarize key takeaways (3-5 bullet points) and provide clear next steps\\n"
        "6. CALL-TO-ACTION: Encourage claps, follows, or engagement\\n\\n"
        "TONE: Authoritative yet accessible. Thought-leadership quality.\\n"
        "FORMATTING: Use markdown (##, ###, *, >, etc.). Include strategic white space.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Publication-ready. Could be featured in top Medium publications. Provide genuine value and insights."
    ),
    "linkedin": (
        "Write a professional, engagement-driving LinkedIn post about '{topic}' using the BAB framework (Before-After-Bridge):\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HOOK (first 2 lines): Start with a relatable problem, surprising insight, or bold statement. First line is crucial!\\n"
        "2. MAIN CONTENT ({length} words):\\n"
        "   - Share professional insights or lessons learned\\n"
        "   - Include specific examples or mini case study\\n"
        "   - Provide actionable advice (numbered list works well)\\n"
        "   - Show expertise without being preachy\\n"
        "3. CREDIBILITY: Subtly establish authority (experience, results, credentials)\\n"
        "4. ENGAGEMENT DRIVER: End with a thought-provoking question or request for experiences\\n"
        "5. HASHTAGS: 3-5 industry-relevant hashtags\\n"
        "6. FORMATTING: Use line breaks every 2-3 lines. Consider emojis for bullet points (✅ ⚡ 💡)\\n\\n"
        "TONE: Professional but personable. Thought leader, not salesperson. Humble confidence.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Should spark meaningful professional discussions. Aim for comments, not just likes."
    ),
    "facebook": (
        "Create a highly engaging Facebook post about '{topic}' designed for maximum reach and interaction:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HOOK (first line): Grab attention with emotion, curiosity, or relatability\\n"
        "2. MAIN CONTENT ({length} words):\\n"
        "   - Tell a story or share relatable experience\\n"
        "   - Keep paragraphs short (2-3 sentences)\\n"
        "   - Use conversational language\\n"
        "3. EMOTIONAL APPEAL: Make people feel something (joy, nostalgia, inspiration, surprise)\\n"
        "4. COMMUNITY BUILDING: Create sense of shared experience or identity\\n"
        "5. ENGAGEMENT TRIGGER: Ask for opinions, experiences, or tag a friend\\n"
        "6. EMOJIS: Use 2-4 relevant emojis for visual appeal\\n"
        "7. HASHTAGS: 2-3 relevant hashtags (Facebook uses them less than other platforms)\\n\\n"
        "TONE: Warm, friendly, conversational. Like chatting with friends.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Should encourage comments and shares. Think: 'This is so relatable!' or 'I have to share this!'"
    ),
    "tiktok": (
        "Write a viral-worthy TikTok video script about '{topic}' optimized for the algorithm:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HOOK (first 3 seconds): CRITICAL! Use pattern interrupt - surprising statement, question, or visual cue. Examples: 'Wait for it...', 'You're doing this wrong...', 'POV:', 'This changed everything...'\\n"
        "2. SCRIPT ({length} words):\\n"
        "   - Fast-paced, energetic delivery\\n"
        "   - Short sentences and phrases\\n"
        "   - Include text overlay suggestions\\n"
        "   - Note key visual moments or transitions\\n"
        "3. VALUE/ENTERTAINMENT: Teach something, make them laugh, or inspire them - pick one focus\\n"
        "4. TRENDING ELEMENTS: Suggest current trending sound or format (e.g., 'Use trending audio: [genre]')\\n"
        "5. ENGAGEMENT HACK: Include a question or 'comment X if you agree' moment\\n"
        "6. CTA: Like, follow, save, or duet/stitch invitation\\n"
        "7. HASHTAGS: 3-5 mix of trending and niche hashtags\\n\\n"
        "TONE: Energetic, authentic, Gen-Z friendly. No millennial cringe.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Must have viral potential. Think: watch time, rewatchability, shareability."
    ),
    "reddit": (
        "Write an authentic, community-valued Reddit post about '{topic}' that won't get downvoted:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. TITLE: Clear, specific, honest. No clickbait (Redditors hate that). Consider subreddit norms.\\n"
        "2. OPENING: Get straight to the point. Provide context if needed.\\n"
        "3. MAIN CONTENT ({length} words):\\n"
        "   - Be genuine and transparent\\n"
        "   - Share personal experience or ask genuine question\\n"
        "   - Provide value to the community\\n"
        "   - Use proper formatting (paragraphs, bullet points)\\n"
        "4. COMMUNITY RESPECT: Acknowledge you're not an expert if applicable. Be humble.\\n"
        "5. DISCUSSION STARTER: Ask for others' experiences, opinions, or advice\\n"
        "6. NO SELF-PROMOTION: Reddit hates ads. Provide value first.\\n\\n"
        "TONE: Authentic, humble, conversational. Like talking to knowledgeable peers.\\n"
        "FORMATTING: Use Reddit markdown (**, *, >, etc.)\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Must add value to the community. Think: 'This deserves upvotes and thoughtful comments.'"
    ),
    "pinterest": (
        "Write a high-converting Pinterest pin description about '{topic}' optimized for search and saves:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. HEADLINE (first line): Keyword-rich, benefit-driven. This is what shows in feed.\\n"
        "2. DESCRIPTION ({length} words):\\n"
        "   - Front-load important keywords (Pinterest is a search engine!)\\n"
        "   - Describe the value/benefit clearly\\n"
        "   - Include specific details (numbers, steps, results)\\n"
        "   - Use natural language, not keyword stuffing\\n"
        "3. INSPIRATION/ASPIRATION: Paint a picture of the outcome or transformation\\n"
        "4. CALL-TO-ACTION: 'Click to learn more', 'Save for later', 'Get the full guide'\\n"
        "5. BOARD SUGGESTION: Recommend relevant board name\\n"
        "6. HASHTAGS: 3-5 specific, searchable hashtags\\n\\n"
        "TONE: Inspiring, helpful, aspirational. Focus on benefits and outcomes.\\n"
        "SEO FOCUS: Think like a search engine. What would someone search for?\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Must be save-worthy and drive clicks. Think: 'I need to remember this!'"
    ),
    "youtube": (
        "Write a click-worthy, SEO-optimized YouTube video description about '{topic}':\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. TITLE (not in description, but suggest one): Compelling, keyword-rich, under 60 chars. Include numbers or power words.\\n"
        "2. FIRST 2 LINES: Most important! Visible before 'Show more'. Hook viewers and include main keyword.\\n"
        "3. MAIN DESCRIPTION ({length} words):\\n"
        "   - Expand on video content with timestamps\\n"
        "   - Include relevant keywords naturally (first 200 words matter most for SEO)\\n"
        "   - Add value beyond the video\\n"
        "4. TIMESTAMPS: Suggest chapter markers (e.g., 0:00 Intro, 2:15 Main Point)\\n"
        "5. LINKS: Suggest relevant links (resources, social media, website)\\n"
        "6. CALL-TO-ACTION: Subscribe, like, comment, notification bell, watch next video\\n"
        "7. HASHTAGS: 3-4 relevant hashtags (YouTube uses first 3)\\n"
        "8. ABOUT SECTION: 2-3 sentence channel description\\n\\n"
        "TONE: Enthusiastic, helpful, professional.\\n"
        "SEO OPTIMIZATION: Include target keywords in first 200 words. Think search intent.\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Should improve CTR and watch time. Provide genuine value in description itself."
    ),
    "blog": (
        "Write a comprehensive, SEO-optimized blog post about '{topic}' that ranks and converts:\\n\\n"
        "STRUCTURE REQUIREMENTS:\\n"
        "1. TITLE (H1): SEO-optimized, compelling, includes target keyword. Consider: 'Ultimate Guide', 'How to', 'X Ways to', '[Year] Guide'\\n"
        "2. META DESCRIPTION (suggest one): 150-160 chars, includes keyword, compelling click reason\\n"
        "3. INTRODUCTION (first 100 words):\\n"
        "   - Hook with problem or promise\\n"
        "   - Include target keyword early\\n"
        "   - Preview what reader will learn\\n"
        "4. MAIN CONTENT ({length} words minimum):\\n"
        "   - Use H2 and H3 headings (include keywords)\\n"
        "   - Short paragraphs (2-4 sentences)\\n"
        "   - Include bullet points and numbered lists\\n"
        "   - Add examples, data, or case studies\\n"
        "   - Use transition phrases between sections\\n"
        "5. VISUAL SUGGESTIONS: Note where images, infographics, or screenshots would help\\n"
        "6. CONCLUSION: Summarize key points, provide clear next steps\\n"
        "7. CALL-TO-ACTION: Newsletter signup, product link, related content, social share\\n\\n"
        "TONE: Authoritative, helpful, conversational. Expert but accessible.\\n"
        "SEO REQUIREMENTS:\\n"
        "- Include target keyword in title, first paragraph, and 2-3 H2s\\n"
        "- Use LSI keywords (related terms) naturally\\n"
        "- Internal and external link suggestions\\n"
        "{image_hint}\\n\\n"
        "QUALITY STANDARDS: Should rank on page 1 of Google and convert readers. Provide comprehensive, actionable value."
    )
}

def validate_input(data):
    if not data or "topic" not in data or "platforms" not in data:
        raise ValueError("Missing required fields: 'topic' and 'platforms'")
    if not isinstance(data["topic"], str) or len(data["topic"].strip()) < 3:
        raise ValueError("Topic must be a string with at least 3 characters")
    if not isinstance(data["platforms"], list) or not data["platforms"]:
        raise ValueError("Platforms must be a non-empty list")
    length = int(data.get("length", DEFAULT_LENGTH))
    if length <= 0:
        raise ValueError("Length must be a positive integer")
    tone = data.get("tone", "neutral")
    audience = data.get("audience", "")
    cta = data.get("cta", "")
    return {
        "topic": data["topic"].strip(),
        "platforms": [p for p in data["platforms"] if p in PLATFORM_PROMPTS],
        "length": length,
        "webscrape_url": data.get("webscrape_url", "").strip(),
        "tone": tone,
        "audience": audience,
        "cta": cta
    }

def clean_markdown_formatting(text):
    """Clean markdown formatting from AI-generated content while preserving structure"""
    import re
    
    if not text:
        return text
    
    # Remove markdown code blocks ``` (they're not useful for social media)
    text = re.sub(r'```[^`]*```', '', text, flags=re.DOTALL)
    text = re.sub(r'`([^`]+)`', r'\1', text)  # `code` -> code
    
    # Remove excessive newlines and clean up spacing
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'^\s+|\s+$', '', text, flags=re.MULTILINE)
    
    # Preserve basic markdown formatting (headings, bold, italic, lists, etc.)
    # Ensure proper line breaks for paragraphs
    text = text.replace('\n', '<br>')
    
    return text.strip()
