# PhishShield 🛡️

A web app that detects phishing/scam messages (SMS, email, WhatsApp) commonly
targeting Indian users — fake KYC alerts, lottery scams, fake job offers,
courier/customs scams, and more.

## Why

Scam messages exploiting urgency, fake bank alerts, and prize claims have
surged in India. Most people have no quick way to sanity-check a suspicious
message before reacting to it. PhishShield gives an instant risk score and
explains *why* a message looks suspicious.

## How it works

1. Paste any SMS/email text into the form
2. A TF-IDF + Naive Bayes classifier, trained on labeled phishing and
   legitimate message examples, scores the message
3. The app also highlights specific red-flag phrases (e.g. "urgent",
   "verify now", "processing fee") and any links found in the message

## Tech stack

- Python, Flask
- scikit-learn (TF-IDF vectorizer + Multinomial Naive Bayes)
- HTML/CSS (no frontend framework needed)

## Setup

```bash
pip install -r requirements.txt
python train_model.py   # trains and saves model.joblib + vectorizer.joblib
python app.py            # runs the Flask app on http://localhost:5000
```

## Project structure

```
phish-shield/
├── app.py              # Flask app and scoring logic
├── train_model.py       # trains the classifier
├── dataset.py            # labeled training examples + keyword lexicon
├── model.joblib          # trained model (generated)
├── vectorizer.joblib      # trained TF-IDF vectorizer (generated)
├── templates/index.html   # web UI
├── static/style.css        # styling
└── requirements.txt
```

## Notes

This is an educational awareness tool, not a substitute for official
bank/government verification. The training dataset is a small curated
set of common scam patterns — a production version would use a much
larger labeled dataset (e.g. public SMS spam corpora) for better recall.

## Possible next steps

- Expand the training dataset with a public phishing/SMS spam corpus
- Add a URL reputation check (via a safe-browsing API)
- Deploy on Render/Railway with a persistent model
- Add a browser extension front-end
