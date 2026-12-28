from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
LABEL_SETS = {"reviewed": "true_label", "audit": "audit_label"}


def load():
    path = OUT / "eval_table.csv"
    if not path.exists():
        raise SystemExit("Run `python src/build_eval.py` first.")
    df = pd.read_csv(path)
    return df[df.evaluate]


def wilson(k, n, z=1.96):
    """95% interval for a proportion k/n."""
    if n == 0:
        return (float("nan"), float("nan"))
    p, d = k / n, 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (mid - half, mid + half)


def metrics(truth, score, threshold):
    y = np.asarray(truth) == "pothole"
    p = np.asarray(score) >= threshold
    tp, fp = int((y & p).sum()), int((~y & p).sum())
    fn, tn = int((y & ~p).sum()), int((~y & ~p).sum())
    div = lambda a, b: a / b if b else float("nan")
    return dict(n=len(y), tp=tp, fp=fp, fn=fn, tn=tn, recall=div(tp, tp + fn),
                precision=div(tp, tp + fp), f1=div(2 * tp, 2 * tp + fp + fn),
                accuracy=div(tp + tn, len(y)))


def average_precision(truth, score):
    d = pd.DataFrame({"y": np.asarray(truth) == "pothole", "s": np.asarray(score)})
    g = d.groupby("s").y.agg(["sum", "size"]).sort_index(ascending=False).cumsum()
    recall = g["sum"] / d.y.sum()
    return float((recall.diff().fillna(recall) * g["sum"] / g["size"]).sum())
