import re
STOPWORDS = {
    "is", "a", "the", "of", "and", "to", "in", "on", "for", "with"
}

def tokenize(text:str) -> list[str]:
    text=text.lower()
    tokens=re.findall(r"[a-z0-9]+", text)
    return [t for t in tokens if t not in STOPWORDS]
