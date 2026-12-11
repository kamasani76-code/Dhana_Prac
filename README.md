# FHIR RAG + AI Agent | Healthcare | CVS Health Style

Built a HIPAA-aware FHIR RAG + Agent that answers patient & claim questions from FHIR data with source citations, no hallucination.

## What I Built
- Stored FHIR Patient + Claim + Observation in SQLite
- Created embeddings (384-dim) + FAISS Index
- Semantic Search: "sugar" -> Diabetes, "high BP" -> Hypertension, "inhaler" -> Asthma
- **LLM Layer:** Gemini 3.8 Flash - Answers ONLY from FHIR data, else "I don't know"
- **Agent Layer:** Routes question to correct tool - Patient History vs Claim Checker

## Results
- Total Claims: $2500
- RAG Test: 3/3 Pass (SQL fails all 3)
- **Example:** "Who has sugar?" -> "John Doe has Diabetes, Blood Sugar 180 mg/dL. Source: Patient/101, Observation/obs-101"
- **Example:** "Why claim denied?" -> Agent -> Claim Checker -> Explains from Claim resource

## Agent Tools
1. **Patient History Search** - Patient + Observation lookup
2. **Claim Checker** - Claim denial reasoning

## Key Design Decisions
- **Grounding:** LLM answers ONLY from FHIR data, no hallucination
- **Source Citation:** Every answer cites Patient / Observation / Claim ID
- **PHI Safety:** No PHI sent without masking, API key via .env

## Tech
Python, SQLite, FHIR R4, FAISS, Google Gemini 3.8 Flash, RAG, Agent Tool Routing

## How to Run
```bash
python3 fhir_db.py
python3 rag_search.py
python3 llm_answer.py
python3 agent.py
