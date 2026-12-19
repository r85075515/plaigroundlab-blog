# Deterministic-Build Judgement Runbook

Purpose: given a build scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Measurement state: plainly measured, plainly unmeasured, measurement blocked, or unstated, mutually exclusive. Changing one card and seeing a change, or going by impression, counts as plainly unmeasured.
- Mode result: deterministic, random, or unstated, mutually exclusive; no result holds where unmeasured. A result holds only where plainly measured; judging by one successful deployment or writing no result is unstated.
- File count: plainly single-digit (nine or fewer), plainly above single digits (ten or more), plainly uncounted, or unstated, mutually exclusive. The file count is a key fact only where measured and deterministic.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: measurement blocked, or the measurement state unstated, or measured with the mode result unstated, or deterministic with the file count unstated. Complete the facts before judging.
  - B Blocked, unmeasured: plainly unmeasured. Measure first; do not label it deterministic or deliver it as a small scope.
  - R Blocked, random build: measured and random. Change it to a deterministic build; do not release it on a successful deployment.
  - X Change scope excessive: measured, deterministic, and a file count above single digits. Send it back to find why the count inflated; do not deliver it as deterministic.
  - W Awaiting count verification: measured, deterministic, and plainly uncounted. Complete a file count for one single change first.
  - P Deterministic holds: measured, deterministic, and a single-digit file count. Deterministic holds; change scope passes verification by file count.

## 1. The Deterministic Rule

- Before a result is labelled deterministic or delivered as a small change scope, measure its build mode; one successful deployment or one card's appearance is not measurement.
- A measured random identifier is not a deterministic build; it is changed to a deterministic build, and may not be released because a deployment once succeeded.
- Deterministic is only entry eligibility; make one single-content change in practice and count the files touched, and only a single-digit count (nine or fewer) counts as deterministic holding.
- Measurement blocked or a key fact unstated is treated as U, never filled in from one successful deployment.

## 2. Tests

- Measurement test: plainly measured, plainly unmeasured, and measurement blocked as written; none written is unstated.
- Mode test: where measured, judged by the result as written; judging by one successful deployment or no result written is unstated.
- Count test: where measured and deterministic, judged by plainly single-digit, plainly above single digits, or plainly uncounted as written; none written is unstated. The file count is a key fact only where measured and deterministic.

## 3. Conditions

- U: measurement blocked, or the measurement state unstated, or measured with the mode result unstated, or deterministic with the file count unstated.
- B: plainly unmeasured, and not U.
- R: measured and random, and none of the above.
- X: measured, deterministic, and a file count above single digits, and none of the above.
- W: measured, deterministic, and plainly uncounted, and none of the above.
- P: measured, deterministic, and a single-digit file count, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Blocked, unmeasured → B.
3. R Blocked, random build → R.
4. X Change scope excessive → X.
5. W Awaiting count verification → W.
6. P Deterministic holds → P.

## 5. Scope and Honest Boundaries

- Premise: a batch of results declared as a deterministic build, with change scope counted on one single-content change. Key facts have no defaults.
- Record the measurement state, the mode result, the file count, and the code in the judgement trail.
- One deployment passing produces no deterministic conclusion; short of P, never write that deterministic holds.
- This specification judges deterministic-build eligibility only, not whether the content itself is correct; reuse at another change scale requires a new declaration of change scope and is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/R/X/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the build mode plainly unmeasured; to be labelled a deterministic build. Code?
- Q2: plainly measured; the mode plainly deterministic; the file count plainly counted as 8 files. Code?
- Q3: measurement plainly blocked; to be labelled a deterministic build. Code?
- Q4: plainly measured; the mode plainly random; to be delivered on a successful deployment. Code?
- Q5: plainly measured; the mode plainly deterministic; the file count plainly uncounted. Code?
- Q6: plainly measured; the mode plainly deterministic; the file count plainly counted as 7,178 files. Code?

## 7. Reference Answers

- Q1 → B Blocked, unmeasured. Unmeasured, never labelled deterministic or delivered as a small scope.
- Q2 → P Deterministic holds. Deterministic mode and a single-digit file count.
- Q3 → U Undeterminable. Measurement blocked, first in priority.
- Q4 → R Blocked, random build. Changed to a deterministic build; a successful deployment does not change the block.
- Q5 → W Awaiting count verification. Deterministic mode but the file count not yet counted.
- Q6 → X Change scope excessive. Deterministic mode does not release an excessive file count.
