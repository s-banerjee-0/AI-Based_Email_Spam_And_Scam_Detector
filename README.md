# 🛡️ Email Spam & Scam Detector

An AI-based email classification system that detects **Spam** and highlights **Phishing/Scam indicators** using Machine Learning and rule-based pattern matching.

---

## 📌 Problem Statement

Email spam and phishing attacks are among the most prevalent cybersecurity threats, costing individuals and businesses billions of dollars annually. Manually identifying malicious emails is slow and unreliable. This project automates that process using a Machine Learning pipeline trained on thousands of real-world examples.

---

## 🎯 Objective

Build a complete, locally-runnable system that:
1. Classifies emails as **Ham (Safe)** or **Spam**
2. Highlights **suspicious phishing/scam indicators** via rule-based checks
3. Presents results through a clean **Streamlit web interface**

---

## ✨ Features

| Feature | Description |
|---|---|
| ML Classification | TF-IDF + Logistic Regression trained on 5,572 labelled messages |
| Scam Indicator Layer | 13 rule-based pattern checks for phishing language |
| Confidence Score | Probability score shown for each prediction |
| Streamlit UI | Clean, multi-page web interface |
| Sample Emails | 10 synthetic test examples across all categories |
| Model Evaluation | Accuracy, Precision, Recall, F1-Score, Confusion Matrix |

---

## 🧰 Technologies

| Component | Technology |
|---|---|
| Language | Python 3.x |
| Data handling | Pandas, NumPy |
| ML Framework | Scikit-learn |
| Feature Extraction | TF-IDF Vectorizer |
| Classifier | Logistic Regression |
| Text Preprocessing | Custom (regex-based, no NLTK required) |
| Web Interface | Streamlit |
| Visualisation | Matplotlib, Seaborn |

---

## 📦 Dataset

**Source:** [UCI Machine Learning Repository — SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

- **Size:** 5,572 SMS messages
- **Labels:** `ham` (legitimate) and `spam`
- **Automatic download:** `train_model.py` downloads and converts the dataset automatically on first run
- **Limitation:** The dataset contains SMS messages rather than full email bodies. The model generalises reasonably to short email texts.

---

## 🤖 Machine Learning Methodology

### Pipeline

```
Raw Text
  → Text Cleaning (lowercase, remove URLs/HTML/numbers/punctuation)
  → TF-IDF Vectorizer (max 20,000 features, bigrams, sublinear TF)
  → Logistic Regression (balanced class weights, L2 regularisation)
  → Prediction + Probability
```

### Why TF-IDF?
TF-IDF (Term Frequency–Inverse Document Frequency) converts text to numerical vectors by weighting words that are frequent in a document but rare across all documents. This makes it excellent for capturing spam-specific vocabulary.

### Why Logistic Regression?
- Fast to train and inference
- Probabilistic output (gives confidence scores)
- Interpretable
- Performs well on high-dimensional sparse text data
- No risk of overfitting that deeper models might introduce

### Rule-Based Scam Layer
A separate pattern-matching layer checks for 13 suspicious indicators:
- Urgency phrases ("act now", "limited time")
- Account/password/OTP requests
- Banking information requests
- Suspicious URLs
- Lottery and prize language
- Money transfer requests (Western Union, Bitcoin, wire transfer)
- Personal ID requests (SSN, passport number)

These are clearly labelled as rule-based and do **not** affect the ML prediction.

---

## 🏗️ System Architecture

```
email-spam-scam-detector/
│
├── data/
│   └── dataset.csv              # Downloaded automatically
│
├── models/
│   ├── spam_model.pkl           # Trained sklearn Pipeline
│   └── confusion_matrix.png    # Generated after training
│
├── src/
│   ├── preprocessing.py         # Text cleaning + indicator checks
│   ├── train_model.py           # Training script
│   └── predict.py               # Prediction API
│
├── app.py                       # Streamlit application
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Model Evaluation

> Results obtained after actual training run. Test split: 20% (1,115 samples), SMS Spam Collection dataset.

| Metric | Actual Result |
|---|---|
| Accuracy | **98.03%** |
| Precision (spam) | **92.05%** |
| Recall (spam) | **93.29%** |
| F1-Score (spam) | **92.67%** |

Ham class: Precision 99%, Recall 99%, F1 99% (966 test samples)
Spam class: Precision 92%, Recall 93%, F1 93% (149 test samples)

*Trained on 4,457 samples, tested on 1,115. These are real numbers from a verified training run.*

---

## 🖼️ Screenshots

> Add screenshots of the running app here after setup.

- `screenshots/home.png` — Home page
- `screenshots/detect_spam.png` — Spam detection result
- `screenshots/detect_safe.png` — Safe email result
- `screenshots/sample_emails.png` — Sample emails page

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.9 or higher
- pip

### Step 1 — Clone / download the project

```bash
git clone <your-repo-url>
cd email-spam-scam-detector
```

### Step 2 — Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Train the model

```bash
python src/train_model.py
```

This will:
1. Download the SMS Spam Collection dataset automatically
2. Clean and preprocess the data
3. Train the Logistic Regression model
4. Print evaluation metrics (accuracy, precision, recall, F1, confusion matrix)
5. Save `models/spam_model.pkl` and `models/confusion_matrix.png`

### Step 5 — Start the Streamlit app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 🧪 Example Predictions

| Email snippet | Expected | Notes |
|---|---|---|
| "Hi, are we still on for lunch Friday?" | ✅ Ham | Personal email |
| "70% OFF sale this weekend only!" | ⚠️ Spam | Promotional |
| "You've won $500,000 — send bank details" | 🚨 Spam + Phishing | Lottery scam |
| "Verify your account or it will be suspended" | 🚨 Spam + Phishing | Account phishing |
| "Please find the Q3 report attached" | ✅ Ham | Business email |

---

## ⚠️ Limitations

1. **SMS vs Email:** Trained on SMS data — may miss long-form email patterns.
2. **English only:** Does not handle other languages.
3. **No metadata:** Email headers, sender reputation, and reply-to addresses are not analysed.
4. **Rule-based false positives:** Some legitimate emails (e.g., security newsletters) may trigger indicator warnings.
5. **Evolving threats:** Spammers continuously evolve tactics; a static model will degrade over time without retraining.
6. **No deep semantic understanding:** The model relies on surface-level vocabulary patterns, not meaning.

---

## 🔮 Future Improvements

- Train on a dedicated email dataset (Enron, SpamAssassin)
- Add a three-class model if a labelled phishing dataset is used
- Integrate email header analysis
- Implement active learning for continuous model updates
- Add multi-language support
- Deploy as a browser extension or email plugin

---

## 🎓 Viva / Project Explanation

### Q1: What problem does this project solve?
It automatically classifies incoming emails as safe or spam, and identifies suspicious phishing patterns — reducing the risk of users falling for scams.

### Q2: Why is Machine Learning useful here?
Manually writing rules for every type of spam is impossible as spam evolves constantly. ML learns statistical patterns from thousands of examples and generalises to new, unseen messages.

### Q3: What is TF-IDF?
TF-IDF stands for Term Frequency–Inverse Document Frequency. It converts text to a numerical matrix where each word gets a score based on:
- **TF:** How often the word appears in this document
- **IDF:** How rare it is across all documents (rare = more informative)

This gives spam-specific words like "prize", "urgent", and "click" high scores in spam messages.

### Q4: Why Logistic Regression?
Logistic Regression is fast, interpretable, works well with high-dimensional sparse text data, and produces probability scores (confidence). For a binary text classification task, it's often as accurate as much more complex models.

### Q5: What is classification?
Classification is a supervised learning task where the model learns from labelled examples (ham/spam) and assigns one of those labels to new, unseen inputs.

### Q6: What are Precision, Recall, and F1-Score?
- **Precision:** Of all emails predicted as spam, what fraction was actually spam? (avoids false alarms)
- **Recall:** Of all actual spam emails, what fraction did the model catch? (avoids missing spam)
- **F1-Score:** The harmonic mean of precision and recall — balances both concerns.

### Q7: What is a Confusion Matrix?
A 2×2 table showing:
- **True Positives (TP):** Spam correctly identified
- **True Negatives (TN):** Ham correctly identified
- **False Positives (FP):** Ham wrongly flagged as spam
- **False Negatives (FN):** Spam that slipped through

### Q8: What is the difference between Spam and Scam/Phishing?
- **Spam:** Unsolicited bulk messages, usually promotional.
- **Phishing/Scam:** Fraudulent messages designed to steal personal information or money by impersonating trusted entities.

### Q9: What are the limitations?
- No model is 100% accurate
- Trained on SMS; full emails may behave differently
- Rule-based layer can false-positive on legitimate emails
- Does not analyse email headers or sender information
- Cannot understand new sophisticated social-engineering tactics

---

## 📄 Conclusion

This project demonstrates a complete, end-to-end Machine Learning pipeline for email classification — from raw dataset to a deployable web application. Using TF-IDF vectorization with Logistic Regression, the system achieves strong performance on the SMS Spam Collection benchmark. The addition of a transparent rule-based phishing indicator layer provides extra protection and explainability beyond what the ML model alone offers.

---

*Built as a college AI/ML demonstration project. Dataset credit: UCI Machine Learning Repository.*
