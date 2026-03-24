def generate_report(email_text, iocs, regex_flags, ml_prediction, risk_score, severity):
    report = []
    report.append("=== INCIDENT REPORT ===")
    report.append(f"Severity: {severity}")
    report.append(f"Risk Score: {risk_score}")
    report.append("")

    report.append("Indicators of Compromise (IOCs):")
    report.append(f"  URLs: {iocs.get('urls')}")
    report.append(f"  IPs: {iocs.get('ips')}")
    report.append(f"  Keywords: {iocs.get('keywords')}")
    report.append("")

    report.append("Regex Detection Flags:")
    for k, v in regex_flags.items():
        report.append(f"  {k}: {v}")
    report.append("")

    report.append(f"ML Prediction: {'PHISHING' if ml_prediction == 1 else 'LEGITIMATE'}")
    report.append("")
    report.append("Recommended Actions:")
    report.append("- Quarantine the email")
    report.append("- Block sender domain")
    report.append("- Warn the user")

    return "\n".join(report)


# Test
if __name__ == "__main__":
    email = "Urgent! Verify your bank account now."

    iocs = {
        "urls": ["http://fakebank.ru/login"],
        "ips": [],
        "keywords": ["urgent", "verify"]
    }

    regex_flags = {
        "ip_based_url": False,
        "suspicious_tld": True,
        "urgency_language": True
    }

    ml_prediction = 1
    risk_score = 90
    severity = "HIGH"

    report = generate_report(
        email, iocs, regex_flags, ml_prediction, risk_score, severity
    )
    print(report)
