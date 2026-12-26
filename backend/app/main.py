from fastapi import FastAPI
from sqlalchemy import text

from app.api import auth, papers, search, compare
from app.db.database import engine

app = FastAPI(title="ResearchLens API")
app.include_router(auth.router)
app.include_router(papers.router)
app.include_router(search.router)
app.include_router(compare.router)


@app.get("/health")
def health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}