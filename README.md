# SEO-SearchEngine
# SearchEngine

A lightweight web search engine built with Python and Flask. It crawls websites, extracts page content, stores indexed pages in SQLite, and ranks search results using TF-IDF and cosine similarity.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/flask-web%20app-lightgrey)
![SQLite](https://img.shields.io/badge/storage-SQLite-003B57)
![License](https://img.shields.io/badge/license-MIT-green)

<!-- Add a screenshot or GIF of the search page and a results page here:
![SearchEngine demo](docs/demo.gif)
-->

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Usage](#usage)
- [Design Decisions](#design-decisions)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Features

- Web crawler with configurable depth
- HTML title and text extraction
- SQLite-backed page storage
- TF-IDF document indexing
- Cosine-similarity ranking
- Direct URL and title matching
- Flask web interface
- URL-based crawling from the search page

## How It Works

```mermaid
flowchart LR
    A[URL] --> B[Crawler<br/>Requests]
    B --> C[Parser<br/>Beautiful Soup]
    C --> D[(SQLite<br/>data/search.db)]
    D --> E[Indexer<br/>TF-IDF matrix]
    F[Search query] --> G[Ranking<br/>cosine similarity]
    E --> G
    G --> H[Results page]
```

1. The crawler downloads a webpage using Requests.
2. Beautiful Soup extracts the page title and visible text.
3. The page URL, title, and content are stored in `data/search.db`.
4. scikit-learn builds a TF-IDF matrix from indexed page content.
5. Queries are converted into the same vector space and ranked using cosine similarity.
6. Exact URL or title matches are returned first.

## Project Structure

```text
SearchEngine/
├── app.py            # Flask routes and application entry point
├── crawler.py        # Web crawler
├── database.py       # SQLite database operations
├── indexer.py        # TF-IDF index construction
├── parser.py         # HTML parsing and text extraction
├── ranking.py        # Cosine-similarity ranking
├── search.py         # Search and result handling
├── utils.py          # Shared helpers
└── requirements.txt  # Python dependencies
```

## Requirements

- Python 3.8+
- Flask
- Requests
- Beautiful Soup 4
- scikit-learn
- NumPy

All dependencies are listed in `requirements.txt`.

## Installation

```bash
git clone https://github.com/rust-devil/SearchEngine.git
cd SearchEngine
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

Then open <http://127.0.0.1:5000> in your browser.

## Usage

### Search

Enter a keyword or phrase in the web interface. Results are ranked by similarity to the page content. Pages whose URL or title match the query exactly are shown first.

> The index only contains pages you have crawled, so crawl a few sites before searching.

### Crawl a website

Use the crawl route:

```text
http://127.0.0.1:5000/crawl?url=https://example.com
```

This crawls the supplied page and the links discovered within one level of it. Crawling is synchronous, so pages with many links may take a while to finish.

### Crawl from the search box

You can also enter an HTTP or HTTPS URL directly into the search field. If it has not been crawled yet, the application crawls it first and then runs the search.

## Design Decisions

- **TF-IDF + cosine similarity:** simple, explainable, and a good fit for learning how ranking works without external search infrastructure.
- **SQLite:** zero-setup storage that keeps the project easy to run locally.
- **Flask:** minimal framework that keeps the focus on crawling, indexing, and ranking.
- **Exact URL/title matches first:** gives predictable results when a user searches for a known page.

## Limitations

- Crawling is shallow and defaults to a depth of one level.
- Crawled results are stored locally in SQLite.
- Crawled HTML is not deduplicated by canonical URL.
- The crawler has no `robots.txt` enforcement or crawl-delay policy, so only crawl sites you are allowed to crawl and be considerate of request volume.
- This project is intended for educational use rather than production-scale web search.

## Roadmap

- [ ] Respect `robots.txt` and add a crawl delay
- [ ] Canonical URL normalization and deduplication
- [ ] Cache the TF-IDF index and refresh it only after crawls
- [ ] Result snippets with highlighted matches
- [ ] Compare ranking with BM25
- [ ] Unit tests (`pytest`) and CI with GitHub Actions
- [ ] Background or asynchronous crawling
- [ ] Pinned dependency versions

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r requirements.txt`. |
| No results found | Crawl at least one page first using `/crawl?url=...`. |
| Crawl fails or times out | Check the URL, your network connection, and whether the site blocks automated requests. |
| Port 5000 already in use | Stop the other process using it, or change the port in `app.py`. |

## Contributing

Issues and pull requests are welcome. For larger changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
