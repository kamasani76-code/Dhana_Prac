# parse_835.py - 835 File -> Parse -> DB Update
# X12 835 -> SQLite fhir_aetna.db

import sqlite3
import re

def parse_835(filename="claim_304.835"):
    print(f"📄 Reading: {filename}")

    with open(filename, "r") as f:
        content = f.read()

    # CLP Segment - Claim Info
    # CLP*304*1*1250*0*0
    # CLP*ClaimID*Status*Claimed*Paid*PatientResp
    clp_match = re.search(r"CLP\*(\d+)\*(\d+)\*([\d.]+)\*([\d.]+)", content)
    # CAS Segment - Denial Reason
    # CAS*CO*197*200
    cas_match = re.search(r"CAS\*(\w+)\*(\d+)\*([\d.]+)", content)
    # LQ Segment - Remark Code
    lq_match = re.search(r"LQ\*HE\*(\w+)", content)

    if not clp_match:
        print("❌ CLP - Not Found")
        return

    claim_id = clp_match.group(1)
    status_code = clp_match.group(2)  # 1 = Denied, 2 = Paid
    claimed = clp_match.group(3)
    paid = clp_match.group(4)

    denial_code = cas_match.group(2) if cas_match else "N/A"
    remark = lq_match.group(1) if lq_match else "N/A"

    # Status - Decide chey
    if status_code == "1":
        status = "Denied"
    elif status_code == "2":
        status = "Approved"
    else:
        status = "Pending"

    # Denial Reason - Map chey
    reason_map = {
        "197": "Prior Auth Missing",
        "16": "Missing Information",
        "18": "Duplicate Claim",
        "50": "Not Deemed Medical Necessity",
        "96": "Non-Covered Charge"
    }
    reason = reason_map.get(denial_code, f"Code {denial_code}")

    print(f"✅ Claim ID: {claim_id}")
    print(f"✅ Status: {status} (Code: {status_code})")
    print(f"✅ Claimed: ${claimed} | Paid: ${paid}")
    print(f"✅ Denial Code: CAS*CO*{denial_code} -> {reason}")
    print(f"✅ Remark: {remark}")

    # DB Update
    print(f"\n💾 Updating DB: fhir_aetna.db...")
    conn = sqlite3.connect("fhir_aetna.db")
    cursor = conn.cursor()

    # Table - Check chey
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='claims'")
    if not cursor.fetchone():
        print("❌ claims table - Ledu - First - DB - Create chey")
        return

    # Update - Chey
    cursor.execute("""
        UPDATE claims 
        SET status = ?, denied_reason = ? 
        WHERE CAST(id AS TEXT) = ?
    """, (status, reason, str(claim_id)))

    conn.commit()

    # Verify - Chey
    cursor.execute("SELECT id, status, denied_reason FROM claims WHERE CAST(id AS TEXT) = ?", (str(claim_id),))
    row = cursor.fetchone()
    print(f"✅ DB Updated: {row}")

    conn.close()
    print("\n🎉 Parser - Done! 835 -> DB - Complete!")

if __name__ == "__main__":
    parse_835()