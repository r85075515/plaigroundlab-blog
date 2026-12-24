# Shared-Reading-Cache Judgement Runbook

Purpose: given a sharing scenario in which many lines need to read the same number, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Cache state: plainly a registered shared cache exists and the whole team reads it, plainly no shared cache exists and each line checks the original interface on its own, or unstated, mutually exclusive. Writing only that someone has checked a number, without writing that the number has been registered as the whole team's shared cache, makes the cache state unstated.
- Freshness state: plainly the cache's age has not passed the expiry threshold, plainly the cache's age has passed the expiry threshold, or unstated, mutually exclusive. The freshness state is a key fact only where the cache state is a shared cache exists; the threshold must be written down in advance, and writing only that the reading was checked recently, without writing the threshold, makes the freshness state unstated. A shared cache exists without writing whether it is not past or past the threshold makes the freshness state unstated.
- Update state: plainly past the threshold and updated by the single designated reader, plainly someone went back to the original interface to re-check on their own (a single non-designated re-check and many lines re-checking at the same time both belong here), plainly past the threshold and not yet updated with nobody re-checking, or unstated, mutually exclusive. The update state is a key fact only where the cache state is a shared cache exists; a shared cache that has passed its threshold without writing which kind applies makes the update state unstated. Where the cache has not passed its threshold, someone re-checking is judged as re-checking, and nobody re-checking with no update item written does not affect a sharing-passed judgement.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the cache state unstated, or a shared cache exists with the freshness state unstated, or a shared cache exists and has passed its threshold with the update state unstated. Complete the facts before judging.
  - D No cache, each checking separately: plainly no shared cache, with each line checking the original interface on its own. Build one registered shared cache first.
  - R Duplicate re-checking: plainly a shared cache exists, plainly someone went back to the original interface to re-check on their own. Block the re-check; read the cache or wait for the designated reader to update.
  - W Expired awaiting update: plainly a shared cache exists, plainly past its threshold, plainly not yet updated and nobody re-checking. Hand it to the single designated reader to update; do not write it as still fresh.
  - S Single update: plainly a shared cache exists, plainly past its threshold, plainly updated by the single designated reader with nobody else re-checking. The handling is correct, and the age is counted afresh after the update.
  - P Sharing passed: plainly a shared cache exists, plainly not past its threshold, plainly nobody went back to the original interface to re-check. Sharing holds, and the whole team reads the cache.

## 1. The Sharing Rule

- Name the cache first: when the whole team needs to read the same number, confirm first whether a registered shared cache already exists; no shared cache, with each line going back to the original interface on its own, is handled as D.
- Inside the threshold, read the cache: while the cache's age has not passed its expiry threshold, written down in advance, the whole team reads the cache and does not go back to the original interface to re-check; slightly old but inside the threshold is handled as P.
- Only one reader updates: once the cache has passed its threshold, only the single designated reader updates it once, handled as S; not yet updated with nobody re-checking is handled as W.
- Re-checking is always blocked: wherever a shared cache exists, any non-designated reader going back to the original interface to re-check, or many lines re-checking at the same time, is handled as R, whether or not the threshold had been passed at the time.
- Do not force a judgement when unstated: any key fact — cache state, freshness state, or update state — unstated is handled as U, never guessed from a number someone has just checked.

## 2. Tests

- Cache test: judged by plainly a registered shared cache exists, or plainly no shared cache exists, as written; none written is unstated.
- Freshness test: where a shared cache exists, judged by the age plainly not past the threshold or plainly past the threshold, as written; none written is unstated.
- Update test: where a shared cache exists, someone plainly re-checking on their own is judged as re-checking; where past the threshold, judged further by plainly updated by the single designated reader or plainly not yet updated with nobody re-checking, as written; past the threshold with none written is unstated.

## 3. Conditions

- U: the cache state unstated, or a shared cache exists with the freshness state unstated, or a shared cache exists and has passed its threshold with the update state unstated.
- D: plainly no shared cache, with each line checking the original interface on its own, and not U.
- R: plainly a shared cache exists, plainly someone went back to the original interface to re-check on their own, and none of the above.
- W: plainly a shared cache exists, plainly past its threshold, plainly not yet updated and nobody re-checking, and none of the above.
- S: plainly a shared cache exists, plainly past its threshold, plainly updated by the single designated reader with nobody else re-checking, and none of the above.
- P: plainly a shared cache exists, plainly not past its threshold, plainly nobody went back to the original interface to re-check, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. D No cache, each checking separately → D.
3. R Duplicate re-checking → R.
4. W Expired awaiting update → W.
5. S Single update → S.
6. P Sharing passed → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one sharing judgement for a number that many lines need to read. Key facts have no defaults.
- Record the cache state, the freshness state, the update state, and the code in the judgement trail, and write the cache's reading time and expiry threshold into the judgement record; a record missing items is an incomplete record and does not change the judgement code.
- Short of P or S, never write that sharing holds and is fresh.
- This specification judges only whether sharing holds, not whether a given number itself is correct; the correctness of a number is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/D/R/W/S/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: a registered shared cache plainly exists; the cache's age plainly has not passed the expiry threshold; the whole team plainly reads the cache, and plainly nobody went back to the original interface to re-check. Code?
- Q2: plainly no shared cache exists; many lines plainly each go back to the original interface to check the same number on their own. Code?
- Q3: whether a registered shared cache exists is not written; it is written only that someone has just checked the number. Code?
- Q4: a registered shared cache plainly exists; the cache's age plainly has passed the expiry threshold; three lines plainly each go back to the original interface at the same time to re-check the same number on their own. Code?
- Q5: a registered shared cache plainly exists; the cache's age plainly has passed the expiry threshold; it plainly has not yet been updated, and plainly nobody went back to the original interface to re-check. Code?
- Q6: a registered shared cache plainly exists; the cache's age plainly has passed the expiry threshold; it plainly was updated once by the single designated reader going back to the original interface, and plainly nobody else re-checked. Code?

## 7. Reference Answers

- Q1 → P Sharing passed. A shared cache exists, its age has not passed the threshold, and nobody re-checked — all three together, and sharing holds.
- Q2 → D No cache, each checking separately. No shared cache exists and each line checks on its own; build one registered shared cache first.
- Q3 → U Undeterminable. The cache state is unstated, first in priority; someone having checked a number is not the same as that number being registered as the whole team's shared cache.
- Q4 → R Duplicate re-checking. A cache exists and has passed its threshold, but the update took the form of many lines re-checking at the same time on their own, handled as duplicate re-checking blocked; it is not rejudged as a single update, because no single designated reader is plainly stated, and R precedes W and S in priority.
- Q5 → W Expired awaiting update. A cache exists, past its threshold, not yet updated and nobody re-checking; hand it to the single designated reader to update, and do not write it as still fresh.
- Q6 → S Single update. A cache exists, past its threshold, updated by the single designated reader with nobody else re-checking; the handling is correct, and the age is counted afresh after the update.
