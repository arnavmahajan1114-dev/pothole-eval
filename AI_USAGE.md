# AI usage

## Tools and scope

Claude (Anthropic), in the claude.ai chat with code execution. Claude did the first pass of the **whole task**:
data checks, code, image inspection, the audit labels, the results, and the drafts of README.md, DECISIONS.md
and this file. The initial commits were made by Claude in one session.

Claude also drafted the final wording of the three README answers, which I reviewed.

## Where the AI was wrong or incomplete (from Claude's own session)

1. It first assumed the vendor had normalised the labels properly. That gave about 93.2–93.3%, not 92.5%.
The mismatch showed the assumption was wrong; trying several rules led to the `pot\\\\\\\_hole` explanation.
2. Its first error sheet listed "missed potholes" using the human labels as truth. Looking at the images showed
that many were plain road, so the list mixed model errors with labelling errors.
3. Its image audit is a brightness-and-shape rule tuned on these very images. It is not a general pothole
checker and should not be treated as ground truth.
4. Claude gave me a long one-line Python command that did not work in my Windows Command Prompt. I noticed from the error "'d' is not recognized", and opened the images by hand instead.

## My own checks

*I ran the scripts, opened the mistakes gallery and checked all 14 suspect labels by eye. Seven tiles labelled "pothole" (T100309, T100428, T100511, T100124, T100088, T100130, T100317) were clean road. Seven labelled "no pothole" (T100270, T100117, T100018, T100049, T100240, T100362, T100470) had potholes. I agreed with the image audit on all 14.*

## A decision I made against the AI's suggestion

*Claude left the 18 tiles with no prediction out of the main results, and also raised counting them as misses as an alternative. I chose to treat the 4 potholes among them as missed in what I'd tell the client, because the crew would get no alert. This lowers the catch rate from 66% to 62% at 0.50, and from 85% to 79% at 0.30.*

