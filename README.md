# FHIR RAG + AI Agent - CVS Health / Aetna Style

AI Agent that answers healthcare questions from FHIR data. No hallucination. Every answer has a Source.

## What It Does

| Question | Tool Used | Answer |
| :--- | :--- | :--- |
| who has sugar? | Patient History Search (RAG) | Blood Sugar 180 mg/dL, Diabetes - Source: obs-101 |
| why claim denied? | Claim Checker (SQL) | Claim 304 Denied - Reason: Prior Auth Missing - Source: Claim/304 |
| show all claims | Claim Checker (SQL) | 4 claims - 301 Approved, 304 Denied |

## Tools

**1. Patient History Search (RAG)**
- FAISS vector search + Gemini LLM
- Searches patients, observations, conditions

**2. Claim Checker (SQL Tool)**
- Direct query on `claims` table in `fhir_aetna.db`
- Returns claim status + denied reason

**Agent Router:** Question batti correct tool ni choose chesthundi.

## Project Structure
fhir_rag/
├── agent.py - Agent Router + Claim Checker Tool
├── llm_answer.py - RAG: FAISS + Gemini
├── add_denied_claim.py - Test Data: Denied Claim 304
├── fhir_aetna.db - SQLite DB (not in git)
└── .gitignore

## Setup

```bash
# 1. Install
pip install google-genai faiss-cpu sqlite3

# 2. Set API Key - Never hardcode
export GEMINI_API_KEY="your_key_here"

# 3. Run Agent
python agent.py
SecurityNo API keys in code - Uses os.environ.get("GEMINI_API_KEY").gitignore protects .env, *.dbGitHub Push Protection enabled
TechPython, SQLite, FAISS, Gemini, FHIR R2
