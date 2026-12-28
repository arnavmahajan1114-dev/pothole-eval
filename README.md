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
I'd tell the client two things, both at a threshold of 0.30. Out of every 100 potholes, the model catches about 85. And out of every 100 times it raises an alarm, only about 48 are real potholes. So it finds most of them, but roughly half the crew trips would be wasted. I care about the first number because a missed pothole is a danger on the road, and the second because wasted trips cost time and money. I wouldn't quote accuracy. Potholes are so rare here that a model which never reports one still scores about 93%. I'd also be upfront that we only had 59 potholes to test on, so the real catch rate could be anywhere from about 73 to 92 out of 100. At the vendor's setting of 0.50, it catches only 66 out of 100. At the vendor's setting of 0.50, it catches only 66 out of 100. If the 4 potholes that got no prediction are counted as misses, it catches about 79 out of 100 at 0.30

### b. Top three fixes
The first thing I'd fix is the data. Some clean road is marked as pothole, some potholes are marked as clean, and some test images were also used in training. I'd start by re-checking everything labelled by ann_03, since all the label mistakes I found were theirs. Fixing this won't make the model better, but we'd finally know how good it is. 
Next, I'd tackle the dark rectangular patches. The model keeps mistaking them for potholes, and they caused 32 of its 35 false alarms at 0.50. Training it on more of these should cut wasted trips. 
Third, I'd add more pothole examples, especially from evening flights and drone D3, where results look weaker. I hope that means fewer misses, but I'd have to test it on new data to be sure.

### c. Would I let the client use it today?
Not by itself. I'd be happy to try it in a small pilot where it helps people rather than replaces them. I'd set the threshold to 0.30 and have someone check each alarm before sending a crew. Regular road inspections should carry on, because the model can still miss about 15 to 20 out of 100 potholes. I'd also check some of the tiles it calls clean every week, and give evening and D3 images extra attention. Before trusting it on its own, I'd want to test it on new surveys with properly checked labels, nothing from training, and a few hundred real potholes. We should agree with the client beforehand on what counts as good enough, and the model should meet that in all lighting conditions and for every drone. I'd also want the vendor to explain the missing predictions and why training images ended up in the test set.

## What I would do next
Get an authorised reviewer to confirm the 14 suspect labels (I checked them by eye and agreed with all 14); check for near-duplicate images and neighbouring-tile overlap; ask how the 80 re-checked tiles were chosen; and test on new real-world surveys.

## Limits
The images look very simple or synthetic, so performance on real road imagery may differ. Intervals assume
independent tiles, which neighbouring tiles are not.
