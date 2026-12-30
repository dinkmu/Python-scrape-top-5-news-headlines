# Top 5 Headlines

A small Python script that prints 5 headlines from Wikipedia's
[Current events portal](https://en.wikipedia.org/wiki/Portal:Current_events),
using `requests` and `BeautifulSoup`.

## Setup

```bash
python -m venv venv
```

Activate it:

- Windows (PowerShell): `venv\Scripts\Activate.ps1`
- macOS / Linux: `source venv/bin/activate`

```bash
pip install -r requirements.txt
```

## Run

```bash
python headlines.py
```

## How the headlines are found

Each day's news is in `div.current-events-content`. Outer list items are topic
labels, so the script selects only `<li>` items with no list inside them.
