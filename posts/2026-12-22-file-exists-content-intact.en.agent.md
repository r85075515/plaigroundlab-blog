# File-Exists-Is-Not-Content-Intact Judgement Runbook

Purpose: given a content-intact check around a cleanup or restart, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Before-count state: plainly rows counted before the cleanup, plainly rows not counted before the cleanup, or unstated, mutually exclusive. Whether rows were counted before, if not written, is unstated.
- After-check state: plainly rows counted after the cleanup, plainly only the file's existence checked after the cleanup without counting rows, plainly rows not yet counted after the cleanup, or unstated, mutually exclusive. The after-check state is a key fact only where the before-count state is written. Existence-only includes writing only that the file exists, the path exists, or the size is close, without writing that rows were counted.
- Comparison result: plainly the two counts equal, plainly the two counts unequal, or unstated, mutually exclusive. The comparison result is a key fact only where the after-check state is rows counted; an after-count taken without writing whether the counts are equal or unequal makes the comparison result unstated. Where the before and after values are plainly a different file, a different kind of record row, or a different way of counting, the two numbers cannot be compared and the comparison result counts as unstated.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the before-count state unstated, or the after-check state unstated, or rows counted after with the comparison result unstated. Complete the facts before judging.
  - B Blocked, no before-count: plainly rows not counted before the cleanup. There is no baseline, and any later claim of intactness never counts.
  - E Existence-only: plainly rows counted before the cleanup, with the after-check state existence-only without counting rows. Existence is not evidence of content; count the rows.
  - W Awaiting after-count: plainly rows counted before the cleanup, with the after-check state rows not yet counted. Complete the after-count first; do not write it as intact.
  - L Count mismatch: plainly rows counted before the cleanup, plainly rows counted after the cleanup, plainly the two counts unequal. The content has changed and intactness does not hold.
  - P Content intact: plainly rows counted before the cleanup, plainly rows counted after the cleanup, plainly the two counts equal. Content intact holds.

## 1. The Check Rule

- Before a cleanup or restart begins, count the target file's record rows and leave a record; with no before value, no later claim of intact content may be made.
- After a cleanup or restart, count the same file's record rows again; merely confirming that the file exists, the path exists, or the size is close is not an after-count and is handled as E.
- The before and after values must be the same file, the same kind of record row, and the same way of counting; change the target or the metric and the two numbers cannot be compared, and the comparison result counts as unstated.
- Equal row counts on both sides, and only then does intactness hold, handled as P; unequal counts, whether up or down, are handled as L.
- Any key fact — before-count state, after-check state, or comparison result — unstated is treated as U, never guessed from a file's existence or a screen impression.

## 2. Tests

- Before-count test: plainly rows counted before the cleanup and plainly rows not counted before the cleanup as written; none written is unstated.
- After-check test: judged by plainly rows counted after the cleanup, plainly existence-only without counting rows, or plainly rows not yet counted, as written; none written is unstated.
- Comparison test: where rows were counted after, judged by the two counts plainly equal or unequal as written; neither written, or a different target or metric before and after, counts as unstated.

## 3. Conditions

- U: the before-count state unstated, or the after-check state unstated, or rows counted after with the comparison result unstated.
- B: plainly rows not counted before the cleanup, and not U.
- E: plainly rows counted before the cleanup, with the after-check state existence-only without counting rows, and none of the above.
- W: plainly rows counted before the cleanup, with the after-check state rows not yet counted, and none of the above.
- L: plainly rows counted before the cleanup, plainly rows counted after the cleanup, plainly the two counts unequal, and none of the above.
- P: plainly rows counted before the cleanup, plainly rows counted after the cleanup, plainly the two counts equal, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Blocked, no before-count → B.
3. E Existence-only → E.
4. W Awaiting after-count → W.
5. L Count mismatch → L.
6. P Content intact → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one cleanup or restart involving a file's content, and a check of its intactness. Key facts have no defaults.
- Record the before-count state, the after-check state, the comparison result, and the code in the judgement trail, and write both numbers, before and after, into the judgement record; a record missing the numbers is an incomplete record and does not change the judgement code.
- Short of P, never write that the content is intact.
- This specification judges only whether intactness holds, not whether a given cleanup should be done; the cleanup decision is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/E/W/L/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: rows plainly were counted before the cleanup; rows plainly were counted after the cleanup; the two counts plainly are unequal, the after count smaller than the before count. Code?
- Q2: rows plainly were counted before the cleanup; rows plainly were counted after the cleanup; the two counts plainly are equal. Code?
- Q3: the before-count state is not written; rows plainly were counted after the cleanup; the two counts plainly are equal. Code?
- Q4: rows plainly were not counted before the cleanup; after the cleanup, plainly only the file's existence was checked without counting rows, and no change in content was reported. Code?
- Q5: rows plainly were counted before the cleanup; after the cleanup, plainly only the file's existence was checked, the file plainly exists, and rows were not counted. Code?
- Q6: rows plainly were counted before the cleanup; rows plainly have not yet been counted after the cleanup. Code?

## 7. Reference Answers

- Q1 → L Count mismatch. Both sides were counted, but the counts are unequal, the content has changed, and intactness does not hold.
- Q2 → P Content intact. Both sides were counted and the counts are equal, so intactness holds.
- Q3 → U Undeterminable. The before-count state is unstated, first in priority.
- Q4 → B Blocked, no before-count. No rows counted before the cleanup and no baseline, taking priority over the existence-only judgement, and a report of no change does not convert it into intact.
- Q5 → E Existence-only. The before value was counted, but after the cleanup only the file's existence was checked and rows were not counted; existence is not evidence of content.
- Q6 → W Awaiting after-count. The before value was counted, but rows have not yet been counted after the cleanup; complete the after-count first and do not write it as intact.
