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
15--Dec-2026

# 🏥 FHIR RAG - Healthcare AI Pipeline

End-to-End Healthcare Data Pipeline: **HL7 -> Mirth Connect -> SQLite FHIR DB -> FAISS RAG -> AI Agent**

Built on MacBook Air - Python + Mirth Connect + SQLite + FAISS

---

## 🎯 What This Project Does

1.  **Send HL7 ADT^A01 Message** via MLLP
2.  **Mirth Connect** receives it on port `6661`
3.  **JavaScript Writer** in Mirth writes it to `mirth_output/output.hl7`
4.  **Python** parses HL7 and inserts patient into SQLite FHIR DB
5.  **RAG** loads patients from DB, creates FAISS embeddings
6.  **AI Agent** answers Patient History + Claim questions using Tools

---

## 🏗️ Architecture

send_hl7.pyMLLP (Port 6661)v
Mirth Connect [HL7_to_Database Channel]JavaScript Writerv
mirth_output/output.hl7mirth_to_db.pyv
fhir_aetna.db (SQLite)
    |
    +--> all_patients.py
    +--> rag_search.py (FAISS + SentenceTransformer)
    +--> agent.py (Patient History + Claim Checker Tools)javascript
---

## 📁 Project Structure

| File | What It Does |
| --- | --- |
| `send_hl7.py` | Sends HL7 ADT^A01 message to Mirth via MLLP |
| `mirth_to_db.py` | Parses `mirth_output/output.hl7` and inserts into DB |
| `fhir_db.py` | SQLite DB setup |
| `all_patients.py` | Lists all patients from DB |
| `search_patient.py` | Search patient by name / ID |
| `rag_search.py` | RAG - FAISS search over patients |
| `agent.py` | AI Agent - Patient History + Claim Checker |
| `fhir_aetna.db` | SQLite FHIR Database |
| `mirth_output/` | Output folder for Mirth |

---

## ⚙️ Setup

### 1. Install Dependencies

```bash
pip install sentence-transformers faiss-cpu hl72. Start Mirth Connectbash# Mirth Administrator - Open Channel HL7_to_Database
# Source: MLLP Listener - Port 6661
# Destination: JavaScript WriterMirth Destination - JavaScript Writer Code:javascriptvar dir = new java.io.File("/Users/dhana/fhir_rag/mirth_output");
if (!dir.exists()) dir.mkdirs();

var file = new java.io.File(dir, "output.hl7");
var writer = new java.io.FileWriter(file, false);
writer.write(connectorMessage.getEncodedData());
writer.close();Save + Deploy Channel
3. Create DB (First Time Only)bashpython3 fhir_db.py
python3 add_patient.py🚀 How To Run - Full Flow
Step 1 - Send HL7 to Mirthbashpython3 send_hl7.py
# Output: SENT OK + ACK ReceivedStep 2 - Check Mirth Output Filebashcat mirth_output/output.hl7
# Should show: MSH|^~\&|... ADT^A01 ... PID|...|MRN67890...Step 3 - Insert into DBbashpython3 mirth_to_db.py
# Output: INSERTED: MRN67890 | KAMASANI DHANA | WARD^102^BED2Step 4 - Verify Patientsbashpython3 all_patients.pyExpected Output:javascriptID        Name            Condition
103       Sita Sharma     Asthma
101       John Doe        Diabetes
102       Ram Kumar       Hypertension
MRN67890  KAMASANI DHANA  WARD^102^BED2
Total number of patients: 4Step 5 - Run RAGbashpython3 rag_search.pyExpected:javascript✅ 4 Patients loaded from SQLite
✅ FAISS Index Ready
🎯 RAG Answer Found: Patient John Doe has Diabetes...
✅ YOUR FIRST RAG IS WORKING!Step 6 - Run AI Agentbashpython3 agent.pyTests:
Test 1 - Patient History: John Doe - Blood Sugar 180 mg/dL - DiabetesTest 2 - Claim Checker: Claim 304 - $2000 - DENIED - Prior Auth MissingTest 3 - Claim Total: Same - Correct🧪 Sample HL7 MessagejavascriptMSH|^~\&|HIS|HOSP|MIRTH|HOSP|20261215124500||ADT^A01|MSG002|P|2.3.1
EVN||20261215124500
PID|1||MRN67890^^^HOSP^MR||KAMASANI^DHANA||19900101|M|||Bengaluru^KA^560001^IN
PV1|1|I|WARD^102^BED2||||DOCTOR^SMITH🛠️ TroubleshootingProblemFixNoClassDefFoundError: java/sql/DriverDon't use Database Writer. Use JavaScript Writer.File Content shows \${message.encodedData}File Writer Template not evaluated. Use JavaScript Writer with connectorMessage.getEncodedData()Deployed Channels: 0Save Changes first, then Deploy Channelcan't open file app.pyNo app.py in this project. Use all_patients.py / rag_search.py / agent.pyMirth Terminal BusyOpen new Terminal with + icon, don't close Mirth Terminal✅ Demo Script
"I send HL7 ADT message. Mirth receives it, writes to file. Python parses it and inserts into SQLite FHIR DB. Then RAG + Agent searches it and answers questions."👨‍💻 Author
Dhana Kamasani
FHIR RAG - Healthcare AI Pipeline - Dec 2026
