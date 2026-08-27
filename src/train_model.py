"""
train_model.py — Download dataset, train a Spam/Ham classifier, evaluate it,
and save the trained sklearn Pipeline to disk.

Run from the project root:
    python src/train_model.py

The script uses the UCI SMS Spam Collection dataset, which is downloaded
automatically the first time it is run. No manual download is required.
"""

import os
import sys
import urllib.request
import zipfile
import pathlib
import pickle
import warnings

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # headless backend — no GUI required
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix,
)

warnings.filterwarnings("ignore")

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ROOT        = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR    = ROOT / "data"
MODELS_DIR  = ROOT / "models"
DATA_FILE   = DATA_DIR / "dataset.csv"
MODEL_FILE  = MODELS_DIR / "spam_model.pkl"

DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)

# Add src/ to path so preprocessing can be imported when run as a script
sys.path.insert(0, str(ROOT / "src"))
from preprocessing import clean_series

# ---------------------------------------------------------------------------
# Dataset acquisition
# ---------------------------------------------------------------------------

DATASET_URL = (
    "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
)

def download_dataset():
    """Download the SMS Spam Collection if not already present."""
    if DATA_FILE.exists():
        print(f"[INFO] Dataset already exists at {DATA_FILE}")
        return

    zip_path = DATA_DIR / "sms_spam.zip"
    print("[INFO] Downloading SMS Spam Collection dataset …")
    urllib.request.urlretrieve(DATASET_URL, zip_path)

    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(DATA_DIR)

    # The archive contains 'SMSSpamCollection' (tab-separated, no header)
    raw_file = DATA_DIR / "SMSSpamCollection"
    if not raw_file.exists():
        raise FileNotFoundError(
            "Expected 'SMSSpamCollection' inside the ZIP — "
            "please download it manually from "
            "https://archive.ics.uci.edu/dataset/228/sms+spam+collection "
            "and place it as data/SMSSpamCollection"
        )

    df = pd.read_csv(raw_file, sep="\t", header=None, names=["label", "text"])
    df.to_csv(DATA_FILE, index=False)
    zip_path.unlink(missing_ok=True)
    print(f"[INFO] Dataset saved to {DATA_FILE}  ({len(df)} rows)")


# ---------------------------------------------------------------------------
# Load & inspect
# ---------------------------------------------------------------------------

def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE)

    # Normalise column names (handle both raw & converted files)
    df.columns = [c.strip().lower() for c in df.columns]
    if "label" not in df.columns or "text" not in df.columns:
        # Fall-back: assume first col is label, second is text
        df.columns = ["label", "text"] + list(df.columns[2:])

    df = df[["label", "text"]].copy()
    df.dropna(subset=["text"], inplace=True)
    df["label"] = df["label"].str.strip().str.lower()

    print("\n[INFO] Dataset loaded")
    print(f"  Total samples : {len(df)}")
    print(f"  Label distribution:\n{df['label'].value_counts().to_string()}")
    return df


# ---------------------------------------------------------------------------
# Preprocessing
# ---------------------------------------------------------------------------

def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["clean_text"] = clean_series(df["text"])
    return df


# ---------------------------------------------------------------------------
# Training
# ---------------------------------------------------------------------------

def train(df: pd.DataFrame):
    X = df["clean_text"]
    y = df["label"]          # 'ham' or 'spam'

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"\n[INFO] Train: {len(X_train)}  |  Test: {len(X_test)}")

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            sublinear_tf=True,
            max_features=20_000,
            ngram_range=(1, 2),
            min_df=2,
        )),
        ("clf", LogisticRegression(
            C=1.0,
            max_iter=1_000,
            solver="lbfgs",
            class_weight="balanced",
        )),
    ])

    print("[INFO] Training Logistic Regression …")
    pipeline.fit(X_train, y_train)

    return pipeline, X_test, y_test


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------

def evaluate(pipeline, X_test, y_test):
    y_pred = pipeline.predict(X_test)

    acc  = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, pos_label="spam")
    rec  = recall_score(y_test, y_pred, pos_label="spam")
    f1   = f1_score(y_test, y_pred, pos_label="spam")

    print("\n" + "="*50)
    print("  MODEL EVALUATION RESULTS")
    print("="*50)
    print(f"  Accuracy  : {acc:.4f}  ({acc*100:.2f}%)")
    print(f"  Precision : {prec:.4f}")
    print(f"  Recall    : {rec:.4f}")
    print(f"  F1-Score  : {f1:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["ham", "spam"]))

    # Confusion matrix plot
    cm = confusion_matrix(y_test, y_pred, labels=["ham", "spam"])
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues",
        xticklabels=["ham", "spam"],
        yticklabels=["ham", "spam"],
        ax=ax,
    )
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title("Confusion Matrix")
    plt.tight_layout()
    cm_path = MODELS_DIR / "confusion_matrix.png"
    fig.savefig(cm_path, dpi=120)
    plt.close(fig)
    print(f"\n[INFO] Confusion matrix saved: {cm_path}")

    return {"accuracy": acc, "precision": prec, "recall": rec, "f1": f1}


# ---------------------------------------------------------------------------
# Save
# ---------------------------------------------------------------------------

def save_model(pipeline):
    with open(MODEL_FILE, "wb") as f:
        pickle.dump(pipeline, f)
    print(f"[INFO] Model saved: {MODEL_FILE}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    download_dataset()
    df = load_data()
    df = preprocess(df)
    pipeline, X_test, y_test = train(df)
    evaluate(pipeline, X_test, y_test)
    save_model(pipeline)
    print("\n[DONE] Training complete. Run: streamlit run app.py")
