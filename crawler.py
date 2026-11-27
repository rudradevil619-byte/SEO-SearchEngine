import requests

from bs4 import BeautifulSoup

from urllib.parse import urljoin

from parser import parse

from database import save_page


visited = set()


def crawl(url, depth=1):

    if depth < 0:
        return

    if url in visited:
        return

    visited.add(url)

    try:

        print("Crawling:", url)

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return

        title, text = parse(response.text)

        save_page(url, title, text)

        soup = BeautifulSoup(response.text, "html.parser")

        for a in soup.find_all("a", href=True):

            link = urljoin(url, a["href"])

            if link.startswith("http"):

                crawl(link, depth - 1)

    except Exception as e:
        print(e)