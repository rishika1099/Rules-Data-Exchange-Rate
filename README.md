# Rules to Data Exchange Rate

**How many labelled examples is a hand-written rule worth? The answer changes sign at 160
examples.**

Every applied NLP project faces the same fork: write more rules, or label more data. The
argument is usually had in the abstract. It has a number, and the number is measurable: hold
accuracy fixed and ask how much labelled data a set of rules lets you not collect.

```bash
pip install scikit-learn numpy
python3 run_exchange.py
open dashboard/index.html
```

About 70 seconds. First run downloads 20 Newsgroups and caches it.

## Keeping it honest

The obvious way to cheat is to pick keywords by looking at the labelled data you are comparing
against, which makes the rules a lossy encoding of that data and the exchange rate meaningless.

So rules are written once from a **300-document held-out seed split that no model in the
comparison ever trains on**, then frozen. Rules are keyword-to-class patterns
(`graphics`, `gif`, `postscript` → comp.graphics; `vitamin`, `doctor`, `cancer` → sci.med), the
kind of thing a domain expert writes in an afternoon. Headers, footers and quotes are stripped
from the text so the task is about content.

## What it found

| labelled examples | no rules | 8 rules | 20 rules | 40 rules | 80 rules |
|---|---|---|---|---|---|
| 20 | 26.0% | 38.3% | 42.4% | **44.7%** | 41.4% |
| 80 | 44.2% | 53.0% | 56.7% | **58.8%** | 58.3% |
| 160 | **68.4%** | 59.1% | 63.8% | 61.9% | 64.6% |
| 2000 | **86.3%** | 82.9% | 81.9% | 82.3% | 79.9% |

**With 20 examples, rules take accuracy from 26% to 45%.** With 2000, the same kind of rules
take 86.3% down to 79.9%.

**The curves cross at 160 examples, for every rule budget tested.** Adding more rules does not
move the crossing point. It only changes how much you gain before it and how much you pay after.

**The exchange rate changes sign:**

| accuracy target | examples needed with no rules | examples saved per rule |
|---|---|---|
| 55% | 109 | +1.1 to +2.2 |
| 65% | 145 | -0.5 to -25.9 |
| 80% | 510 | negative at every budget |

At a 55% target a rule substitutes for one or two labelled examples. At 80% every rule budget
has a negative rate: the systems with rules need *more* data to reach the same accuracy, and the
largest budget never reaches it at all within the data available.

## Why

A keyword feature is a strong, coarse prior. When the model has almost nothing to learn from, a
coarse prior is far better than nothing. Once there is enough data to learn a finer boundary, the
same feature is a shortcut the model keeps taking, and the words that best separate 300 seed
documents are not the words that best separate the full distribution.

## The answer

"Should we write rules or label data" has no single answer, and the two regimes give opposite
advice. Rules are a way to buy a working prototype cheaply. They are not a way to buy a good
system, and the moment they stop paying is early: **160 labelled examples**, which on this task
is about a morning's work.

## Caveats

Rules here are single keywords. Real expert rules are richer (regexes, negations,
co-occurrence), and a richer rule language would plausibly push the crossover later without
changing its existence.

The model is logistic regression on tf-idf. A model with stronger regularization might absorb
unhelpful rule features more gracefully, which would raise the post-crossover curves without
affecting the low-data regime where rules earn their keep.

Four topics with fairly distinct vocabulary is a friendly case for keyword rules. On a task
where classes share vocabulary, the low-data gain would be smaller.

## Layout

```
run_exchange.py       the sweep and the exchange-rate calculation
exch/rules.py         writing rules from the seed split, and applying them
results/exchange.json
dashboard/            self-contained dashboard, no CDN
```
