import requests
from helpers import speak

# Replace with your NewsAPI key from https://newsapi.org (free tier available)
NEWS_API_KEY = "YOUR_NEWSAPI_KEY_HERE"


def get_news():
    try:
        if NEWS_API_KEY == "YOUR_NEWSAPI_KEY_HERE":
            # Fallback: scrape BBC headlines via RSS (no key needed)
            import xml.etree.ElementTree as ET
            rss_url = "http://feeds.bbci.co.uk/news/rss.xml"
            res = requests.get(rss_url, timeout=5)
            root = ET.fromstring(res.content)
            items = root.findall(".//item")[:5]
            speak("Here are the top news headlines from BBC:")
            for i, item in enumerate(items, 1):
                title = item.find("title").text
                speak(f"Headline {i}: {title}")
            return

        url = (
            "https://newsapi.org/v2/top-headlines"
            f"?country=us&apiKey={NEWS_API_KEY}&pageSize=5"
        )
        res = requests.get(url, timeout=5).json()
        articles = res.get("articles", [])
        if not articles:
            speak("No news articles found.")
            return

        speak("Here are today's top headlines:")
        for i, article in enumerate(articles, 1):
            speak(f"Headline {i}: {article['title']}")
    except Exception as e:
        speak("Sorry, I couldn't fetch the news right now.")
