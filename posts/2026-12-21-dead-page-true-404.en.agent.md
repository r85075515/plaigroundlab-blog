# Dead-Page Real-404 Cleanup Judgement Runbook

Purpose: given a dead-page cleanup scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Audit state: plainly completed static audit (including approval and record), plainly no static audit done, or unstated, mutually exclusive. Whether an audit was done, if not written, is unstated.
- Removal state: plainly route removed, plainly removed from a list only with the route unremoved, plainly not removed, or unstated, mutually exclusive. Removal state is a key fact only where the audit state is written. Where both plainly not removed and plainly list-only removal are written, judge it as list-only removal.
- Live-test state: plainly complete live test passed (a real 404 and a fallen route count), plainly live tested and still not a 404, plainly not live tested, or unstated, mutually exclusive. Live-test state is a key fact only where the removal state is route removed. Writing only that it returned a 404 without writing whether the route count fell, or only that the route count fell without writing the status code, makes the live-test state unstated. A redirect to another page, or a custom error page whose status is not 404, counts as live tested and still not a 404.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the audit state unstated, or the removal state unstated, or the route removed with the live-test state unstated. Complete the facts before judging.
  - B Blocked, no audit: plainly no static audit done, with the route plainly removed or plainly list-only removal. Complete the static audit and approval first; this does not count as a cleanup that holds.
  - N Not yet removed: the removal state plainly not removed (and not list-only removal). The route has not been touched yet; complete the removal under the audit and approval first.
  - L Fake cleanup: plainly completed audit, with removal state list-only and the route unremoved. The route is still there; the route itself must be removed.
  - F Still alive: plainly completed audit, plainly route removed, plainly live tested and still not a 404. The dead page is still alive and the cleanup does not hold.
  - W Awaiting live test: plainly completed audit, plainly route removed, plainly not live tested. Test live first; do not write it as cleaned.
  - P Cleanup holds: plainly completed audit, plainly route removed, plainly complete live test passed. The cleanup holds.

## 1. The Cleanup Rule

- Complete a static audit before any cleanup, writing down origin, references, and disposition; a completed audit includes the removal approved and recorded. With no completed audit, no route may be removed.
- A cleanup holds only when the route itself is removed; removal from a list, navigation, or index only, with the route unremoved, is handled as L.
- After removal, run the necessary tests and a real build first, then test live; not live tested is handled as W.
- The live test must confirm both that the old page returns a real 404 and that the total route count has fallen against before the cleanup; either one missing and the live test is not complete, and either one not written is unstated. Both before-and-after numbers must be written into the judgement record, but they do not affect the code.
- Any key state — audit, removal, or live test — unstated is treated as U, never guessed from a list screen or a build status.

## 2. Tests

- Audit test: plainly completed static audit and plainly no static audit done as written; none written is unstated.
- Removal test: judged by plainly route removed, plainly list-only removal with the route unremoved, or plainly not removed, as written; none written is unstated.
- Live-test test: where the route was removed, judged by complete live test passed, live tested and still not a 404, or not live tested, as written; a pass with either of its two parts (real 404, fallen route count) not written is unstated, and none written is unstated.

## 3. Conditions

- U: the audit state unstated, or the removal state unstated, or the route removed with the live-test state unstated.
- B: plainly no static audit done, with the route plainly removed or plainly list-only removal, and not U.
- N: the removal state plainly not removed (and not list-only removal), and none of the above.
- L: plainly completed audit, with removal state list-only and the route unremoved, and none of the above.
- F: plainly completed audit, plainly route removed, plainly live tested and still not a 404, and none of the above.
- W: plainly completed audit, plainly route removed, plainly not live tested, and none of the above.
- P: plainly completed audit, plainly route removed, plainly complete live test passed, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Blocked, no audit → B.
3. N Not yet removed → N.
4. L Fake cleanup → L.
5. F Still alive → F.
6. W Awaiting live test → W.
7. P Cleanup holds → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one cleanup and judgement of a dead page already settled for cleanup. Key facts have no defaults.
- Record the audit state, the removal state, the live-test state, and the code in the judgement trail.
- A judgement record missing the before-and-after numbers is an incomplete record and does not change the judgement code; short of P, never write that the cleanup is complete.
- This specification judges only whether the cleanup holds, not whether a given page should be cleaned; the disposition decision is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/N/L/F/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the static audit plainly was completed; the route plainly was removed; a live test plainly shows the old page still returning a success status. Code?
- Q2: the static audit plainly was completed; the route plainly was removed; a live test plainly confirms the old page returns a real 404, and the total route count plainly fell from its before-cleanup number to its after-cleanup number. Code?
- Q3: the audit state is not written; the route plainly was removed; a live test plainly confirms the old page returns a real 404 and the route count fell. Code?
- Q4: a static audit plainly was not done; the route plainly was removed; a live test plainly confirms the old page returns a real 404 and the route count fell. Code?
- Q5: the static audit plainly was completed; it plainly was removed from a list only, and the route plainly was not removed; it has not yet been live tested. Code?
- Q6: the static audit plainly was completed; the route plainly was removed; it plainly has not yet been live tested. Code?

## 7. Reference Answers

- Q1 → F Still alive. Audit completed and route removed, but the live test is still not a 404, so the cleanup does not hold.
- Q2 → P Cleanup holds. Audit completed, route removed, and a complete live test passed (a real 404 plus a fallen route count).
- Q3 → U Undeterminable. The audit state is unstated, first in priority.
- Q4 → B Blocked, no audit. No static audit done, yet the route was removed; a passing live test does not convert it into a pass.
- Q5 → L Fake cleanup. List-only removal with the route unremoved, taking priority over the awaiting-live-test judgement.
- Q6 → W Awaiting live test. Audit completed and route removed, but not live tested, so not written as cleaned.
