import re
import unicodedata

STOP_WORDS = {"a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
              "in", "is", "it", "of", "on", "or", "that", "the", "this", "to",
              "we", "with"}


def tokenize(text: str) -> list[str]:
    text = unicodedata.normalize("NFKC", text)
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [word for word in words if word not in STOP_WORDS]