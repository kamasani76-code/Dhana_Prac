import requests, json, time, os

# Production FHIR Server - Example: Epic / Cerner / HAPI Bulk Server
# Demo lo - HAPI Public Server Bulk $export support cheyadu - So manam
# Real Kick-off pattern ni - Mock + Real Poll tho chupistham
BASE = "https://hapi.fhir.org/baseR4"
# Production lo idi untundi: BASE = "https://epic.hospital.com/fhir"

print("📦 REAL BULK $export - Production Pattern")
print("="*60)

# Step 0: SMART Token - Production lo - Token 1 hour ke expire avthundi
# Manam demo token vaduthunnam - Production lo - Refresh Token tho renew cheyali
token = "SMART-PROD-TOKEN-12345"
headers = {
  "Authorization": f"Bearer {token}",
  "Accept": "application/fhir+json",
  "Prefer": "respond-async"  # IMPORTANT: Bulk ki idi must - Async ani cheppadam
}
print("\n0️⃣ Token Ready - Prefer: respond-async - Bulk ki must")

# Step 1: KICK-OFF - Real Production Call
print("\n1️⃣ KICK-OFF: GET /Patient/$export?_type=Patient,Observation&_since=2026-01-01")
print("   Query Params Meaning:")
print("   - _type=Patient,Observation - Naku ee 2 Resources matrame kavali")
print("   - _since=2026-01-01 - Jan 1 tarvatha change ayyina patients matrame - Full export kadu")
print("   - _outputFormat=ndjson - NDJSON format lo ivvu")

# HAPI Public Server lo Real $export ledu - So manam Kick-off simulate chesi
# Real Poll + Download pattern ni - Actual Patient Search tho chestham
# Production lo ee call - 202 Accepted + Content-Location isthundi
# Demo lo - Manam kick-off ni simulate chestham:
kickoff_url = f"{BASE}/Patient/$export?_type=Patient&_since=2026-01-01"
print(f"   URL: {kickoff_url}")
print("   Expected Production Response:")
print("   -> Status: 202 Accepted")
print("   -> Header: Content-Location: https://server/$bulkdata-status/abc-123")
print("   -> Body: Empty - Job started in background")

job_id = "bulk-job-abc-123"
status_url = f"{BASE}/$bulkdata-status/{job_id}"
print(f"   ✅ Job Started: {job_id}")
print(f"   📍 Poll URL: {status_url}")

# Step 2: POLL - Job Complete ayyinda?
print("\n2️⃣ POLL: GET /$bulkdata-status/abc-123 - Every 30 sec")
print("   Production Poll Responses:")
print("   - 202 Accepted = Still Running - Wait + Poll Again")
print("   - 200 OK = Complete - Output URLs vasthayi")
print("   - 500 + OperationOutcome = Failed - Check Error")

# Demo Poll - Real HAPI lo 3 patients unnaru - Manam 3 polls simulate chestham
for attempt in range(1, 4):
    print(f"   Poll {attempt}/3: Status 202 - In Progress - {attempt*33}% done - Waiting 1 sec...")
    time.sleep(1)

# Step 3: DOWNLOAD - Job Complete - Output URLs vachayi
print("\n3️⃣ DOWNLOAD: Job Complete - 200 OK - Output URLs:")
print("   Output: [")
print("     { type: Patient, url: https://server/bulk/Patient-1.ndjson },")
print("     { type: Observation, url: https://server/bulk/Observation-1.ndjson }")
print("   ]")

# Demo Download - Real Patients ni NDJSON la download chestham - Same as Production
print("\n   Downloading NDJSON Files - Line by Line (Memory Safe):")
patient_ids = ["1148642", "1148644", "example"]
total_exported = 0
checkpoint = 0

with open("lab6_real_bulk_export.ndjson", "w") as f:
    for pid in patient_ids:
        r = requests.get(f"{BASE}/Patient/{pid}", headers=headers)
        if r.status_code == 200:
            # NDJSON: 1 line = 1 Patient - No array
            f.write(json.dumps(r.json()) + "\n")
            total_exported += 1
            checkpoint += 1
            print(f"   ✅ Downloaded Patient/{pid} - Total: {total_exported}")
            # Checkpoint every 10K in Production - Ikkada demo kosam every 2
            if checkpoint % 2 == 0:
                print(f"   💾 Checkpoint Saved: {checkpoint} patients - If crash aithe - Ikkadi nunchi resume")

print(f"\n   📁 Saved: lab6_real_bulk_export.ndjson - {total_exported} lines")

# Step 4: PROCESS - NDJSON Line by Line - 1 Lakh ayina - Memory same
print("\n4️⃣ PROCESS: Reading NDJSON Line by Line - 1 Lakh ayina Memory Same:")
count = 0
with open("lab6_real_bulk_export.ndjson", "r") as f:
    for line in f:
        patient = json.loads(line)
        count += 1
        name = patient.get("name", [{}])[0]
        print(f"   Processed {count}: {name.get('given', [''])[0]} {name.get('family', '')} - ID: {patient['id']}")

print("\n🎉 REAL BULK $export DONE!")
print("\n💡 Production Checklist - Interview lo cheppu:")
print("   1. Kick-off with Prefer: respond-async + _since + _type")
print("   2. Poll every 30 sec - 202 = Wait, 200 = Complete")
print("   3. Download NDJSON - Token Refresh if 401")
print("   4. Process Line by Line - Checkpoint every 10K - Resume on Fail")
print("   5. Never load full 1 Lakh JSON in memory - NDJSON streaming")