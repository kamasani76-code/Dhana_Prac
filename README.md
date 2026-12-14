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

# FHIR Interoperability + RAG + AI Agent

11+ Years - CVS Health / Aetna - Healthcare - Remote - India

## Track 2 - FHIR Interoperability Labs - HAPI FHIR R4

| Lab | What | Live ID |
| --- | --- | --- |
| Lab 1 | Patient + Observation Create + Read - LOINC 2339-0 | Patient 1148642 |
| Lab 2 | HL7 v2 ORU^R01 -> FHIR - PID->Patient, OBX->Observation | Patient 1148644 |
| Lab 3 | SMART on FHIR - OAuth2 Scopes, Token Flow | launch/patient, patient/Patient.read |
| Lab 4 | Bulk $export - NDJSON - Population Health | bulk_export_patient.ndjson |
| Lab 5 | Validation - OperationOutcome - 400/404/422 | Error Handling |

Run: `python3 lab1_fhir.py`

Server: https://hapi.fhir.org/baseR4

## FHIR RAG + AI Agent

- Patient History via FAISS Vector Search
- Claim Checker via SQL - Exact Amount, Status
- Router Agent decides Tool
- Answer ONLY from Context + Source Citation obs-101 / Claim-304

## Skills
FHIR R4, HL7 v2, SMART on FHIR, API Connect, IIB/ACE, DataPower, MQ, Python, SQL, FAISS, RAG, HIPAA, X12 837/835
