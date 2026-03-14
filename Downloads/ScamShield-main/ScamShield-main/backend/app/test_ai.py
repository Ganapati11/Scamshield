from services.scam_analyzer import analyze_message

text = """
URGENT VACANCY
Security guard job Dubai
Salary 80000
Registration fee 8000
Call 9876543210
"""

result = analyze_message(text)

print(result)