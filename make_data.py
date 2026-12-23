"""Made old.csv and new.csv. SIMULATED retrieval results: no search system was run. python make_data.py"""

import csv
import random

rng = random.Random(7)
rows = []
for i in range(1, 121):
    hard = rng.random()
    old = {"recall_at_5": int(hard < 0.80), "answer_correct": int(hard < 0.70)}
    drop = rng.random() < 0.16
    new = {"recall_at_5": 0 if drop else old["recall_at_5"], "answer_correct": 0 if drop else old["answer_correct"]}
    if not old["answer_correct"] and rng.random() < 0.10:
        new = {"recall_at_5": 1, "answer_correct": 1}
    rows.append((f"q{i:03d}", old, new))
for name, k in (("old.csv", 1), ("new.csv", 2)):
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "recall_at_5", "answer_correct"])
        w.writerows([r[0], *r[k].values()] for r in rows)
