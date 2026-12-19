# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor


def char_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, special, spaces


def mask_token(token):
    """Mask emails (a***@domain) and 10-digit phone numbers (******1234) using slicing."""
    if "@" in token and "." in token:
        local, domain = token.split("@", 1)
        return local[:2] + "*" * max(len(local) - 2, 1) + "@" + domain
    clean = token.strip(".,;:!?")
    if clean.isdigit() and len(clean) == 10:
        return "*" * 6 + clean[-4:]
    return token


def password_score(pw):
    rules = [
        ("Length >= 10", len(pw) >= 10),
        ("Has uppercase AND lowercase", any(c.isupper() for c in pw) and any(c.islower() for c in pw)),
        ("Has a digit", any(c.isdigit() for c in pw)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pw)),
        ("No spaces", " " not in pw),
    ]
    score = sum(1 for _, ok in rules if ok)
    return rules, score


def main():
    paragraph = input("Enter a paragraph: ").strip()
    password = input("Enter a candidate password: ")

    words = paragraph.split()
    clean_words = [w.strip(".,;:!?\"'()").lower() for w in words]
    sentences = sum(paragraph.count(p) for p in ".!?")
    up, low, dig, sym, sp = char_breakdown(paragraph)

    print("\n========== TEXT FORENSICS REPORT ==========")
    print(f"Word count      : {len(words)}")
    print(f"Sentence count  : {sentences}")
    print(f"Uppercase       : {up}")
    print(f"Lowercase       : {low}")
    print(f"Digits          : {dig}")
    print(f"Special symbols : {sym}")
    print(f"Spaces          : {sp}")

    palins = sorted({w for w in clean_words if len(w) > 1 and w == w[::-1]})
    print(f"Palindrome words: {palins if palins else 'none'}")
    print("Reversed words  :", " ".join(w[::-1] for w in words))
    print("Masked preview  :", " ".join(mask_token(w) for w in words))

    print("\n========== PASSWORD AUDIT ==========")
    rules, score = password_score(password)
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
