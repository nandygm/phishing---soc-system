import re

SUSPICIOUS_KEYWORDS = [
    "verify", "urgent", "login", "account",
    "password", "bank", "click here"
]

def extract_urls(text):
    return re.findall(r'https?://[^\s]+', text)

def extract_ips(text):
    return re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text)

def extract_keywords(text):
    found = []
    text_lower = text.lower()
    for word in SUSPICIOUS_KEYWORDS:
        if word in text_lower:
            found.append(word)
    return found

def extract_iocs(email_text):
    return {
        "urls": extract_urls(email_text),
        "ips": extract_ips(email_text),
        "keywords": extract_keywords(email_text)
    }

if __name__ == "__main__":
    sample_email = """
    Urgent! Verify your bank account immediately.
    Click here: http://fakebank.ru/login
    """
    print(extract_iocs(sample_email))