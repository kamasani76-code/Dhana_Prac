import sqlite3, json
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()

# Kottha Table - Claims
cursor.execute("""
CREATE TABLE IF NOT EXISTS claims (
  id TEXT PRIMARY KEY,
  patient_name TEXT,
  amount INTEGER,
  fhir_json TEXT
)
""")

claim = {
  "resourceType": "Claim",
  "id": "301",
  "patient": "John Doe",
  "total": 1250,
  "status": "Approved"
}

cursor.execute("INSERT OR REPLACE INTO claims VALUES (?, ?, ?, ?)",
  ("301", "John Doe", 1250, json.dumps(claim)))
conn.commit()
print("✅ Claim 301 Added - $1250")
conn.close()