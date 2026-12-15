# claim_to_837.py - FHIR Claim -> X12 837
# Claim 301 -> 837 File

def create_837():
    # Claim Data - Nee fhir_aetna.db lo nundi
    claim_id = "301"
    patient_name = "JOHN DOE"
    patient_id = "12345"
    provider = "APOLLO HOSPITAL"
    payer = "AETNA"
    total_amount = "1250"
    diagnosis = "E11"  # Diabetes - ICD-10 Code
    service = "83036"  # Blood Sugar Test - CPT Code
    service_amount = "200"

    # 837 File - Build chesthunnam
    lines = []
    lines.append("ISA*00*          *00*          *ZZ*APOLLO         *ZZ*AETNA          *261215*1200*^*00501*000000001*0*P*:")
    lines.append("GS*HC*APOLLO*AETNA*20261215*1200*1*X*005010X222A1")
    lines.append("ST*837*0001*005010X222A1")
    lines.append("BHT*0019*00*12345*20261215*1200*CH")

    # 1000A - Submitter - Hospital
    lines.append("NM1*41*2*APOLLO HOSPITAL*****46*123456789")
    # 1000B - Receiver - Aetna
    lines.append("NM1*40*2*AETNA*****46*987654321")

    # 2000A - Billing Provider
    lines.append("HL*1**20*1")
    lines.append(f"NM1*85*2*{provider}*****XX*1234567890")

    # 2000B - Subscriber / Patient
    lines.append("HL*2*1*22*0")
    lines.append(f"NM1*IL*1*{patient_name}****MI*{patient_id}")
    lines.append("DMG*D8*19900101*M")

    # 2300 - Claim - Main
    lines.append(f"CLM*{claim_id}*{total_amount}***11:B:1*Y*A*Y*Y")
    lines.append(f"HI*ABK:{diagnosis}")  # Diagnosis - Diabetes
    lines.append("NM1*82*1*SMITH*JOHN****XX*9876543210")

    # 2400 - Service Line
    lines.append(f"LX*1")
    lines.append(f"SV1*HC:{service}*{service_amount}*UN*1***1")
    lines.append("DTP*472*D8*20261215")

    # Trailer
    lines.append(f"SE*{len(lines)+1}*0001")
    lines.append("GE*1*1")
    lines.append("IEA*1*000000001")

    # File lo - Save chey
    with open("claim_301.837", "w") as f:
        f.write("\n".join(lines))

    print("✅ claim_301.837 - Created!")
    print("--- File Content ---")
    print("\n".join(lines))

if __name__ == "__main__":
    create_837()