import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://localhost/researchlens"
)
SECRET_KEY = os.environ["SECRET_KEY"]