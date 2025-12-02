import requests
from bs4 import BeautifulSoup

def get_articles():
    url = "https://www.jagran.com/news/national-news"
    response = requests.get(url)
    response.encoding = 'utf-8'

    if response.status_code != 200:
        print("Failed to fetch page:", response.status_code)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    # Jagran headlines are inside <h3> or <h2> with <a>
    for item in soup.select("h3 a, h2 a"):
        title = item.get_text(strip=True)
        link = item.get("href")

        if title and link:
            if not link.startswith("http"):
                link = "https://www.jagran.com" + link
            articles.append({
                "title": title,
                "link": link,
                "language": "hi"
            })

    print(f"Fetched {len(articles)} articles.")
    return articles


def get_english_articles():
    """
    Simple English scraper for a single English news section.
    You can add more English sources later or adjust selectors per site.
    """
    import requests
    from bs4 import BeautifulSoup

    url = "https://www.thehindu.com/news/national/"  # example English source
    try:
        response = requests.get(url, timeout=10)
        response.encoding = 'utf-8'
    except Exception as e:
        print("Failed to fetch English site:", e)
        return []

    if response.status_code != 200:
        print("Failed to fetch page:", response.status_code)
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    articles = []
    for item in soup.select("h3 a, h2 a, a.story-card-news"):  # a few common selectors
        title = item.get_text(strip=True)
        link = item.get("href")
        if title and link:
            if not link.startswith("http"):
                # prepend site origin when needed
                link = "https://www.thehindu.com" + link
            articles.append({
                "title": title,
                "link": link,
                "language": "English"
            })

    print(f"Fetched {len(articles)} English articles.")
    return articles


# For quick local test, you can keep this under __main__ temporarily:
if __name__ == "__main__":
    en = get_english_articles()
    for i, a in enumerate(en[:10], 1):
        print(f"E{i}. {a['title']}")


if __name__ == "__main__":
    news = fetch_hindi_news()
    for i, article in enumerate(news[:10], 1):
        print(f"{i}. {article['title']}")
