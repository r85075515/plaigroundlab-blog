# File Handoff Locker Judgement Runbook

Purpose: given a file-handoff scenario, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the locker handoff rules of Section 1 and the conditions of Section 3; conditions a scenario does not mention are taken to meet the premises of Section 5, and facts stated in plain words are judged as stated.

## 0. Definitions and Result Codes

- Agreed shared location: the location in the shared cloud folder both sides agreed on beforehand, accessible to both; the shared location in this specification always means that agreed location, and some other shared location does not count.
- Actual placement: the file actually landing in the agreed shared location; a file only on a local machine, only in some other location, or only said to have been sent, is not actual placement.
- Opens: the file can be opened, and is not damaged or incomplete; a scenario that states in plain words that it opens, with no mention of damage or incompleteness, is taken to meet this definition.
- Dedicated pickup steps: extra pickup steps required although the shared folder is usable — for example a dedicated pickup code, manual release, a new tool or a new account, or a flow built just for a single handoff; simply placing the file in the shared location and telling the location is not a dedicated pickup step.
- Exact location told: the other side has been told the exact location from which the file can be found directly; a scenario that does not mention telling the location is taken to have told it, and only a plainly missing telling counts as not told.
- Handoff established: only where all three hold — the file actually in the agreed shared location, opening, and the other side told the exact location.
- Result codes (exactly one per scenario, by the priority order of Section 4):
  - U Undetermined: the record cannot be read, or whether the file is in the shared location is unstated, or the file is already in the shared location but whether it opens is unstated, so the judgement cannot be completed. Never force a judgement — complete the record, the location, and the openability first.
  - O Over-design blocked: the file has not yet been placed in the shared location, and the plan still requires extra dedicated pickup steps although the shared folder is usable. Block the complicated pickup and go by locker instead — place the file directly in the shared location and tell the location.
  - F False handoff: the handoff has been claimed complete, but the file is not in the agreed shared location. Correct it to not yet handed off, place the file actually in the agreed shared location, then judge again.
  - B In the locker but will not open: the file is in the shared location, but will not open, is damaged, or is incomplete. Replace it with a file that opens and is complete, then judge again.
  - N Location not told: the file is in the shared location and opens, but plainly the other side was not told the exact location. First make up the telling of the exact location, then judge again.
  - W Waiting to be placed: the file has not yet been placed, no completion has been claimed, and the plan is simply to place it in the shared location with no dedicated pickup steps. Place it in the shared location as planned and tell the location.
  - P Handoff established: the file is actually in the agreed shared location, opens, and the exact location has been told. The handoff holds — the other side picks it up by location.

## 1. Locker Handoff Rules

- The locker is the proper route: where both sides already have an agreed shared cloud folder and both can access it, the sender places the file directly in the agreed shared location and the recipient picks it up by the exact location told; a scenario that does not mention the shared folder is taken to meet this premise.
- No complicated pickup: where the shared folder is usable, a single handoff gets no extra dedicated pickup steps — for example a dedicated pickup code, manual release, a new tool or a new account, or a flow built just for that one handoff; such a plan, while the file has not yet been placed, is always blocked in favour of the locker. O is limited to a file not yet placed.
- Trust the actual location, not the claim: a handoff is measured by the file actually landing in the agreed shared location; a file only on a local machine, only in some other location, or only said to have been sent, counts as not yet placed in the agreed shared location.
- It counts as handed over only if it opens: being in the shared location is not enough — the file must open, and must not be damaged or incomplete; a file already in the shared location whose openability is unstated must not be guessed at, and is handled as undetermined.
- Tell the exact location after placing: once the file is placed, tell the other side the exact location from which the file can be found directly; where plainly it was not told, make up the telling first, then judge again.
- Keep the unstated and the defaults apart: an unreadable record, whether the file is in the shared location unstated, or the file already in the shared location with its openability unstated, is handled as undetermined; a scenario that does not mention telling the location is taken to have told it, one that does not mention dedicated pickup steps is taken to have none with the plan treated as simple placement, and one that does not mention a claim of completion is taken to have claimed none.
- Judge as of judgement time: the actual location, openability, and telling state at judgement time decide; a file already placed is judged by its actual state and is never O, and only a file not yet placed brings the plan and the claim into turn.

## 2. Validity Tests

- Information test: the record can be read (a scenario that does not mention it being unreadable is taken to have a readable record), the scenario states in plain words whether the file is in the shared location, and, where it already is, whether it opens is stated in plain words too; a plainly unreadable record, or anything unstated, counts as unstated.
- Location test: the file actually landing in the agreed shared location passes actual placement; a file only on a local machine, only in some other location, or only said to have been sent, fails it.
- Openability test: where the file is in the shared location, plainly opening with no mention of damage or incompleteness passes; plainly not opening, damaged, or incomplete fails; openability unstated counts as unstated.
- Over-design test: the file not yet placed, the shared folder usable (a scenario that does not mention it is taken to have a usable folder), and the plan plainly requiring extra dedicated pickup steps, passes over-design; dedicated pickup steps not mentioned are taken as none, and simply placing the file in the shared location and telling the location fails over-design.
- Claim test: a handoff plainly claimed complete passes the claim; a claim of completion not mentioned is taken as no claim, and plainly no claim of completion fails it.
- Telling test: the other side told the exact location passes; a scenario that does not mention telling the location is taken under Section 5 to have told it, and a plainly missing telling fails this test.

## 3. Conditions for Each Judgement

- U holds only when the record cannot be read, or whether the file is in the shared location is unstated, or the file is already in the shared location but whether it opens is unstated, so the judgement under Section 1 cannot be completed.
- O holds only when the file has not yet been placed in the shared location and the plan still requires extra dedicated pickup steps although the shared folder is usable, and the case is not U.
- F holds only when the handoff has been claimed complete but the file is not in the agreed shared location, and the case is not U or O.
- B holds only when the file is in the shared location but will not open, is damaged, or is incomplete, and none of the above applies.
- N holds only when the file is in the shared location and opens but plainly the other side was not told the exact location, and none of the above applies.
- W holds only when the file has not yet been placed, no completion has been claimed, and the plan is simply to place it in the shared location with no dedicated pickup steps, and none of the above applies.
- P holds only when the file is actually in the agreed shared location, opens, and the exact location has been told, and none of the above applies.

## 4. Judgement Order (Priority; Take the First That Holds)

Check each scenario in order and take the first code that holds; conditions a scenario does not mention are taken to meet the premises, and facts stated in plain words are judged as stated:

1. U Undetermined: the record cannot be read, or whether the file is in the shared location is unstated, or the file is already in the shared location but whether it opens is unstated → U; never force a judgement — complete the record, the location, and the openability first.
2. O Over-design blocked: the file has not yet been placed in the shared location, and the plan still requires extra dedicated pickup steps although the shared folder is usable, and not U → O; block the complicated pickup and go by locker instead — place the file directly in the shared location and tell the location.
3. F False handoff: the handoff has been claimed complete, but the file is not in the agreed shared location, and not U or O → F; correct it to not yet handed off, place the file actually in the agreed shared location, then judge again.
4. B In the locker but will not open: the file is in the shared location, but will not open, is damaged, or is incomplete, and none of the above → B; replace it with a file that opens and is complete, then judge again.
5. N Location not told: the file is in the shared location and opens, but plainly the other side was not told the exact location, and none of the above → N; first make up the telling of the exact location, then judge again.
6. W Waiting to be placed: the file has not yet been placed, no completion has been claimed, and the plan is simply to place it in the shared location with no dedicated pickup steps, and none of the above → W; place it in the shared location as planned and tell the location.
7. P Handoff established: the file is actually in the agreed shared location, opens, and the exact location has been told, and none of the above → P; the handoff holds — the other side picks it up by location.

## 5. Scope and Honest Boundaries

- Premise: this specification premises one file handoff awaiting judgement, with an agreed shared cloud folder both sides already have and both can access. A scenario that does not mention the shared folder is taken to meet this premise, a record not mentioned as unreadable is taken as readable, telling the location not mentioned as told, dedicated pickup steps not mentioned as none with the plan treated as simple placement, and a claim of completion not mentioned as no claim; a plainly unreadable record, or whether the file is in the shared location plainly unstated, or the file already in the shared location with its openability unstated, is U under Section 3.
- The judgement trail is recorded: every handoff judgement records the file, the agreed shared location, whether it was actually placed, whether it opens, whether the exact location was told, and the result code; "sent" alone is not a completed record.
- A claim never upgrades: the same "sent" quoted many times, or a flow written ever so formally, does not become a file actually landing in the shared location; repetition and formality do not change the state of the object itself.
- Anything short of an established handoff is never written as handed off: U is written as undetermined with the missing items, O as over-design blocked with the go-by-locker handling, F as a false handoff with where the file actually is, B as in the locker but will not open with the damage or incompleteness, N as location not told with the telling still owed, W as waiting to be placed with the simple placement plan.
- The judgement ends at the handoff: this specification judges whether the file was actually handed over to the agreed shared location, whether it opens, and whether the location was told, not the quality of the file's contents, and not whether the other side used it afterwards; those are handled separately.

## 6. Judgement Exercises (Self-Test)

For each scenario below, give, under Sections 0 to 5: the result code (U / O / F / B / N / W / P) and the key reason. Answers are in Section 7; finish first, then compare. Conditions not specially noted in this section are taken to meet the premises; facts stated in plain words are judged as stated.

- Q1: The record can be read, and the shared cloud folder both sides agreed on is usable and accessible to both; the file has actually landed in the agreed shared location, plainly opens and is complete, and the other side has been told the exact location. What is the code?
- Q2: The record can be read, and the shared cloud folder both sides agreed on is usable and accessible to both; the team has claimed the handoff complete, but the file is only on a local machine, not in the agreed shared location, and the plan has no dedicated pickup steps. What is the code?
- Q3: The record can be read, and the shared cloud folder both sides agreed on is usable and accessible to both; the file has not yet been placed in the shared location, no completion has been claimed, and the plan still requires a dedicated pickup code and manual release before pickup is allowed. What is the code?
- Q4: The record can be read, the file has actually landed in the agreed shared location, and plainly opens and is complete; but plainly the other side was not told the exact location. What is the code?
- Q5: The record can be read, the file has actually landed in the agreed shared location, and the other side has been told the exact location; but the file is plainly damaged and will not open. What is the code?
- Q6: The record can be read, and the shared cloud folder both sides agreed on is usable and accessible to both; the file has not yet been placed in the shared location, no completion has been claimed, and the plan is simply to place it in the shared location and tell the location, with no dedicated pickup steps. What is the code?
- Q7: The record can be read, the file has actually landed in the agreed shared location, and the other side has been told the exact location; but whether the file opens is not stated in plain words. What is the code?

## 7. Reference Answers

- Q1 → P Handoff established. The file is actually in the agreed shared location, opens, and the exact location has been told; by position 7 of Section 4 the code is P: the handoff holds — the other side picks it up by location.
- Q2 → F False handoff. The handoff has been claimed complete, yet the file is only on a local machine, not in the agreed shared location, with no dedicated pickup steps; by position 3 of Section 4 the code is F: correct it to not yet handed off, place the file actually in the agreed shared location, then judge again.
- Q3 → O Over-design blocked. The file has not yet been placed, and although the shared folder is usable the plan still requires a dedicated pickup code and manual release; by position 2 of Section 4 the code is O: block the complicated pickup, go by locker instead, and place the file directly in the shared location and tell the location.
- Q4 → N Location not told. The file is in the shared location and opens, but plainly the other side was not told the exact location; by position 5 of Section 4 the code is N: first make up the telling of the exact location, then judge again.
- Q5 → B In the locker but will not open. The file is in the shared location but plainly damaged and will not open; by position 4 of Section 4 the code is B: replace it with a file that opens and is complete, then judge again.
- Q6 → W Waiting to be placed. The file has not yet been placed, no completion has been claimed, and the plan is simple placement with no dedicated pickup steps; by position 6 of Section 4 the code is W: place it in the shared location as planned and tell the location.
- Q7 → U Undetermined. The file is already in the shared location, but whether it opens is unstated; by position 1 of Section 4 the code is U: never force a judgement — complete the openability first.
