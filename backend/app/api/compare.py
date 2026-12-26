from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.paper import Paper
from app.models.section import Section
from app.models.user import User
from app.services.comparison import summarise

router = APIRouter(prefix="/compare", tags=["compare"])


@router.get("")
def compare(
    ids: list[int] = Query(min_length=2, max_length=4),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    results = []
    for paper_id in ids:
        paper = db.get(Paper, paper_id)
        if not paper or paper.user_id != user.id:
            raise HTTPException(status_code=404, detail="Paper not found")
        sections = db.scalars(
            select(Section).where(Section.paper_id == paper_id).order_by(Section.position)
        ).all()
        results.append({"id": paper.id, "title": paper.title, **summarise(sections)})
    return results