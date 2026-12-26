import re

# field: (headings to look in, phrases to look for)
RULES = {
    "objective": (("abstract", "introduction"),
                  ("we introduce", "we propose", "we present", "we aim", "in this paper")),
    "method": (("method", "approach", "model", "dataset", "abstract"),
               ("we use", "we train", "we collect", "our approach", "our method", "sampled from")),
    "findings": (("result", "conclusion", "experiment", "abstract"),
                 ("results show", "we find", "we show", "outperform", "achieve", "demonstrate")),
    "limitations": (("limitation", "discussion", "conclusion", "challenge"),
                    ("limitation", "however", "cannot", "future work", "in the future")),
}


def split_sentences(text):
    text = " ".join(text.replace("-\n", "").split())
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)


def extract_field(sections, headings, cues):
    for name in headings:
        for section in sections:
            if name not in section.heading.lower():
                continue
            sentences = split_sentences(section.content)
            matches = [s for s in sentences if any(c in s.lower() for c in cues)]
            if name == "limitation":
                matches = matches or sentences
            if matches:
                return {"text": " ".join(matches[:2]), "heading": section.heading,
                        "page_start": section.page_start, "page_end": section.page_end}
    return None


def summarise(sections):
    return {field: extract_field(sections, *rule) for field, rule in RULES.items()}