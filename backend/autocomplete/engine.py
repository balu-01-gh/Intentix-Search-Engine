from autocomplete.trie import Trie
from autocomplete.fuzzy import edit_distance

class AutocompleteEngine:
    def __init__(self):
        self.trie = Trie()
        self.known_phrases = set()

    def index_titles(self, documents):
        for doc in documents:
            title = doc["title"].lower()
            self.trie.insert(title)
            self.known_phrases.add(title)

    def suggest(self, query: str, limit=5):
        query = query.lower()

        # 1️⃣ Prefix suggestions (Trie)
        prefix_matches = self.trie.suggest(query, limit)

        # 2️⃣ Fuzzy suggestions (typos)
        fuzzy_matches = [
            p for p in self.known_phrases
            if edit_distance(query, p[:len(query)]) <= 1
        ]

        # 3️⃣ Merge & rank
        combined = list(dict.fromkeys(prefix_matches + fuzzy_matches))

        return combined[:limit]
