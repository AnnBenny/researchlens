from collections import Counter

from app.search.tokenizer import tokenize

EXTRA = {"can", "our", "which", "these", "has", "have", "not", "also", "each",
         "such", "their", "than", "all", "more", "use", "used", "using", "one",
         "two", "its", "was", "were", "been", "other", "table", "figure"}


def singular(word):
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is", "as")):
        return word[:-1]
    return word


def useful_words(text):
    words = tokenize(text.replace("-\n", ""))
    return [singular(w) for w in words if len(w) > 2 and w.isalpha() and w not in EXTRA]

def analyse(papers):  # papers is a list of (year, text)
    by_year, keywords, yearly = Counter(), Counter(), {}

    for year, text in papers:
        words = useful_words(text)
        keywords.update(words)
        if year:
            by_year[year] += 1
            yearly.setdefault(year, Counter()).update(words)

    top = keywords.most_common(10)
    trends = []
    for year in sorted(yearly):
        total = sum(yearly[year].values()) or 1
        row = {"year": year}
        for word, _ in top[:3]:
            row[word] = round(1000 * yearly[year][word] / total, 1)
        trends.append(row)

    return {
        "by_year": [{"year": y, "papers": n} for y, n in sorted(by_year.items())],
        "keywords": [{"word": w, "count": n} for w, n in top],
        "trends": trends,
    }