import pymupdf
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.database import Base, get_db
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)

    def test_db():
        with Session() as session:
            yield session

    app.dependency_overrides[get_db] = test_db
    monkeypatch.setattr("app.api.papers.UPLOAD_DIR", tmp_path)
    monkeypatch.setattr("app.api.papers.index_new", lambda: None)
    yield TestClient(app)
    app.dependency_overrides.clear()


def login(client, email):
    data = {"email": email, "password": "test-password-123"}
    client.post("/auth/register", json=data)
    token = client.post("/auth/login", json=data).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def make_pdf():
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), "A Test Paper", fontsize=18)
    page.insert_text((72, 110), "Abstract", fontsize=14)
    page.insert_text((72, 140), "We propose a simple method for ranking.", fontsize=10)
    return document.tobytes()


def test_login_required(client):
    assert client.get("/papers").status_code in (401, 403)


def test_users_cannot_see_each_other(client):
    ann = login(client, "ann@example.com")
    sam = login(client, "sam@example.com")
    files = {"file": ("paper.pdf", make_pdf(), "application/pdf")}
    paper = client.post("/papers", files=files, headers=ann).json()

    assert len(client.get("/papers", headers=ann).json()) == 1
    assert client.get("/papers", headers=sam).json() == []
    url = f"/papers/{paper['id']}"
    assert client.get(f"{url}/sections", headers=sam).status_code == 404
    assert client.delete(url, headers=sam).status_code == 404