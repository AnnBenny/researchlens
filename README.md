# ResearchLens

A research paper assistant: upload PDFs, search and compare them, and ask questions answered from your own papers with page citations.

Version 1, tagged `v1.0`, uses only traditional information retrieval. This version adds retrieval-augmented generation (RAG) with Gemini.

## Features
- User accounts with a private paper library
- PDF upload with title, author, year and section extraction
- Question answering with cited sources
- Search using BM25, TF-IDF with cosine similarity, and hybrid (Reciprocal Rank Fusion)
- Rule-based paper comparison
- Keyword and publication year analytics

## How the RAG pipeline works
1. PDF text is split into sections, then into overlapping chunks of up to 200 words.
2. Each chunk is embedded with `gemini-embedding-2` (768 numbers) and stored in PostgreSQL.
3. A question is embedded, and chunks are ranked by cosine similarity and by BM25.
4. Reciprocal Rank Fusion combines both rankings and keeps the top 5.
5. `gemini-3.5-flash-lite` answers using only those chunks and cites them.

## Tech stack
React, TypeScript, Vite, Recharts, FastAPI, SQLAlchemy, Alembic, PostgreSQL, PyMuPDF, Gemini API, Pytest

## Setup
Requires Python 3.14, Node.js 26, PostgreSQL 18 and a Gemini API key.

```bash
createdb researchlens
cd backend
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')" > .env
```

Add `GEMINI_API_KEY=your-key` on a new line in `backend/.env`, then:

```bash
alembic upgrade head
fastapi dev app/main.py
```

In a second terminal, from the project folder:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. New uploads are indexed in the background. To index anything left over, run `python -m app.services.indexing` from `backend`.

## Tests
From `backend`: `python -m pytest -v`. API tests use a temporary SQLite database and do not call Gemini.

## Search evaluation
This measures the version 1 keyword search on five queries, not the RAG answers.

| Method | Precision@5 | Recall@5 | MRR | Time (ms) |
|---|---|---|---|---|
| BM25 | 0.520 | 0.960 | 0.900 | 4.0 |
| TF-IDF | 0.400 | 0.777 | 0.900 | 4.7 |
| Hybrid | 0.520 | 0.960 | 0.900 | 8.3 |

It is a very small test. Relevant sections were chosen from headings and short previews with help from an AI assistant and were not all independently verified.

## Limitations
- RAG answers and retrieval have not been formally evaluated, and answers can be wrong
- Paper text and questions are sent to Google's Gemini API
- The free API tier has rate limits, and failed indexing must be rerun
- Every chunk is compared for each question, so it will slow down as the library grows
- Section detection and comparison follow simple rules and can miss or misread text
- Publication year is detected only from arXiv stamps, and scanned PDFs are not supported
- The login token is kept in browser local storage