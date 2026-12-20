# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import re

def mask_sensitive_data(text):
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[EMAIL MASKED]', text)
    phone_pattern = r'(?<!\w)\+?\d[\d\s().-]{7,}\d(?!\w)'
    def mask_phone(match):
        digits = re.sub(r'\D', '', match.group())
        return '*' * max(0, len(digits) - 4) + digits[-4:]
    return re.sub(phone_pattern, mask_phone, text)

def analyze_text(paragraph):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = re.findall(r'[.!?]+(?=\s|$)', paragraph)
    print("\\n========== TEXT ANALYSIS ==========")
    print("Total words:", len(words))
    print("Total sentences:", len(sentences))
    print("Uppercase letters:", sum(c.isupper() for c in paragraph))
    print("Lowercase letters:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))
    palindromes = [w for w in words if len(w) > 1 and w.strip("'").lower() == w.strip("'").lower()[::-1]]
    print("Palindrome words:", palindromes)
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_sensitive_data(paragraph))

def check_password(password):
    rules = [
        ("Length >= 10", len(password) >= 10),
        ("Mixed uppercase and lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a special symbol", any(not c.isalnum() and not c.isspace() for c in password)),
        ("No spaces", not any(c.isspace() for c in password))
    ]
    print("\\n========== PASSWORD AUDIT ==========")
    score = 0
    for label, passed in rules:
        print(f"{label}: {'PASSED' if passed else 'FAILED'}")
        score += int(passed)
    print(f"Password strength: {score}/5")
    print("Result:", "Strong" if score == 5 else "Medium" if score >= 3 else "Weak")

def main():
    print("TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    if not paragraph.strip():
        print("Paragraph cannot be empty.")
        return
    analyze_text(paragraph)
    check_password(password)

if __name__ == "__main__":
    main()
