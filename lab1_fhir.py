import requests, json

BASE = "https://hapi.fhir.org/baseR4"

# 1. CREATE PATIENT
patient = {
  "resourceType": "Patient",
  "name": [{"family": "Kamasani", "given": ["Dhana"]}],
  "gender": "male",
  "birthDate": "1990-01-01",
  "identifier": [{"system": "http://cvshealth.com/mrn", "value": "MRN-12345"}]
}
r = requests.post(f"{BASE}/Patient", json=patient)
patient_id = r.json()["id"]
print(f"✅ Patient Created: {patient_id}")

# 2. CREATE OBSERVATION - Blood Sugar 180
obs = {
  "resourceType": "Observation",
  "status": "final",
  "code": {
    "coding": [{"system": "http://loinc.org", "code": "2339-0", "display": "Glucose"}],
    "text": "Blood Sugar"
  },
  "subject": {"reference": f"Patient/{patient_id}"},
  "valueQuantity": {"value": 180, "unit": "mg/dL", "system": "http://unitsofmeasure.org", "code": "mg/dL"}
}
r2 = requests.post(f"{BASE}/Observation", json=obs)
print(f"✅ Observation Created: {r2.json()['id']} - Blood Sugar 180")

# 3. SEARCH
r3 = requests.get(f"{BASE}/Observation?patient={patient_id}")
print(f"✅ Search Found: {r3.json()['total']} Observations")

# 4. READ
r4 = requests.get(f"{BASE}/Patient/{patient_id}")
print(f"✅ Read Patient: {r4.json()['name'][0]['family']}")