# Delivery-Body Judgement Runbook

Purpose: given a delivery scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Body check: plainly checked, plainly not checked, body unreadable, or unstated, mutually exclusive. Looking only at a local folder or cache counts as plainly not checked.
- Body result: complete and openable, complete but unopenable, partly missing, checked in full and empty, or unstated, mutually exclusive; no result holds where the body was not checked. "Checked in full and empty" holds only where the whole declared scope of the agreed location was actually checked; checking only part is unstated.
- Local state: plainly present, plainly absent, or unstated, mutually exclusive.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the body unreadable, or the body check unstated, or checked with the body result unstated, or complete and openable with the local state unstated. Complete the facts before judging.
  - B Blocked, body unchecked: plainly not checked, whatever the local state. Check the body first; do not judge it missing or produce a replacement.
  - N Truly missing: checked and checked in full and empty. Only now chase it or produce a replacement to specification.
  - M Partly missing: checked and partly missing. Chase only the missing items, never remake the batch.
  - F Complete but unopenable: checked and complete but unopenable. Ask the delivering side to redeliver usable files.
  - D Delivered, awaiting pickup: checked, complete and openable in the body, absent locally. Pick it up; do not chase or remake.
  - P Delivery holds: checked, complete and openable in the body, present locally. The delivery holds.

## 1. The Delivery-Body Rule

- Before judging a delivery missing, chasing it, or producing a replacement, check the agreed delivery location itself; an absent local cache is not evidence.
- Present or absent locally never changes whether the body was delivered; complete and openable in the body while absent locally is awaiting pickup.
- The declared count complete but any item unopenable is not a usable delivery.
- The body unreadable or a key fact unstated is treated as U, never filled in from the local state.

## 2. Tests

- Check test: plainly checked, plainly not checked, and body unreadable as written; none written is unstated.
- Result test: where checked, judged by the result as written; checking only part or no result written is unstated.
- Local test: plainly present or plainly absent as written; neither written is unstated. The local state is a key fact only where the body was checked and is complete and openable.

## 3. Conditions

- U: the body unreadable, or the body check unstated, or checked with the body result unstated, or complete and openable with the local state unstated.
- B: plainly not checked, and not U.
- N: checked and checked in full and empty, and none of the above.
- M: checked and partly missing, and none of the above.
- F: checked and complete but unopenable, and none of the above.
- D: checked, complete and openable in the body, absent locally, and none of the above.
- P: checked, complete and openable in the body, present locally, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Blocked, body unchecked → B.
3. N Truly missing → N.
4. M Partly missing → M.
5. F Complete but unopenable → F.
6. D Delivered, awaiting pickup → D.
7. P Delivery holds → P.

## 5. Scope and Honest Boundaries

- Premise: a delivery with an agreed delivery location and a declared count. Key facts have no defaults.
- Record the body check, the body result, the local state, and the code in the judgement trail.
- Local absence produces no conclusion of non-delivery; short of P, never write that the delivery holds.
- This specification judges delivery only, not the quality of the work.

## 6. Practice (Self-Test)

Give the code (U/B/N/M/F/D/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the delivery body plainly not checked; the local folder plainly without the files; a replacement planned. Code?
- Q2: the body plainly checked; the body plainly complete and openable; plainly absent locally. Code?
- Q3: the body plainly unreadable; plainly absent locally. Code?
- Q4: the body plainly checked; the whole declared scope plainly checked and empty; plainly absent locally. Code?
- Q5: the body plainly checked; the body plainly partly missing; plainly absent locally. Code?
- Q6: the body plainly checked; the body plainly complete and openable; plainly present locally. Code?
- Q7: the body plainly checked; the body plainly complete but an item unopenable; plainly absent locally. Code?

## 7. Reference Answers

- Q1 → B Blocked, body unchecked. Unchecked, never judged missing or replaced.
- Q2 → D Delivered, awaiting pickup. Complete and openable in the body; absent locally is merely awaiting pickup.
- Q3 → U Undeterminable. The body unreadable, first in priority.
- Q4 → N Truly missing. Checked and checked in full and empty.
- Q5 → M Partly missing. Chase only the missing items.
- Q6 → P Delivery holds. Complete and openable in the body and present locally.
- Q7 → F Complete but unopenable. Complete is not a usable delivery.
