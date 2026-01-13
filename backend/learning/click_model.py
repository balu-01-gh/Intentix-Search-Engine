from collections import defaultdict

class ClickModel:
    def __init__(self):
        self.clicks = defaultdict(int)

    def record(self, query, doc_id):
        key = (query.lower(), doc_id)
        self.clicks[key] += 1

    def score(self, query, doc_id):
        return min(self.clicks.get((query.lower(), doc_id), 0) / 5, 1.0)
