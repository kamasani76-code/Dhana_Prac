# add_denied_claim.py - Add 1 Denied Claim for Testing
import sqlite3, json

conn = sqlite3.connect("fhir_aetna.db")
cur = conn.cursor()

# Check columns first
cur.execute("PRAGMA table_info(claims)")
print("Columns:", cur.fetchall())

# Denied Claim - John Doe - Prior Auth Missing--its ok
denied = {
    "resourceType": "Claim",
    "id": "304",
    "patient": "John Doe",
    "total": 2000,
    "status": "Denied",
    "reason": "Prior Auth Missing"
}

cur.execute(
    "INSERT OR REPLACE INTO claims VALUES (?,?,?,?)",
    ("304", "John Doe", 2000, json.dumps(denied))
)
conn.commit()

# Verify
cur.execute("SELECT * FROM claims")
rows = cur.fetchall()
print(f"Total claims now: {len(rows)}")
for r in rows:
    print(r)

conn.close()
print("✅ Denied Claim 304 Added")