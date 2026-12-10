import sqlite3
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()
cursor.execute("INSERT OR REPLACE INTO patients VALUES (?, ?, ?, ?)",
  ("103", "Sita Sharma", "Asthma", '{"resourceType":"Patient","id":"103"}'))
conn.commit()
print("✅ Sita Added - Asthma")
conn.close()