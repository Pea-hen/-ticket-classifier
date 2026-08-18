# Reflection

With more data, the biggest improvement would come from a larger, more
varied training set (hundreds of real tickets per category instead of
12) — the current confidence scores are honestly a bit low precisely
*because* the model has so few examples to generalize from, even
though it still picks the right category. More time would also go
toward smarter preprocessing (lemmatization, handling typos/slang)
and trying a stronger model like a fine-tuned transformer (e.g.
DistilBERT) once enough labeled data exists, since TF-IDF + Naive
Bayes struggles with tickets that mix vocabulary from multiple
categories (e.g. "billing issue with the app crashing").
