"""Print metrics at a chosen threshold:  python src/metrics.py 0.3 [--labels audit]"""
import argparse

from common import LABEL_SETS, load, metrics, wilson

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("threshold", type=float)
ap.add_argument("--labels", choices=LABEL_SETS, default="reviewed")
args = ap.parse_args()
if not 0 <= args.threshold <= 1:
    ap.error("threshold must be between 0 and 1")

df = load()
m = metrics(df[LABEL_SETS[args.labels]], df.pothole_score, args.threshold)
print(f"labels={args.labels} threshold={args.threshold} tiles={m['n']}")
print(f"                 pred pothole  pred no_pothole\ntrue pothole     {m['tp']:>12}  {m['fn']:>15}")
print(f"true no_pothole  {m['fp']:>12}  {m['tn']:>15}")
for name, k, n in (("recall", m["tp"], m["tp"] + m["fn"]), ("precision", m["tp"], m["tp"] + m["fp"])):
    lo, hi = wilson(k, n)
    print(f"{name:<9} {m[name]:.1%}  (95% interval {lo:.0%} to {hi:.0%})")
print(f"f1 {m['f1']:.3f}   accuracy {m['accuracy']:.1%}")
