# Finished-Product Review Judgement Runbook

Purpose: given a finished-product review situation, produce the single judgement code defined by this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the evidence rules in Section 1 and the complete-review conditions in Section 3; conditions a situation does not mention are treated as satisfying the premises in Section 5, and facts stated explicitly in a situation are judged as stated.

## 0. Definitions and Result Codes

- Sampled check: checking only some of the product's segments (the sampled segments), without watching the whole product in full and in order.
- Complete watch: watching from the first segment, in the product's order, through to the last segment, skipping nothing and passing every join; see Section 3.
- Within-segment defect: a blocking defect discoverable by looking at a single segment on its own, such as a damaged picture, missing sound, or wrong content in that segment; it counts whenever it is seen in any check.
- Whole-product defect: a blocking defect visible only on a complete watch in order, such as joins that do not flow, material that appears twice, misplaced ordering, or overall pacing that collapses; before a complete watch, it may be judged neither present nor absent.
- Result codes (exactly one per situation, judged by the priority order in Section 4):
  - D Within-segment defect: any checked segment itself carries a within-segment blocking defect. The product is returned for correction.
  - F Whole-product rejection: a complete watch was done, no within-segment defect was found, but a whole-product blocking defect was found. The whole product is rejected.
  - U Undetermined: a complete review was attempted but blocked by a damaged file, an unplayable passage, or a missing part, and no within-segment defect was found in the parts checked. No whole-product pass or rejection may be claimed.
  - P Whole-product pass: a complete watch was done, with no within-segment defect and no whole-product defect found. The whole product passes.
  - S Sampled pass only: only a sampled check was done, every sampled segment passed, and the whole product has neither been watched in full nor attempted and blocked. The conclusion covers only the sampled segments.
  - W Not yet reviewed: the product has been delivered, but no check of any kind has been done yet, not even sampling. There is no conclusion at all.

## 1. Evidence Rules

- Scope is the conclusion: a review conclusion holds only for the scope actually watched; if only some segments were sampled, the conclusion is that those segments pass — it is not a whole-product pass.
- Whole-product claims need a complete watch: a whole-product-level conclusion (pass or rejection) may be made only after one complete watch; before that, no whole-product pass may be claimed, and no absence of whole-product defects may be claimed either.
- Sampling is not whole-product evidence: a sampled pass is segment-level evidence and is never upgraded into whole-product evidence.
- A within-segment defect counts on sight: a within-segment defect counts whenever it is seen, in a sampled check or a complete review, and is not shelved merely because the whole product has not yet been watched.

## 2. Defect Types and Judgement Eligibility

- Within-segment defect: eligibility is not limited by review scope; finding one in any checked segment establishes it, judged D.
- Whole-product defect: only a complete watch is eligible to judge it; a complete watch that finds one is judged F, and without a complete watch it may be judged neither present nor absent.
- Both types at once: if a complete watch finds both a within-segment defect and a whole-product defect, the priority order in Section 4 judges D first (the within-segment defect takes precedence).

## 3. Conditions for a Complete Review

- Watched in order, in full: starting from the first segment, watching in the product's order through to the last segment, skipping nothing, and passing every join — all three together count as a complete watch.
- Any gap means not complete: missing any segment, skipping any join, or watching only part of the product is not a complete watch and cannot establish P or F.
- Blocked means not finished: a review blocked midway by a damaged file, an unplayable passage, or a missing part counts as blocked and unfinished, judged U, not S; S is reserved for situations where only sampling was done and no complete review was attempted.
- Sampling done: checking only some segments, with no complete watch attempted, counts as sampling done and the whole product unreviewed, judged S (when every sampled segment passed).

## 4. Judgement Order (Priority; Take the First That Applies)

Check each situation in order and take the first code that applies; conditions a situation does not mention are treated as satisfying the premises, and facts stated explicitly are judged as stated:

1. D Within-segment defect: any checked segment itself carries a within-segment blocking defect → D, the product is returned for correction, whether or not the whole product has been watched.
2. F Whole-product rejection: a complete watch was done, no within-segment defect was found, but a whole-product blocking defect was found, and D does not apply → F, the whole product is rejected.
3. U Undetermined: a complete review was attempted but blocked by a damaged file, an unplayable passage, or a missing part, no within-segment defect was found in the parts checked, and D and F do not apply → U, no whole-product pass or rejection may be claimed; fix the blockage first, then review.
4. P Whole-product pass: a complete watch was done, with no within-segment defect and no whole-product defect found, and none of the above applies → P, the whole product passes.
5. S Sampled pass only: only a sampled check was done, every sampled segment passed, the whole product has neither been watched in full nor attempted and blocked, and none of the above applies → S, the conclusion covers only the sampled segments and may not be written as a whole-product pass.
6. W Not yet reviewed: no check of any kind has been done yet, not even sampling → W, there is no conclusion at all; schedule a review first, then judge.

## 5. Scope and Honesty Boundaries

- Premises: this specification presumes that the product has been delivered, that review is in principle executable, and that whether a defect is blocking is as stated in the situation. Conditions not mentioned are treated as holding.
- State the scope: every review conclusion must attach its review scope — watched in full, or exactly which segments were sampled; a pass with no stated scope does not count as a whole-product pass.
- No claim before judgement: a situation that has not reached P or F may claim neither a whole-product pass nor a whole-product rejection; S is written as sampled pass only, U as undetermined with the blockage stated, and W as not yet reviewed.
- Judgement ends at the review conclusion: this specification judges the review conclusion code for a finished product; it does not prove that commercial or strategic judgements about the product are right — those are decided separately, outside this specification.
- Keep the review trail: every judgement records the scope watched, the defect types found, and the result; writing only "should be fine" does not complete a judgement record.

## 6. Judgement Exercises (Self-Test)

For each situation below, give, under Sections 0 to 5: the result code (D / F / U / P / S / W) and the key reason. The answers are in Section 7 — finish first, then compare. Conditions not specially noted in this section are treated as satisfying the premises; facts stated explicitly in a situation are judged as stated.

- Q1: A product has been watched once, in full and in order; no within-segment defect was found, and no whole-product defect was found either. What is the code?
- Q2: A product received only a sampled check: three of its twenty segments were sampled and all three passed; the whole product has neither been watched in full nor attempted. The review record says the whole product passed. What is the code?
- Q3: A product has been watched once, in full and in order; no within-segment defect was found, but the join between the seventh and eighth segments does not flow, and one piece of material appears twice, both blocking defects. What is the code?
- Q4: A product received only a sampled check, and one of the sampled segments itself has a damaged picture, a within-segment blocking defect; the whole product has not yet been watched in full. What is the code?
- Q5: A complete review of a product was attempted in order, but the file is damaged in the middle and cannot be played, so the watch could not be completed; the parts already seen showed no within-segment defect. What is the code?
- Q6: A product has been delivered, but no check of any kind has been done yet, not even sampling. What is the code?

## 7. Reference Answers

- Q1 → P Whole-product pass. A complete watch was done, with no within-segment defect and no whole-product defect found, judged P at position 4 of Section 4: the whole product passes.
- Q2 → S Sampled pass only. Only a sampled check was done, the three sampled segments all passed, and the whole product has neither been watched in full nor attempted and blocked, judged S at position 5 of Section 4: the conclusion covers only the sampled segments, and recording it as a whole-product pass is a scope inflation that must be corrected.
- Q3 → F Whole-product rejection. A complete watch was done, no within-segment defect was found, but whole-product blocking defects were found — a join that does not flow and repeated material — judged F at position 2 of Section 4: the whole product is rejected.
- Q4 → D Within-segment defect. A sampled segment itself carries a within-segment blocking defect, judged D at position 1 of Section 4: a within-segment defect counts on sight, whether or not the whole product has been watched, and the product is returned for correction.
- Q5 → U Undetermined. A complete review was attempted but blocked by a file damaged in the middle, and no within-segment defect was found in the parts checked, judged U at position 3 of Section 4: no whole-product pass or rejection may be claimed; fix the blockage first, then review.
- Q6 → W Not yet reviewed. No check of any kind has been done, judged W at position 6 of Section 4: there is no conclusion at all; schedule a review first, then judge.
