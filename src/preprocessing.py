"""
preprocessing.py — Text cleaning and normalization utilities.
All functions are stateless; they operate on a single string or a pandas Series.
"""

import re
import string


# ---------------------------------------------------------------------------
# Core text cleaning
# ---------------------------------------------------------------------------

def clean_text(text: str) -> str:
    """
    Normalize a raw email/message string:
    1. Lowercase
    2. Remove URLs
    3. Remove email addresses
    4. Remove HTML tags
    5. Remove numbers
    6. Remove punctuation
    7. Collapse whitespace
    """
    if not isinstance(text, str):
        text = str(text)

    # Lowercase
    text = text.lower()

    # Remove URLs (http/https/www)
    text = re.sub(r"http\S+|www\.\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Remove numbers
    text = re.sub(r"\d+", " ", text)

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Collapse whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def clean_series(series):
    """Apply clean_text to every row of a pandas Series."""
    return series.fillna("").apply(clean_text)


# ---------------------------------------------------------------------------
# Rule-based phishing / scam indicator checks
# ---------------------------------------------------------------------------

SUSPICIOUS_PATTERNS = [
    (r"urgent\s+action\s+required",   "Urgent action required"),
    (r"verify\s+your\s+account",       "Account verification request"),
    (r"click\s+here",                  "Click-here prompt"),
    (r"your\s+account\s+will\s+be\s+suspended", "Account suspension threat"),
    (r"password",                      "Password mentioned"),
    (r"\botp\b",                       "OTP / one-time-password mentioned"),
    (r"bank\s+account|banking\s+details|account\s+number",
                                       "Banking information requested"),
    (r"http\S+|www\.\S+",             "Suspicious URL present"),
    (r"(act\s+now|limited\s+time|expires?\s+soon|don'?t\s+delay|respond\s+immediately)",
                                       "Excessive urgency"),
    (r"(send\s+money|wire\s+transfer|western\s+union|moneygram|bitcoin|crypto)",
                                       "Money transfer request"),
    (r"(you\s+have\s+won|you\s+are\s+a\s+(winner|lucky)|lottery|prize\s+winner)",
                                       "Lottery / prize language"),
    (r"(free\s+gift|claim\s+your\s+prize|congratulations\s+you)",
                                       "Prize claim language"),
    (r"(social\s+security|ssn|national\s+id|passport\s+number)",
                                       "Personal ID information requested"),
]


def find_suspicious_indicators(text: str) -> list[str]:
    """
    Return a list of human-readable indicator descriptions found in *text*.
    Operates on the original (uncleaned) text so URLs and casing are preserved.
    """
    if not isinstance(text, str):
        return []

    text_lower = text.lower()
    found = []
    for pattern, description in SUSPICIOUS_PATTERNS:
        if re.search(pattern, text_lower):
            found.append(description)
    return found
