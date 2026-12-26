from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.paper import Paper
from app.models.section import Section
from app.models.user import User
from app.services.analytics import analyse

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("")
def analytics(user: User = Depends(get_current_user),
              db: Session = Depends(get_db)):
    papers = db.scalars(
        select(Paper).where(Paper.user_id == user.id).order_by(Paper.id)
    ).all()
    unique = {p.title.lower(): p for p in papers}  # skip repeat uploads

    data = []
    for paper in unique.values():
        contents = db.scalars(
            select(Section.content).where(
                Section.paper_id == paper.id,
                ~Section.heading.ilike("%references%"),
            )
        ).all()
        data.append((paper.year, "\n".join(contents)))
    return analyse(data)