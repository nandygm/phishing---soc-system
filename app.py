import sys
import os
import importlib.util

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

extract_iocs = load_module(
    os.path.join(BASE_DIR, "ioc_extractor", "extract_iocs.py"),
    "extract_iocs"
).extract_iocs

regex_phishing_check = load_module(
    os.path.join(BASE_DIR, "regex_engine", "regex_rules.py"),
    "regex_rules"
).regex_phishing_check

predict_email = load_module(
    os.path.join(BASE_DIR, "ml_classifier", "predict_email.py"),
    "predict_email"
).predict_email

calculate_risk = load_module(
    os.path.join(BASE_DIR, "risk_engine", "risk_score.py"),
    "risk_score"
).calculate_risk

generate_report = load_module(
    os.path.join(BASE_DIR, "reports", "incident_report.py"),
    "incident_report"
).generate_report


def soc_pipeline(email_text):
    iocs = extract_iocs(email_text)
    regex_flags = regex_phishing_check(email_text)
    ml_prediction = predict_email(email_text)
    risk_score, severity = calculate_risk(iocs, regex_flags, ml_prediction)

    report = generate_report(
        email_text,
        iocs,
        regex_flags,
        ml_prediction,
        risk_score,
        severity
    )
    return report


if __name__ == "__main__":
    email = "Urgent! Verify your bank account now."
    print(soc_pipeline(email))

