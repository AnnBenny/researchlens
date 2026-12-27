from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, UploadFile
from app.services.indexing import index_new 
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.db.database import get_db
from app.models.paper import Paper
from app.models.user import User

from app.models.section import Section
from app.processing.sections import analyse_pdf
from app.schemas.paper import PaperRead, SectionRead

router = APIRouter(prefix="/papers", tags=["papers"])
UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"
MAX_SIZE = 20 * 1024 * 1024  # 20 MB


@router.post("", response_model=PaperRead, status_code=201)
def upload_paper(
    file: UploadFile,
    background: BackgroundTasks,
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

    try:
        result = analyse_pdf(str(path))
    except Exception:
        path.unlink()
        raise HTTPException(status_code=400, detail="Could not read this PDF")

    title = result["title"] or Path(file.filename or "Untitled").stem
    paper = Paper(user_id=user.id, title=title[:500], year=result["year"],
                  authors=result["authors"], file_path=str(path))
    db.add(paper)
    db.flush()  # gives paper its id before the final save

    for position, section in enumerate(result["sections"], start=1):
        db.add(Section(paper_id=paper.id, position=position, **section))

    db.commit()
    db.refresh(paper)
    background.add_task(index_new)
    return paper


@router.get("", response_model=list[PaperRead])
def list_papers(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return db.scalars(select(Paper).where(Paper.user_id == user.id)).all()

@router.get("/{paper_id}/sections", response_model=list[SectionRead])
def list_sections(
    paper_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    paper = db.get(Paper, paper_id)
    if not paper or paper.user_id != user.id:
        raise HTTPException(status_code=404, detail="Paper not found")
    query = select(Section).where(Section.paper_id == paper_id)
    return db.scalars(query.order_by(Section.position)).all()


@router.delete("/{paper_id}", status_code=204)
def delete_paper(
    paper_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    paper = db.get(Paper, paper_id)
    if not paper or paper.user_id != user.id:
        raise HTTPException(status_code=404, detail="Paper not found")
    path = Path(paper.file_path)
    db.delete(paper)
    db.commit()
    path.unlink(missing_ok=True)