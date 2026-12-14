import requests, json

BASE = "https://hapi.fhir.org/baseR4"

print("🛡️ FHIR Validation + Error Handling - OperationOutcome")
print("="*50)

# Test 1: VALID Patient - Success
print("\n1️⃣ VALID Patient - Should Succeed:")
valid = {
  "resourceType": "Patient",
  "name": [{"family": "Test", "given": ["Valid"]}],
  "gender": "female",
  "birthDate": "1995-05-05"
}
r = requests.post(f"{BASE}/Patient", json=valid)
print(f"   Status: {r.status_code} - ✅ Created: {r.json().get('id')}")

# Test 2: INVALID Patient - Wrong Gender - Should Fail with OperationOutcome
print("\n2️⃣ INVALID Patient - Wrong Gender 'alien' - Should Fail:")
invalid = {
  "resourceType": "Patient",
  "name": [{"family": "Test", "given": ["Invalid"]}],
  "gender": "alien",  # FHIR lo male/female/other/unknown matrame valid
  "birthDate": "1995-05-05"
}
r2 = requests.post(f"{BASE}/Patient", json=invalid)
print(f"   Status: {r2.status_code}")
if r2.status_code >= 400:
    oo = r2.json()
    print(f"   ResourceType: {oo.get('resourceType')} - This is OperationOutcome!")
    for issue in oo.get("issue", [])[:2]:
        print(f"   ❌ Issue: [{issue.get('severity')}] {issue.get('code')} - {issue.get('diagnostics', '')[:120]}")

# Test 3: NOT FOUND - Patient ledu
print("\n3️⃣ NOT FOUND - Patient/999999999 - Should Return 404:")
r3 = requests.get(f"{BASE}/Patient/999999999")
print(f"   Status: {r3.status_code}")
if r3.status_code == 404:
    oo = r3.json()
    print(f"   ResourceType: {oo.get('resourceType')}")
    print(f"   ✅ Correct: 404 + OperationOutcome - Not HTML Error Page")

# Test 4: INVALID Observation - Missing Status (Required Field)
print("\n4️⃣ INVALID Observation - Missing 'status' (Required):")
bad_obs = {
  "resourceType": "Observation",
  "code": {"text": "Blood Sugar"},
  "subject": {"reference": "Patient/1148642"}
  # status missing - FHIR lo mandatory
}
r4 = requests.post(f"{BASE}/Observation", json=bad_obs)
print(f"   Status: {r4.status_code} - {'✅ Rejected - Validation Working' if r4.status_code>=400 else '⚠️ Accepted - HAPI lenient'}")

print("\n🎉 VALIDATION LAB DONE!")
print("\n💡 Interview Line:")
print("   'I handle FHIR errors via OperationOutcome - 400 Validation,")
print("    401 Token Expired, 404 Not Found, 422 Business Rule -")
print("    Same format: code, message, traceId - Like API Connect error handling'")