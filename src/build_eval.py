"""Load, check and join the vendor files. Writes outputs/eval_table.csv and outputs/data_issues.md."""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "outputs"

# "none" is read as no_pothole; every such tile with a score was checked in the image audit.
LABEL_MAP = {"pothole": "pothole", "pot_hole": "pothole", "no_pothole": "no_pothole",
             "no pothole": "no_pothole", "none": "no_pothole", "": ""}


def read(name):
    return pd.read_csv(DATA / name, dtype=str, keep_default_na=False)


def tile_shape(path):
    """Audit aid, NOT ground truth: classify the dark region of a tile as plain / patch / irregular.

    Thresholds were set by looking at these images and will not carry over to real photos.
    """
    grey = ndimage.median_filter(np.asarray(Image.open(path).convert("L"), float), 3)
    comps, n = ndimage.label(grey < 0.72 * np.median(grey))
    if n == 0:
        return "plain"
    sizes = np.bincount(comps.ravel())[1:]
    k = int(sizes.argmax())
    if sizes[k] < 80:
        return "plain"
    box = ndimage.find_objects(comps)[k]
    fill = sizes[k] / ((box[0].stop - box[0].start) * (box[1].stop - box[1].start))
    return "rectangular_patch" if fill > 0.9 else "irregular_hole"


def build():
    labels, preds, train, review = (read(f) for f in
        ("test_labels.csv", "predictions.csv", "train_manifest.csv", "relabel_check.csv"))

    norm = labels.label.str.strip().str.lower()
    unknown = set(norm) - set(LABEL_MAP)
    assert not unknown, f"unmapped labels: {unknown}"

    dup_rows = int(preds.image_id.duplicated().sum())
    assert preds.drop_duplicates().image_id.is_unique, "duplicate ids with conflicting scores"
    preds = preds.drop_duplicates()
    assert set(preds.image_id) <= set(labels.image_id)
    assert set(review.image_id) <= set(labels.image_id)

    df = labels.rename(columns={"label": "raw_label"})
    df["annotator_label"] = norm.map(LABEL_MAP)
    df = df.merge(preds, on="image_id", how="left", validate="one_to_one")
    df["pothole_score"] = pd.to_numeric(df.pothole_score)
    scored = df.pothole_score.notna()
    expected = np.where(df.pothole_score >= 0.5, "pothole", "no_pothole")
    mismatch = int((scored & (df.predicted_label != expected)).sum())

    df = df.merge(review[["image_id", "reviewed_label"]], on="image_id", how="left",
                  validate="one_to_one").fillna({"reviewed_label": "", "predicted_label": "",
                                                 "model_version": ""})
    df["true_label"] = df.reviewed_label.where(df.reviewed_label != "", df.annotator_label)
    df["in_train"] = df.sha1.isin(set(train.sha1))

    paths = [DATA / "images" / f for f in df.file_name]
    hash_bad = sum(hashlib.sha1(p.read_bytes()).hexdigest() != h for p, h in zip(paths, df.sha1))
    df["image_shape"] = [tile_shape(p) for p in paths]
    df["audit_label"] = np.where(df.image_shape == "irregular_hole", "pothole", "no_pothole")

    df["exclude_reason"] = np.select(
        [df.in_train, ~scored, df.true_label == ""],
        ["in_training_set", "no_prediction", "blank_label"], default="")
    df["evaluate"] = df.exclude_reason == ""

    reviewed = df[df.reviewed_label != ""]
    disagree = reviewed[reviewed.reviewed_label != reviewed.annotator_label]
    leaked = df[df.in_train].merge(train[["sha1", "label", "file_name"]], on="sha1",
                                   suffixes=("", "_train"))
    missing = df[~scored]
    audit_diff = df[(df.true_label != "") & (df.true_label != df.audit_label)]

    raw = labels.label.value_counts()
    issues = [
        ("Inconsistent label spellings", f"{len(raw)} distinct raw values: " +
         ", ".join(f"`{k!r}` {v}" for k, v in raw.items()), "Trimmed, lower-cased, mapped to two classes"),
        ("Blank labels", int((norm == "").sum()), "Excluded"),
        ("Duplicate prediction rows", f"{dup_rows} (identical copies)", "Removed"),
        ("Test tiles with no prediction", f"{len(missing)}, of which {(missing.true_label == 'pothole').sum()} labelled pothole",
         "Excluded and reported; ask vendor why"),
        ("Test images byte-identical to training images", f"{int(df.in_train.sum())} "
         f"({(leaked.true_label == 'pothole').sum()} potholes)", "Excluded (leakage)"),
        ("...yet file names give different capture months", f"{(leaked.file_name.str[3:9] != leaked.file_name_train.str[3:9]).sum()}",
         "Unexplained: dates or files are wrong; ask vendor"),
        ("Reused file names in training manifest", int(train.file_name.duplicated().sum()),
         "Different hashes; noted only"),
        ("Senior reviewer disagrees with annotator", f"{len(disagree)} of {len(reviewed)}; by annotator: "
         f"{disagree.annotator.value_counts().to_dict()} (reviewed: {reviewed.annotator.value_counts().to_dict()})",
         "Senior label used"),
        ("Image audit disagrees with final label", f"{len(audit_diff)}; by annotator: {audit_diff.annotator.value_counts().to_dict()}",
         "NOT overwritten; reported as a second view"),
        ("Image audit vs senior reviewer on the reviewed tiles", f"{(reviewed.audit_label == reviewed.reviewed_label).sum()} of {len(reviewed)} agree",
         "Used as a check on the audit"),
        ("Predicted label inconsistent with score at 0.5", mismatch, "None needed"),
        ("Image hash mismatches", hash_bad, "None needed"),
    ]
    return df, issues


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    df, issues = build()
    df.to_csv(OUT / "eval_table.csv", index=False)
    lines = ["# Data checks", "", "| Check | Found | Action |", "|---|---|---|"]
    lines += [f"| {a} | {b} | {c} |" for a, b, c in issues]
    lines += ["", f"Tiles in test file: {len(df)}. Evaluated: {int(df.evaluate.sum())}.",
              f"Excluded (first matching reason): {df.exclude_reason[~df.evaluate].value_counts().to_dict()}"]
    (OUT / "data_issues.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
