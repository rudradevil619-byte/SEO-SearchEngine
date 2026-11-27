import indexer

from ranking import rank


def search(query):

    if indexer.matrix is None:
        indexer.build_index()

    if indexer.matrix is None or not indexer.pages:
        return []

    query_lower = query.strip().lower()

    # Direct URL/title substring match for queries that look like URLs or keywords.
    url_matches = []
    for page in indexer.pages:
        page_url = page[1] or ""
        page_title = page[2] or ""
        if query_lower in page_url.lower() or query_lower in page_title.lower():
            url_matches.append({
                "title": page_title,
                "url": page_url,
                "score": 1.0
            })

    if url_matches:
        return url_matches

    query_vector = indexer.vectorizer.transform([query])

    scores = rank(query_vector, indexer.matrix)

    results = []

    for i, score in enumerate(scores):

        if score > 0:

            results.append({
                "title": indexer.pages[i][2],
                "url": indexer.pages[i][1],
                "score": float(score)
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results