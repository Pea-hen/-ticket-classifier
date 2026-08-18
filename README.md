# Support Ticket Auto-Classifier

Classifies support tickets into **Billing**, **Technical**, **HR**, or **General**
using TF-IDF features + Naive Bayes / Logistic Regression.

## Files
- `tickets_dataset.py` — 48 labeled sample tickets (12 per category)
- `ticket_classifier.py` — preprocessing, training, evaluation, and prediction logic
- `streamlit_app.py` — bonus: mini live demo GUI
- `REFLECTION.md` — bonus: reflection note

## Setup
```bash
pip install scikit-learn numpy streamlit
```

## Run it

**Train + evaluate + predict 5 sample tickets:**
```bash
python ticket_classifier.py
```

**Interactive CLI demo** (type your own ticket, get a live prediction):
```bash
python ticket_classifier.py --cli
```

**Streamlit GUI demo:**
```bash
streamlit run streamlit_app.py
```

## What it does
1. **Preprocessing** — lowercases text, strips punctuation/numbers/URLs, removes stopwords.
2. **Feature representation** — TF-IDF vectorization (unigrams) of the cleaned subject + body.
3. **Training** — trains both Naive Bayes and Logistic Regression, picks whichever scores higher on a held-out test split, then refits it on the full labeled set.
4. **Evaluation** — prints accuracy and a full precision/recall/F1 classification report.
5. **Live prediction** — classifies 5 new, hand-written unseen tickets.

### Bonus objectives implemented
- ✅ **Confidence score** — `predict_proba` returns a probability for the predicted category.
- ✅ **Human review threshold** — predictions under 60% confidence are flagged `NEEDS HUMAN REVIEW` instead of auto-assigned.
- ✅ **Priority tagging** — simple keyword rules (`urgent`, `down`, `not working`, `crash`, `error`, etc.) tag each ticket `Urgent` or `Normal`.
- ✅ **Mini live demo** — both a CLI (`--cli`) and a Streamlit web UI let you type a new ticket and classify it instantly.
- ✅ **Reflection note** — see `REFLECTION.md`.

### Edge-case handling
Tickets that don't clearly fit any category still get a prediction (the highest-probability class), but the confidence score will typically be low — which is exactly what triggers the "needs human review" flag. This is the intended fallback: rather than silently guessing, ambiguous tickets get routed to a person.
