import sqlite3
name=input("Tell patient name:");
conn=sqlite3.connect('fhir_aetna.db');
cursor=conn.cursor();
cursor.execute("SELECT name, condition FROM patients WHERE name=?", (name,))
print(cursor.fetchall());