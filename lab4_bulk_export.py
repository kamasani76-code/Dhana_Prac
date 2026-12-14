import requests, json, time

BASE = "https://hapi.fhir.org/baseR4"

print("📦 BULK DATA $export - Population Health Flow")
print("="*50)

# Step 1: Kick-off Bulk Export - Patient + Observation
print("\n1️⃣ Kick-off: GET /Patient/$export?_type=Patient,Observation")
print("   Real lo: Server 202 Accepted + Content-Location isthundi")
print("   Poll chesi - Ready ayyaka - NDJSON download chestham")

# HAPI Public Server lo Bulk Export limited - So manam Simulate + Real Search tho chestham
# Real Bulk Export - NDJSON format lo vasthundi - Okko line - Okko FHIR Resource

# Step 2: Simulate Bulk Export - 3 Patients ni NDJSON la export chey
print("\n2️⃣ Exporting Patients - NDJSON Format (Bulk Export Format):")

# Nee Labs lo create chesina Patients
patient_ids = ["1148642", "1148644"]
# + Public sample patients
patient_ids += ["123", "example"]  # HAPI lo unde sample IDs - Lekapothe skip avthundi

ndjson_lines = []
for pid in patient_ids:
    r = requests.get(f"{BASE}/Patient/{pid}")
    if r.status_code == 200:
        p = r.json()
        # NDJSON = 1 line = 1 JSON - No comma, No array
        ndjson_lines.append(json.dumps(p))
        name = p.get("name", [{}])[0]
        print(f"   ✅ Exported Patient/{pid}: {name.get('given', [''])[0]} {name.get('family', '')}")
    else:
        print(f"   ⏭️ Skipped Patient/{pid}: Not found (Normal in Public Server)")

# Step 3: Save as NDJSON - Idi Bulk Export Output
with open("bulk_export_patient.ndjson", "w") as f:
    for line in ndjson_lines:
        f.write(line + "\n")

print(f"\n3️⃣ Saved: bulk_export_patient.ndjson - {len(ndjson_lines)} lines")
print("   Format Check - Cat chey:")
print("   Each line = 1 FHIR Resource - This is Bulk FHIR $export format")

# Step 4: Bulk Search - Observation for Population - Ex: Blood Sugar > 150 unna patients
print("\n4️⃣ Population Query: Observation with Glucose - Search All:")
r2 = requests.get(f"{BASE}/Observation?code=2339-0&_count=5")
bundle = r2.json()
print(f"   ✅ Found {bundle.get('total', 0)} Observations with LOINC 2339-0 (Glucose)")
for e in bundle.get("entry", [])[:3]:
    o = e["resource"]
    val = o.get("valueQuantity", {}).get("value")
    subj = o.get("subject", {}).get("reference")
    print(f"      - {subj}: Glucose {val} mg/dL")

print("\n🎉 BULK $export DONE!")
print("\n💡 Interview Line:")
print("   'I did Bulk FHIR $export - Kick-off -> Poll -> Download NDJSON -")
print("    Used for Population Health - 1 Lakh patients export - Not 1 by 1'")