"""
Trains a TF-IDF + Multinomial Naive Bayes classifier to detect
phishing/scam messages vs legitimate messages.

Run this once to generate model.joblib and vectorizer.joblib,
which app.py loads at startup.
"""

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from dataset import DATA


def main():
    texts = [t for t, _ in DATA]
    labels = [label for _, label in DATA]

    X_train, X_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        min_df=1,
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    model = MultinomialNB(alpha=0.3)
    model.fit(X_train_vec, y_train)

    preds = model.predict(X_test_vec)
    print("Accuracy:", accuracy_score(y_test, preds))
    print(classification_report(y_test, preds, target_names=["Legit", "Phishing"]))

    # Retrain on full dataset for the deployed model
    X_full_vec = vectorizer.fit_transform(texts)
    model.fit(X_full_vec, labels)

    joblib.dump(model, "model.joblib")
    joblib.dump(vectorizer, "vectorizer.joblib")
    print("\nSaved model.joblib and vectorizer.joblib")


if __name__ == "__main__":
    main()
