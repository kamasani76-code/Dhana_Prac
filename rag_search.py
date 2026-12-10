import sqlite3
import json
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

print("⏳ Model loading... First Time")

# 1. Model load - Text ni Numbers ga marchadaniki
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. SQLite nunchi FHIR data techuko
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()
cursor.execute("SELECT id, name, condition, fhir_json FROM patients")
rows = cursor.fetchall()
conn.close()

print(f"✅ {len(rows)} Patients loaded from SQLite")

# 3. Documents ready chey - RAG ki
documents = []
for r in rows:
    doc = f"Patient {r[1]} has {r[2]}. ID {r[0]}. FHIR: {r[3]}"
    documents.append(doc)

print("📄 Documents:", documents)

# 4. Embeddings - Text -> Numbers
embeddings = model.encode(documents)
print(f"✅ Embeddings created: {embeddings.shape}")

# 5. FAISS Index - Vector DB
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))
print("✅ FAISS Index Ready - Vector DB Connected")

# 6. Question adugu - RAG Retrieve
question = "Who has sugar problem?"
question = "Who has Asthma?"
question = "Who has sugar?"
print(f"\n❓ Question: {question}")

q_embedding = model.encode([question])
distances, indices = index.search(np.array(q_embedding), k=1)

best = documents[indices[0][0]]
print(f"\n🎯 RAG Answer Found:")
print(f"   {best}")
# Best match ID ni techuko
best_idx = indices[0][0]
best_id = rows[best_idx][0]
print(f"   Source: Patient/{best_id}")
print(f"\n✅ YOUR FIRST RAG IS WORKING!")
