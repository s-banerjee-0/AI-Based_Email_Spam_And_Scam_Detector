"""
predict.py — Load the saved Pipeline and expose a simple prediction API.

Imported by app.py; can also be called from a REPL or another script.
"""

import pickle
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from preprocessing import clean_text, find_suspicious_indicators

MODEL_FILE = ROOT / "models" / "spam_model.pkl"

_pipeline = None   # module-level cache


def load_pipeline():
    """Load (and cache) the sklearn Pipeline from disk."""
    global _pipeline
    if _pipeline is None:
        if not MODEL_FILE.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_FILE}\n"
                "Please run  python src/train_model.py  first."
            )
        with open(MODEL_FILE, "rb") as f:
            _pipeline = pickle.load(f)
    return _pipeline


def predict(raw_text: str) -> dict:
    """
    Classify *raw_text* and return a result dictionary:

    {
        "label"      : "spam" | "ham",
        "confidence" : float  (0–100),
        "indicators" : list[str],   # rule-based phishing checks
    }
    """
    pipeline = load_pipeline()

    cleaned = clean_text(raw_text)
    proba   = pipeline.predict_proba([cleaned])[0]   # shape (n_classes,)

    # Pipeline classes are alphabetically sorted by sklearn: ['ham', 'spam']
    classes = pipeline.classes_.tolist()
    spam_idx = classes.index("spam")
    ham_idx  = classes.index("ham")

    spam_prob = proba[spam_idx]
    ham_prob  = proba[ham_idx]

    label      = "spam" if spam_prob >= ham_prob else "ham"
    confidence = max(spam_prob, ham_prob) * 100

    indicators = find_suspicious_indicators(raw_text)

    return {
        "label"      : label,
        "confidence" : round(confidence, 1),
        "spam_prob"  : round(spam_prob * 100, 1),
        "ham_prob"   : round(ham_prob * 100, 1),
        "indicators" : indicators,
    }


# ---------------------------------------------------------------------------
# Quick CLI test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import sys
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else (
        "Congratulations! You've won a £1,000 prize. "
        "Click here to claim now before it expires!"
    )
    result = predict(text)
    print(f"\nText      : {text[:80]}…")
    print(f"Label     : {result['label'].upper()}")
    print(f"Confidence: {result['confidence']}%")
    if result["indicators"]:
        print("Indicators:")
        for ind in result["indicators"]:
            print(f"  • {ind}")
