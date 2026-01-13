EXPANSIONS = {
    "ml": ["machine", "learning"],
    "ai": ["artificial", "intelligence"],
    "dl": ["deep", "learning"]
}

def expand_query(tokens):
    expanded = tokens[:]
    for t in tokens:
        expanded.extend(EXPANSIONS.get(t, []))
    return list(set(expanded))
