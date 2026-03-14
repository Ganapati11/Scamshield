import re
import requests


# Extract phone numbers from text
def extract_phone_numbers(text: str):
    pattern = r'\b\d{10}\b'
    phones = re.findall(pattern, text)
    return phones


# Call backend API to check if number is reported
def check_phone_in_database(phone: str):

    try:
        url = f"http://127.0.0.1:8000/check-phone/{phone}"
        response = requests.get(url)
        return response.json()

    except Exception:
        return {"status": "api_error"}


# Main AI analyzer
def analyze_message(text: str):

    phones = extract_phone_numbers(text)

    db_results = []

    for phone in phones:
        db_results.append(check_phone_in_database(phone))

    scam_keywords = [
        "registration fee",
        "processing fee",
        "urgent vacancy",
        "limited seats",
        "send money",
        "visa fee",
        "apply now",
        "guaranteed job"
    ]

    risk = 0
    reasons = []

    for word in scam_keywords:
        if word in text.lower():
            risk += 0.2
            reasons.append(word)

    if risk > 1:
        risk = 1

    if risk > 0.6:
        level = "HIGH"
    elif risk > 0.3:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "phones_found": phones,
        "database_results": db_results,
        "risk_score": risk,
        "risk_level": level,
        "reasons": reasons
    }