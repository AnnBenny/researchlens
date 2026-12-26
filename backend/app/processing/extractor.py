import sys

import pymupdf


def extract_pdf(path: str) -> dict:
    with pymupdf.open(path) as document:
        metadata = document.metadata or {}
        pages = [
            {"number": number, "text": page.get_text()}
            for number, page in enumerate(document, start=1)
        ]
    return {
        "title": metadata.get("title") or None,
        "authors": metadata.get("author") or None,
        "pages": pages,
    }


if __name__ == "__main__":
    result = extract_pdf(sys.argv[1])
    print("Title:", result["title"])
    print("Authors:", result["authors"])
    print("Pages:", len(result["pages"]))
    print(result["pages"][0]["text"][:800])