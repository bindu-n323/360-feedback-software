# fetch_south_news.py
import requests
from bs4 import BeautifulSoup
from database import save_article, create_table
from sentiment import analyze_news_sentiment

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

LANGS = {
    "kn": "Kannada",
    "ta": "Tamil",
    "te": "Telugu"
}

def google_rss(lang_code):
    # Google News RSS feed for the given language
    return f"https://news.google.com/rss?hl={lang_code}-IN&gl=IN&ceid=IN:{lang_code}"

def fetch_language_news(lang_code, lang_name):
    print(f"\n🗞️ Fetching {lang_name} news...")
    url = google_rss(lang_code)
    inserted = 0

    try:
        response = requests.get(url, headers=UA, timeout=12)
        response.raise_for_status()
    except Exception as e:
        print(f"⚠️  Failed to fetch {lang_name}: {e}")
        return 0

    soup = BeautifulSoup(response.content, "xml")
    items = soup.find_all("item")

    if not items:
        print(f"⚠️  No {lang_name} articles found.")
        return 0

    for item in items:
        title = item.title.text.strip() if item.title else ""
        link = item.link.text.strip() if item.link else ""
        if not title or not link:
            continue

        try:
            result = analyze_news_sentiment(title)
            english = result.get("english", title)
            sentiment = result.get("sentiment", "Neutral")
        except Exception:
            english = title
            sentiment = "Neutral"

        save_article(title, link, lang_name, english, sentiment)
        inserted += 1

    print(f"✅ Inserted {inserted} {lang_name} articles.")
    return inserted

def main():
    create_table()
    total = 0
    for code, name in LANGS.items():
        total += fetch_language_news(code, name)
    print(f"\n🎉 Total new South Indian articles inserted: {total}")

if __name__ == "__main__":
    main()
