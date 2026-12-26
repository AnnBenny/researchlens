from typing import Literal

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.paper import Paper
from app.models.section import Section
from app.models.user import User
from app.search.bm25 import bm25_search
from app.search.hybrid import hybrid_search
from app.search.tfidf import tfidf_search
from app.search.tokenizer import tokenize

router = APIRouter(prefix="/search", tags=["search"])
METHODS = {"bm25": bm25_search, "tfidf": tfidf_search, "hybrid": hybrid_search}


@router.get("")
def search(
    q: str = Query(min_length=1),
    method: Literal["hybrid", "bm25", "tfidf"] = "hybrid",
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = db.execute(
        select(Section, Paper.title)
        .join(Paper, Section.paper_id == Paper.id)
        .where(Paper.user_id == user.id)
        .where(~Section.heading.ilike("%references%"))
    ).all()
    documents = [f"{title} {s.heading} {s.content}" for s, title in rows]

    results = []
    for index, score in METHODS[method](q, documents)[:10]:
        section, title = rows[index]
        text = section.content.lower()
        found = [text.find(w) for w in tokenize(q) if w in text]
        start = max(min(found, default=0) - 80, 0)
        results.append({
            "paper_id": section.paper_id,
            "title": title,
            "heading": section.heading,
            "page_start": section.page_start,
            "page_end": section.page_end,
            "snippet": section.content[start:start + 250],
            "score": round(score, 4),
        })
    return results