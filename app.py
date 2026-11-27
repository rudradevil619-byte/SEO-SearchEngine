from flask import Flask, render_template, request

from crawler import crawl

from database import create_tables, get_page_by_url

from indexer import build_index

from search import search

app = Flask(__name__)

create_tables()


@app.route("/crawl")
def crawl_site():

    url = request.args.get("url")

    crawl(url, depth=1)

    build_index()

    return "Finished Crawling"


@app.route("/", methods=["GET", "POST"])
def home():

    results = []
    query = ""
    searched = False

    if request.method == "POST":

        query = request.form["query"].strip()
        searched = True

        if query:
            if query.startswith("http://") or query.startswith("https://"):
                if get_page_by_url(query) is None:
                    crawl(query, depth=1)
                    build_index()

            results = search(query)

    return render_template(
        "index.html",
        results=results,
        query=query,
        searched=searched
    )


if __name__ == "__main__":
    app.run(debug=True)