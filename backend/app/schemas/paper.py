from pydantic import BaseModel


class PaperRead(BaseModel):
    id: int
    title: str
    year: int | None