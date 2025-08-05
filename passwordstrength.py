import re

def password_strength(password):
    score = 0
    # Criteria flags
    length_criteria = len(password) >= 8
    lower_criteria = re.search(r"[a-z]", password) is not None
    upper_criteria = re.search(r"[A-Z]", password) is not None
    digit_criteria = re.search(r"\d", password) is not None
    special_criteria = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    # Scoring
    score += length_criteria
    score += lower_criteria
    score += upper_criteria
    score += digit_criteria
    score += special_criteria

    # Strength level
    levels = {
        5: "Very Strong",
        4: "Strong",
        3: "Medium",
        2: "Weak",
        1: "Very Weak",
        0: "Very Weak"
    }
    print("Assessment Criteria:")
    print(f"Length >= 8: {length_criteria}")
    print(f"Has lowercase: {lower_criteria}")
    print(f"Has uppercase: {upper_criteria}")
    print(f"Has digit: {digit_criteria}")
    print(f"Has special char: {special_criteria}")

    return levels[score]

# Example usage
password = input("Enter your password: ")
strength = password_strength(password)
print(f"Password strength: {strength}")
