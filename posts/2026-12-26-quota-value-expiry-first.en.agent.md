# Quota-Value-and-Expiry Assignment Judgement Runbook

Purpose: given a quota-assignment scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Classification state: plainly classification is complete (every job awaiting assignment has been marked irreplaceable or replaceable), plainly classification is not complete (unclassified, or only part of the jobs marked), or unstated, mutually exclusive. Writing only that there is a lot of quota or a lot of work, without writing whether classification was made, makes the classification state unstated. Irreplaceable means only one kind of high-value capacity can do it; replaceable means other capacity can also do it, judged by capability, not by convenience.
- Assignment state: plainly the correct assignment (high-value does only irreplaceable work, and replaceable work is carried first by soon-expiring or general capacity), plainly precious misuse (high-value assigned to replaceable work), plainly expiry inverted (high-value not misused, yet replaceable work used unexpired capacity and soon-expiring capacity sat idle), plainly no assignment yet, or unstated, mutually exclusive. The assignment state is a key fact only where the classification state is complete; classification complete without writing which kind of assignment applies makes the assignment state unstated. No assignment yet is itself a plain fact, not unstated. Where a scenario matches the surface descriptions of both precious misuse and expiry inverted, the assignment state is judged as precious misuse, because precious misuse precedes expiry inverted in priority.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the classification state unstated, or classified with the assignment state unstated, or unclassified with no assignment yet, or an assignment combination that falls under none of the other codes. Complete the facts before judging.
  - B Assigned before classification: plainly classification is not complete, and plainly an assignment has already been made (assignment to any capacity belongs here). Block the assignment and complete the classification first.
  - M Precious misuse: plainly classified, plainly the assignment state is precious misuse. Block the misuse and reassign the replaceable work to soon-expiring or general capacity.
  - D Expiry inverted: plainly classified, plainly the assignment state is expiry inverted (and not precious misuse). Change it so soon-expiring capacity is burned first.
  - W Awaiting assignment: plainly classified, plainly no assignment yet. Complete the assignment by value and expiry.
  - P Correct assignment: plainly classified, plainly the assignment state is the correct assignment. The assignment is correct; carry it out as written.

## 1. The Assignment Rule

- Classify before assigning: each job completes classification before assignment, before any assignment may be made; assigning before classification is complete is handled as B.
- High-value does only irreplaceable work: high-value quota may be assigned only to irreplaceable work; assigning it to replaceable work is handled as M.
- Burn the soon-expiring first: replaceable work is assigned first to soon-expiring capacity or general capacity; using unexpired capacity while soon-expiring capacity sits idle is handled as D.
- The expiry order does not overturn the value order: burning the soon-expiring first applies only to the choice of capacity for replaceable work; irreplaceable work is still carried by high-value quota.
- No assignment yet is handled as awaiting assignment: classified with no assignment yet is handled as W.
- Do not force a judgement when unstated: any key fact — classification or assignment — unstated is handled as U, and classification is never guessed from the volume of work or quota.

## 2. Tests

- Classification test: judged by plainly classification complete, or plainly classification not complete, as written; none written is unstated.
- Assignment test: where classified, judged by plainly the correct assignment, plainly precious misuse, plainly expiry inverted, or plainly no assignment yet, as written; none written is unstated. A scenario matching the surface descriptions of both precious misuse and expiry inverted is judged as precious misuse.

## 3. Conditions

- U: the classification state unstated, or classified with the assignment state unstated, or unclassified with no assignment yet, or an assignment combination that falls under none of the other codes.
- B: plainly classification is not complete, and plainly an assignment has already been made, and not U.
- M: plainly classified, plainly the assignment state is precious misuse, and none of the above.
- D: plainly classified, plainly the assignment state is expiry inverted (and not precious misuse), and none of the above.
- W: plainly classified, plainly no assignment yet, and none of the above.
- P: plainly classified, plainly the assignment state is the correct assignment, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Assigned before classification → B.
3. M Precious misuse → M.
4. D Expiry inverted → D.
5. W Awaiting assignment → W.
6. P Correct assignment → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one quota-assignment judgement involving at least one kind of high-value capacity and at least one job awaiting assignment. Key facts have no defaults. General scheduling unrelated to quota assignment, and quota purchasing decisions, are outside this specification.
- Record the classification state, the assignment state, and the code in the judgement trail, and write each job's classification and carrying capacity into the judgement record; a record missing one job's expiry time is an incomplete record and does not change the judgement code.
- Short of P, never write that the assignment is correct.
- This specification judges only whether the assignment is on target, not how much quota in total should be bought or ordered; quota purchasing is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/M/D/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: classification plainly is complete and every job awaiting assignment plainly has been marked irreplaceable or replaceable; the assignment plainly is high-value doing only irreplaceable work, and replaceable work plainly is carried first by soon-expiring capacity, burned first. Code?
- Q2: classification plainly is complete and every job awaiting assignment plainly has been marked irreplaceable or replaceable; high-value plainly is assigned to replaceable work; the expiry order for replaceable work plainly is correct, with soon-expiring capacity burned first. Code?
- Q3: it is written only that there is a lot of quota and a lot of work; whether classification was completed is not written. Code?
- Q4: classification plainly is not complete and only part of the jobs were marked; an assignment plainly has already been made, assigning one of the jobs to a capacity. Code?
- Q5: classification plainly is complete and every job awaiting assignment plainly has been marked irreplaceable or replaceable; plainly there is no assignment at all yet. Code?
- Q6: classification plainly is complete and every job awaiting assignment plainly has been marked irreplaceable or replaceable; high-value plainly does only irreplaceable work and plainly is not assigned to replaceable work; replaceable work plainly used unexpired capacity, and soon-expiring capacity plainly sat idle. Code?

## 7. Reference Answers

- Q1 → P Correct assignment. Classified, high-value does only irreplaceable work, and soon-expiring capacity is burned first on replaceable work — both together, and the assignment is correct.
- Q2 → M Precious misuse. Classified, yet high-value is assigned to replaceable work, handled as precious misuse blocked; a correct expiry order does not rejudge it as P, because P holds only where high-value does only irreplaceable work, and M precedes P in priority.
- Q3 → U Undeterminable. The classification state is unstated, first in priority; writing only that quota and work are plentiful is not the same as classification being complete.
- Q4 → B Assigned before classification. Classification not complete, yet an assignment has already been made, handled as assigned before classification blocked, with classification completed first; it is not rejudged under another code, because every other code holds only where classification is complete.
- Q5 → W Awaiting assignment. Classified, with no assignment yet; complete the assignment by value and expiry, and do not write it as already assigned.
- Q6 → D Expiry inverted. Classified, high-value not misused, yet replaceable work used unexpired capacity and soon-expiring capacity sat idle, handled as expiry inverted and changed so the soon-expiring is burned first; it is not rejudged as M, because high-value plainly is not assigned to replaceable work.
