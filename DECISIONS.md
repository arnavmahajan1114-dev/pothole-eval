# Decisions
Format: found / had to choose → options → chose and why.

1. **Nine label spellings** → drop odd ones; map them → Mapped. `pot_hole` is plainly a pothole.
2. **`none` (62 rows)** → unknown; negative → Negative. It reads as "no pothole"; checked against the image audit.
3. **6 blank labels** → guess from image or score; exclude → Excluded. Using the score would bias the test.
4. **12 duplicate prediction rows** → keep; drop → Dropped. They are identical and double-count tiles.
5. **18 tiles without a prediction** → score as 0; exclude → Excluded, with a worst case (recall 66% → 62%).
6. **60 test images identical to training images** → keep; exclude → Excluded. They are not unseen data.
7. **Senior reviewer vs annotator** → annotator; senior; drop disputed → Senior. Dropping would remove hard cases.
8. **14 more suspect labels in the evaluated set** → overwrite; ignore; report separately → Reported separately. My audit is not an authorised reviewer and was built after seeing errors.
9. **Which metrics** → accuracy; ROC AUC; recall and precision → Recall, precision and counts. Potholes are rare. Average precision is supporting detail.
10. **Baseline** → random; always no_pothole → Always no_pothole, the simplest rival to an accuracy claim.
11. **Vendor's method** → accept; reconstruct → Tried label and duplicate rules; reported the one matching both 92.5% and n=888.
12. **Threshold** → 0.50; F1 optimum; cost based → 0.30, cost based, with the cost ratio stated as an assumption.
13. **Uncertainty** → point values; intervals → Wilson 95% intervals, since there are only 59 potholes.
14. **Data in git** → commit; ignore → Ignored. It is the company's data and the repo may be public.
15. **How to report the 4 unscored potholes** → leave out; count as misses → Kept the main tables model-only, and in what I'd tell the client I also count them as missed (79% at 0.30), because no alert would be raised.