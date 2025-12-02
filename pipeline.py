from scraper import get_articles, get_english_articles  # ✅ fetch both Hindi & English
from sentiment import analyze_news_sentiment
from database import save_article, create_table

def main():
    print("Initializing database...")
    create_table()

    print("\nFetching latest Hindi news...")
    hindi_articles = get_articles()
    print(f"Fetched {len(hindi_articles)} Hindi articles.")

    print("\nFetching latest English news...")
    english_articles = get_english_articles()
    print(f"Fetched {len(english_articles)} English articles.\n")

    # Combine both
    all_articles = hindi_articles + english_articles
    print(f"Total {len(all_articles)} articles to process.\n")

    if not all_articles:
        print("No new articles found.")
        return

    for idx, article in enumerate(all_articles, start=1):
        text = article.get("title", "")
        link = article.get("link", "")
        language = article.get("language", "Unknown")

        print(f"[{idx}] Processing ({language}): {text[:60]}...")

        # Analyze sentiment
        result = analyze_news_sentiment(text)
        english_text = result.get("english", text)
        sentiment = result.get("sentiment", "Neutral")

        # Save to DB
        save_article(text, link, language, english_text, sentiment)

    print("\n✅ All Hindi & English articles processed and saved successfully!")

if __name__ == "__main__":
    main()
