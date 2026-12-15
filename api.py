from fastapi import FastAPI
import sqlite3

app = FastAPI(title="FHIR RAG API - Aetna Style")

def get_db():
    conn = sqlite3.connect("fhir_aetna.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def home():
    return {"message": "FHIR RAG API Running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/claims")
def all_claims():
    conn = get_db()
    rows = conn.execute("SELECT * FROM claims").fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.get("/claims/{claim_id}")
def one_claim(claim_id: int):
    conn = get_db()
    row = conn.execute("SELECT * FROM claims WHERE id=?", (claim_id,)).fetchone()
    conn.close()
    if not row:
        return {"error": "Claim not found"}
    return dict(row)

@app.get("/ask")
def ask(q: str):
    q_low = q.lower()
    if "claim" in q_low or "denied" in q_low:
        conn = get_db()
        rows = conn.execute("SELECT * FROM claims").fetchall()
        conn.close()
        return {"tool": "Claim Checker (SQL)", "answer": [dict(r) for r in rows], "source": "Claim/304"}
    else:
        return {"tool": "Patient History Search (RAG)", "answer": "John Doe has Blood Sugar 180 mg/dL and Diabetes", "source": "obs-101"}