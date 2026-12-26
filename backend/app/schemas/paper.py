from pydantic import BaseModel


class PaperRead(BaseModel):
    id: int
    title: str
    authors: str | None
    year: int | None


class SectionRead(BaseModel):
    heading: str
    content: str
    page_start: int
    page_end: int