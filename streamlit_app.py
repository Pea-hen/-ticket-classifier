"""
Mini live demo (Streamlit) — bonus objective.

Run with:
    streamlit run streamlit_app.py

Type a ticket subject + body and get an instant category, confidence
score, human-review flag, and urgent/normal priority tag.
"""

import streamlit as st
from ticket_classifier import build_and_train, predict_ticket, CONFIDENCE_THRESHOLD

st.set_page_config(page_title="Ticket Classifier", page_icon="🎫")

st.title("🎫 Support Ticket Auto-Classifier")
st.caption("Billing · Technical · HR · General — TF-IDF + Naive Bayes / Logistic Regression")


@st.cache_resource
def load_model():
    return build_and_train()


vectorizer, model, model_name = load_model()
st.sidebar.write(f"**Active model:** {model_name}")
st.sidebar.write(f"**Review threshold:** {CONFIDENCE_THRESHOLD:.0%}")

subject = st.text_input("Ticket subject", placeholder="e.g. Can't log into my account")
body = st.text_area("Ticket body", placeholder="Describe the issue...", height=120)

if st.button("Classify ticket", type="primary") and (subject or body):
    result = predict_ticket(subject, body, vectorizer, model)

    col1, col2, col3 = st.columns(3)
    col1.metric("Category", result["category"])
    col2.metric("Confidence", f"{result['confidence']:.1%}")
    col3.metric("Priority", result["priority"])

    if result["needs_review"]:
        st.warning("⚠️ Confidence below threshold — routed to **manual review queue**.")
    else:
        st.success("✅ Confidence above threshold — auto-assigned.")

    with st.expander("See full probability breakdown"):
        for cat, prob in sorted(result["all_probs"].items(), key=lambda x: -x[1]):
            st.write(f"{cat}: {prob:.1%}")
            st.progress(float(prob))
