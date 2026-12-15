# FHIR RAG + AI Agent - CVS Health / Aetna Style

AI Agent that answers healthcare questions from FHIR data. No hallucination. Every answer has a Source.

## What It Does

| Question       | Tool Used | Answer |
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


## X12 837 / 835 - Claims

End-to-End Claims Flow: Hospital -> Aetna

| File | Description |
| --- | --- |
| `claim_to_837.py` | Converts Claim 301 to X12 837 - Creates a Claim File |
| `claim_301.837` | Real 837 File - CLM*301*1250 - Diabetes E11 |
| `claim_304_835.py` | Creates Aetna Reply - X12 835 - Denied Claim |
| `claim_304.835` | Real 835 File - CLP*304 - CAS*CO*197 - Prior Auth Missing |
| `parse_835.py` | Parses 835 File and Updates Claim Status in DB |

### How To Run

```bash
python3 claim_to_837.py
cat claim_301.837

python3 claim_304_835.py
cat claim_304.835

python3 parse_835.py
```
## Full Flow
Hospital -> 837 (Claim 301 - $1250) -> Aetna -> 835 (Claim 304 - Denied) -> Parser -> fhir_aetna.db Updated

## Key Codes

Code              | Meaning
CAS*CO*197        | Prior Auth Missing
CLP*304*1*1250*0  | Claim 304 - Claimed $1250 - Paid $0 - Denied
HI*ABK:E11        | Diabetes - ICD-10
SV1*HC:83036      | Blood Sugar Test - CPT

## Docker
Run the project in Docker - Works the same on any machine.
docker build -t fhir-rag-app .
docker run -it fhir-rag-app

docker build -t fhir-rag-app .
docker run -v $(pwd)/fhir_aetna.db:/app/fhir_aetna.db -p 8000:8000 fhir-rag-app


## Files

File              | Description
Dockerfile        | Python 3.11 + FAISS + Gemini - Image
.dockerignore     | Excludes *.db, .env from Docker build
claim_to_837.py   | Converts Claim 301 to X12 837 - Creates a Claim File
claim_301.837     | Real 837 File - CLM*301*1250 - Diabetes E11
claim_304_835.py  | Creates Aetna Reply - X12 835 - Denied Claim
claim_304.835     | Real 835 File - CLP*304 - CAS*CO*197 - Prior Auth Missing
parse_835.py      | Parses 835 File and Updates Claim Status in DB


## FastAPI

Endpoint                    | What
GET /                       | API Running Check
GET /health                 | Health Check
GET /claims                 | All 4 Claims
GET /claims/301             | Claim 301 - Approved - $1250
GET /claims/302             | Claim 302 - Ram Kumar - $800
GET /claims/303             | Claim 303 - Sita Sharma - $450
GET /claims/304             | Single Claim - Denied - Prior Auth Missing
GET /ask?q=why claim denied | Agent Router - Claim Checker
GET /ask?q=who has sugar    | Agent Router - Patient History RAG
GET /docs                   | Swagger UI - Try it out
GET /openapi.json           | OpenAPI Spec
GET /redoc                  | ReDoc UI

## How To Run FastAPI

pip3 install fastapi uvicorn
uvicorn api:app --reload --port 8000

## Swagger UI

http://127.0.0.1:8000/docs

## Note - DB File

fhir_aetna.db is not in git (.gitignore). On another machine, copy the DB file manually or the /claims endpoint will error.

scp fhir_aetna.db user@other-machine:/path/to/fhir_rag/



## Author
**Dhana Kamasani**

FHIR RAG - Healthcare AI Pipeline - Dec 2026

