"""Print the top 5 headlines from Wikipedia's Current events portal."""

import sys

import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/Portal:Current_events"
HEADERS = {"User-Agent": "Mozilla/5.0"}
# Each day's news sits in <div class="current-events-content">. Nested <li> tags
# group stories by topic, so only an <li> with no list inside it is a story.
SELECTOR = "div.current-events-content li:not(:has(ul))"
COUNT = 5


def extract_headlines(html, limit=COUNT):
    """Return up to `limit` unique, non-empty headlines in page order."""
    soup = BeautifulSoup(html, "html.parser")
    headlines = []
    for tag in soup.select(SELECTOR):
        # Drop source links such as "(Reuters)" from the end of each story.
        for source in tag.select("a.external"):
            if source.get_text().startswith("("):
                source.decompose()
        text = " ".join(tag.get_text().split())
        if text and text not in headlines:
            headlines.append(text)
            if len(headlines) == limit:
                break
    return headlines


def main():
    try:
        page = requests.get(URL, headers=HEADERS, timeout=10)
    except requests.RequestException as error:
        sys.exit(f"Could not reach {URL}: {error}")

    if page.status_code != 200:
        sys.exit(f"Request failed with status code {page.status_code}")

    # page.content lets BeautifulSoup detect the encoding itself.
    headlines = extract_headlines(page.content)

    if not headlines:
        sys.exit("No headlines found. The page layout may have changed.")

    for number, headline in enumerate(headlines, 1):
        print(f"{number}. {headline}")

    if len(headlines) < COUNT:
        print(f"Only found {len(headlines)} of {COUNT} headlines.", file=sys.stderr)


if __name__ == "__main__":
    main()
