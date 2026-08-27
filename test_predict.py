import sys
sys.path.insert(0, 'src')
from predict import predict

tests = [
    ("Hi John, are we still on for lunch Friday? Cheers, Sarah", "expect: ham"),
    ("URGENT: Your account will be suspended. Verify now or lose access.", "expect: spam+phishing"),
    ("Congratulations you have won 1000 prize click here to claim now limited time", "expect: spam"),
    ("Please find the Q3 report attached. Let us schedule a meeting next week.", "expect: ham"),
    ("Send your bank account number and OTP to verify your identity immediately.", "expect: spam+phishing"),
]

for text, note in tests:
    r = predict(text)
    indicators = ", ".join(r["indicators"]) if r["indicators"] else "none"
    print(f"[{r['label'].upper():4s}] {r['confidence']}%  | {note}")
    print(f"  indicators: {indicators}")
    print(f"  text: {text[:75]}")
    print()
