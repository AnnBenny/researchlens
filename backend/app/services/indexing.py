import time
import threading
from google.genai import errors
from sqlalchemy import select

from app.db.database import SessionLocal
from app.models import user  # noqa: F401  (registers the users table)
from app.models.chunk import Chunk
from app.models.paper import Paper
from app.models.section import Section
from app.processing.chunking import chunk_text
from app.services.llm import embed_texts


def embed_with_retry(texts):
    for attempt in range(5):
        try:
            return embed_texts(texts)
        except errors.ClientError as error:
            if error.code != 429 or attempt == 4:
                raise
            print("Rate limit reached, waiting 60 seconds...")
            time.sleep(60)


def index_all():
    with SessionLocal() as db:
        rows = db.execute(
            select(Section, Paper.title)
            .join(Paper, Section.paper_id == Paper.id)
            .where(~Section.heading.ilike("%references%"))
            .where(Section.id.not_in(select(Chunk.section_id)))
            .order_by(Section.id)
        ).all()

        for section, title in rows:
            chunks = chunk_text(section.content)
            for start in range(0, len(chunks), 20):
                batch = chunks[start:start + 20]
                vectors = embed_with_retry([f"title: {title} | text: {c}" for c in batch])
                for content, vector in zip(batch, vectors, strict=True):
                    db.add(Chunk(section_id=section.id, content=content,
                                 embedding=vector))
            db.commit()
            print(f"Indexed: {title[:40]} | {section.heading}")

lock = threading.Lock()


def index_new():
    with lock:  # one indexing run at a time
        index_all()
        
if __name__ == "__main__":
    index_all()
