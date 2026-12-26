from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.paper import Paper
from app.models.user import User
from app.schemas.paper import PaperRead

router = APIRouter(prefix="/papers", tags=["papers"])
UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"
MAX_SIZE = 20 * 1024 * 1024  # 20 MB


@router.post("", response_model=PaperRead, status_code=201)
def upload_paper(
    file: UploadFile,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    content = file.file.read(MAX_SIZE + 1)
    if len(content) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File is too large")
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Not a PDF file")

    UPLOAD_DIR.mkdir(exist_ok=True)
    path = UPLOAD_DIR / f"{uuid4().hex}.pdf"
    path.write_bytes(content)

    title = Path(file.filename or "Untitled").stem[:500]
    paper = Paper(user_id=user.id, title=title, file_path=str(path))
    db.add(paper)
    db.commit()
    db.refresh(paper)
    return paper


@router.get("", response_model=list[PaperRead])
def list_papers(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return db.scalars(select(Paper).where(Paper.user_id == user.id)).all()