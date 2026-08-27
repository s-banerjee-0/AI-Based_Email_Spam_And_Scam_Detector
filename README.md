# 🛡️ AI-Based Email Spam & Scam Detector

An AI-powered email classification system that detects **Spam** and highlights **Phishing/Scam indicators** using Machine Learning and rule-based pattern matching — with a clean Streamlit web interface.

---

## 📌 Problem Statement

Email spam and phishing attacks are among the most prevalent cybersecurity threats, costing individuals and businesses billions of dollars annually. Manually identifying malicious emails is slow and unreliable. This project automates that process using a Machine Learning pipeline trained on thousands of real-world labelled messages.

---

## 🎯 Objective

Build a complete, locally-runnable system that:

- Classifies emails as **Ham (Safe)** or **Spam**
- Highlights **suspicious phishing/scam indicators** via a transparent rule-based layer
- Presents results through a clean **Streamlit web interface** with confidence scores

---

## ✨ Features

| Feature | Description |
|---|---|
| ML Classification | TF-IDF + Logistic Regression trained on 5,572 labelled messages |
| Confidence Score | Probability score displayed for every prediction |
| Scam Indicator Layer | 13 rule-based checks for phishing/scam language patterns |
| Multi-page Streamlit UI | Home, Detect, Sample Emails, and Model Info pages |
| Sample Test Emails | 10 synthetic examples covering all categories |
| Model Evaluation | Accuracy, Precision, Recall, F1-Score, Confusion Matrix |
| Auto Dataset Download | Dataset downloaded and prepared automatically on first run |

---

## 🧰 Technologies

| Component | Technology |
|---|---|
| Language | Python 3.x |
| Data Handling | Pandas, NumPy |
| ML Framework | Scikit-learn |
| Feature Extraction | TF-IDF Vectorizer (bigrams, 20k features) |
| Classifier | Logistic Regression |
| Text Preprocessing | Custom regex-based (no NLTK required) |
| Web Interface | Streamlit |
| Visualisation | Matplotlib, Seaborn |

---

## 📦 Dataset

**Source:** [UCI Machine Learning Repository — SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

- **Size:** 5,572 messages labelled `ham` (legitimate) or `spam`
- **Download:** Handled automatically by `train_model.py` on first run
- **Note:** The dataset contains SMS messages. The model generalises well to short email bodies.

---

## 🤖 Machine Learning Pipeline

```
Raw Email Text
    ↓
Text Cleaning
(lowercase · remove URLs · remove HTML · remove numbers · remove punctuation)
    ↓
TF-IDF Vectorizer
(max 20,000 features · bigrams · sublinear TF scaling)
    ↓
Logistic Regression Classifier
(balanced class weights · L2 regularisation)
    ↓
Prediction + Confidence Score
    ↓
Rule-Based Phishing Indicator Check (separate layer)
    ↓
Final Result Displayed in Streamlit
```

The TF-IDF vectorizer and classifier are bundled together in a single **sklearn Pipeline**, ensuring consistent preprocessing between training and inference.

---

## 🔎 Scam / Phishing Indicator Layer

In addition to the ML classifier, a transparent **rule-based layer** checks for 13 suspicious patterns:

| Pattern | Example |
|---|---|
| Urgency phrases | "act now", "limited time", "expires soon" |
| Account threats | "your account will be suspended" |
| Credential requests | "verify your account", "enter your password" |
| OTP / banking requests | "send your OTP", "bank account number" |
| Suspicious URLs | any `http://` or `www.` link in the message |
| Lottery / prize language | "you have won", "claim your prize" |
| Money transfer requests | "Western Union", "wire transfer", "Bitcoin" |
| Personal ID requests | "social security number", "passport number" |

> These indicators are clearly labelled as rule-based and are **separate from the ML prediction**. They do not modify the model output — they are additional warnings only.

---

## 🏗️ Project Structure

```
email-spam-scam-detector/
│
├── data/
│   └── dataset.csv              ← downloaded & converted automatically
│
├── models/
│   ├── spam_model.pkl           ← trained sklearn Pipeline
│   └── confusion_matrix.png    ← generated after training
│
├── src/
│   ├── preprocessing.py         ← text cleaning + indicator checks
│   ├── train_model.py           ← training & evaluation script
│   └── predict.py               ← prediction API used by the app
│
├── app.py                       ← Streamlit web application
├── download_dataset.py          ← standalone dataset download helper
├── test_predict.py              ← quick CLI validation
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Model Evaluation

> Results from an actual verified training run. Test split: 20% (1,115 samples).

| Metric | Result |
|---|---|
| **Accuracy** | **98.03%** |
| **Precision (spam)** | **92.05%** |
| **Recall (spam)** | **93.29%** |
| **F1-Score (spam)** | **92.67%** |

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Ham | 99% | 99% | 99% | 966 |
| Spam | 92% | 93% | 93% | 149 |

Trained on **4,457 samples**, tested on **1,115 samples**.

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.9 or higher
- pip

### Step 1 — Clone the repository

```bash
git clone https://github.com/s-banerjee-0/AI-Based_Email_Spam_And_Scam_Detector.git
cd AI-Based_Email_Spam_And_Scam_Detector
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
4. Print evaluation metrics to the console
5. Save `models/spam_model.pkl` and `models/confusion_matrix.png`

### Step 5 — Start the app

```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501**

---

## 🧪 Example Predictions

| Email Snippet | Prediction | Indicators |
|---|---|---|
| "Hi, are we still on for lunch Friday?" | ✅ Ham | None |
| "Please find the Q3 report attached." | ✅ Ham | None |
| "70% OFF sale this weekend only! Shop now!" | ⚠️ Spam | None |
| "You've won $500,000 — send bank details now" | 🚨 Spam + Phishing | Lottery language, Banking request, Urgency |
| "Verify your account or it will be suspended" | 🚨 Spam + Phishing | Account threat, Verify account |
| "Click here to reset your password via OTP" | 🚨 Spam + Phishing | OTP mentioned, Click-here prompt |

---

## ⚠️ Limitations

- Trained on SMS data — may not capture long-form email nuances
- English language only
- Does not analyse email headers, sender reputation, or reply-to addresses
- Rule-based layer may produce false positives on legitimate security emails
- A static model will degrade over time as spam tactics evolve — periodic retraining is recommended

---

## 🔮 Future Improvements

- Train on a dedicated email dataset (Enron Spam, SpamAssassin)
- Add email header and metadata analysis
- Implement a three-class model with a labelled phishing dataset
- Add multi-language support
- Deploy as a browser extension or email client plugin
- Integrate active learning for continuous model improvement

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

*Dataset credit: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) — SMS Spam Collection by Tiago A. Almeida and José María Gómez Hidalgo.*
