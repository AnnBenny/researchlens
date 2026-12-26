import math
from collections import Counter

from app.search.tokenizer import tokenize


def cosine(a: dict, b: dict) -> float:
    dot = sum(value * b.get(word, 0) for word, value in a.items())
    length_a = math.sqrt(sum(v * v for v in a.values()))
    length_b = math.sqrt(sum(v * v for v in b.values()))
    return dot / (length_a * length_b) if length_a and length_b else 0.0


def tfidf_search(query: str, documents: list[str]) -> list[tuple[int, float]]:
    tokens = [tokenize(d) for d in documents]
    total = len(documents)
    doc_freq = Counter(word for words in tokens for word in set(words))
    idf = {w: math.log((1 + total) / (1 + n)) + 1 for w, n in doc_freq.items()}

    def vector(words):
        return {w: c * idf[w] for w, c in Counter(words).items() if w in idf}

    query_vector = vector(tokenize(query))
    scores = [(i, cosine(query_vector, vector(words)))
              for i, words in enumerate(tokens)]
    matches = [item for item in scores if item[1] > 0]
    return sorted(matches, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    docs = ["Passage re-ranking with BERT",
            "Dense passage retrieval for question answering",
            "Attention is all you need"]
    for index, score in tfidf_search("passage bert", docs):
        print(round(score, 3), docs[index])