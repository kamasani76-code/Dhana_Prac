import os, sqlite3, glob

DB = "fhir_aetna.db"
FOLDER = "mirth_output"

for filepath in glob.glob(f"{FOLDER}/*.hl7"):
    text = open(filepath).read().strip()
    # HL7 segments - \r tho split
    segs = text.replace('\n', '\r').split('\r')
    pid = [s for s in segs if s.startswith('PID|')]
    pv1 = [s for s in segs if s.startswith('PV1|')]
    if not pid:
        continue
    pid_fields = pid[0].split('|')
    # PID|1||MRN67890^^^...||KAMASANI^DHANA
    mrn = pid_fields[3].split('^')[0] if len(pid_fields) > 3 else "UNKNOWN"
    name_raw = pid_fields[5] if len(pid_fields) > 5 else ""
    name = name_raw.replace('^', ' ').strip()
    condition = ""
    if pv1:
        pv1_fields = pv1[0].split('|')
        condition = pv1_fields[3] if len(pv1_fields) > 3 else ""

    con = sqlite3.connect(DB)
    con.execute("INSERT OR REPLACE INTO patients (id, name, condition, fhir_json) VALUES (?, ?, ?, ?)",
                (mrn, name, condition, text))
    con.commit()
    con.close()
    print(f"INSERTED: {mrn} | {name} | {condition} from {filepath}")
    os.remove(filepath)  # Process ayyaka - File teesey - Malli padakunda

print("DONE")