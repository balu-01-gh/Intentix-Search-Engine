import json
from fastapi import FastAPI

# ---------- PHASE 1 ----------
from indexing.inverted_index import InvertedIndex
from indexing.bm25 import BM25
from indexing.tokenizer import tokenize

# ---------- PHASE 2 ----------
from autocomplete.engine import AutocompleteEngine
from autocomplete.history import QueryHistory

# ---------- PHASE 3 ----------
from intent.classifier import IntentClassifier

# ---------- PHASE 4 ----------
from semantic.embedder import Embedder
from semantic.vector_index import VectorIndex

# ---------- PHASE 5 ----------
from search.query_expansion import expand_query
from learning.click_model import ClickModel

# ---------- PHASE 6 ----------
from ranking.explainable_ranker import ExplainableRanker


# ==========================================================
# APP
# ==========================================================
app = FastAPI(title="Intentix Explainable Search Engine")

# ==========================================================
# LOAD DATA
# ==========================================================
with open("data/documents.json") as f:
    docs = json.load(f)

# ==========================================================
# PHASE 1: BM25
# ==========================================================
index = InvertedIndex()
index.build(docs)
bm25 = BM25(index.index, index.doc_lengths)

# ==========================================================
# PHASE 2: AUTOCOMPLETE + LEARNING
# ==========================================================
autocomplete = AutocompleteEngine()
autocomplete.index_titles(docs)
query_history = QueryHistory()

# ==========================================================
# PHASE 3: INTENT
# ==========================================================
intent_classifier = IntentClassifier()

# ==========================================================
# PHASE 4: SEMANTIC SEARCH
# ==========================================================
embedder = Embedder()
texts = [d["title"] + ". " + d["content"] for d in docs]
doc_ids = [d["id"] for d in docs]

embeddings = embedder.encode(texts)
vector_index = VectorIndex(dim=embeddings.shape[1])
vector_index.build(embeddings, doc_ids)

# ==========================================================
# PHASE 5: CLICK LEARNING
# ==========================================================
click_model = ClickModel()

# ==========================================================
# PHASE 6: EXPLAINABLE RANKING
# ==========================================================
ranker = ExplainableRanker()


# ==========================================================
# ROUTES
# ==========================================================
@app.get("/")
def home():
    return {
        "message": "Intentix Explainable Search Engine",
        "phases": [
            "BM25",
            "Autocomplete",
            "Intent Understanding",
            "Semantic Search",
            "Query Expansion",
            "Click Learning",
            "Explainable Ranking"
        ]
    }




@app.get("/search")
def search(query: str):
    query_history.record(query)
    intent = intent_classifier.classify(query)

    tokens = expand_query(tokenize(query))
    bm25_scores = bm25.score(tokens)

    query_vec = embedder.encode([query])[0]
    semantic_hits = dict(vector_index.search(query_vec, k=5))

    results = []

    for doc_id, bm25_score in bm25_scores.items():
        semantic_score = semantic_hits.get(doc_id, 0.0)
        intent_score = 1.0 if intent in index.documents[doc_id]["title"].lower() else 0.5
        click_score = click_model.score(query, doc_id)

        final_score, explanation = ranker.rank(
            bm25=bm25_score,
            semantic=semantic_score,
            intent=intent_score,
            click=click_score
        )

        results.append({
            "id": doc_id,
            "title": index.documents[doc_id]["title"],
            "score": round(final_score, 4),
            "explanation": explanation
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "query": query,
        "intent": intent,
        "results": results
    }


@app.get("/suggest")
def suggest(q: str, limit: int = 5):
    learned = query_history.top_prefix(q, limit)
    trie = autocomplete.suggest(q, limit)
    combined = list(dict.fromkeys(learned + trie))
    return {"query": q, "suggestions": combined[:limit]}
