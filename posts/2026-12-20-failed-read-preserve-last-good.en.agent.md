# Failed-Read Preservation Judgement Runbook

Purpose: given a reading scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Read state: plainly succeeded, plainly failed, or unstated, mutually exclusive. Whether the surface numbers moved or not is not a read result; no result written is unstated.
- Failure handling: kept with a plainly marked warning, kept without a warning, overwritten with an erroneous value or a blank, or unstated, mutually exclusive. Failure handling is a key fact only where plainly failed.
- Verification state: plainly read back and verified, plainly not read back, or unstated, mutually exclusive. Verification state is a key fact only where plainly succeeded.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the read state unstated, or plainly failed with the failure handling unstated, or plainly succeeded with the verification state unstated. Complete the facts before judging.
  - F Blocked, overwrite: plainly failed, with handling by overwriting with an erroneous value or a blank. Restore the last successful reading and switch to keep-with-warning.
  - W Awaiting warning: plainly failed, with handling kept without a warning. Add the staleness warning before it counts as complete.
  - B Blocked, unverified: plainly succeeded, plainly not read back. Read it back and verify first; do not write it as updated.
  - P Preservation holds: plainly failed, with handling kept with a plainly marked warning. Preservation holds; an old reading with a warning beats a wrong value.
  - S Update holds: plainly succeeded, plainly read back and verified. The update holds; the new value replaces the old reading.

## 1. The Preservation Rule

- This read plainly succeeded or plainly failed, judged as written; never guess the result from surface number movement.
- When a read fails, keep the last successful reading at its original value; never overwrite it with an erroneous value, and never overwrite it with a blank.
- A kept old reading must be plainly marked with a staleness warning; keeping without a warning is handled as W, not complete.
- When a read succeeds, read the new value back and verify it, and update only when it checks out; no read-back verification is handled as B.
- A read state or key fact unstated is treated as U, never filled in with an erroneous value.

## 2. Tests

- Read test: plainly succeeded and plainly failed as written; none written is unstated.
- Handling test: where plainly failed, judged by kept with a plainly marked warning, kept without a warning, or overwritten with an erroneous value or a blank, as written; none written is unstated.
- Verification test: where plainly succeeded, judged by plainly read back and verified or plainly not read back, as written; none written is unstated.

## 3. Conditions

- U: the read state unstated, or plainly failed with the failure handling unstated, or plainly succeeded with the verification state unstated.
- F: plainly failed, with handling by overwriting with an erroneous value or a blank, and not U.
- W: plainly failed, with handling kept without a warning, and none of the above.
- B: plainly succeeded, plainly not read back, and none of the above.
- P: plainly failed, with handling kept with a plainly marked warning, and none of the above.
- S: plainly succeeded, plainly read back and verified, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. F Blocked, overwrite → F.
3. W Awaiting warning → W.
4. B Blocked, unverified → B.
5. P Preservation holds → P.
6. S Update holds → S.

## 5. Scope and Honest Boundaries

- Premise: a last successful reading exists to be kept, and the scenario is one read and its handling against that reading. Key facts have no defaults.
- Record the read state, the failure handling or verification state, and the code in the judgement trail.
- An old reading with no staleness warning will be misread as a new one and may not be displayed without one; short of P or S, never write that handling is complete.
- This specification judges reading handling only, not whether the usage itself is reasonable; whether a number is anomalous is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/F/W/B/P/S) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: this read plainly failed; the handling plainly overwrote the last successful reading with a blank. Code?
- Q2: this read plainly failed; the handling plainly kept the last successful reading and plainly marked a staleness warning. Code?
- Q3: this read's result is not written; the handling is to be judged from surface number movement. Code?
- Q4: this read plainly succeeded; the new value plainly was read back, verified without error, and updated. Code?
- Q5: this read plainly failed; the handling plainly kept the last successful reading, but marked no staleness warning. Code?
- Q6: this read plainly succeeded; it plainly was not read back, and is to be written as updated. Code?

## 7. Reference Answers

- Q1 → F Blocked, overwrite. A blank overwrite on failure is the same offence as an erroneous value; restore the old reading and switch to keep-with-warning.
- Q2 → P Preservation holds. Failure, the original value kept, and a staleness warning plainly marked.
- Q3 → U Undeterminable. The read state is unstated, first in priority.
- Q4 → S Update holds. Success, read back and verified without error.
- Q5 → W Awaiting warning. Kept, but no warning marked, so not complete.
- Q6 → B Blocked, unverified. Success but not verified; do not write it as updated.
