# AI usage

## Tools and scope
Claude (Anthropic), in the claude.ai chat with code execution. Claude did the first pass of the **whole task**:
data checks, code, image inspection, the audit labels, the results, and the drafts of README.md, DECISIONS.md
and this file. The initial commits were made by Claude in one session.

## Where the AI was wrong or incomplete (from Claude's own session)
1. It first assumed the vendor had normalised the labels properly. That gave about 93.2–93.3%, not 92.5%.
   The mismatch showed the assumption was wrong; trying several rules led to the `pot_hole` explanation.
2. Its first error sheet listed "missed potholes" using the human labels as truth. Looking at the images showed
   that many were plain road, so the list mixed model errors with labelling errors.
3. Its image audit is a brightness-and-shape rule tuned on these very images. It is not a general pothole
   checker and should not be treated as ground truth.

## My own checks
_TO BE COMPLETED BY THE CANDIDATE: what you verified, and any AI mistakes you found yourself._

## A decision I made against the AI's suggestion
_TO BE COMPLETED BY THE CANDIDATE: the suggestion, what you did instead, and why._
