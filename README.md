# Pothole classifier pv-2.3.1: independent check

## Bottom line
At the vendor's threshold the model **misses about 1 in 3 potholes** and **about half of its alarms are false**.
The advertised 92.5% accuracy is no better than never reporting a pothole. Moving the threshold to 0.30
helps a lot, but I would only use it in a supervised pilot.

## Run it
Unzip the data pack into `data/` (CSVs, `model_card.md`, `images/`). Python 3.10+.

    pip install -r requirements.txt
    python src/build_eval.py        # checks + outputs/eval_table.csv + data_issues.md
    python src/evaluate.py          # outputs/results.md, threshold_sweep.csv, pr_curve.png
    python src/metrics.py 0.3       # metrics at any threshold (--labels audit)
    python src/gallery.py           # outputs/mistakes.html

## What was evaluated
816 of 900 tiles. Excluded: 60 identical to training images, 18 with no prediction, 6 with a blank label.
Labels are the senior reviewer's where available, otherwise the annotator's (**reviewed labels**).
A second view (**audit labels**) comes from inspecting the dark shape in each image. It was AI-assisted,
is not independent ground truth, and only works because these images are so simple. It agrees with the
senior reviewer on all 80 re-checked tiles, but disagrees with 14 evaluated labels, all from `ann_03`.

Full list of data problems: [outputs/data_issues.md](outputs/data_issues.md).

## Results (reviewed labels)
| | Potholes found (recall) | Alarms that are real (precision) | Missed | False alarms | Accuracy |
|---|---|---|---|---|---|
| Model at 0.50 | 66% (39/59) | 53% | 20 | 35 | 93.3% |
| Model at 0.30 | 85% (50/59) | 48% | 9 | 54 | 92.3% |
| Never report a pothole | 0% | n/a | 59 | 0 | 92.8% |

On audit labels: 70% / 55% at 0.50, and 97% / 55% at 0.30. All slices and intervals: [outputs/results.md](outputs/results.md).

## The vendor's 92.5%
I get 92.5% on exactly 888 tiles by keeping the duplicate prediction rows, dropping blank labels, and counting
only "pothole" (any case) as positive, so the 11 `pot_hole` tiles count as *not* potholes. This is my best
reconstruction, not proof of what the vendor did. Under that same rule, never reporting a pothole scores 93.8%.
Their test set also includes images identical to training images.

## Where it fails
- **Rectangular dark patches** (probably road repairs): 32 of 38 are flagged. They are 32 of the 35 false alarms.
- **Scores near the threshold:** many clear potholes score 0.39 to 0.50.
- **D3 / evening:** D3 flew only at 17:00 or later, so drone and lighting cannot be separated. Recall and precision
  look worse, but the intervals are wide. D3 is 8% of training and 24% of this evaluation.
- **Labels:** many apparent misses are plain road marked "pothole". The senior reviewer's 9 corrections were all `ann_03`.

## Threshold
**Use 0.30** for a pilot. Against 0.50 it finds 11 more potholes for 19 more wasted trips, so it is worth it if a
missed pothole costs more than about 1.7 wasted trips. I assume it does; the client should confirm. The cost
minimum is 0.31 when a miss costs 10 to 20 false alarms. The threshold was picked on test data. Picking it on
12–14 Nov and applying it to 15–17 Nov gave 87% recall, which is reassuring but not a fresh test.

## Questions

### a. How good is this model?
I would give two numbers at our recommended setting of 0.30: it finds about 85 of every 100 potholes, and about
48 of every 100 alarms are real. Recall matters because a missed pothole stays on the highway and is a safety risk.
Precision matters because it tells the client how many crew trips will be wasted. I would add that these come from
only 59 potholes, so true recall could plausibly be anywhere from about 73% to 92%. They also depend on label quality,
and say nothing about other roads, seasons or cameras. At the vendor's own setting of 0.50, recall is only 66%.
I would not quote accuracy: only 7% of tiles have potholes, so a system that never raises an alarm scores 93%
while being useless.

### b. Top three fixes
1. **Fix the labels and the test set.** Re-label all `ann_03` tiles and all disagreements, agree written rules,
use one spelling per class, remove overlap and get the 18 missing scores. I expect the measured numbers to change
and become trustworthy; the model itself will not improve.
2. **Teach it that repair patches are not potholes.** Retrain with many patch examples, labelled as negative.
This targets 32 of 35 false alarms at 0.50, so precision should rise sharply, provided recall holds.
3. **Add varied potholes and conditions, especially evening and D3.** Keep whole surveys or road sections out of
training for testing. I expect fewer near-threshold misses and more even results, but the current sample is too
small to promise how much. Then choose the threshold again on separate validation data.

### c. Would I let the client use it today?
Not on its own, and not to declare any road free of potholes. I would allow a limited pilot that helps human
reviewers, on these conditions: threshold 0.30; a person checks every alarm before a crew is sent; existing
inspections continue, because roughly 15% of potholes may still be missed; a sample of unflagged tiles is reviewed
each week; and evening or D3 imagery gets extra review. Before unsupervised use I would need a clean, independent
test set from new surveys, with no training overlap and two reviewers on the positives; a few hundred real potholes;
recall and precision targets agreed with the client in advance, with the lower end of the recall interval above
the target; acceptable results for each drone and lighting condition; and an explanation from the vendor for the
missing predictions and the training overlap.

## What I would do next
Have a person verify the 14 suspect labels; check near-duplicate (not just identical) images and neighbouring-tile
leakage; ask how the 80 re-checked tiles were chosen; and test on real held-out surveys.

## Limits
The images look very simple or synthetic, so performance on real road imagery may differ. Intervals assume
independent tiles, which neighbouring tiles are not.
