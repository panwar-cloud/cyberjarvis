def decide_risk(malicious, suspicious):

    if malicious > 0:
        return "HIGH"

    elif suspicious > 0:
        return "MEDIUM"

    return "LOW"