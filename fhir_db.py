import sqlite3
import json
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()
print("✅ Database Connected: fhir_aetna.db")
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id TEXT PRIMARY KEY,
    name TEXT,
    condition TEXT,
    fhir_json TEXT
)
""")
patient_fhir = {
    "resourceType": "Patient",
    "id": "101",
    "name": [{"text": "John Doe"}],
    "birthDate": "1968-05-10"
}
cursor.execute("INSERT OR REPLACE INTO patients (id, name, condition, fhir_json) VALUES (?, ?, ?, ?)", ("101", "John Doe", "Diabetes", json.dumps(patient_fhir)))
cursor.execute("INSERT OR REPLACE INTO patients (id, name, condition, fhir_json) VALUES (?, ?, ?, ?)", ("102", "Ram Kumar", "Hypertension", '{"resourceType":"Patient","id":"102"}'))
conn.commit()
print("✅ 2 Patients Inserted")
cursor.execute("SELECT id, name, condition FROM patients WHERE condition = 'Diabetes'")
rows = cursor.fetchall()
print("\n--- Diabetes Patients ---")
for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Condition: {row[2]}")
conn.close()
print("\n✅ Database Closed")
