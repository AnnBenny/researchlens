from fastapi import APIRouter, Depends, HTTPException
from google.genai import errors
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.chunk import Chunk
from app.models.paper import Paper
from app.models.section import Section
from app.models.user import User
from app.services.rag import answer, retrieve

import re

router = APIRouter(prefix="/ask", tags=["ask"])


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@router.post("")
def ask(data: Question, user: User = Depends(get_current_user),
        db: Session = Depends(get_db)):
    rows = db.execute(
        select(Chunk, Section, Paper.title)
        .join(Section, Chunk.section_id == Section.id)
        .join(Paper, Section.paper_id == Paper.id)
        .where(Paper.user_id == user.id)
    ).all()
    if not rows:
        raise HTTPException(status_code=404, detail="No indexed papers yet")

    texts = [f"{title} | {s.heading}: {c.content}" for c, s, title in rows]
    try:
        best = retrieve(data.question, texts, [c.embedding for c, _, _ in rows])
        reply = answer(data.question, [texts[i] for i in best])
    except errors.APIError as error:
        raise HTTPException(status_code=503, detail=f"Gemini error {error.code}, try again")

    sources = []
    for number, i in enumerate(best, start=1):
        _, section, title = rows[i]
        sources.append({"number": number, "title": title, "heading": section.heading,
                        "page_start": section.page_start,
                        "page_end": section.page_end})
        cited = {int(n) for group in re.findall(r"\[([\d,\s]+)\]", reply)
             for n in re.findall(r"\d+", group)}
    return {"answer": reply,
            "sources": [s for s in sources if s["number"] in cited]}