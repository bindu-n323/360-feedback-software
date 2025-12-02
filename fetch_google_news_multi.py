import requests
from bs4 import BeautifulSoup
from langdetect import detect
from database import save_article, create_table
from sentiment import analyze_news_sentiment

# Language map: ISO code -> pretty name for dashboard
LANGS = {
    "hi": "Hindi",
    "en": "English",
    "bn": "Bengali",
    "mr": "Marathi",
    "gu": "Gujarati",
    "pa": "Punjabi",
    "ml": "Malayalam",
    "ta": "Tamil",
    "te": "Telugu",
    "kn": "Kannada",
    "or": "Odia",
    "as": "Assamese",
}

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

def google_news_rss_url(lang_code: str) -> str:
    """
    Generates Google News RSS for a given language (India region)
    """
    return f"https://news.google.com/rss?hl={lang_code}-IN&gl=IN&ceid=IN:{lang_code}"


def fetch_lang(lang_code: str, pretty: str) -> int:
    url = google_news_rss_url(lang_code)
    try:
        r = requests.get(url, headers=UA, timeout=12)
        r.raise_for_status()
    except Exception as e:
        print(f"  ⚠️  {pretty}: fetch failed ({e})")
        return 0

    soup = BeautifulSoup(r.content, "xml")
    items = soup.find_all("item")
    if not items:
        print(f"  ⚠️  {pretty}: no items in RSS feed")
        return 0

    inserted = 0

    for it in items:
        if inserted >= 15:      # ✅ LIMIT FETCH PER LANGUAGE
            break

        title = (it.title.text or "").strip()
        link = (it.link.text or "").strip()
        if not title or not link:
            continue

        # Basic language verification (keeps speed high)
        try:
            detected = detect(title)
            if lang_code != "en" and detected != lang_code:
                continue
        except:
            pass

        # Sentiment + translation
        try:
            res = analyze_news_sentiment(title)
            english = res.get("english", title)
            sentiment = res.get("sentiment", "Neutral")
        except Exception:
            english = title
            sentiment = "Neutral"

        save_article(title, link, pretty, english, sentiment)
        inserted += 1

    print(f"  ✅ {pretty}: inserted {inserted} articles")
    return inserted


def fetch_many(target_langs):
    print("📰 Fetching Google News for:", ", ".join(target_langs))
    create_table()
    total = 0
    for code in target_langs:
        pretty = LANGS.get(code, code)
        total += fetch_lang(code, pretty)
    print(f"\n🎉 Total inserted across all languages: {total}")


if __name__ == "__main__":
    # ✅ Now including Tamil & Telugu + limit 15 per language
    target = ["hi", "en", "bn", "mr", "gu", "pa", "ml", "ta", "te"]
    fetch_many(target)
