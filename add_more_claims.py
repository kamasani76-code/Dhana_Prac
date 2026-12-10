import sqlite3, json
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()

# Ram - Hypertension Checkup
cursor.execute("INSERT OR REPLACE INTO claims VALUES (?, ?, ?, ?)",
  ("302", "Ram Kumar", 800, '{"resourceType":"Claim","id":"302"}'))

# Sita - Asthma Inhaler
cursor.execute("INSERT OR REPLACE INTO claims VALUES (?, ?, ?, ?)",
  ("303", "Sita Sharma", 450, '{"resourceType":"Claim","id":"303"}'))

conn.commit()
print("✅ Ram Claim 302 - $800 Added")
print("✅ Sita Claim 303 - $450 Added")
conn.close()