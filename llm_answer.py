# llm_answer.py - REAL RAG with FAISS Vector DB
import sqlite3
import os
import numpy as np
import faiss
from dotenv import load_dotenv
load_dotenv()
from google import genai

# API Key - Code lo vaddu - Env Var nunchi
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# FAISS Index - Global - Okasari build chestham
_index = None
_chunks = []

def get_embedding(text):
    """Text -> Vector - Gemini Embedding"""
    res = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    # Gemini embedding - values list
    vec = np.array(res.embeddings[0].values, dtype="float32")
    return vec

def build_faiss_index():
    """DB nunchi data teeskoni - FAISS lo pettam"""
    global _index, _chunks
    if _index is not None:
        return _index, _chunks

    conn = sqlite3.connect("fhir_aetna.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [r[0] for r in cur.fetchall()]

    _chunks = []
    for table in tables:
        cur.execute(f"SELECT * FROM {table}")
        for row in cur.fetchall():
            _chunks.append(f"{table}: {dict(row)}")
    conn.close()

    print(f"Building FAISS Index for {len(_chunks)} chunks...")

    # Prathi chunk ki embedding
    vectors = []
    for chunk in _chunks:
        vec = get_embedding(chunk)
        vectors.append(vec)

    vectors = np.array(vectors, dtype="float32")
    dim = vectors.shape[1]

    # FAISS Index - L2 Distance
    _index = faiss.IndexFlatL2(dim)
    _index.add(vectors)
    print(f"FAISS Index Ready - { _index.ntotal } vectors")
    return _index, _chunks

def search_fhir_local(question):
    """FAISS Vector Search - Keyword Kaadu - Meaning tho Search"""
    index, chunks = build_faiss_index()
    q_vec = get_embedding(question)
    q_vec = np.array([q_vec], dtype="float32")

    # Top 3 similar chunks
    distances, indices = index.search(q_vec, 3)
    results = []
    for i in indices[0]:
        if i < len(chunks):
            results.append(chunks[i])
    return results if results else ["No matching FHIR data found in DB"]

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
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return res.text

if __name__ == "__main__":
    print("=== FHIR RAG + FAISS + LLM Ready ===")
    while True:
        q = input("\nQuestion (exit to stop): ")
        if q.lower() == "exit":
            break
        print("\n--- LLM ANSWER ---")
        print(ask_rag(q))