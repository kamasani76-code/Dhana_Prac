# claim_304_835.py - Aetna Reply -> X12 835
# Claim 304 Denied - Prior Auth Missing

def create_835():
    lines = []
    lines.append("ISA*00*          *00*          *ZZ*AETNA          *ZZ*APOLLO         *261215*1200*^*00501*000000002*0*P*:")
    lines.append("GS*HP*AETNA*APOLLO*20261215*1200*2*X*005010X221A1")
    lines.append("ST*835*0001*005010X221A1")
    lines.append("BPR*H*0*C*ACH*01*123456789*DA*987654321*20261215")
    lines.append("TRN*1*123456*123456789")

    # 1000A - Payer - Aetna
    lines.append("NM1*PR*2*AETNA*****PI*987654321")
    # 1000B - Payee - Apollo
    lines.append("NM1*PE*2*APOLLO HOSPITAL*****XX*1234567890")

    # 2000 - Header
    lines.append("LX*1")
    lines.append("TS3*1234567890*20261215*20261215*1*1250****1250")

    # 2100 - Claim Payment Info - Claim 304
    lines.append("CLP*304*1*1250*0*0**MC*123456789*11*1")
    lines.append("NM1*QC*1*KAMASANI*DHANA****MI*67890")
    lines.append("NM1*82*1*SMITH*JOHN****XX*9876543210")
    lines.append("DTM*232*20261215")
    lines.append("DTM*233*20261215")

    # 2110 - Service Line - Denied
    lines.append("SVC*HC:83036*200*0**1")
    lines.append("DTM*472*20261215")
    # CAS - Claim Adjustment - Denial Reason
    # CO = Contractual Obligation, 197 = Prior Auth Missing
    lines.append("CAS*CO*197*200")
    # Remark - Prior Auth Missing
    lines.append("LQ*HE*N364")
    lines.append("AMT*B6*200")

    # Trailer
    lines.append(f"SE*{len(lines)+1}*0001")
    lines.append("GE*1*2")
    lines.append("IEA*1*000000002")

    with open("claim_304.835", "w") as f:
        f.write("\n".join(lines))

    print("✅ claim_304.835 - Created!")
    print("--- File Content ---")
    print("\n".join(lines))

if __name__ == "__main__":
    create_835()