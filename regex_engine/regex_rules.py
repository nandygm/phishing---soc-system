import re

SUSPICIOUS_TLDS = [".ru", ".tk", ".cn", ".xyz"]
URGENCY_KEYWORDS = [
    "urgent", "immediately", "verify",
    "suspend", "action required", "limited time"
]

def has_ip_url(text):
    return bool(re.search(r'https?://\d{1,3}(\.\d{1,3}){3}', text))

def has_suspicious_tld(text):
    for tld in SUSPICIOUS_TLDS:
        if tld in text.lower():
            return True
    return False

def has_urgency_language(text):
    for word in URGENCY_KEYWORDS:
        if word in text.lower():
            return True
    return False

def regex_phishing_check(email_text):
    flags = {
        "ip_based_url": has_ip_url(email_text),
        "suspicious_tld": has_suspicious_tld(email_text),
        "urgency_language": has_urgency_language(email_text)
    }
    return flags
