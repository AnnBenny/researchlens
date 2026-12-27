# ResearchLens

A research paper discovery and analysis platform that uses traditional information retrieval, with no AI models or AI APIs.

## Features
- User accounts, with a private paper library for each user
- PDF upload with title, author, year and section extraction
- Search using BM25, TF-IDF with cosine similarity, and hybrid (Reciprocal Rank Fusion)
- Rule-based comparison of objectives, methods, findings and limitations
- Keyword and publication year analytics
- Search evaluation with Precision@K, Recall@K, MRR and latency

## Tech stack
React, TypeScript, Vite, Recharts, FastAPI, SQLAlchemy, Alembic, PostgreSQL, PyMuPDF, Pytest

## Setup
Requires Python 3.14, Node.js 26 and PostgreSQL 18.

Backend:

```bash
createdb researchlens
cd backend
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')" > .env
alembic upgrade head
fastapi dev app/main.py
```

Frontend, in a second terminal from the project folder:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## Tests
From `backend`: `python -m pytest -v`. The API tests use a temporary SQLite database.

## Evaluation
Five queries on a small collection of research papers:

| Method | Precision@5 | Recall@5 | MRR | Time (ms) |
|---|---|---|---|---|
| BM25 | 0.520 | 0.960 | 0.900 | 4.0 |
| TF-IDF | 0.400 | 0.777 | 0.900 | 4.7 |
| Hybrid | 0.520 | 0.960 | 0.900 | 8.3 |

Hybrid search matched BM25 but did not improve on it in this test.

This is a very small test. Relevant sections were chosen from headings and short previews with help from an AI assistant, and were not all independently verified. The section IDs in `queries.json` apply only to the original database.

## Limitations
- Section detection and comparison follow simple rules and can miss or misread text
- Tables and page numbers may be mixed into section text
- Publication year is detected only from arXiv stamps
- Scanned PDFs are not supported
- The login token is kept in browser local storage
- Search scores are recalculated for every query, so it will slow down as the library grows