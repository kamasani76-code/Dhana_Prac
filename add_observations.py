import sqlite3
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS observations (
  id TEXT PRIMARY KEY,
  patient_name TEXT,
  test_name TEXT,
  value TEXT,
  fhir_json TEXT
)
""")

# John - Blood Sugar - Diabetes kabatti
cursor.execute("INSERT OR REPLACE INTO observations VALUES (?, ?, ?, ?, ?)",
  ("obs-101", "John Doe", "Blood Sugar", "180 mg/dL",
   '{"resourceType":"Observation","id":"obs-101","patient":"John Doe","test":"Blood Sugar","value":"180 mg/dL"}'))

# Ram - Blood Pressure - Hypertension kabatti
cursor.execute("INSERT OR REPLACE INTO observations VALUES (?, ?, ?, ?, ?)",
  ("obs-102", "Ram Kumar", "Blood Pressure", "140/90",
   '{"resourceType":"Observation","id":"obs-102","patient":"Ram Kumar","test":"Blood Pressure","value":"140/90"}'))

# Sita - Oxygen - Asthma kabatti
cursor.execute("INSERT OR REPLACE INTO observations VALUES (?, ?, ?, ?, ?)",
  ("obs-103", "Sita Sharma", "Oxygen Saturation", "98%",
   '{"resourceType":"Observation","id":"obs-103","patient":"Sita Sharma","test":"Oxygen Saturation","value":"98%"}'))

conn.commit()
print("✅ John - Blood Sugar 180 mg/dL Added")
print("✅ Ram - Blood Pressure 140/90 Added")
print("✅ Sita - Oxygen 98% Added")
conn.close()