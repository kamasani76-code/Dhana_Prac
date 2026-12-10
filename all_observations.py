import sqlite3
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()

cursor.execute("""
SELECT p.name, p.condition, c.amount, o.test_name, o.value
FROM patients p
JOIN claims c ON p.name = c.patient_name
JOIN observations o ON p.name = o.patient_name
""")

for row in cursor.fetchall():
    print(f"Patient: {row[0]} ({row[1]}) | Claim: ${row[2]} | Test: {row[3]} = {row[4]}")

conn.close()