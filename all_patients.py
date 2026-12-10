import sqlite3
conn=sqlite3.connect('fhir_aetna.db');
cursor=conn.cursor();
cursor.execute("SELECT id,name, condition FROM patients ");
rows=cursor.fetchall();
print("ID\tName\tCondition");
for row in rows:
    print(f"{row[0]}\t{row[1]}\t{row[2]}");
print(f"\nTotal number of patients:", len(rows));
conn.close();