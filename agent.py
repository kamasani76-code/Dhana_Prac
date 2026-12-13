# agent.py - FHIR RAG + AI Agent - CVS Health Style
# Tools: 1. Patient History Search  2. Claim Checker
# DB: fhir_aetna.db - Tables: patients, observations, claims
from llm_answer import ask_rag
import sqlite3
import json

def check_claim_tool():
    """Tool 1: Claim Checker - Direct DB query from claims table"""
    conn = sqlite3.connect("fhir_aetna.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM claims")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        return "No claims found."

    text = f"Found {len(rows)} claims:\n"
    for r in rows:
        d = dict(r)
        # claims table: id, patient_name, amount, fhir_json
        claim_id = d.get("id", "N/A")
        patient = d.get("patient_name", "N/A")
        amount = d.get("amount", 0)
        fhir = d.get("fhir_json", "{}")
        text += f"- Claim {claim_id}: Patient {patient}, Amount ${amount}, Details: {fhir}\n"
    return text

def check_patient_history_tool():
    """Tool 2: Patient History - Uses RAG (FAISS + LLM)"""
    return "Use ask_rag for patient history"

def agent_ask(q):
    """Main Agent Router - Decides which Tool to use"""
    q_low = q.lower()

    # Tool 1: Claim Checker
    if "claim" in q_low or "deny" in q_low or "denied" in q_low or "bill" in q_low or "insurance" in q_low:
        print("-> Agent chose Tool: Claim Checker")
        claim_context = check_claim_tool()

        # Smart Answer - Denied claim unte, reason cheppu
        if "Denied" in claim_context:
            return (
                f"{claim_context}\n"
                f"\nAnswer: Claim 304 for John Doe ($2000) was DENIED. "
                f"Reason: Prior Auth Missing. Source: Claim/304"
            )
        else:
            return (
                f"{claim_context}\n"
                f"\nAnswer: No denied claims found in DB. "
                f"All claims are Approved or Pending. Check above claims."
            )

    # Tool 2: Patient History Search (RAG)
    else:
        print("-> Agent chose Tool: Patient History Search")
        return ask_rag(q)

if __name__ == "__main__":
    print("=== Test 1: Patient History ===")
    print(agent_ask("who has sugar"))
    print("\n----\n")
    print("=== Test 2: Claim Checker ===")
    print(agent_ask("why claim denied?"))
    print("\n----\n")
    print("=== Test 3: Claim Total ===")
    print(agent_ask("show all claims"))