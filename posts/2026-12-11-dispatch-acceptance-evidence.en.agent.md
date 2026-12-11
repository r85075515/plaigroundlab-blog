# Dispatch Acceptance Executor-Evidence Judgement Runbook

Purpose: given a dispatch-acceptance scenario, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the acceptance rules of Section 1 and the conditions of Section 3; conditions a scenario does not mention are taken to meet the premises of Section 5, and facts stated in plain words are judged as stated.

## 0. Definitions and Result Codes

- Evidence from the executor itself: an acceptance record in the executor's own channel, or a formal start-of-work report from the executor itself, corresponding to this task; messages sent on its behalf by a pipeline, a chat room, or an automated mechanism are not such evidence.
- Pipeline reply: a dispatch pipeline's accepted, a chat room's instant received or accepted, an automated confirmation message; it proves delivery only and is never acceptance evidence.
- Acceptance holds: only where evidence from the executor itself exists and corresponds to this task; with only a pipeline reply, or not even that, acceptance does not hold.
- Acceptance deadline: the deadline the dispatch declares in plain words; not past it at judgement time is within the deadline, past it is overdue. Undeclared counts as deadline unstated.
- Reporting the acceptance status: at dispatch, the principal was told it was dispatched, the acceptance status at that time, and the declared deadline; missing any of the three, or no report at all, counts as not reported.
- Result codes (exactly one per scenario, by the priority order of Section 4):
  - U Undetermined: the acceptance record cannot be read, or whether the dispatch was sent or whether evidence from the executor itself exists is unstated, or there is no such evidence and the acceptance deadline is undeclared or whether it is overdue is unstated, so the judgement cannot be completed. Never force a judgement — complete the record and the deadline first.
  - O Overdue without executor evidence: there is no evidence from the executor itself, and judgement time is past the deadline the dispatch declared. No more quiet waiting — escalate the chase or start the backup, and record the fact of being overdue.
  - R Acceptance status not reported: the dispatch was sent, and plainly the acceptance status was not reported to the principal at dispatch. First make up the report — dispatched, acceptance status, and deadline — then judge again.
  - A Pipeline false acceptance: there is no evidence from the executor itself, the deadline has not passed, yet the task has been claimed or recorded as accepted on evidence amounting at most to a pipeline reply. Correct it to not accepted and keep chasing the executor's own evidence.
  - W Waiting for executor evidence: there is no evidence from the executor itself, the deadline has not passed, no acceptance has been claimed, and the task is being waited on or chased. Wait and chase against the declared deadline, turning to O once it passes.
  - P Executor evidence established: evidence from the executor itself exists and corresponds to this task. Acceptance holds — track execution by the task's progress.

## 1. Acceptance Rules

- Delivery is not acceptance: a dispatch pipeline replying accepted, a chat room instantly replying received or accepted, and automated confirmation messages prove only that the message reached the pipeline, not that the executor itself has woken and taken the job.
- Acceptance means evidence from the executor itself: there are only two kinds — an acceptance record left in the executor's own channel, or a formal start-of-work report issued by the executor itself; both must correspond to this task.
- Every dispatch declares an acceptance deadline: judgement is bounded by the deadline the dispatch declares in plain words; with no declared deadline and no evidence from the executor itself, still waiting cannot be told from already overdue, and the case is handled as undetermined. Where such evidence already exists, the deadline does not affect acceptance.
- Overdue means escalation: still no evidence from the executor itself past the declared deadline must not be met with quiet waiting — escalate the chase or start a backup executor, and record the fact of being overdue.
- Report at the moment of dispatch: as the dispatch goes out, report to the principal that it was dispatched, the acceptance status at that time, and the declared deadline; dispatching in silence, or waiting until there is a result, counts as not reporting the acceptance status.
- Judge as of judgement time: where evidence from the executor itself appears only after the deadline, its existence at judgement time is judged as existence; the overdue history is recorded separately and never rewritten as on-time acceptance.

## 2. Validity Tests

- Existence test: the acceptance record can be read, and the scenario states in plain words whether the dispatch was sent and whether evidence from the executor itself exists; an unreadable record or anything unstated counts as unstated.
- Executor test: the evidence is an acceptance record in the executor's own channel or a formal start-of-work report from the executor itself, corresponding to this task; a pipeline reply, a chat room's instant reply, and an automated confirmation message all fail this test.
- Deadline test: where there is no evidence from the executor itself, the dispatch has declared an acceptance deadline and whether judgement time is past it is stated in plain words; undeclared, or overdue status unstated, counts as deadline unstated.
- Report test: at dispatch, the principal was told it was dispatched, the acceptance status at that time, and the declared deadline; a scenario that does not mention the report is taken under Section 5 to have reported, and a plainly missing report fails this test.
- Claim test: where there is no evidence from the executor itself, a task claimed or recorded as accepted passes the false-acceptance claim; no claim of acceptance, written only as waiting or being chased, fails it.

## 3. Conditions for Each Judgement

- U holds only when the record cannot be read, or whether the dispatch was sent or executor evidence exists is unstated, or there is no such evidence and the deadline is undeclared or overdue status unstated, so the judgement under Section 1 cannot be completed.
- O holds only when there is no evidence from the executor itself and the declared deadline has passed, and the case is not U.
- R holds only when the dispatch was sent and plainly the acceptance status was not reported to the principal, and the case is not U or O.
- A holds only when there is no evidence from the executor itself, the deadline has not passed, yet the task has been claimed or recorded as accepted on at most a pipeline reply, and the case is not U, O, or R.
- W holds only when there is no evidence from the executor itself, the deadline has not passed, and no acceptance has been claimed, and none of the above applies.
- P holds only when evidence from the executor itself exists and corresponds to this task, and none of the above applies.

## 4. Judgement Order (Priority; Take the First That Holds)

Check each scenario in order and take the first code that holds; conditions a scenario does not mention are taken to meet the premises, and facts stated in plain words are judged as stated:

1. U Undetermined: the record cannot be read, or whether the dispatch was sent or executor evidence exists is unstated, or no such evidence and the deadline undeclared or overdue status unstated → U; never force a judgement — complete the record and the deadline first.
2. O Overdue without executor evidence: no evidence from the executor itself and past the declared deadline, and not U → O; no more quiet waiting — escalate the chase or start the backup, and record the fact of being overdue.
3. R Acceptance status not reported: the dispatch was sent and plainly the acceptance status was not reported to the principal, and not U or O → R; first make up the report — dispatched, acceptance status, and deadline — then judge again.
4. A Pipeline false acceptance: no evidence from the executor itself, within the deadline, yet claimed or recorded as accepted, and none of the above → A; correct it to not accepted and keep chasing the executor's own evidence.
5. W Waiting for executor evidence: no evidence from the executor itself, within the deadline, no acceptance claimed, and none of the above → W; wait and chase against the declared deadline, turning to O once it passes.
6. P Executor evidence established: evidence from the executor itself exists and corresponds to this task, and none of the above → P; acceptance holds — track execution by the task's progress.

## 5. Scope and Honest Boundaries

- Premise: this specification premises one dispatch awaiting judgement, with the acceptance state stated in plain words in the scenario. What a scenario does not mention is taken to hold, a report not mentioned being taken as reported; an unreadable record, or whether the dispatch was sent or executor evidence exists plainly unstated, or no such evidence with the deadline undeclared or overdue status unstated, is U under Section 3.
- The judgement trail is recorded: every dispatch judgement records the task, the source of the executor's own evidence or its absence, the declared deadline, and the result code; "dispatched" alone is not a completed record.
- A pipeline reply never upgrades: the same accepted quoted by many members, or a pipeline resending its confirmation many times, does not become evidence from the executor itself; repetition does not change the nature of evidence.
- Anything short of acceptance is never written as accepted: U is written as undetermined with the missing items, O as overdue without executor evidence with the escalation or backup handling, R as acceptance status not reported with the report still owed, A as pipeline false acceptance with the evidence defect, W as waiting for executor evidence with the declared deadline.
- The judgement ends at acceptance: this specification judges whether the executor itself has taken the task, not execution quality, pace, or the worth of the result; those are handled separately.

## 6. Judgement Exercises (Self-Test)

For each scenario below, give, under Sections 0 to 5: the result code (U / O / R / A / W / P) and the key reason. Answers are in Section 7; finish first, then compare. Conditions not specially noted in this section are taken to meet the premises; facts stated in plain words are judged as stated.

- Q1: A dispatch has been sent with a declared acceptance deadline, and at dispatch the principal was told it was dispatched, the acceptance status at that time, and the deadline; the executor's own channel holds an acceptance record corresponding to this task, and the record can be read. What is the code?
- Q2: A dispatch has been sent with a declared acceptance deadline, and the principal was reported to at dispatch; judgement time is within the deadline, the only evidence is the dispatch pipeline replying accepted and the chat room instantly saying received, no evidence from the executor itself can be found, yet the team has recorded the task as accepted. What is the code?
- Q3: A dispatch has been sent with a declared acceptance deadline, and the principal was reported to at dispatch; judgement time is past the declared deadline, still no evidence from the executor itself can be found, only the pipeline's earlier accepted, with all other information stated in plain words. What is the code?
- Q4: A dispatch has been sent with a declared acceptance deadline, and the executor itself has issued a formal start-of-work report corresponding to this task, the record readable; but at dispatch, plainly, the principal was not told it was dispatched, its acceptance status, or the deadline. What is the code?
- Q5: A dispatch has been sent with a declared acceptance deadline, and the principal was reported to at dispatch; judgement time is within the deadline, there is not yet evidence from the executor itself, the team has claimed no acceptance and is waiting and chasing that evidence, with all other information stated in plain words. What is the code?
- Q6: A scenario arrives for judgement, but the acceptance record cannot be read, and whether evidence from the executor itself exists is not stated in plain words either. What is the code?

## 7. Reference Answers

- Q1 → P Executor evidence established. The acceptance record in the executor's own channel corresponds to this task and the report was made; by position 6 of Section 4 the code is P: acceptance holds — track execution by the task's progress.
- Q2 → A Pipeline false acceptance. No evidence from the executor itself, within the deadline, only pipeline and chat-room replies yet recorded as accepted; by position 4 of Section 4 the code is A: correct it to not accepted and keep chasing the executor's own evidence.
- Q3 → O Overdue without executor evidence. Past the declared deadline and still no evidence from the executor itself; by position 2 of Section 4 the code is O: no more quiet waiting — escalate the chase or start the backup, and record the fact of being overdue.
- Q4 → R Acceptance status not reported. The executor's own evidence holds, but plainly the principal was not reported to at dispatch; by position 3 of Section 4 the code is R: first make up the report — dispatched, acceptance status, and deadline — then judge again.
- Q5 → W Waiting for executor evidence. No evidence from the executor itself, within the deadline, no acceptance claimed; by position 5 of Section 4 the code is W: wait and chase against the declared deadline, turning to O once it passes.
- Q6 → U Undetermined. The record cannot be read and whether executor evidence exists is unstated; by position 1 of Section 4 the code is U: never force a judgement — complete the record and the deadline first.
