import math

class BM25:
    def __init__(self, index, doc_lengths, k1=1.5, b=0.75):
        self.index = index
        self.doc_lengths = doc_lengths
        self.N = len(doc_lengths)
        self.avgdl = sum(doc_lengths.values()) / self.N
        self.k1 = k1
        self.b = b

    def score(self, query_tokens):
        scores = {}

        for term in query_tokens:
            if term not in self.index:
                continue

            df = len(self.index[term])
            idf = math.log((self.N - df + 0.5) / (df + 0.5) + 1)

            for doc_id, tf in self.index[term].items():
                dl = self.doc_lengths[doc_id]
                num = tf * (self.k1 + 1)
                den = tf + self.k1 * (1 - self.b + self.b * dl / self.avgdl)
                scores[doc_id] = scores.get(doc_id, 0) + idf * (num / den)

        return scores