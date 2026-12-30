"""Print the top 5 headlines from BBC News."""

import sys

import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
HEADERS = {
    # A normal Chrome User-Agent. All major browsers start it with "Mozilla/5.0".
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    )
}
# On BBC News each headline is expected to be an <h2 data-testid="card-headline">.
# To check: right-click a headline in Chrome and choose Inspect.
SELECTOR = 'h2[data-testid="card-headline"]'
COUNT = 5


def extract_headlines(html, limit=COUNT):
    """Return up to `limit` unique, non-empty headlines in page order."""
    soup = BeautifulSoup(html, "html.parser")
    headlines = []
    for tag in soup.select(SELECTOR):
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
