# FHIR RAG + AI Agent - CVS Health / Aetna Style

AI Agent that answers healthcare questions from FHIR data. No hallucination. Every answer has a Source.

## What It Does

| Question | Tool Used | Answer |
| :--- | :--- | :--- |
| Who has sugar? | Patient History Search (RAG) | Blood Sugar 180 mg/dL, Diabetes - Source: obs-101 |
| Why claim denied? | Claim Checker (SQL) | Claim 304 Denied - Reason: Prior Auth Missing - Source: Claim/304 |
| Show all claims | Claim Checker (SQL) | 4 claims - 301 Approved, 304 Denied |

## Tools

**1. Patient History Search (RAG)**
- FAISS vector search + Gemini LLM
- Searches patients, observations, conditions

**2. Claim Checker (SQL Tool)**
- Direct query on `claims` table in `fhir_aetna.db`
- Returns claim status + denied reason

**Agent Router:** The agent selects the correct tool based on the question.

## Project Structure
fhir_rag/
├── agent.py - Agent Router + Claim Checker Tool
├── llm_answer.py - RAG: FAISS + Gemini
├── add_denied_claim.py - Test Data: Denied Claim 304
├── fhir_aetna.db - SQLite DB (not in git)
└── .gitignore


## Setup

```bash
pip install google-genai faiss-cpu sentence-transformers
export GEMINI_API_KEY="your_key_here"
python3 agent.py 
```


## Security 

No API keys in code - Uses os.environ.get("GEMINI_API_KEY")
.gitignore protects .env, *.db
GitHub Push Protection enabled

## Tech
Python, SQLite, FAISS, Gemini, FHIR R4


# FHIR Interoperability + RAG + AI Agent

11+ Years - CVS Health / Aetna - Healthcare - Remote - India

## Track 2 - FHIR Interoperability Labs - HAPI FHIR R4

| Lab | What | Live ID |
| --- | --- | --- |
| Lab 1 | Patient + Observation Create + Read - LOINC 2339-0 | Patient 1148642 |
| Lab 2 | HL7 v2 ORU^R01 -> FHIR - PID -> Patient, OBX -> Observation | Patient 1148644 |
| Lab 3 | SMART on FHIR - OAuth2 Scopes, Token Flow | launch/patient, patient/Patient.read |
| Lab 4 | Bulk $export - NDJSON - Population Health | bulk_export_patient.ndjson |
| Lab 5 | Validation - OperationOutcome - 400/404/422 | Error Handling |

Run:

```bash
python3 lab1_fhir.py
```

Server: https://hapi.fhir.org/baseR4

## FHIR RAG + AI Agent
Patient History via FAISS Vector Search
Claim Checker via SQL - Exact Amount, Status
Router Agent decides Tool
Answer ONLY from Context + Source Citation obs-101 / Claim-304

## Skills
FHIR R4, HL7 v2, SMART on FHIR, API Connect, IIB/ACE, DataPower, MQ, Python, SQL, FAISS, RAG, HIPAA, X12 837/835



# FHIR RAG - Healthcare AI Pipeline

End-to-End Healthcare Data Pipeline: **HL7 -> Mirth Connect -> SQLite FHIR DB -> FAISS RAG -> AI Agent**

Built on MacBook Air - Python + Mirth Connect + SQLite + FAISS

## What This Project Does

1. Send HL7 ADT^A01 Message via MLLP
2. Mirth Connect receives it on port `6661`
3. JavaScript Writer in Mirth writes it to `mirth_output/output.hl7`
4. Python parses HL7 and inserts patient into SQLite FHIR DB
5. RAG loads patients from DB, creates FAISS embeddings
6. AI Agent answers Patient History + Claim questions using Tools

## Architecture

send_hl7.py -> Mirth (6661) -> mirth_output/output.hl7 -> mirth_to_db.py -> fhir_aetna.db -> RAG / Agent


## How To Run

```bash
python3 send_hl7.py
cat mirth_output/output.hl7
python3 mirth_to_db.py
python3 all_patients.py
python3 rag_search.py
python3 agent.py
```

## Sample HL7 Message

MSH|^~\&|HIS|HOSP|MIRTH|HOSP|20261215124500||ADT^A01|MSG002|P|2.3.1
PID|1||MRN67890^^^HOSP^MR||KAMASANI^DHANA||19900101|M|||Bengaluru^KA^560001^IN
PV1|1|I|WARD^102^BED2||||DOCTOR^SMITH

## Troubleshooting

| Problem                | Fix                                         |
| `NoClassDefFoundError` | Don't use Database Writer. Use JavaScript Writer. |
| `Deployed Channels: 0` | Save Changes first, then Deploy Channel |

## Author
**Dhana Kamasani**

FHIR RAG - Healthcare AI Pipeline - Dec 2026

