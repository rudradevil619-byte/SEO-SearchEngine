from sklearn.metrics.pairwise import cosine_similarity


def rank(query_vector, document_matrix):

    scores = cosine_similarity(query_vector, document_matrix)

    return scores.flatten()