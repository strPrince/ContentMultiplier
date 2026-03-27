import requests
from bs4 import BeautifulSoup
from ..utils import MAX_SCRAPE_LENGTH

def scrape_url_content(url):
    """Scrape and clean content from a URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ContentMultiplierBot/1.0'
        }
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        for element in soup(['script', 'style', 'nav', 'footer']):
            element.decompose()
        text = ' '.join(soup.stripped_strings)
        return text[:MAX_SCRAPE_LENGTH] if text else ""
    except Exception as e:
        raise RuntimeError(f"Could not scrape URL: {str(e)}")
