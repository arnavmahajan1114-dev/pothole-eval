# Data checks

| Check | Found | Action |
|---|---|---|
| Inconsistent label spellings | 9 distinct raw values: `'no_pothole'` 591, `'no_pothole '` 87, `'No Pothole'` 86, `'none'` 62, `'pothole'` 41, `'pot_hole'` 11, `'Pothole'` 9, `'POTHOLE '` 7, `''` 6 | Trimmed, lower-cased, mapped to two classes |
| Blank labels | 6 | Excluded |
| Duplicate prediction rows | 12 (identical copies) | Removed |
| Test tiles with no prediction | 18, of which 4 labelled pothole | Excluded and reported; ask vendor why |
| Test images byte-identical to training images | 60 (10 potholes) | Excluded (leakage) |
| ...yet file names give different capture months | 60 | Unexplained: dates or files are wrong; ask vendor |
| Reused file names in training manifest | 3 | Different hashes; noted only |
| Senior reviewer disagrees with annotator | 9 of 80; by annotator: {'ann_03': 9} (reviewed: {'ann_03': 29, 'ann_02': 27, 'ann_01': 24}) | Senior label used |
| Image audit disagrees with final label | 15; by annotator: {'ann_03': 15} | NOT overwritten; reported as a second view |
| Image audit vs senior reviewer on the reviewed tiles | 80 of 80 agree | Used as a check on the audit |
| Predicted label inconsistent with score at 0.5 | 0 | None needed |
| Image hash mismatches | 0 | None needed |

Tiles in test file: 900. Evaluated: 816.
Excluded (first matching reason): {'in_training_set': 60, 'no_prediction': 18, 'blank_label': 6}
