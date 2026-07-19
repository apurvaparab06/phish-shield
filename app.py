"""
PhishShield - a simple web app that scores a pasted SMS/email message
for phishing/scam likelihood and explains which red-flag phrases triggered it.
"""

import re
import joblib
from flask import Flask, render_template, request

from dataset import SUSPICIOUS_KEYWORDS

app = Flask(__name__)

model = joblib.load("model.joblib")
vectorizer = joblib.load("vectorizer.joblib")

URL_PATTERN = re.compile(r"https?://\S+|www\.\S+|bit\.ly/\S+", re.IGNORECASE)


def find_flagged_terms(text: str):
    lower = text.lower()
    flagged = [kw for kw in SUSPICIOUS_KEYWORDS if kw in lower]
    urls = URL_PATTERN.findall(text)
    return flagged, urls


def analyze(text: str):
    vec = vectorizer.transform([text])
    proba = model.predict_proba(vec)[0]
    phishing_prob = float(proba[1]) * 100
    flagged, urls = find_flagged_terms(text)

    if phishing_prob >= 70:
        verdict = "High Risk"
    elif phishing_prob >= 35:
        verdict = "Suspicious"
    else:
        verdict = "Likely Safe"

    return {
        "score": round(phishing_prob, 1),
        "verdict": verdict,
        "flagged_terms": flagged,
        "urls": urls,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    message_text = ""
    if request.method == "POST":
        message_text = request.form.get("message", "").strip()
        if message_text:
            result = analyze(message_text)
    return render_template("index.html", result=result, message_text=message_text)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
