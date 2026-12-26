import math
from collections import Counter

from app.search.tokenizer import tokenize


def bm25_search(query: str, documents: list[str],
                k1: float = 1.5, b: float = 0.75) -> list[tuple[int, float]]:
    tokens = [tokenize(d) for d in documents]
    total = len(documents)
    if total == 0:
        return []
    average = sum(len(words) for words in tokens) / total
    doc_freq = Counter(word for words in tokens for word in set(words))

    results = []
    for index, words in enumerate(tokens):
        counts = Counter(words)
        score = 0.0
        for word in set(tokenize(query)):
            tf = counts[word]
            if tf == 0:
                continue
            n = doc_freq[word]
            idf = math.log(1 + (total - n + 0.5) / (n + 0.5))
            length = k1 * (1 - b + b * len(words) / average)
            score += idf * tf * (k1 + 1) / (tf + length)
        if score > 0:
            results.append((index, score))

    return sorted(results, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    docs = ["Passage re-ranking with BERT",
            "Dense passage retrieval for question answering",
            "Attention is all you need"]
    for index, score in bm25_search("passage bert", docs):
        print(round(score, 3), docs[index])