
import requests
import xml.etree.ElementTree as ET

NEWS_SOURCES = {
    "BBC": "https://feeds.bbci.co.uk/news/rss.xml",
    "The Guardian": "https://www.theguardian.com/world/rss",
    "NPR": "https://feeds.npr.org/1001/rss.xml"
}


def fetch_news():
    news_list = []

    for source, url in NEWS_SOURCES.items():
        print(f"\nFetching news from {source}...")

        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=15
            )
            response.raise_for_status()

            root = ET.fromstring(response.content)

            for item in root.findall(".//item"):
                headline = item.findtext("title", "").strip()
                article_url = item.findtext("link", "").strip()

                if headline and article_url:
                    news_list.append({
                        "source": source,
                        "headline": headline,
                        "url": article_url
                    })

            print(f"Successfully fetched news from {source}.")

        except Exception as error:
            print(f"Could not fetch {source}: {error}")

    print(f"\nTotal headlines fetched: {len(news_list)}")
    return news_list
