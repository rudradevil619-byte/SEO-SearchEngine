from sklearn.feature_extraction.text import TfidfVectorizer

from database import get_all_pages


vectorizer = TfidfVectorizer(stop_words="english")

matrix = None

pages = []


def build_index():

    global matrix
    global pages

    pages = get_all_pages()

    documents = [page[3] or "" for page in pages]

    if not documents or all(not doc.strip() for doc in documents):
        matrix = None
        return

    try:
        matrix = vectorizer.fit_transform(documents)
    except ValueError:
        matrix = None