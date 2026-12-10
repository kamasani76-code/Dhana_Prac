# FHIR RAG - Healthcare Search

Built a FHIR RAG that searches patients by meaning, not just keywords.

## What I Built
- Stored FHIR Patient + Claim in SQLite
- Created embeddings (384-dim) + FAISS Index
- Semantic Search: "sugar" -> Diabetes, "high BP" -> Hypertension, "inhaler" -> Asthma

## Results
- Total Claims: $2500
- RAG Test: 3/3 Pass (SQL fails all 3)

## How to Run
```bash
python3 fhir_db.py
python3 rag_search.py
