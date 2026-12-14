import requests, json, re

BASE = "https://hapi.fhir.org/baseR4"

# HL7 v2 Message - Hospital Lab nunchi vachindi anuko
hl7_msg = """MSH|^~\\&|EPIC|HOSPITAL|LAB|HOSPITAL|20261214||ORU^R01|MSG123|P|2.5.1
PID|1||MRN-12345^^^HOSPITAL^MRN||Kamasani^Dhana||19900101|M
OBX|1|NM|2339-0^Glucose^LN||180|mg/dL||||||F"""

print("📥 HL7 v2 Received:")
print(hl7_msg)
print("\n🔄 Converting HL7 v2 -> FHIR...")

# Parse PID Segment - PID|1||MRN||Last^First||DOB|Gender
lines = hl7_msg.strip().split("\n")
pid = [l for l in lines if l.startswith("PID|")][0].split("|")
obx = [l for l in lines if l.startswith("OBX|")][0].split("|")

# PID Fields: PID-3 = MRN, PID-5 = Name Last^First, PID-7 = DOB, PID-8 = Gender
mrn = pid[3].split("^^^")[0]
last, first = pid[5].split("^")
dob_raw = pid[7]  # 19900101 -> 1990-01-01
dob = f"{dob_raw[0:4]}-{dob_raw[4:6]}-{dob_raw[6:8]}"
gender = "male" if pid[8] == "M" else "female"

# OBX Fields: OBX-3 = LOINC^Display, OBX-5 = Value, OBX-6 = Unit
loinc_code, display = obx[3].split("^")[0], obx[3].split("^")[1]
value = float(obx[5])
unit = obx[6]

print(f"✅ Parsed: MRN={mrn}, Name={first} {last}, DOB={dob}, {display}={value} {unit}")

# 1. CREATE FHIR Patient from PID
patient = {
  "resourceType": "Patient",
  "identifier": [{"system": "http://hospital.com/mrn", "value": mrn}],
  "name": [{"family": last, "given": [first]}],
  "gender": gender,
  "birthDate": dob
}
r = requests.post(f"{BASE}/Patient", json=patient)
patient_id = r.json()["id"]
print(f"✅ FHIR Patient Created: {patient_id}")

# 2. CREATE FHIR Observation from OBX
obs = {
  "resourceType": "Observation",
  "status": "final",
  "code": {"coding": [{"system": "http://loinc.org", "code": loinc_code, "display": display}], "text": display},
  "subject": {"reference": f"Patient/{patient_id}"},
  "valueQuantity": {"value": value, "unit": unit, "system": "http://unitsofmeasure.org", "code": unit}
}
r2 = requests.post(f"{BASE}/Observation", json=obs)
print(f"✅ FHIR Observation Created: {r2.json()['id']} - {display} {value} {unit}")
print("\n🎉 HL7 v2 -> FHIR Conversion DONE!")