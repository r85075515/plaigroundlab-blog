# Live-Surface Personal-Check Judgement Runbook

Purpose: given the verification situation of a claimed change to a live surface, produce the single judgement code under this specification. This document is the complete specification: another AI reading only this document can give a unique judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements that rest on the evidence rules in Section 1 and the conditions in Section 3; a condition a situation does not mention is treated as meeting the applicable premise in Section 5, and a fact stated in plain words is judged as stated.

## 0. Definitions and Result Codes

- Live surface: the one page or interface a visitor actually loads and sees, identified by its official address.
- Claimed change: the producer's claim that this surface has been replaced from its old version by a new version; whether the claim holds is what verification judges.
- List of expected key elements: a list written down hard before the check, naming every key element the new version must show and every old marker that must be gone; if the list has not been written down hard, the check has not begun.
- Verifier: the person performing the personal check, who must be someone other than the producer; a producer loading and reporting on their own work is not a personal check.
- Personal check: the verifier personally loads the official address, reads readable actual content, and compares it item by item against the list and the old markers; only when all three steps are present is the check complete. Loading without comparing, or content that cannot be read, does not count as complete.
- Propagation window: the time stated in plain words, at the moment completion is claimed, as needed for build and propagation, running from the claimed completion moment; a change that states no window in plain words is treated as if its window has already elapsed; a window declared only after a load has shown the old version does not hold, and the situation is judged as if the window had already elapsed.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - V Unverified: the verifier has not yet personally loaded the surface, and the only evidence is the producer's self-report, a build status, or a relayed screenshot. It must never be written as live; the verifier loads it in person first, then judges.
  - U Undetermined: the verifier has personally attempted the load, but meets a sign-in wall, an error page, a blank page, or a tool failure, so the actual content cannot be read and the comparison cannot be completed. Stop and judge no pass; clear the blockage first, then check in person.
  - D Recheck pending: the verifier has personally loaded the surface and read its content, the content still shows the old version, but the declared propagation window has not yet elapsed, and the recheck after the window has not yet been completed. Judge neither failure nor pass; load it again once the window has elapsed.
  - O Old version unchanged: the verifier has completed the personal check and its comparison, the propagation window has elapsed (or no window was declared), and the content still matches the old version item by item, with none of the new elements on the list present. The claim does not hold; return it to the producer with the personal-load record attached.
  - M Content mismatch: the verifier has completed the personal check and its comparison, the window has elapsed, the content is readable, but it neither matches the old version item by item nor matches the full new list — some new elements missing, some old markers still present, or wrong content outside the list appearing; any one of these makes it a mismatch. Return it with an item-by-item difference list.
  - P Verified pass: the verifier has completed the personal check and its comparison, the window has elapsed, every item on the list is present, and every old marker is gone. Pass; the claim holds and may be closed.

## 1. Evidence Rules

- Only a personal load counts: whether a live surface has changed is judged solely by the item-by-item comparison result after the verifier personally loads the official address and reads its actual content.
- A self-report is not evidence: the producer's completion report, a successful build status, deployment records, and relayed screenshots prove only that an action happened at the production end, never what the live surface shows right now; all of them count only as leads.
- The verifier must be independent: the person performing the personal check must be someone other than the producer; a producer loading and reporting on their own work is not a personal check.
- Write the list first, then check: before the check begins, the list of expected key elements is written down hard; a load without a list is browsing, not a check.
- Comparison is counted item by item: a pass requires every item on the list present and every old marker gone; matching only part of the list means that part has not passed.

## 2. Classification and Completion Tests

- List test: the list has been written down hard before the check, naming every key element the new version must show and every old marker that must be gone; only then is the list complete. If it has not been written down hard, the check has not begun.
- Personal-check test: the verifier has personally loaded the official address, read readable actual content, and compared it item by item against the list and the old markers; only then is the personal check complete. Loading without comparing, or content that cannot be read, does not count.
- Window test: the window is the one declared in plain words at the moment completion was claimed, running from that moment; a checking moment past the window's end counts as elapsed, and not yet past it counts as not elapsed; no declared window, or one declared afterwards, counts in every case as already elapsed.
- Recheck test: when a load inside the window shows the old version, the verifier has personally loaded the surface again after the window has elapsed and completed the comparison; only then is the recheck complete. The first load alone does not count.
- Pass test: after the window has elapsed, the personal check is complete, every item on the list is present, and every old marker is gone; only then is it a pass. Missing any one item is not a pass.

## 3. Conditions for Each Judgement

- V holds when: the verifier has not yet personally loaded the surface, and the only evidence is the producer's self-report, a build status, or a relayed screenshot.
- U holds when: the verifier has personally attempted the load, but meets a sign-in wall, an error page, a blank page, or a tool failure, so the actual content cannot be read and the comparison cannot be completed, and V does not apply.
- D holds when: the verifier has personally loaded the surface and read its content, the content still shows the old version, but the declared propagation window has not yet elapsed, and the recheck after the window has not yet been completed, and neither V nor U applies.
- O holds when: the verifier has completed the personal check and its comparison, the propagation window has elapsed (or no window was declared), the content still matches the old version item by item with none of the new elements on the list present, and none of the above apply.
- M holds when: the verifier has completed the personal check and its comparison, the window has elapsed, the content is readable, but it neither matches the old version item by item nor matches the full new list, and none of the above apply.
- P holds when: the verifier has completed the personal check and its comparison, the window has elapsed, every item on the list is present and every old marker is gone, and none of the above apply.

## 4. Judgement Order (Priority Order, Take the First That Holds)

For each situation, check in order and take the first code that holds; a condition a situation does not mention is treated as meeting the applicable premise, and a fact stated in plain words is judged as stated:

1. V Unverified: the verifier has not yet personally loaded the surface, and the evidence is only a self-report, a build status, or a relay → V, it must never be written as live; the verifier loads it in person first, then judges.
2. U Undetermined: the verifier has attempted the load, but the content cannot be read because of a sign-in wall, an error, a blank page, or a tool failure, and V does not apply → U, stop and judge no pass; clear the blockage first, then check in person.
3. D Recheck pending: a personal load has been done and the content still shows the old version, but the propagation window has not yet elapsed and the recheck after it has not yet been completed, and neither V nor U applies → D, judge neither failure nor pass; load it again once the window has elapsed.
4. O Old version unchanged: a personal load after the window has elapsed, with the comparison complete, still matches the old version item by item, with none of the new elements present, and none of the above apply → O, the claim does not hold; return it to the producer with the personal-load record attached.
5. M Content mismatch: a personal load after the window has elapsed, with the comparison complete, whose content is neither the full old version nor a new version matching the full list, and none of the above apply → M, return it with an item-by-item difference list; never write it as mostly changed.
6. P Verified pass: a personal load after the window has elapsed, with the comparison complete, every item on the list present, and every old marker gone, and none of the above apply → P, pass; the claim holds and may be closed.

## 5. Scope and Honest Boundaries

- Premise: this specification rests on the premise that a claimed change to a live surface is to be verified, and the states of the list, the window, and the load are listed in plain words in the situation. Anything a situation does not mention is treated as holding; a window a situation does not mention is treated, under the definition in Section 0, as undeclared and therefore already elapsed.
- Keep the judgement trail: every personal check records the load moment, who loaded it, the item-by-item comparison result, and the result code; writing only "confirmed live" never counts as a completed record.
- Say blockage out loud: a situation judged U must state the items that are walled, in error, blank, or tool-failed, and never substitute "it should have changed" for evidence.
- Anything short of a pass must never be written as live: a situation that does not reach P must never be written as live; V is written as unverified with its existing leads, U as undetermined with its blocked items, D as recheck pending with its window end, O as old version unchanged with its personal-load record, and M as a content mismatch with its item-by-item difference list.
- Judgement reaches only this one surface: this specification judges the present content of the one live surface whose change was claimed; it does not judge other pages, backend data, or production-end records, which are verified separately, outside this specification.

## 6. Judgement Exercises (For Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (V / U / D / O / M / P) and the key reason. The answers are in Section 7; finish first, then compare. A condition not specially noted in this section is treated as meeting the applicable premise; a fact stated in plain words in a situation is judged as stated.

- Q1: The producer reports the replacement complete and the build shows success, but the verifier has not yet personally loaded the surface, and the only material at hand is that report and the build status. Question: what is the code?
- Q2: The verifier personally attempts to load the surface but runs into a sign-in wall; the actual content cannot be read, and the comparison cannot be completed. Question: what is the code?
- Q3: The verifier has personally loaded the surface and read its content, and the content still shows the old version; this change declared a propagation window in plain words at the moment completion was claimed, that window has not yet elapsed, and the recheck after the window has not yet been completed. Question: what is the code?
- Q4: The verifier has personally loaded the surface and completed the item-by-item comparison, and the propagation window has already elapsed; the content still matches the old version item by item, and none of the new elements on the list has appeared. Question: what is the code?
- Q5: The verifier has personally loaded the surface and completed the item-by-item comparison, the propagation window has already elapsed, and the content is readable; the new version's new headline has appeared, but one new section on the list has not appeared, and one old marker is still on the page. Question: what is the code?
- Q6: The verifier has personally loaded the surface and completed the item-by-item comparison, and the propagation window has already elapsed; every new element on the list has appeared, and every old marker is gone. Question: what is the code?

## 7. Reference Answers

- Q1 → V Unverified. The verifier has not yet personally loaded the surface, and the evidence is only a self-report and a build status, judged V at position 1 of Section 4: it must never be written as live; the verifier loads it in person first, then judges.
- Q2 → U Undetermined. The verifier has attempted the load, but a sign-in wall makes the content unreadable and the comparison impossible, judged U at position 2 of Section 4: stop and judge no pass; clear the blockage first, then check in person.
- Q3 → D Recheck pending. A personal load has been done and the content still shows the old version, but the plainly declared propagation window has not yet elapsed and the recheck after it has not yet been completed, judged D at position 3 of Section 4: judge neither failure nor pass; load it again once the window has elapsed.
- Q4 → O Old version unchanged. A personal load after the window has elapsed, with the comparison complete, still matches the old version item by item, with none of the new elements present, judged O at position 4 of Section 4: the claim does not hold; return it to the producer with the personal-load record attached.
- Q5 → M Content mismatch. A personal load after the window has elapsed, with the comparison complete, whose content is neither the full old version nor a new version matching the full list — a new section missing and an old marker still present — judged M at position 5 of Section 4: return it with an item-by-item difference list.
- Q6 → P Verified pass. A personal load after the window has elapsed, with the comparison complete, every item on the list present, and every old marker gone, judged P at position 6 of Section 4: pass; the claim holds and may be closed.
