import pytest

from app.evaluation.metrics import precision_at_k, recall_at_k, reciprocal_rank
from app.search.bm25 import bm25_search
from app.search.hybrid import hybrid_search
from app.search.tfidf import tfidf_search
from app.search.tokenizer import tokenize

DOCS = ["Passage re-ranking with BERT",
        "Dense passage retrieval for question answering",
        "Attention is all you need"]


def test_metrics():
    ranked, relevant = [12, 7, 15, 3, 9], {7, 15, 20}
    assert precision_at_k(ranked, relevant, 5) == 0.4
    assert recall_at_k(ranked, relevant, 5) == pytest.approx(2 / 3)
    assert reciprocal_rank(ranked, relevant) == 0.5


@pytest.mark.parametrize("search", [bm25_search, tfidf_search, hybrid_search])
def test_ranking(search):
    assert [i for i, _ in search("passage bert", DOCS)] == [0, 1]


def test_tokenizer():
    assert tokenize("The BERT model") == ["bert", "model"]