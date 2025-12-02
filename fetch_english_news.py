import sqlite3
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from textblob import TextBlob

DB_PATH = "data/news.db"

def fetch_english_news():
    url = "https://timesofindia.indiatimes.com/rssfeeds/-2128936835.cms"  # TOI Top Stories RSS feed
    response = requests.get(url)
    soup = BeautifulSoup(response.content, features="xml")
    items = soup.find_all("item")

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    for item in items[:10]:  # limit to 10 for testing
        title = item.title.text
        link = item.link.text
        pub_date = item.pubDate.text if item.pubDate else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Simple sentiment analysis using TextBlob
        sentiment_score = TextBlob(title).sentiment.polarity
        if sentiment_score > 0:
            sentiment = "Positive"
        elif sentiment_score < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        cur.execute("""
            INSERT INTO news (title, sentiment, fetched_at, link, language)
            VALUES (?, ?, ?, ?, ?)
        """, (title, sentiment, pub_date, link, 'en'))

    conn.commit()
    conn.close()
    print("✅ English news inserted successfully!")

if __name__ == "__main__":
    fetch_english_news()
