"""Hand-written rules, and the discipline of not letting them peek at the training data.

A rule is a keyword and the class it argues for, the kind of thing a domain expert writes in an
afternoon. The honesty problem is obvious: if the keywords are chosen by looking at the labelled
data being compared against, the rules are just a lossy encoding of that data and the exchange
rate is meaningless.

So the rules here are written once, from a small held-out seed split that no model in the
comparison ever trains on, and are then frozen. That is the closest analogue to expert knowledge
that a reproducible script can offer, and it is stated plainly rather than hidden.
"""
from __future__ import annotations

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer


def write_rules(seed_texts, seed_labels, n_classes, per_class, min_df=3):
    """Derive keyword rules from the seed split only.

    Scores each word by how sharply it points at one class, and keeps the sharpest few per
    class. This is a stand-in for an expert listing the words they associate with each topic.
    """
    vec = CountVectorizer(min_df=min_df, stop_words="english", max_features=6000)
    X = vec.fit_transform(seed_texts).toarray()
    vocab = np.array(vec.get_feature_names_out())
    counts = np.vstack([X[seed_labels == c].sum(0) for c in range(n_classes)]) + 1.0
    share = counts / counts.sum(0, keepdims=True)
    freq = counts.sum(0)
    rules = []
    for c in range(n_classes):
        # sharp, and common enough to fire: precision weighted by log frequency
        strength = share[c] * np.log1p(freq)
        for i in np.argsort(-strength)[:per_class]:
            rules.append({"word": str(vocab[i]), "cls": int(c),
                          "share": round(float(share[c][i]), 3)})
    return rules


def rule_features(texts, rules):
    """One column per rule: does the keyword appear in this document."""
    if not rules:
        return np.zeros((len(texts), 0))
    lowered = [t.lower() for t in texts]
    return np.array([[1.0 if r["word"] in t else 0.0 for r in rules] for t in lowered])


def rules_only_predict(texts, rules, n_classes):
    """What the rules alone would predict, by voting. No learning at all."""
    F = rule_features(texts, rules)
    votes = np.zeros((len(texts), n_classes))
    for j, r in enumerate(rules):
        votes[:, r["cls"]] += F[:, j]
    # documents that fire no rule fall back to a fixed class, as a real rule system would
    return np.where(votes.sum(1) > 0, votes.argmax(1), 0)
