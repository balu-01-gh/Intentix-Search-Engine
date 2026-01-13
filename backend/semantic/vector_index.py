import faiss
import numpy as np

class VectorIndex:
    def __init__(self, dim: int):
        self.index = faiss.IndexFlatIP(dim)  # cosine via inner product
        self.doc_ids = []

    def build(self, embeddings: np.ndarray, doc_ids: list[int]):
        self.index.add(embeddings)
        self.doc_ids = doc_ids

    def search(self, query_embedding: np.ndarray, k=5):
        scores, idxs = self.index.search(query_embedding.reshape(1, -1), k)
        results = []
        for score, idx in zip(scores[0], idxs[0]):
            if idx == -1:
                continue
            results.append((self.doc_ids[idx], float(score)))
        return results
