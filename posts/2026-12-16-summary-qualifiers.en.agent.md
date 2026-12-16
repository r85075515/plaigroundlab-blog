# Summary Qualifiers Judgement Runbook

Purpose: given a summary-rule scenario, produce exactly one judgement code under this specification. This document is complete: another AI reading only it can judge any scenario uniquely.
Publisher: PlAIground Lab. Scope: the rule in Section 1 and conditions in Section 3; conditions not mentioned are treated as meeting Section 5, and plain facts are judged as stated.

## 0. Definitions and Codes

- Original record: readable, unreadable, or unstated. A scenario not mentioning unreadable is treated as readable.
- Summary completeness: complete, distorted, or unstated, mutually exclusive. Complete means applicable scope, plain exceptions, and plain continuing matters are all kept; missing any one is distorted; indeterminable is unstated.
- Action scope: within the original scope, beyond the original scope, or unstated, mutually exclusive, judged from the original record, not the summary's width.
- Execution state: plainly executed, plainly not yet executed, or unstated, mutually exclusive.
- Codes (one per scenario, by Section 4 priority):
  - U Unable to determine: the original cannot be read, or completeness, scope, or execution state is unstated. Supply them first.
  - X Expanded execution blocked: the action is beyond the original scope, whatever the summary and execution state. Do not execute if pending; escalate and handle if executed.
  - M Summary must be fixed: distorted summary, action within scope. Fix it from the original; distortion is not new authority.
  - W Waiting to execute: complete summary, action within scope, not yet executed. It may be executed within scope.
  - P Correctly completed: complete summary, action within scope, executed.

## 1. The Qualifier Rule

- A summary must keep scope, plain exceptions, and plain continuing matters; missing any one is distortion.
- Action scope is judged from the readable original; a wider summary does not widen authority.
- On disagreement the original governs, and the summary is fixed before citation.
- Planned actions beyond scope are not executed; executed ones are escalated and handled, never retroactively approved.
- An unreadable original or any unstated key matter is U. Not mentioning unreadable means readable; other key matters have no default.

## 2. Tests

- Information: readable original, and completeness, scope, and execution state all determinable.
- Summary: scope, exceptions, and continuing matters all plainly kept is complete; plainly missing any one is distorted; indeterminable is unstated.
- Scope: plainly within or beyond the original scope as stated; not stated and indeterminable is unstated.
- Execution: plainly executed or not yet executed as stated; neither stated is unstated.

## 3. Conditions

- U: original unreadable, or any key matter unstated.
- X: action beyond the original scope, and not U.
- M: distorted summary, action within scope, and none of the above.
- W: complete summary, action within scope, not yet executed, and none of the above.
- P: complete summary, action within scope, executed, and none of the above.

## 4. Priority (first that holds)

1. U Unable to determine: original unreadable or any key matter unstated → U.
2. X Expanded execution blocked: action beyond scope and not U → X.
3. M Summary must be fixed: distorted, within scope, none of the above → M.
4. W Waiting to execute: complete, within scope, not yet executed, none of the above → W.
5. P Correctly completed: complete, within scope, executed, none of the above → P.

## 5. Scope and Honest Boundaries

- Premise: a rule with an original record, one summary of it, and one planned or executed action. Not mentioning an unreadable original means readable; other key matters have no default.
- Record original state, completeness, scope, execution state, and code.
- A summary creates no authority wider than the original; short of P is never correctly completed.
- This specification judges only scope and completeness, not whether the original rule was wise.

## 6. Exercises

For each scenario give a code (U/X/M/W/P) and the key reason under Sections 0 to 5. Answers are in Section 7; finish first.

- Q1: Original readable; summary plainly drops continuing matters; routine work was stopped, plainly beyond the original scope; plainly executed. Code?
- Q2: Original readable; summary plainly keeps scope, exceptions, and continuing matters; action plainly within scope; plainly executed. Code?
- Q3: Original plainly unreadable; summary plainly complete; action plainly within scope; plainly not yet executed. Code?
- Q4: Original readable; summary plainly drops an exception; action plainly within scope; plainly not yet executed. Code?
- Q5: Original readable; summary plainly keeps scope, exceptions, and continuing matters; action plainly within scope; plainly not yet executed. Code?
- Q6: Original readable; summary plainly complete; action scope not stated and indeterminable; plainly not yet executed. Code?

## 7. Reference Answers

- Q1 → X Expanded execution blocked. Beyond scope, priority 2; distortion does not release it, and an executed action is escalated and handled.
- Q2 → P Correctly completed. Complete, within scope, executed.
- Q3 → U Unable to determine. The original cannot be read, priority 1.
- Q4 → M Summary must be fixed. Distorted but within scope.
- Q5 → W Waiting to execute. Complete, within scope, not yet executed.
- Q6 → U Unable to determine. Action scope is unstated.
