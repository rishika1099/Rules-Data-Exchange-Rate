#!/usr/bin/env python3
"""How many labelled examples is a hand-written rule worth?

    python3 run_exchange.py

Every applied NLP project faces the same fork: write more rules, or label more data. The
argument is usually had in the abstract. It has a number, and the number is measurable: hold
accuracy fixed, and ask how much labelled data a given set of rules lets you not collect.

Real text (20 Newsgroups, four topics, headers and quotes stripped). Rules are keyword-to-class
patterns written once from a held-out seed split that nothing in the comparison trains on, then
frozen, so they are knowledge added to the system rather than a re-encoding of the training set.
"""
from __future__ import annotations

import json
import os
import statistics
import time

import numpy as np
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from exch.config import (CATEGORIES, DASHBOARD, DATA_SIZES, RESULTS, RULE_COUNTS, SEED_DOCS,
                         SEEDS, seed)
from exch.rules import rule_features, rules_only_predict, write_rules


def fit_and_score(train_texts, train_y, test_texts, test_y, rules):
    """A model over tf-idf plus one binary feature per rule."""
    vec = TfidfVectorizer(min_df=1, stop_words="english", max_features=20000, sublinear_tf=True)
    Xtr = vec.fit_transform(train_texts).toarray()
    Xte = vec.transform(test_texts).toarray()
    if rules:
        Xtr = np.hstack([Xtr, rule_features(train_texts, rules)])
        Xte = np.hstack([Xte, rule_features(test_texts, rules)])
    clf = LogisticRegression(max_iter=2000, C=1.0)
    clf.fit(Xtr, train_y)
    return float((clf.predict(Xte) == test_y).mean())


def examples_for(curve, target):
    """Interpolate how many examples a curve needs to reach the target accuracy."""
    prev = None
    for n, acc in curve:
        if acc >= target:
            if prev is None:
                return float(n)
            n0, a0 = prev
            if acc == a0:
                return float(n)
            frac = (target - a0) / (acc - a0)
            return float(np.exp(np.log(n0) + frac * (np.log(n) - np.log(n0))))
        prev = (n, acc)
    return None


def main() -> None:
    began = time.time()
    tr = fetch_20newsgroups(subset="train", categories=CATEGORIES,
                            remove=("headers", "footers", "quotes"))
    te = fetch_20newsgroups(subset="test", categories=CATEGORIES,
                            remove=("headers", "footers", "quotes"))
    n_classes = len(CATEGORIES)
    print(f"20 Newsgroups, {len(tr.data)} train / {len(te.data)} test, "
          f"{n_classes} topics\n", flush=True)

    rng = np.random.default_rng(seed("split"))
    order = rng.permutation(len(tr.data))
    seed_idx, pool_idx = order[:SEED_DOCS], order[SEED_DOCS:]
    seed_texts = [tr.data[i] for i in seed_idx]
    seed_y = tr.target[seed_idx]

    rule_sets = {}
    for per in RULE_COUNTS:
        rules = [] if per == 0 else write_rules(seed_texts, seed_y, n_classes, per)
        alone = None if not rules else float(
            (rules_only_predict(te.data, rules, n_classes) == te.target).mean())
        rule_sets[per] = {"rules": rules, "n": len(rules), "alone_accuracy": alone}
        if rules:
            print(f"  {per} rules per class ({len(rules)} total): rules alone score "
                  f"{alone:.3f}", flush=True)

    print("\n  accuracy by labelled examples and rule count:", flush=True)
    grid = []
    for per in RULE_COUNTS:
        rules = rule_sets[per]["rules"]
        curve = []
        for n in DATA_SIZES:
            accs = []
            for sd in SEEDS:
                r = np.random.default_rng(seed(f"sample/{per}/{n}/{sd}"))
                pick = r.choice(pool_idx, min(n, len(pool_idx)), replace=False)
                accs.append(fit_and_score([tr.data[i] for i in pick], tr.target[pick],
                                          te.data, te.target, rules))
            curve.append({"n": n, "accuracy": round(statistics.mean(accs), 4),
                          "sd": round(statistics.pstdev(accs), 4)})
        grid.append({"rules_per_class": per, "n_rules": len(rules),
                     "alone_accuracy": rule_sets[per]["alone_accuracy"],
                     "curve": curve})
        row = "  ".join(f"{c['n']}:{c['accuracy']:.3f}" for c in curve)
        print(f"    {per:>2} rules/class  {row}", flush=True)

    # The exchange rate: at each accuracy target, how much data do rules save?
    baseline = next(g for g in grid if g["rules_per_class"] == 0)
    base_curve = [(c["n"], c["accuracy"]) for c in baseline["curve"]]
    targets = [0.55, 0.65, 0.75, 0.80]
    exchange = []
    for target in targets:
        base_n = examples_for(base_curve, target)
        row = {"target": target, "baseline_examples": base_n, "per_rule": {}}
        for g in grid:
            if g["rules_per_class"] == 0:
                continue
            n = examples_for([(c["n"], c["accuracy"]) for c in g["curve"]], target)
            if n is None or base_n is None:
                row["per_rule"][g["n_rules"]] = None
                continue
            saved = base_n - n
            row["per_rule"][g["n_rules"]] = {
                "examples_needed": round(n, 1), "examples_saved": round(saved, 1),
                "per_rule_worth": round(saved / g["n_rules"], 2)}
        exchange.append(row)

    print("\n  exchange rate: labelled examples saved per rule, at each accuracy target",
          flush=True)
    for row in exchange:
        parts = []
        for k, v in row["per_rule"].items():
            parts.append(f"{k} rules: {v['per_rule_worth']:+.1f}" if v else f"{k} rules: n/a")
        base = f"{row['baseline_examples']:.0f}" if row["baseline_examples"] else "n/a"
        print(f"    {row['target']:.2f} (needs {base} examples alone)   " + "   ".join(parts),
              flush=True)

    # Where do rules stop helping, or start hurting?
    crossovers = []
    for g in grid:
        if g["rules_per_class"] == 0:
            continue
        for c, b in zip(g["curve"], baseline["curve"]):
            if c["accuracy"] <= b["accuracy"]:
                crossovers.append({"n_rules": g["n_rules"], "n_examples": c["n"],
                                   "with": c["accuracy"], "without": b["accuracy"]})
                break

    payload = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "runtime_seconds": round(time.time() - began, 1),
        "dataset": f"20 Newsgroups, {n_classes} topics, headers and quotes removed",
        "n_test": len(te.data), "seed_docs": SEED_DOCS, "seeds": SEEDS,
        "data_sizes": DATA_SIZES, "rule_counts": RULE_COUNTS,
        "example_rules": [r["word"] for r in rule_sets[max(RULE_COUNTS)]["rules"][:24]],
        "grid": grid, "exchange": exchange, "crossovers": crossovers,
    }
    os.makedirs(RESULTS, exist_ok=True)
    os.makedirs(DASHBOARD, exist_ok=True)
    json.dump(payload, open(os.path.join(RESULTS, "exchange.json"), "w"), indent=2)
    with open(os.path.join(DASHBOARD, "data.js"), "w") as handle:
        handle.write("window.EXCH = ")
        json.dump(payload, handle, indent=2)
        handle.write(";\n")
    print(f"\ndone in {time.time() - began:.1f}s -> results/exchange.json", flush=True)


if __name__ == "__main__":
    main()
