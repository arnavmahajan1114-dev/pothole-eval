"""All results in the README. Writes outputs/results.md, threshold_sweep.csv and pr_curve.png."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import LABEL_SETS, OUT, average_precision, load, metrics, wilson

out = []


def table(rows):
    cols = list(rows[0])
    out.append("| " + " | ".join(cols) + " |")
    out.append("|" + "---|" * len(cols))
    out.extend("| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows)
    out.append("")


def pct(x):
    return "n/a" if np.isnan(x) else f"{x:.1%}"


def summary(name, truth, score, t):
    m = metrics(truth, score, t)
    r, p = wilson(m["tp"], m["tp"] + m["fn"]), wilson(m["tp"], m["tp"] + m["fp"])
    return {"case": name, "n": m["n"], "TP": m["tp"], "FN": m["fn"], "FP": m["fp"], "TN": m["tn"],
            "recall (95% CI)": f"{pct(m['recall'])} ({r[0]:.0%}-{r[1]:.0%})" if m["tp"] + m["fn"] else "n/a",
            "precision (95% CI)": f"{pct(m['precision'])} ({p[0]:.0%}-{p[1]:.0%})" if m["tp"] + m["fp"] else "n/a",
            "accuracy": pct(m["accuracy"])}


df = load()
full = pd.read_csv(OUT / "eval_table.csv")

out.append("# Results\n\n## Headline, threshold 0.5\n")
rows = []
for name, col in LABEL_SETS.items():
    rows.append(summary(f"model, {name} labels", df[col], df.pothole_score, 0.5))
    rows.append(summary(f"always no_pothole, {name} labels", df[col], np.zeros(len(df)), 0.5))
table(rows)
for name, col in LABEL_SETS.items():
    out.append(f"Average precision ({name}): {average_precision(df[col], df.pothole_score):.3f}; "
               f"a random ranking would get about {(df[col] == 'pothole').mean():.3f}.\n")

out.append("## Reproducing the vendor's accuracy\n")
preds = pd.read_csv(OUT.parent / "data" / "predictions.csv")
raw = pd.read_csv(OUT.parent / "data" / "test_labels.csv", keep_default_na=False)
rows = []
for dups in ("kept", "removed"):
    j = raw.merge(preds if dups == "kept" else preds.drop_duplicates(), on="image_id")
    j = j[j.label.str.strip() != ""]
    low = j.label.str.strip().str.lower()
    for rule, y in (("only 'pothole', any case", low == "pothole"),
                    ("'pothole' and 'pot_hole'", low.isin(["pothole", "pot_hole"])),
                    ("exact string 'pothole'", j.label == "pothole")):
        hit = j.pothole_score >= 0.5
        rows.append({"duplicates": dups, "what counts as a pothole": rule, "n": len(j),
                     "accuracy": pct((y == hit).mean()), "all-no_pothole accuracy": pct(1 - y.mean())})
table(rows)

out.append("## Slices, threshold 0.5\n")
df = df.copy()
hour = pd.to_datetime(df.capture_time).dt.hour
df["time_of_day"] = np.where(hour >= 17, "17:00 and later", "before 17:00")
for col in ("annotator", "drone_id", "time_of_day", "image_shape"):
    for label_name, truth in LABEL_SETS.items():
        if col == "image_shape" and label_name == "audit":
            continue
        out.append(f"### By {col} ({label_name} labels)\n")
        table([summary(str(v), g[truth], g.pothole_score, 0.5) for v, g in df.groupby(col)])
out.append("### Drone against time of day (tiles)\n")
ct = pd.crosstab(df.drone_id, df.time_of_day)
table([{"drone": i, **r.to_dict()} for i, r in ct.iterrows()])
train = pd.read_csv(OUT.parent / "data" / "train_manifest.csv")
out.append(f"D3 share: training {(train.drone_id == 'D3').mean():.0%}, evaluation {(df.drone_id == 'D3').mean():.0%}.\n")

out.append("## Threshold sweep\n\nCost = false alarms + R x missed potholes (R is an assumption; ask the client).\n")
grid = np.round(np.arange(0.05, 0.96, 0.01), 2)
sweep = []
for name, col in LABEL_SETS.items():
    for t in grid:
        sweep.append({"labels": name, "threshold": t, **metrics(df[col], df.pothole_score, t)})
sweep = pd.DataFrame(sweep)
sweep.to_csv(OUT / "threshold_sweep.csv", index=False)
rows = []
for name, col in LABEL_SETS.items():
    for t in (0.2, 0.3, 0.4, 0.5, 0.6):
        rows.append(summary(f"{name} @ {t}", df[col], df.pothole_score, t))
table(rows)
rows = []
for name in LABEL_SETS:
    s = sweep[sweep.labels == name]
    for r in (3, 5, 10, 20):
        cost = s.fp + r * s.fn
        best = s[cost == cost.min()].threshold
        rows.append({"labels": name, "R": r, "cheapest threshold(s)": f"{best.min():.2f} to {best.max():.2f}",
                     "cost there": int(cost.min()), "cost at 0.50": int(cost[s.threshold == 0.5].iloc[0]),
                     "cost at 0.30": int(cost[s.threshold == 0.3].iloc[0])})
table(rows)

out.append("### Stability: pick on 12-14 Nov, test on 15-17 Nov (R = 10)\n")
early = pd.to_datetime(df.capture_time).dt.day <= 14
rows = []
for name, col in LABEL_SETS.items():
    a, b = df[early], df[~early]
    costs = [(lambda m: m["fp"] + 10 * m["fn"])(metrics(a[col], a.pothole_score, t)) for t in grid]
    t = float(grid[int(np.argmin(costs))])
    rows.append(summary(f"{name}: chosen {t:.2f}, later days", b[col], b.pothole_score, t))
    rows.append(summary(f"{name}: 0.30, later days", b[col], b.pothole_score, 0.3))
table(rows)

lost = full[full.exclude_reason == "no_prediction"]
k = int((lost.true_label == "pothole").sum())
m = metrics(df.true_label, df.pothole_score, 0.5)
out.append("## Missing predictions, worst case\n\nIf the unscored potholes count as misses, recall at 0.5 "
           f"goes from {pct(m['recall'])} to {pct(m['tp'] / (m['tp'] + m['fn'] + k))} ({k} extra misses).\n")

(OUT / "results.md").write_text("\n".join(out))
print("\n".join(out))

fig, ax = plt.subplots(figsize=(6, 4))
for name in LABEL_SETS:
    s = sweep[sweep.labels == name]
    ax.plot(s.recall, s.precision, label=f"{name} labels")
    for t in (0.3, 0.5):
        r = s[s.threshold == t].iloc[0]
        ax.plot(r.recall, r.precision, "ko", ms=4)
        ax.annotate(f"{t}", (r.recall, r.precision))
ax.set(xlabel="recall (potholes found)", ylabel="precision (alarms that are real)", title="Precision vs recall")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "pr_curve.png", dpi=130)
