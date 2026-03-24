def calculate_risk(iocs, regex_flags, ml_prediction):
    score = 0

    # IOC-based scoring
    if iocs.get("urls"):
        score += 30
    if iocs.get("ips"):
        score += 20
    if iocs.get("keywords"):
        score += 10

    # Regex-based scoring
    if regex_flags.get("ip_based_url"):
        score += 30
    if regex_flags.get("suspicious_tld"):
        score += 20
    if regex_flags.get("urgency_language"):
        score += 10

    # ML-based scoring
    if ml_prediction == 1:
        score += 40

    # Severity classification
    if score >= 70:
        severity = "HIGH"
    elif score >= 40:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    return score, severity


if __name__ == "__main__":
    sample_iocs = {
        "urls": ["http://fakebank.ru/login"],
        "ips": [],
        "keywords": ["urgent", "verify"]
    }

    sample_regex = {
        "ip_based_url": False,
        "suspicious_tld": True,
        "urgency_language": True
    }

    sample_ml = 1

    score, severity = calculate_risk(sample_iocs, sample_regex, sample_ml)
    print("Risk Score:", score)
    print("Severity:", severity)
