import sqlite3
conn = sqlite3.connect("fhir_aetna.db")
cursor = conn.cursor()

# Claims Table lo anni chudu
cursor.execute("SELECT id, patient_name, amount FROM claims ORDER BY id")
rows = cursor.fetchall()

print("--- All Claims in DB ---")
for r in rows:
    print(f"Claim ID: {r[0]} | Patient: {r[1]} | Amount: ${r[2]}")

print(f"\nTotal Claims: {len(rows)}")

# Patient + Claim Kalipi - JOIN
print("\n--- Patient + Claim Together (JOIN) ---")
cursor.execute("""
SELECT p.name, p.condition, c.id, c.amount 
FROM patients p
JOIN claims c ON p.name = c.patient_name
""")
for r in cursor.fetchall():
    print(f"Patient: {r[0]} ({r[1]}) | Claim: {r[2]} | Amount: ${r[3]}")

conn.close()