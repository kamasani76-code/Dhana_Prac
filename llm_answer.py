# llm_answer.py - FIXED - Reads from fhir_aetna.db (SQLite)
import sqlite3
from google import genai

client = genai.Client(api_key="PASTE_YOUR_API_KEY_HERE")  # Replace with

def search_fhir_local(question):
    conn = sqlite3.connect("fhir_aetna.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Tables em unnayo chuddam
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [r[0] for r in cur.fetchall()]
    print(f"Tables found: {tables}")

    results = []
    q_words = [w for w in question.lower().split() if len(w) > 3]

    for table in tables:
        try:
            cur.execute(f"SELECT * FROM {table}")
            rows = cur.fetchall()
            for row in rows:
                text = str(dict(row)).lower()
                if any(w in text for w in q_words) or "diabetes" in text and "sugar" in question.lower():
                    results.append(f"{table}: {dict(row)}")
        except Exception as e:
            print(f"Skip {table}: {e}")

    conn.close()
    return results[:5] if results else ["No matching FHIR data found in DB"]

def ask_rag(question):
    retrieved = search_fhir_local(question)
    context = "\n".join(retrieved)
    prompt = f"""
You are a Healthcare AI Assistant for CVS Health.
Rules:
1. Answer ONLY from FHIR data below. Do not hallucinate.
2. If not found, say "I don't know, please check with doctor."
3. Cite Source Resource ID.

FHIR DATA:
{context}

QUESTION: {question}
"""
    res = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )
    return res.text

if __name__ == "__main__":
    print("=== FHIR RAG + LLM Ready (SQLite) ===")
    while True:
        q = input("\nQuestion (exit to stop): ")
        if q.lower() == "exit": break
        print("\n--- LLM ANSWER ---")
        print(ask_rag(q))