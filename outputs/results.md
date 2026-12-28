# Results

## Headline, threshold 0.5

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| model, reviewed labels | 816 | 39 | 20 | 35 | 722 | 66.1% (53%-77%) | 52.7% (41%-64%) | 93.3% |
| always no_pothole, reviewed labels | 816 | 0 | 59 | 0 | 757 | 0.0% (0%-6%) | n/a | 92.8% |
| model, audit labels | 816 | 41 | 18 | 33 | 724 | 69.5% (57%-80%) | 55.4% (44%-66%) | 93.8% |
| always no_pothole, audit labels | 816 | 0 | 59 | 0 | 757 | 0.0% (0%-6%) | n/a | 92.8% |

Average precision (reviewed): 0.570; a random ranking would get about 0.072.

Average precision (audit): 0.638; a random ranking would get about 0.072.

## Reproducing the vendor's accuracy

| duplicates | what counts as a pothole | n | accuracy | all-no_pothole accuracy |
|---|---|---|---|---|
| kept | only 'pothole', any case | 888 | 92.5% | 93.8% |
| kept | 'pothole' and 'pot_hole' | 888 | 93.2% | 92.6% |
| kept | exact string 'pothole' | 888 | 91.3% | 95.6% |
| removed | only 'pothole', any case | 876 | 92.5% | 93.8% |
| removed | 'pothole' and 'pot_hole' | 876 | 93.3% | 92.6% |
| removed | exact string 'pothole' | 876 | 91.3% | 95.7% |

## Slices, threshold 0.5

### By annotator (reviewed labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| ann_01 | 292 | 17 | 4 | 8 | 263 | 81.0% (60%-92%) | 68.0% (48%-83%) | 95.9% |
| ann_02 | 294 | 17 | 5 | 17 | 255 | 77.3% (57%-90%) | 50.0% (34%-66%) | 92.5% |
| ann_03 | 230 | 5 | 11 | 10 | 204 | 31.2% (14%-56%) | 33.3% (15%-58%) | 90.9% |

### By annotator (audit labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| ann_01 | 292 | 17 | 4 | 8 | 263 | 81.0% (60%-92%) | 68.0% (48%-83%) | 95.9% |
| ann_02 | 294 | 17 | 5 | 17 | 255 | 77.3% (57%-90%) | 50.0% (34%-66%) | 92.5% |
| ann_03 | 230 | 7 | 9 | 8 | 206 | 43.8% (23%-67%) | 46.7% (25%-70%) | 92.6% |

### By drone_id (reviewed labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| D1 | 316 | 21 | 5 | 11 | 279 | 80.8% (62%-91%) | 65.6% (48%-80%) | 94.9% |
| D2 | 303 | 12 | 10 | 12 | 269 | 54.5% (35%-73%) | 50.0% (31%-69%) | 92.7% |
| D3 | 197 | 6 | 5 | 12 | 174 | 54.5% (28%-79%) | 33.3% (16%-56%) | 91.4% |

### By drone_id (audit labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| D1 | 316 | 21 | 4 | 11 | 280 | 84.0% (65%-94%) | 65.6% (48%-80%) | 95.3% |
| D2 | 303 | 13 | 6 | 11 | 273 | 68.4% (46%-85%) | 54.2% (35%-72%) | 94.4% |
| D3 | 197 | 7 | 8 | 11 | 171 | 46.7% (25%-70%) | 38.9% (20%-61%) | 90.4% |

### By time_of_day (reviewed labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| 17:00 and later | 197 | 6 | 5 | 12 | 174 | 54.5% (28%-79%) | 33.3% (16%-56%) | 91.4% |
| before 17:00 | 619 | 33 | 15 | 23 | 548 | 68.8% (55%-80%) | 58.9% (46%-71%) | 93.9% |

### By time_of_day (audit labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| 17:00 and later | 197 | 7 | 8 | 11 | 171 | 46.7% (25%-70%) | 38.9% (20%-61%) | 90.4% |
| before 17:00 | 619 | 34 | 10 | 22 | 553 | 77.3% (63%-87%) | 60.7% (48%-72%) | 94.8% |

### By image_shape (reviewed labels)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| irregular_hole | 59 | 39 | 13 | 2 | 5 | 75.0% (62%-85%) | 95.1% (84%-99%) | 74.6% |
| plain | 719 | 0 | 7 | 1 | 711 | 0.0% (0%-35%) | 0.0% (0%-79%) | 98.9% |
| rectangular_patch | 38 | 0 | 0 | 32 | 6 | n/a | 0.0% (0%-11%) | 15.8% |

### Drone against time of day (tiles)

| drone | 17:00 and later | before 17:00 |
|---|---|---|
| D1 | 0 | 316 |
| D2 | 0 | 303 |
| D3 | 197 | 0 |

D3 share: training 8%, evaluation 24%.

## Threshold sweep

Cost = false alarms + R x missed potholes (R is an assumption; ask the client).

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| reviewed @ 0.2 | 816 | 50 | 9 | 90 | 667 | 84.7% (73%-92%) | 35.7% (28%-44%) | 87.9% |
| reviewed @ 0.3 | 816 | 50 | 9 | 54 | 703 | 84.7% (73%-92%) | 48.1% (39%-58%) | 92.3% |
| reviewed @ 0.4 | 816 | 47 | 12 | 44 | 713 | 79.7% (68%-88%) | 51.6% (42%-62%) | 93.1% |
| reviewed @ 0.5 | 816 | 39 | 20 | 35 | 722 | 66.1% (53%-77%) | 52.7% (41%-64%) | 93.3% |
| reviewed @ 0.6 | 816 | 31 | 28 | 27 | 730 | 52.5% (40%-65%) | 53.4% (41%-66%) | 93.3% |
| audit @ 0.2 | 816 | 57 | 2 | 83 | 674 | 96.6% (88%-99%) | 40.7% (33%-49%) | 89.6% |
| audit @ 0.3 | 816 | 57 | 2 | 47 | 710 | 96.6% (88%-99%) | 54.8% (45%-64%) | 94.0% |
| audit @ 0.4 | 816 | 51 | 8 | 40 | 717 | 86.4% (75%-93%) | 56.0% (46%-66%) | 94.1% |
| audit @ 0.5 | 816 | 41 | 18 | 33 | 724 | 69.5% (57%-80%) | 55.4% (44%-66%) | 93.8% |
| audit @ 0.6 | 816 | 32 | 27 | 26 | 731 | 54.2% (42%-66%) | 55.2% (42%-67%) | 93.5% |

| labels | R | cheapest threshold(s) | cost there | cost at 0.50 | cost at 0.30 |
|---|---|---|---|---|---|
| reviewed | 3 | 0.37 to 0.37 | 75 | 95 | 81 |
| reviewed | 5 | 0.37 to 0.37 | 95 | 135 | 99 |
| reviewed | 10 | 0.31 to 0.31 | 142 | 235 | 144 |
| reviewed | 20 | 0.31 to 0.31 | 232 | 435 | 234 |
| audit | 3 | 0.31 to 0.31 | 51 | 87 | 53 |
| audit | 5 | 0.31 to 0.31 | 55 | 123 | 57 |
| audit | 10 | 0.31 to 0.31 | 65 | 213 | 67 |
| audit | 20 | 0.31 to 0.31 | 85 | 393 | 87 |

### Stability: pick on 12-14 Nov, test on 15-17 Nov (R = 10)

| case | n | TP | FN | FP | TN | recall (95% CI) | precision (95% CI) | accuracy |
|---|---|---|---|---|---|---|---|---|
| reviewed: chosen 0.31, later days | 420 | 26 | 4 | 25 | 365 | 86.7% (70%-95%) | 51.0% (38%-64%) | 93.1% |
| reviewed: 0.30, later days | 420 | 26 | 4 | 26 | 364 | 86.7% (70%-95%) | 50.0% (37%-63%) | 92.9% |
| audit: chosen 0.31, later days | 420 | 28 | 0 | 23 | 369 | 100.0% (88%-100%) | 54.9% (41%-68%) | 94.5% |
| audit: 0.30, later days | 420 | 28 | 0 | 24 | 368 | 100.0% (88%-100%) | 53.8% (41%-67%) | 94.3% |

## Missing predictions, worst case

If the unscored potholes count as misses, recall at 0.5 goes from 66.1% to 61.9% (4 extra misses).
