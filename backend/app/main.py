from fastapi import FastAPI
from sqlalchemy import text

from app.api import auth

from app.db.database import engine

app = FastAPI(title="ResearchLens API")
app.include_router(auth.router)


@app.get("/health")
def health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}