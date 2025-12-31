import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def smart_universal_scraper(url, filename="smart_data.csv"):
    print(f"🚀 Scraping: {url}")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        print(f"✅ Status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 🚨 AMAZON BOT DETECTION CHECK
    error_texts = ['sorry', 'something went wrong', '503', 'captcha', 'robot']
    page_text = soup.get_text().lower()
    if any(error in page_text for error in error_texts):
        print("🚫 AMAZON BLOCKED - Use these alternatives:")
        print("   https://quotes.toscrape.com")
        print("   https://books.toscrape.com") 
        print("   https://example.com")
        print("   https://news.ycombinator.com")
        return False
    
    data = []
    
    # MAIN CONTENT ONLY (skip navigation/errors)
    main_content = soup.find('main') or soup.find('article') or soup.body
    
    if main_content:
        # Headings
        for h in main_content.find_all(['h1', 'h2', 'h3'])[:10]:
            data.append({
                'type': f'{h.name.upper()}',
                'content': h.get_text().strip()[:150],
                'tag': h.name
            })
        
        # Paragraphs
        for p in main_content.find_all('p')[:15]:
            data.append({
                'type': 'PARAGRAPH',
                'content': p.get_text().strip()[:150],
                'tag': 'p'
            })
    
    # Links
    for a in soup.find_all('a', href=True)[:20]:
        if a.get_text().strip():
            data.append({
                'type': 'LINK',
                'content': a.get_text().strip()[:100],
                'url': a['href'][:200]
            })
    
    if data:
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"✅ SAVED {len(data)} ITEMS to {filename}")
        return True
    else:
        print("❌ No useful data found")
        return False

url = input("Enter URL (or press Enter for auto-test): ") or test_urls[0]
smart_universal_scraper(url, "smart_data.csv")
