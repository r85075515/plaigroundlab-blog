# Connectable-Clip First-to-Last Judgement Runbook

Purpose: given a connectable-clip scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Verification state: plainly verified, plainly unverified, verification blocked, or unstated, mutually exclusive. Looking at only the first frame or only the last frame counts as plainly unverified.
- First-to-last result: equal, unequal, or unstated, mutually exclusive; no result holds where unverified. A result holds only where plainly verified; comparing only one frame or writing no result is unstated.
- Splice test: plainly invisible, plainly visible, plainly untested, or unstated, mutually exclusive. The splice test is a key fact only where verified and equal.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: verification blocked, or the verification state unstated, or verified with the first-to-last result unstated, or equal ends with the splice test unstated. Complete the facts before judging.
  - B Blocked, unverified: plainly unverified. Verify first; do not label it connectable or use it as a template.
  - F Rejected, unequal ends: verified and unequal. Send it back to the source to be remade with equal ends; do not cover it in the edit.
  - V Seam still visible: verified, equal ends, and a plainly visible splice. Send it back to find the seam's cause; do not use it as a template.
  - W Awaiting splice test: verified, equal ends, and plainly untested splicing. Complete the splice test first.
  - P Connectable holds: verified, equal ends, and a plainly invisible splice. Connectable holds; it may serve as a template.

## 1. The First-Equals-Last Rule

- Before a clip is labelled connectable or used as a template, verify the relation between its first frame and its last frame; an impression or a single frame's appearance is not verification.
- A verified unequal result is not a connectable clip; it is sent back to the source to be remade, and may not be covered over in the edit with a transition or blur.
- Equal ends are only entry eligibility; only an actual splice whose seam is invisible counts as connectable.
- Verification blocked or a key fact unstated is treated as U, never filled in from a single-frame impression.

## 2. Tests

- Verification test: plainly verified, plainly unverified, and verification blocked as written; none written is unstated.
- Result test: where verified, judged by the result as written; comparing only one frame or no result written is unstated.
- Splice test: where verified and equal, judged by plainly invisible, plainly visible, or plainly untested as written; none written is unstated. The splice test is a key fact only where verified and equal.

## 3. Conditions

- U: verification blocked, or the verification state unstated, or verified with the first-to-last result unstated, or equal ends with the splice test unstated.
- B: plainly unverified, and not U.
- F: verified and unequal, and none of the above.
- V: verified, equal ends, and a plainly visible splice, and none of the above.
- W: verified, equal ends, and plainly untested splicing, and none of the above.
- P: verified, equal ends, and a plainly invisible splice, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Blocked, unverified → B.
3. F Rejected, unequal ends → F.
4. V Seam still visible → V.
5. W Awaiting splice test → W.
6. P Connectable holds → P.

## 5. Scope and Honest Boundaries

- Premise: a batch of clips declared for connectable use. Key facts have no defaults.
- Record the verification state, the first-to-last result, the splice test, and the code in the judgement trail.
- One finished piece passing produces no connectable conclusion; short of P, never write that connectable holds.
- This specification judges connectable eligibility only, not other reviews of the clip's content; reuse as a standalone single segment requires a new declaration of use and is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/F/V/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the first-to-last relation plainly unverified; to be labelled a connectable template. Code?
- Q2: plainly verified; the ends plainly equal; the splice test plainly invisible. Code?
- Q3: verification plainly blocked; to be labelled a connectable template. Code?
- Q4: plainly verified; the ends plainly unequal; to be delivered under a transition cover. Code?
- Q5: plainly verified; the ends plainly equal; splicing plainly untested. Code?
- Q6: plainly verified; the ends plainly equal; the splice test plainly visible. Code?

## 7. Reference Answers

- Q1 → B Blocked, unverified. Unverified, never labelled connectable or used as a template.
- Q2 → P Connectable holds. Equal ends and a plainly invisible splice.
- Q3 → U Undeterminable. Verification blocked, first in priority.
- Q4 → F Rejected, unequal ends. Sent back to the source to be remade; a cover does not change the rejection.
- Q5 → W Awaiting splice test. Equal ends but splicing not yet tested.
- Q6 → V Seam still visible. Equal ends do not release a visible splice.
