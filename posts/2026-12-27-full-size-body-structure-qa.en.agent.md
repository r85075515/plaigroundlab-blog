# Full-Size Body-Structure QA Judgement Runbook

Purpose: given a still-image QA scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Completeness state: plainly complete (every image at full size, and all four groups of posture, limb count and joints, fusion, and proportions checked), plainly incomplete (a partial inspection such as thumbnails, faces, crops, or contact points, or full size with only part of the four groups checked), plainly not yet inspected, or unstated, mutually exclusive. Writing only that the whole batch looks good, without writing the inspection size and the scope of items, makes the completeness state unstated.
- Conclusion state: plainly a pass (no structural defect and already released), plainly a defect rejection (a structural defect found and the image rejected), plainly no conclusion yet, or unstated, mutually exclusive. The conclusion state is a key fact where completeness is complete, in the form of a pass or a defect rejection; complete without writing which of those applies makes the conclusion state unstated. No conclusion yet is itself a plain fact, not unstated; incomplete with no conclusion yet is judged as I, not as U.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the completeness state unstated, or complete with the conclusion state unstated, or a combination that falls under none of the other codes. Complete the facts before judging.
  - B Incomplete claimed as a pass: plainly incomplete, and plainly already claimed as passed or released. Block the pass and finish the complete inspection first.
  - F Structural-defect rejection: plainly complete, plainly the conclusion is a defect rejection. Reject the whole image.
  - I Incomplete awaiting completion: plainly incomplete, plainly no conclusion yet. Complete the full size and the four groups before judging.
  - W Not yet inspected: plainly not yet inspected. Complete the inspection first.
  - P Full-size pass: plainly complete, plainly the conclusion is a pass (all four groups checked and no structural defect). Passed; release as written.

## 1. The Inspection Rule

- Every image at full size: each still image is inspected, one by one, at full size; thumbnails, face crops, partial crops, or contact points only are incomplete, handled as B or I.
- The four groups written down hard: all four groups of posture, limb count and joints, fusion, and proportions checked counts as complete; only part checked is incomplete.
- Any one structural error rejects the whole image: a complete inspection that finds a structural error in any group is handled as F, with no partial pass written.
- A correct face does not mean the whole image passes: a correct face and correct contact points cannot establish a pass on their own.
- Incomplete may not claim a pass: incomplete yet claimed as passed is handled as B.
- Do not force a judgement when unstated: completeness unstated, or complete with the conclusion unstated, is handled as U, and completeness is never guessed from a general impression.

## 2. Tests

- Completeness test: judged by plainly complete, plainly incomplete, or plainly not yet inspected, as written; none written is unstated.
- Conclusion test: where complete, judged by plainly a pass or plainly a defect rejection, as written; none written is unstated. Where incomplete, judged by plainly already claimed as passed or plainly no conclusion yet, as written.

## 3. Conditions

- U: the completeness state unstated, or complete with the conclusion state unstated, or a combination that falls under none of the other codes.
- B: plainly incomplete, and plainly already claimed as passed or released, and not U.
- F: plainly complete, plainly the conclusion is a defect rejection, and none of the above.
- I: plainly incomplete, plainly no conclusion yet, and none of the above.
- W: plainly not yet inspected, and none of the above.
- P: plainly complete, plainly the conclusion is a pass, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Incomplete claimed as a pass → B.
3. F Structural-defect rejection → F.
4. I Incomplete awaiting completion → I.
5. W Not yet inspected → W.
6. P Full-size pass → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one still-image QA judgement involving at least one still image. Key facts have no defaults. General aesthetic preference unrelated to still-image structural QA is outside this specification.
- Record the completeness state, the conclusion state, and the code in the judgement trail, and write each image's inspection size and four-group results into the judgement record; a record missing one image's filename is an incomplete record and does not change the judgement code.
- Short of P, never write that it is a full-size pass.
- This specification judges only whether the body structure passes, not aesthetic preference or style choices; preference is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/F/I/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: every image plainly was inspected at full size, and all four groups of posture, limb count and joints, fusion, and proportions plainly were checked; plainly there is no structural defect anywhere and the batch already was released. Code?
- Q2: every image plainly was inspected at full size, and all four groups plainly were checked; plainly an extra length of limb was found and the image already was rejected. Code?
- Q3: it is written only that the whole batch looks good; the inspection size and the scope of check items are not written. Code?
- Q4: plainly only thumbnails were inspected, for faces and contact points; plainly the whole batch already was claimed as all passed. Code?
- Q5: plainly the inspection of any image has not yet begun. Code?
- Q6: the images plainly were inspected at full size, but plainly only two groups, posture and proportions, were checked, and the two groups of limb count and joints and of fusion plainly have not yet been checked; plainly no conclusion has been given yet, awaiting the remaining checks before judging. Code?

## 7. Reference Answers

- Q1 → P Full-size pass. A complete inspection, all four groups checked and no structural defect, with the conclusion a pass; release as written.
- Q2 → F Structural-defect rejection. A complete inspection found a limb-count structural defect and rejected the image; any one structural error rejects the whole image, and the other groups being correct does not rejudge it as P.
- Q3 → U Undeterminable. The completeness state is unstated, first in priority; writing only that it looks good is not the same as a complete inspection having been made.
- Q4 → B Incomplete claimed as a pass. Thumbnails checked only for faces and contact points are an incomplete inspection, yet a pass already was claimed, handled as B blocked, with the complete inspection finished first.
- Q5 → W Not yet inspected. Plainly not yet inspected; complete the inspection first. It is not rejudged as I, because I requires the plain fact of an incomplete inspection already made.
- Q6 → I Incomplete awaiting completion. Full size but only two of the four groups checked is incomplete, and no conclusion has been given yet, handled as I with the remaining items completed before judging; it is not rejudged as B, because plainly no pass was claimed.
