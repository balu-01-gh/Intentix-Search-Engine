from collections import defaultdict

class QueryHistory:
    def __init__(self):
        self.freq = defaultdict(int)

    def record(self, query: str):
        query = query.lower().strip()
        if query:
            self.freq[query] += 1

    def top_prefix(self, prefix: str, limit=5):
        prefix = prefix.lower()
        matches = [
            (q, f) for q, f in self.freq.items()
            if q.startswith(prefix)
        ]
        matches.sort(key=lambda x: x[1], reverse=True)
        return [q for q, _ in matches[:limit]]
