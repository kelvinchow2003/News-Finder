import requests

from bs4 import BeautifulSoup

import feedparser

from datetime import datetime

def get_official_tpa_news():

    """

    Scrapes the official Green P news archive for service announcements.

    """

    url = "https://parking.greenp.com/news-archive/"

    print(f"--- Fetching Official News from {url} ---")

    headers = {

        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

    }

    try:

        response = requests.get(url, headers=headers)

        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # The site typically lists news in article tags or lists within the content section

        # We look for headings or links that look like news items

        content_area = soup.find('div', class_='entry-content') or soup.find('main')

        if not content_area:

            print("Could not locate main content area.")

            return

        # finding paragraphs or list items that contain dates or links

        items = content_area.find_all(['p', 'li', 'h3'])

        count = 0

        for item in items:

            text = item.get_text(strip=True)

            # simplistic filter to ensure we are getting substantial text

            if len(text) > 20 and count < 5: 

                print(f"• {text}")

                link = item.find('a')

                if link and link.get('href'):

                    print(f"  Link: {link.get('href')}")

                count += 1

        if count == 0:

            print("No recent items found in the standard structure.")

    except Exception as e:

        print(f"Error fetching official news: {e}")

    print("\n")

def get_google_news_rss():

    """

    Fetches recent news from Google News RSS feed for 'Toronto Parking Authority'.

    """

    # Query: Toronto Parking Authority, filtered for Canada (CA)

    rss_url = "https://news.google.com/rss/search?q=Toronto+Parking+Authority&hl=en-CA&gl=CA&ceid=CA:en"

    print(f"--- Fetching Media Coverage from Google News ---")

    try:

        feed = feedparser.parse(rss_url)

        if not feed.entries:

            print("No news entries found.")

            return

        # Print the top 5 entries

        for i, entry in enumerate(feed.entries[:5]):

            print(f"{i+1}. {entry.title}")

            print(f"   Published: {entry.published}")

            print(f"   Link: {entry.link}")

            print("-" * 40)

    except Exception as e:

        print(f"Error fetching Google News: {e}")

if __name__ == "__main__":

    print(f"News Search started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # 1. Get Official Service Announcements

    get_official_tpa_news()

    # 2. Get General Media Coverage

    get_google_news_rss()
 