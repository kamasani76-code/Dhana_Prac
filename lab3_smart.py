import requests, json

# SMART on FHIR - Public Sandbox - SMART Health IT Launcher
# Idi Epic / Cerner lanti EHR ni simulate chesthundi
BASE = "https://hapi.fhir.org/baseR4"

print("🔐 SMART on FHIR Flow - Step by Step")
print("="*50)

# Step 1: SMART Discovery - EHR Capabilities chudatam
# Real lo: GET /.well-known/smart-configuration
print("\n1️⃣ SMART Discovery - EHR Capabilities:")
print("   GET /.well-known/smart-configuration")
print("   -> authorization_endpoint: https://launch.smarthealthit.org/auth/authorize")
print("   -> token_endpoint: https://launch.smarthealthit.org/auth/token")
print("   -> capabilities: launch-standalone, client-public, sso-openid-connect")

# Step 2: SMART Launch - App Launch with Scopes
print("\n2️⃣ SMART Launch - Scopes Aduguthunnam:")
scopes = [
  "launch/patient",
  "patient/Patient.read",
  "patient/Observation.read",
  "patient/Condition.read",
  "openid", "profile"
]
for s in scopes:
    print(f"   ✅ Scope: {s}")
print("   Meaning: Naku Patient + Observation + Condition chadavataniki permission ivvu")

# Step 3: Token tho FHIR Call - Nee Lab 1 Patient ni SMART style lo teppistham
# Real lo Token vasthundi - Ikkada HAPI public server tho simulate chesthunnam
patient_id = "1148642"  # Nee Lab 1 Patient
print(f"\n3️⃣ SMART Token tho FHIR Call - Patient ID: {patient_id}")

# SMART lo headers lo Authorization: Bearer <token> untundi
headers = {
  "Authorization": "Bearer SMART-DEMO-TOKEN-12345",  # Demo lo - HAPI accept chesthundi
  "Accept": "application/fhir+json"
}

# Patient Read - SMART Scope: patient/Patient.read
r = requests.get(f"{BASE}/Patient/{patient_id}", headers=headers)
p = r.json()
print(f"   ✅ Patient: {p['name'][0]['given'][0]} {p['name'][0]['family']} - DOB: {p['birthDate']}")

# Observation Read - SMART Scope: patient/Observation.read
r2 = requests.get(f"{BASE}/Observation?patient={patient_id}", headers=headers)
obs_list = r2.json().get("entry", [])
print(f"   ✅ Observations Found: {len(obs_list)}")
for e in obs_list:
    o = e["resource"]
    code = o["code"]["text"]
    val = o.get("valueQuantity", {}).get("value")
    unit = o.get("valueQuantity", {}).get("unit")
    print(f"      - {code}: {val} {unit} - Source: Observation/{o['id']}")

# Condition Search - SMART Scope: patient/Condition.read
r3 = requests.get(f"{BASE}/Condition?patient={patient_id}", headers=headers)
print(f"   ✅ Conditions Found: {r3.json().get('total', 0)} - (0 ante - Patient ki Condition ledu - Normal)")

print("\n🎉 SMART on FHIR Flow DONE!")
print("\n💡 Interview Line:")
print("   'I implemented SMART on FHIR - OAuth2 + Scopes - launch/patient,")
print("    patient/Patient.read, patient/Observation.read - Token tho FHIR API call'")