# Intentix – Explainable Hybrid Search Engine 🚀

**Intentix** is a from‑scratch, explainable search engine that blends lexical retrieval (BM25) with semantic embeddings, adds intent awareness, learning‑driven autocomplete, click‑based learning signals, and provides transparent, per‑result score breakdowns.  It is deliberately built **from the ground up** to give developers a deep, hands‑on understanding of modern search‑engine internals rather than relying on opaque third‑party APIs.  This makes it an ideal foundation for future Retrieval‑Augmented Generation (RAG) AI assistants.

---

## ✨ Key Highlights

- **Hybrid Search** – Combine BM25 lexical scoring with semantic vector similarity.
- **Intent‑aware Ranking** – Rule‑based intent classification boosts relevance.
- **Learning‑based Autocomplete** – Trie + query‑history learning.
- **Click‑based Learning Signals** – Real‑world user behavior informs ranking.
- **Explainable Ranking** – Each result returns a detailed breakdown of score contributions.
- **FastAPI Backend** – Lightweight, async API ready for production.

---

## 🏗️ Architecture Overview
```
User Query
   ↓
Tokenization & Query Expansion
   ↓
BM25 Lexical Retrieval
   ↓
Semantic Vector Search (FAISS‑style)
   ↓
Intent Understanding
   ↓
Click Learning Signals
   ↓
Explainable Ranking Fusion
   ↓
Ranked Results + Explanations
```

---

## 🔧 Implemented Phases
| Phase | Feature | Status |
|------|---------|--------|
| **Phase 1** | Lexical Search – Inverted index, BM25, tokenization pipeline | ✅ |
| **Phase 2** | Trie‑based Autocomplete from document titles | ✅ |
| **Phase 2.1** | Learning‑based Autocomplete – query‑history tracking | ✅ |
| **Phase 3** | Intent Understanding – rule‑based classification & ranking boost | ✅ |
| **Phase 4** | Semantic Search – Sentence‑Transformers embeddings, vector similarity | ✅ |
| **Phase 5** | Query Expansion & Click Learning – synonym expansion, click‑signal scoring | ✅ |
| **Phase 6** | Explainable Ranking – multi‑signal fusion with per‑signal contribution breakdown | ✅ |

---

## 📡 Example API Output (Explainable Search)
```json
{
  "id": 3,
  "title": "Machine Learning Basics",
  "score": 0.8724,
  "explanation": {
    "bm25": 0.41,
    "semantic": 0.32,
    "intent": 0.15,
    "click": 0.08,
    "final_score": 0.87
  }
}
```

---

## 🛠️ Tech Stack
- **Backend**: Python, FastAPI, Uvicorn
- **Search & ML**: Custom BM25 implementation, Sentence‑Transformers (`all‑MiniLM‑L6‑v2`), FAISS‑style vector index
- **Ranking & Learning**: Hand‑crafted fusion logic, click‑signal learning, intent rules

---

## 🤔 Why Intentix?
- **Educational Value** – By implementing every component yourself you gain insight into how modern search engines combine lexical and semantic signals.
- **Transparency** – Every ranking factor is exposed, enabling debugging, research, and teaching.
- **Extensibility** – The modular design lets you plug‑in advanced models (e.g., RAG, LLM re‑rankers) on top of a solid retrieval core.
- **Foundation for AI Assistants** – With explainable retrieval already in place, building a RAG‑based assistant becomes a straightforward next step.

---

## 🚀 Getting Started
```bash
# Clone the repo (if not already)
git clone <repo-url>
cd INTENTIX-SEARCH

# Create a virtual environment and install deps
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Run the FastAPI server
uvicorn backend.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for the interactive OpenAPI UI.

---

## 📚 Further Reading
- **Hybrid Retrieval** – Combining BM25 and dense vectors yields the best of both worlds.
- **Explainable AI** – Transparent score breakdowns help users trust and debug search results.
- **RAG Foundations** – Intentix provides the retrieval layer needed for Retrieval‑Augmented Generation pipelines.

## 📈 Future Roadmap

- **RAG Integration**: Plug a Retrieval‑Augmented Generation layer on top of the explainable retrieval core to build AI assistants that can answer complex queries with citations.
- **LLM Re‑ranking**: Use large language models to re‑rank hybrid results for even higher relevance.
- **User‑Feedback Loop**: Expose an API for users to submit relevance feedback, feeding back into the click‑learning module.
- **Scalable Vector Store**: Swap the in‑memory FAISS‑style index for a production‑grade vector DB (e.g., Milvus, Pinecone) to handle millions of documents.
- **Multilingual Support**: Extend tokenization and embedding pipelines to multilingual models, enabling cross‑language search.
- **Dashboard & Monitoring**: Add a web UI to visualize ranking breakdowns, click‑signal trends, and system health metrics.
- **Open‑Source Release**: Publish the code, documentation, and example datasets on GitHub with CI/CD pipelines for easy contribution.

These next steps will turn Intentix from a research prototype into a production‑ready, extensible search platform ready for AI‑driven applications.



*Happy searching!*