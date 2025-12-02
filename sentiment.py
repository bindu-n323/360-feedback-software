from googletrans import Translator
from textblob import TextBlob

translator = Translator()

def analyze_news_sentiment(title, lang="auto"):
    try:
        # Step 1: translate to English if needed
        translated = translator.translate(title, src=lang, dest='en')
        english_text = translated.text
    except Exception as e:
        print("Translation failed:", e)
        english_text = title  # fallback if translation fails

    # Step 2: sentiment analysis
    blob = TextBlob(english_text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "original": title,
        "english": english_text,
        "sentiment": sentiment
    }

if __name__ == "__main__":
    sample = "प्रधानमंत्री ने नई योजना की घोषणा की"
    result = analyze_news_sentiment(sample, lang='hi')
    print(result)
