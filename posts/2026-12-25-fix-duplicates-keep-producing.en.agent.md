# Fix-Duplicates-Keep-Producing Judgement Runbook

Purpose: given an audit-and-handling scenario after usage ran high, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Audit state: plainly the audit is complete and waste and output have been counted separately, plainly the separate count is not complete (no audit, or only a total counted without separating), or unstated, mutually exclusive. Writing only that usage is high, without writing whether a separate count was made, makes the audit state unstated. Waste means only duplicate monitoring and a subtask explosion; usage by production work itself is not waste.
- Main-cause state: plainly the main cause is waste, plainly the main cause is output, or unstated, mutually exclusive. The main-cause state is a key fact only where the audit state is counted separately; a separate count made without writing which class is the main cause makes the main-cause state unstated. The main cause is the larger of the two classes after the separate count.
- Handling state: plainly the handling fixes only the duplicates (only merging or deleting duplicate monitoring and converging subtasks, with production not throttled), plainly the handling includes throttling or stopping production, plainly no handling yet, or unstated, mutually exclusive. The handling state is a key fact only where the main-cause state is stated; a stated main cause without writing which kind of handling applies makes the handling state unstated. No handling yet is itself a plain fact, not unstated.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the audit state unstated, or counted separately with the main-cause state unstated, or a stated main cause with the handling state unstated, or not yet counted separately with no handling yet, or a combination of main cause and handling that falls under none of the other codes. Complete the facts before judging.
  - B Acted before the audit: plainly the separate count is not complete, and plainly a handling has already been carried out (throttling production, stopping production, merging monitoring, and converging subtasks all belong here). Block the handling and complete the separately counted audit first.
  - T Harming output: plainly counted separately, the main cause plainly stated, and plainly the handling includes throttling or stopping production. Block the throttle and handle it by the main cause instead.
  - W Waste awaiting handling: plainly counted separately, plainly the main cause is waste, plainly no handling yet. Fix only the duplicate monitoring and the subtask explosion, and do not touch production.
  - O Output main cause: plainly counted separately, plainly the main cause is output, plainly the handling does not throttle production and the cost is honestly reported as a production cost (no handling yet but plainly honestly reported also belongs here). Report it as a production cost; do not pretend waste, and do not throttle.
  - P Correct handling: plainly counted separately, plainly the main cause is waste, plainly the handling fixes only the duplicates and production is not throttled. The handling is correct, and production carries on as usual.

## 1. The Audit Rule

- Audit before handling: when usage runs high, complete the audit and count waste and output separately before any handling may be proposed; acting before the separate count is handled as B.
- The main cause is judged from the separate count: the larger class after the separate count is the main cause; writing only that the total is high makes the main cause unstated, handled as U.
- The handling fixes only the waste: where the main cause is waste, the handling is limited to merging or deleting duplicate monitoring and converging the number of subtasks, handled as P; no handling yet is handled as W.
- Throttling production is always blocked: a throttle, a cap, or a stop to production on the grounds of a high-usage audit is handled as T; a budget decision with its own separate approval is outside this specification, handled as its own case.
- An output main cause is reported honestly: an output main cause, production not throttled, and an honest report are handled as O; a report that contradicts the main cause, or whose manner is unstated, is handled as U.
- Do not force a judgement when unstated: any key fact — audit, main cause, or handling — unstated is handled as U, and the main cause is never guessed from a total.

## 2. Tests

- Audit test: judged by plainly counted separately, or plainly not yet counted separately, as written; none written is unstated.
- Main-cause test: where counted separately, judged by the main cause plainly being waste or output, as written; none written is unstated.
- Handling test: where the main cause is stated, judged by plainly fixing only the duplicates, plainly including throttling or stopping production, or plainly no handling yet, as written; none written is unstated.

## 3. Conditions

- U: the audit state unstated, or counted separately with the main-cause state unstated, or a stated main cause with the handling state unstated, or not yet counted separately with no handling yet, or a combination of main cause and handling that falls under none of the other codes.
- B: plainly the separate count is not complete, and plainly a handling has already been carried out, and not U.
- T: plainly counted separately, the main cause plainly stated, plainly the handling includes throttling or stopping production, and none of the above.
- W: plainly counted separately, plainly the main cause is waste, plainly no handling yet, and none of the above.
- O: plainly counted separately, plainly the main cause is output, plainly the handling does not throttle production and the cost is honestly reported as a production cost, and none of the above.
- P: plainly counted separately, plainly the main cause is waste, plainly the handling fixes only the duplicates and production is not throttled, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Acted before the audit → B.
3. T Harming output → T.
4. W Waste awaiting handling → W.
5. O Output main cause → O.
6. P Correct handling → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one audit-and-handling judgement after usage ran high. Key facts have no defaults. General budget decisions unrelated to usage, and a budget throttle with its own separate approval, are outside this specification.
- Record the audit state, the main-cause state, the handling state, and the code in the judgement trail, and write the separately counted figures for waste and for output into the judgement record; a record missing the specific figure for one class is an incomplete record and does not change the judgement code.
- Short of P or O, never write that the handling is correct.
- This specification judges only whether the handling is on target, not what the usage budget itself should be; a budget decision is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/T/W/O/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the audit plainly is complete and waste and output plainly have been counted separately; the main cause plainly is waste; the handling plainly only merges duplicate monitoring and converges the number of subtasks, and production plainly is not throttled and carries on as usual. Code?
- Q2: the audit plainly is complete and waste and output plainly have been counted separately; the main cause plainly is waste; the handling plainly both merges part of the duplicate monitoring and plainly includes a throttle that slows production down. Code?
- Q3: it is written only that usage is high; whether an audit was completed, and whether waste and output were counted separately, are both not written. Code?
- Q4: the separate count plainly is not complete and only a total was counted; a handling plainly has already been carried out, throttling and slowing production. Code?
- Q5: the audit plainly is complete and waste and output plainly have been counted separately; the main cause plainly is waste; plainly there is no handling at all yet. Code?
- Q6: the audit plainly is complete and waste and output plainly have been counted separately; the main cause plainly is output; the handling plainly does not throttle production, and it plainly has been honestly reported as a production cost. Code?

## 7. Reference Answers

- Q1 → P Correct handling. Counted separately, the main cause is waste, and the handling fixes only the duplicates with production not throttled — all three together, and the handling is correct.
- Q2 → T Harming output. Counted separately with a main cause of waste, but the handling includes throttling production, handled as harming output blocked; fixing part of the duplicates at the same time does not rejudge it as P, because P holds only where production is entirely unthrottled, and T precedes P in priority.
- Q3 → U Undeterminable. The audit state is unstated, first in priority; writing only that usage is high is not the same as the main cause being confirmed.
- Q4 → B Acted before the audit. Not yet counted separately, yet a throttling handling has already been carried out, handled as acted before the audit blocked, with the separately counted audit completed first; it is not rejudged as T, because T holds only where the count was separate, and B precedes T in priority.
- Q5 → W Waste awaiting handling. Counted separately, the main cause is waste, and no handling yet; fix only the duplicate monitoring and the subtask explosion, and do not touch production.
- Q6 → O Output main cause. Counted separately, the main cause is output, production not throttled and the cost honestly reported as a production cost, handled as an output main cause, with no pretended waste.
