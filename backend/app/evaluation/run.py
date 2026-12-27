import json
import sys
import time
from pathlib import Path

from sqlalchemy import select

from app.db.database import SessionLocal
from app.evaluation.metrics import precision_at_k, recall_at_k, reciprocal_rank
from app.models.paper import Paper
from app.models.section import Section
from app.models.user import User
from app.search.bm25 import bm25_search
from app.search.hybrid import hybrid_search
from app.search.tfidf import tfidf_search

METHODS = {"bm25": bm25_search, "tfidf": tfidf_search, "hybrid": hybrid_search}
K = 5


def load_sections(email):
    with SessionLocal() as db:
        return db.execute(
            select(Section.id, Paper.title, Section.heading, Section.content)
            .join(Paper, Section.paper_id == Paper.id)
            .join(User, Paper.user_id == User.id)
            .where(User.email == email.lower())
            .where(~Section.heading.ilike("%references%"))
            .order_by(Section.id)
        ).all()


def main(mode, email):
    rows = load_sections(email)
    documents = [f"{r.title} {r.heading} {r.content}" for r in rows]
    queries = json.loads(Path(__file__).with_name("queries.json").read_text())

    if mode == "pool":
        for item in queries:
            found = set()
            for search in METHODS.values():
                found.update(i for i, _ in search(item["query"], documents)[:K])
            print(f"\nQUERY: {item['query']}")
            for i in sorted(found):
                print(f"  {rows[i].id}: {rows[i].title[:40]} | {rows[i].heading}")
        return

    judged = [q for q in queries if q["relevant"]]
    if not judged:
        print("Add relevant section IDs to queries.json first.")
        return

    print(f"{len(judged)} queries\nmethod   P@5    R@5    MRR    ms")
    for name, search in METHODS.items():
        p = r = m = ms = 0
        for item in judged:
            start = time.perf_counter()
            results = search(item["query"], documents)
            ms += (time.perf_counter() - start) * 1000
            ranked = [rows[i].id for i, _ in results]
            relevant = set(item["relevant"])
            p += precision_at_k(ranked, relevant, K)
            r += recall_at_k(ranked, relevant, K)
            m += reciprocal_rank(ranked, relevant)
        n = len(judged)
        print(f"{name:8} {p/n:.3f}  {r/n:.3f}  {m/n:.3f}  {ms/n:.1f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])