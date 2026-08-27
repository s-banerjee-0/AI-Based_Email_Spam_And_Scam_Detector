"""
app.py — Streamlit web application for Email Spam & Scam Detection.

Run:
    streamlit run app.py
"""

import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import streamlit as st
from predict import predict, load_pipeline, MODEL_FILE

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Email Spam & Scam Detector",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS — minimal, professional
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1f2328;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #57606a;
        margin-top: 0;
    }
    .result-box {
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        margin: 1rem 0;
    }
    .safe-box   { background: #f0fdf4; border-left: 5px solid #22c55e; }
    .spam-box   { background: #fff7ed; border-left: 5px solid #f97316; }
    .scam-box   { background: #fef2f2; border-left: 5px solid #ef4444; }
    .info-box   { background: #f0f9ff; border-left: 5px solid #3b82f6; }
    .indicator  { color: #b91c1c; font-size: 0.92rem; }
    .section-title { font-size: 1.05rem; font-weight: 600; margin-bottom: 0.4rem; }
    hr.light { border: none; border-top: 1px solid #e5e7eb; margin: 1.2rem 0; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sidebar — navigation
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🛡️ Email Security")
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🔍 Detect Email", "📋 Sample Emails", "ℹ️ Model Info"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(
        "<small style='color:#57606a'>AI-based spam & scam detection "
        "using TF-IDF + Logistic Regression.</small>",
        unsafe_allow_html=True,
    )


# ===========================================================================
# PAGE: Home
# ===========================================================================
if page == "🏠 Home":
    st.markdown('<p class="main-header">🛡️ Email Spam & Scam Detector</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-powered classification of emails as Safe, Spam, or Phishing.</p>', unsafe_allow_html=True)

    st.markdown('<hr class="light">', unsafe_allow_html=True)

    st.markdown("### 📌 Problem Statement")
    st.markdown(
        "Email spam and phishing attacks are among the most common cyber threats. "
        "Manually reviewing suspicious emails is time-consuming and error-prone. "
        "This system uses Machine Learning to automatically classify emails and "
        "highlight suspicious patterns."
    )

    st.markdown("### ⚙️ How It Works")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("**1. Input**\n\nPaste an email into the text box.")
    with col2:
        st.markdown("**2. Preprocess**\n\nText is cleaned and normalized.")
    with col3:
        st.markdown("**3. ML Model**\n\nTF-IDF + Logistic Regression classifies it.")
    with col4:
        st.markdown("**4. Result**\n\nPrediction, confidence & indicators shown.")

    st.markdown("### 🧰 Technologies Used")
    tech_cols = st.columns(3)
    tech_cols[0].markdown("- Python 3.x\n- Scikit-learn\n- Pandas / NumPy")
    tech_cols[1].markdown("- TF-IDF Vectorizer\n- Logistic Regression\n- NLTK-free preprocessing")
    tech_cols[2].markdown("- Streamlit\n- Matplotlib / Seaborn\n- SMS Spam Collection dataset")

    st.markdown("### 🔑 Classification Labels")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.success("✅ **HAM (Safe)**\nLegitimate, non-spam email.")
    with c2:
        st.warning("⚠️ **SPAM**\nUnsolicited promotional or bulk message.")
    with c3:
        st.error("🚨 **Scam / Phishing indicators**\nRule-based warning layer (see Detect page).")


# ===========================================================================
# PAGE: Detect Email
# ===========================================================================
elif page == "🔍 Detect Email":
    st.markdown("## 🔍 Detect Email")
    st.markdown("Paste or type an email message below and click **Detect**.")

    # Check model is available
    model_ready = MODEL_FILE.exists()
    if not model_ready:
        st.error(
            "⚠️ **Model not found.**  "
            "Please run `python src/train_model.py` from the project root first, "
            "then refresh this page."
        )
        st.stop()

    # Input
    email_text = st.text_area(
        "Email content",
        placeholder="Paste your email here…",
        height=220,
        label_visibility="collapsed",
    )

    col_btn, col_clear = st.columns([1, 5])
    detect_clicked = col_btn.button("🔍 Detect Email", type="primary", use_container_width=True)
    if col_clear.button("🗑️ Clear", use_container_width=False):
        st.rerun()

    if detect_clicked:
        if not email_text.strip():
            st.warning("Please enter some email text before clicking Detect.")
        else:
            with st.spinner("Analysing email…"):
                result = predict(email_text)

            label      = result["label"]
            confidence = result["confidence"]
            indicators = result["indicators"]

            # ---------------------------------------------------------------
            # Determine final display category
            # ---------------------------------------------------------------
            # The ML model gives ham/spam.  If it's spam AND phishing
            # indicators exist, we elevate the warning to "Scam/Phishing".
            if label == "spam" and indicators:
                display_label = "SCAM / PHISHING"
                box_class     = "scam-box"
                icon          = "🚨"
            elif label == "spam":
                display_label = "SPAM"
                box_class     = "spam-box"
                icon           = "⚠️"
            else:
                display_label = "HAM (SAFE)"
                box_class     = "safe-box"
                icon           = "✅"

            # ---------------------------------------------------------------
            # Result card
            # ---------------------------------------------------------------
            st.markdown("---")
            st.markdown('<p class="section-title">Detection Result</p>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="result-box {box_class}">'
                f'<span style="font-size:1.6rem">{icon}</span>&nbsp;'
                f'<strong style="font-size:1.3rem">{display_label}</strong><br>'
                f'<span style="color:#57606a;font-size:0.93rem">'
                f'ML model prediction: <b>{label.upper()}</b>'
                f'</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

            # ---------------------------------------------------------------
            # Confidence
            # ---------------------------------------------------------------
            st.markdown('<p class="section-title">Confidence Score</p>', unsafe_allow_html=True)
            st.metric(label="Confidence", value=f"{confidence}%")
            st.progress(int(confidence))

            prob_col1, prob_col2 = st.columns(2)
            prob_col1.metric("Ham probability",  f"{result['ham_prob']}%")
            prob_col2.metric("Spam probability", f"{result['spam_prob']}%")

            # ---------------------------------------------------------------
            # Rule-based indicators
            # ---------------------------------------------------------------
            st.markdown("---")
            st.markdown('<p class="section-title">🔎 Suspicious Indicators (Rule-Based)</p>', unsafe_allow_html=True)
            if indicators:
                st.markdown(
                    '<div class="result-box scam-box">'
                    '<small><em>These are rule-based pattern matches, '
                    'not proof of malicious intent.</em></small><br><br>'
                    + "".join(f'<span class="indicator">⚠️ {i}</span><br>' for i in indicators)
                    + '</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    '<div class="result-box safe-box">'
                    '✅ No suspicious pattern indicators detected.'
                    '</div>',
                    unsafe_allow_html=True,
                )

            # ---------------------------------------------------------------
            # Explanation
            # ---------------------------------------------------------------
            st.markdown("---")
            st.markdown('<p class="section-title">💡 Explanation</p>', unsafe_allow_html=True)
            if label == "spam":
                st.markdown(
                    "The ML model classified this message as **spam** based on vocabulary "
                    "patterns learned from thousands of labelled emails. Common spam signals "
                    "include promotional language, prize claims, urgency phrases, and unusual "
                    "requests. The model does **not** read individual words to make a human "
                    "judgment — it uses statistical patterns in the text."
                )
            else:
                st.markdown(
                    "The ML model classified this message as **ham (safe)** because its "
                    "vocabulary patterns resemble legitimate email in the training data. "
                    "Always exercise caution — no automated classifier is perfect."
                )

            if indicators:
                st.info(
                    "**Note:** Even though the ML model may have classified this as ham, "
                    "rule-based indicators suggest the email contains suspicious language. "
                    "Treat it with caution."
                )


# ===========================================================================
# PAGE: Sample Emails
# ===========================================================================
elif page == "📋 Sample Emails":
    st.markdown("## 📋 Sample Emails for Testing")
    st.markdown(
        "The emails below are **synthetic examples created solely for testing**. "
        "They do not represent real communications."
    )

    SAMPLES = [
        {
            "category": "✅ Normal personal email",
            "label": "Ham",
            "text": (
                "Hi John, hope you're doing well! Just wanted to check if we're still "
                "on for lunch this Friday. Let me know what time works for you. Cheers, Sarah"
            ),
        },
        {
            "category": "✅ Genuine business email",
            "label": "Ham",
            "text": (
                "Dear Mr. Smith, please find attached the quarterly report for Q3 2024. "
                "The financials look positive. Let's schedule a meeting next week to discuss "
                "the numbers in detail. Best regards, Finance Team"
            ),
        },
        {
            "category": "✅ Job advertisement",
            "label": "Ham",
            "text": (
                "We are hiring a Software Engineer with 3+ years of Python experience. "
                "The role is remote-friendly and offers a competitive salary. "
                "Send your CV to careers@example.com by 30th August."
            ),
        },
        {
            "category": "⚠️ Promotional / marketing email",
            "label": "Spam (likely)",
            "text": (
                "SALE ALERT! Up to 70% OFF on all products this weekend only! "
                "Don't miss out — shop now at www.bigdeals.example.com. "
                "Unsubscribe at any time."
            ),
        },
        {
            "category": "⚠️ Marketing email",
            "label": "Spam (likely)",
            "text": (
                "You have been selected for our exclusive membership program. "
                "Get unlimited access to premium content for just $1 for the first month. "
                "Click here to activate your trial today!"
            ),
        },
        {
            "category": "🚨 Lottery scam",
            "label": "Spam + Phishing indicators",
            "text": (
                "CONGRATULATIONS! You have been selected as a winner of the International "
                "Lottery Program. You have won $500,000 USD. To claim your prize, send your "
                "full name, address, and bank account number to lottery@claimprize.example.com. "
                "Act now — offer expires in 48 hours!"
            ),
        },
        {
            "category": "🚨 Bank phishing email",
            "label": "Spam + Phishing indicators",
            "text": (
                "Dear Customer, your account has been temporarily suspended due to unusual "
                "activity. Please verify your account immediately by clicking the link below "
                "and entering your username and password. Failure to verify within 24 hours "
                "will result in permanent suspension. http://secure-bank-verify.example.com"
            ),
        },
        {
            "category": "🚨 Password-reset phishing",
            "label": "Spam + Phishing indicators",
            "text": (
                "We received a request to reset the password for your account. "
                "Click here to reset your password: http://reset-password.phishingexample.com "
                "If you did not request this, enter your OTP to secure your account. "
                "Your account will be suspended if no action is taken."
            ),
        },
        {
            "category": "🚨 Fake account suspension",
            "label": "Spam + Phishing indicators",
            "text": (
                "URGENT: Your account will be suspended within 12 hours. "
                "Our security team has detected suspicious activity. "
                "Verify your identity by providing your social security number and banking details "
                "to avoid permanent account closure. Respond immediately."
            ),
        },
        {
            "category": "🚨 Suspicious payment request",
            "label": "Spam + Phishing indicators",
            "text": (
                "Hello, I am a lawyer representing a late client who shares your surname. "
                "He left an estate of $3.2 million. I need your assistance to transfer this money. "
                "You will receive 30% as compensation. Please send money for transfer fees via "
                "Western Union to initiate the process. Reply urgently."
            ),
        },
    ]

    for i, sample in enumerate(SAMPLES):
        with st.expander(f"{sample['category']}  |  Expected: {sample['label']}"):
            st.code(sample["text"], language=None)
            if st.button(f"Run detection on sample {i+1}", key=f"sample_{i}"):
                result = predict(sample["text"])
                label  = result["label"]
                conf   = result["confidence"]
                inds   = result["indicators"]

                if label == "spam" and inds:
                    disp = "🚨 SCAM / PHISHING"
                elif label == "spam":
                    disp = "⚠️ SPAM"
                else:
                    disp = "✅ HAM (SAFE)"

                st.markdown(f"**Result:** {disp}  |  **Confidence:** {conf}%")
                if inds:
                    st.markdown("**Indicators:** " + ", ".join(inds))


# ===========================================================================
# PAGE: Model Info
# ===========================================================================
elif page == "ℹ️ Model Info":
    st.markdown("## ℹ️ Model Information")

    st.markdown("### Dataset")
    st.markdown(
        "- **Source:** [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)\n"
        "- **Size:** 5,572 SMS messages labelled `ham` or `spam`\n"
        "- **Classes:** Binary — Ham (legitimate) vs Spam\n"
        "- **Note:** This dataset contains SMS messages, not full emails. "
        "The model generalises reasonably to short email bodies."
    )

    st.markdown("### Machine Learning Pipeline")
    st.markdown(
        "1. **Text Cleaning** — lowercase, remove URLs, email addresses, HTML, numbers, punctuation\n"
        "2. **TF-IDF Vectorizer** — up to 20,000 features, bigrams, sublinear TF scaling\n"
        "3. **Logistic Regression** — balanced class weights, L2 regularisation\n"
        "4. **Sklearn Pipeline** — vectorizer and classifier packaged together for consistent inference"
    )

    st.markdown("### Scam / Phishing Layer")
    st.markdown(
        "In addition to the ML classifier, a **rule-based indicator layer** checks for "
        "patterns such as urgency phrases, requests for passwords or banking details, "
        "suspicious URLs, lottery language, and money-transfer requests. "
        "These rules are transparent and fully separate from the ML model."
    )

    st.markdown("### Evaluation Metrics")
    st.markdown(
        "The model is evaluated on a held-out 20% test split. Metrics reported: "
        "Accuracy, Precision, Recall, F1-Score, and Confusion Matrix. "
        "Actual scores are printed when `train_model.py` is run. "
        "A confusion matrix image is saved to `models/confusion_matrix.png`."
    )

    cm_path = ROOT / "models" / "confusion_matrix.png"
    if cm_path.exists():
        st.image(str(cm_path), caption="Confusion Matrix (test set)", width=380)
    else:
        st.info("Run `python src/train_model.py` to generate the confusion matrix image.")

    st.markdown("### Limitations")
    st.markdown(
        "- Trained on SMS data; may not capture full-length email nuances.\n"
        "- Does not understand context, sender reputation, or email headers.\n"
        "- Rule-based indicators can produce false positives on legitimate emails.\n"
        "- No model is 100% accurate — always apply human judgment.\n"
        "- The system processes English text only."
    )
