"""
Support Ticket Auto-Classifier
================================
Categories: Billing, Technical, HR, General

Pipeline:
  raw text -> clean text -> TF-IDF vectorize -> classifier -> category
                                                             -> confidence %
                                                             -> priority tag

Run:
    python ticket_classifier.py            # trains, evaluates, demos 5 tickets
    python ticket_classifier.py --cli      # interactive CLI: type a ticket, get a live prediction
"""

import re
import sys
import string
import argparse

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

from tickets_dataset import TICKETS

# --------------------------------------------------------------------------
# CONFIG
# --------------------------------------------------------------------------
CONFIDENCE_THRESHOLD = 0.60          # below this -> "Needs Human Review"
RANDOM_STATE = 42

URGENT_KEYWORDS = [
    "down", "urgent", "not working", "asap", "immediately", "broken",
    "crash", "crashes", "crashing", "can't log in", "cannot log in",
    "locked", "emergency", "failing", "error", "critical",
]

# --------------------------------------------------------------------------
# 1. TEXT PREPROCESSING
# --------------------------------------------------------------------------
STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "i", "me", "my", "we", "our", "you", "your", "he", "she", "it", "they",
    "them", "this", "that", "these", "those", "to", "of", "in", "on", "for",
    "and", "or", "but", "with", "at", "by", "from", "up", "about", "into",
    "over", "after", "so", "than", "too", "very", "can", "could", "would",
    "should", "will", "just", "do", "does", "did", "has", "have", "had",
    "not", "no", "if", "then", "there", "here", "as", "please", "im",
}


def clean_text(text: str) -> str:
    """Lowercase, strip punctuation/numbers, remove stopwords."""
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)          # urls
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\d+", " ", text)                      # numbers
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    return " ".join(tokens)


def combine_subject_body(subject: str, body: str) -> str:
    # Weight the subject a bit more by repeating it — subjects are short
    # but high-signal for ticket routing.
    return f"{subject} {subject} {body}"


# --------------------------------------------------------------------------
# 2. BONUS: PRIORITY TAGGING (keyword rules)
# --------------------------------------------------------------------------
def tag_priority(raw_text: str) -> str:
    text_lower = raw_text.lower()
    for kw in URGENT_KEYWORDS:
        if kw in text_lower:
            return "Urgent"
    return "Normal"


# --------------------------------------------------------------------------
# 3. TRAINING
# --------------------------------------------------------------------------
def build_and_train():
    subjects_bodies = [combine_subject_body(s, b) for s, b, _ in TICKETS]
    labels = [c for _, _, c in TICKETS]
    cleaned = [clean_text(t) for t in subjects_bodies]

    X_train_text, X_test_text, y_train, y_test = train_test_split(
        cleaned, labels, test_size=0.25, random_state=RANDOM_STATE, stratify=labels
    )

    vectorizer = TfidfVectorizer(ngram_range=(1, 1), min_df=1, sublinear_tf=True)
    X_train = vectorizer.fit_transform(X_train_text)
    X_test = vectorizer.transform(X_test_text)

    models = {
        "Naive Bayes": MultinomialNB(),
        "Logistic Regression": LogisticRegression(max_iter=1000),
    }

    print("=" * 60)
    print("TRAINING & EVALUATION")
    print("=" * 60)

    best_model, best_name, best_acc = None, None, -1
    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        print(f"\n--- {name} ---")
        print(f"Accuracy: {acc:.2%}")
        print(classification_report(y_test, preds, zero_division=0))

        if acc > best_acc:
            best_model, best_name, best_acc = model, name, acc

    print(f"\n>> Selected model for live predictions: {best_name} (accuracy {best_acc:.2%})\n")

    # Refit the winning model on ALL labeled data so the live demo
    # benefits from the full dataset, not just the training split.
    X_all = vectorizer.fit_transform(cleaned)
    best_model.fit(X_all, labels)

    return vectorizer, best_model, best_name


# --------------------------------------------------------------------------
# 4. PREDICTION (single ticket, with confidence + review flag + priority)
# --------------------------------------------------------------------------
def predict_ticket(subject: str, body: str, vectorizer, model):
    raw = f"{subject} {body}"
    combined = combine_subject_body(subject, body)
    cleaned = clean_text(combined)
    vec = vectorizer.transform([cleaned])

    probs = model.predict_proba(vec)[0]
    classes = model.classes_
    best_idx = int(np.argmax(probs))
    category = classes[best_idx]
    confidence = probs[best_idx]

    needs_review = confidence < CONFIDENCE_THRESHOLD
    priority = tag_priority(raw)

    return {
        "category": category,
        "confidence": confidence,
        "needs_review": needs_review,
        "priority": priority,
        "all_probs": dict(zip(classes, probs)),
    }


def format_prediction(subject: str, result: dict) -> str:
    review_flag = " ⚠️ NEEDS HUMAN REVIEW" if result["needs_review"] else ""
    priority_flag = " 🔴 URGENT" if result["priority"] == "Urgent" else ""
    return (
        f"Subject: {subject}\n"
        f"  -> Category   : {result['category']}\n"
        f"  -> Confidence : {result['confidence']:.1%}{review_flag}\n"
        f"  -> Priority   : {result['priority']}{priority_flag}"
    )


# --------------------------------------------------------------------------
# 5. DEMO: 5 unseen sample tickets written by hand
# --------------------------------------------------------------------------
SAMPLE_NEW_TICKETS = [
    ("Can't access my account", "My login keeps failing with an error and the site seems to be down right now, this is urgent."),
    ("Question about my invoice total", "The total on my latest invoice looks higher than expected, can someone check the charges?"),
    ("Requesting maternity leave info", "I'm expecting and would like to understand our maternity leave policy and how to file for it."),
    ("Do you offer student discounts", "Just curious if there's a student or education discount available for your annual plan."),
    ("Ticket that doesn't clearly fit", "Hi there, just saying hello and wanted to know a bit more about your company culture."),
]


def run_batch_demo(vectorizer, model):
    print("=" * 60)
    print("LIVE PREDICTIONS ON 5 NEW, UNSEEN SAMPLE TICKETS")
    print("=" * 60)
    for subject, body in SAMPLE_NEW_TICKETS:
        result = predict_ticket(subject, body, vectorizer, model)
        print()
        print(format_prediction(subject, result))
    print()


# --------------------------------------------------------------------------
# 6. BONUS: MINI LIVE DEMO (CLI)
# --------------------------------------------------------------------------
def run_cli_demo(vectorizer, model):
    print("=" * 60)
    print("INTERACTIVE TICKET CLASSIFIER (type 'quit' to exit)")
    print("=" * 60)
    while True:
        subject = input("\nTicket subject: ").strip()
        if subject.lower() in ("quit", "exit"):
            break
        body = input("Ticket body: ").strip()
        if body.lower() in ("quit", "exit"):
            break
        result = predict_ticket(subject, body, vectorizer, model)
        print()
        print(format_prediction(subject, result))
        probs_str = ", ".join(f"{k}: {v:.1%}" for k, v in sorted(
            result["all_probs"].items(), key=lambda x: -x[1]))
        print(f"  -> All scores : {probs_str}")


# --------------------------------------------------------------------------
# MAIN
# --------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Support ticket auto-classifier")
    parser.add_argument("--cli", action="store_true", help="Launch interactive CLI demo")
    args = parser.parse_args()

    vectorizer, model, model_name = build_and_train()
    run_batch_demo(vectorizer, model)

    if args.cli:
        run_cli_demo(vectorizer, model)


if __name__ == "__main__":
    main()
