import sqlite3
conn=sqlite3.connect('fhir_aetna.db');
cursor=conn.cursor();
# Total Amount
cursor.execute("SELECT SUM(amount) FROM claims")
total = cursor.fetchone()[0]
print(f"💰 Total Claims Amount: ${total}")

# Evariki Ekkuva Claim?
cursor.execute("SELECT patient_name, amount FROM claims ORDER BY amount DESC LIMIT 1")
top = cursor.fetchone()
print(f"🏆 Highest Claim: {top[0]} - ${top[1]}")

# Average
cursor.execute("SELECT AVG(amount) FROM claims")
avg = cursor.fetchone()[0]
print(f"📊 Average Claim: ${avg:.0f}")

conn.close()
