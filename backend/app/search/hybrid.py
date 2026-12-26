from app.search.bm25 import bm25_search
from app.search.tfidf import tfidf_search


def reciprocal_rank_fusion(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for rank, (index, _) in enumerate(ranking, start=1):
            scores[index] = scores.get(index, 0) + 1 / (k + rank)
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def hybrid_search(query, documents):
    return reciprocal_rank_fusion([
        bm25_search(query, documents),
        tfidf_search(query, documents),
    ])


if __name__ == "__main__":
    docs = ["Passage re-ranking with BERT",
            "Dense passage retrieval for question answering",
            "Attention is all you need"]
    for index, score in hybrid_search("passage bert", docs):
        print(round(score, 4), docs[index])