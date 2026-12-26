import re
import sys
from collections import Counter

import pymupdf

KNOWN = {"abstract", "introduction", "related work", "background", "method",
         "methods", "methodology", "experiments", "results", "discussion",
         "limitations", "conclusion", "conclusions", "references"}


def read_lines(path):
    lines = []
    with pymupdf.open(path) as document:
        for number, page in enumerate(document, start=1):
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    spans = line["spans"]
                    text = "".join(s["text"] for s in spans).replace("\x00", "").strip()
                    if not text or line["dir"] != (1.0, 0.0):  # skip sideways text
                        continue
                    lines.append({
                        "text": text,
                        "page": number,
                        "size": max(s["size"] for s in spans),
                        "bold": all(s["flags"] & 16 or "Bold" in s["font"]
                                    or "Medi" in s["font"] for s in spans),
                    })
    return lines


def is_heading(line, body_size):
    text = line["text"]
    if len(text) > 80 or not any(c.isalpha() for c in text):
        return False
    name = re.sub(r"^(\d+(\.\d+)*|[IVX]+)\.?\s+", "", text).lower()
    if name in KNOWN and (line["bold"] or line["size"] > body_size):
        return True
    return line["size"] > body_size + 0.8

def find_year(path):
    with pymupdf.open(path) as document:
        first_page = document[0].get_text()
    match = re.search(r"arXiv:(\d{2})\d{2}\.\d{4,5}", first_page)
    return 2000 + int(match.group(1)) if match else None

def analyse_pdf(path):
    lines = read_lines(path)
    if not lines:
        return {"title": None, "authors": None, "sections": []}

    sizes = Counter()
    for line in lines:
        sizes[round(line["size"], 1)] += len(line["text"])
    body_size = sizes.most_common(1)[0][0]

    title_size = max(l["size"] for l in lines if l["page"] == 1)
    title, front, sections = [], [], []

    for line in lines:
        if line["page"] == 1 and line["size"] == title_size and not sections:
            title.append(line["text"])
        elif is_heading(line, body_size):
            sections.append({"heading": line["text"], "content": "",
                             "page_start": line["page"], "page_end": line["page"]})
        elif sections:
            sections[-1]["content"] += line["text"] + "\n"
            sections[-1]["page_end"] = line["page"]
        else:
            front.append(line["text"])

    return {"title": " ".join(title) or None,
            "authors": " ".join(front) or None,
            "year": find_year(path),
            "sections": sections}


if __name__ == "__main__":
    result = analyse_pdf(sys.argv[1])
    print("Title:", result["title"])
    print("Authors:", result["authors"])
    for s in result["sections"]:
        print(f'{s["heading"]}  (pages {s["page_start"]}-{s["page_end"]})')