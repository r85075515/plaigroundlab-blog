# Existence Judgement Runbook

Purpose: given an existence situation, produce the single judgement code under this specification. This document is the complete specification: another AI reading only this document can produce a unique judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the evidence rules in Section 1 and the complete-check conditions in Section 2; conditions a situation does not mention are taken to satisfy the applicability premises in Section 5, and facts stated explicitly are judged as stated.

## 0. Definitions and Result Codes

- First-party check: the judge personally queries the target, inside the site or backend of the platform the target belongs to, using an exactly matching identifier; its result is the only conclusive evidence of existence.
- External search: results from search engines, external directories, and other sources outside the platform; clues only, never conclusive evidence.
- Identifier: the string that uniquely designates the target (an account handle, a number, or an equivalent unique marker); it must match character for character — a similar name or a close spelling does not count as a match.
- Scope to be checked: the full extent that must be covered by a check, fixed by the nature of the target (for example, whichever of the public in-site pages and the backend records applies).
- Complete check: the platform is correct, the identifier is correct character for character, and the full scope to be checked has been covered — all three together, as detailed in Section 2.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - E Existence Confirmed: the first-party check finds a target whose identifier matches exactly. The target exists.
  - N Non-Existence Confirmed: a complete first-party check is finished and the target is still not found. Non-existence is confirmed.
  - U Undecidable: a first-party check was attempted but was blocked by sign-in, permissions, a blank page, or a system error and could not be completed. Never claim it exists or does not exist.
  - I Check Incomplete: the first-party check has begun but only part of the scope has been covered, it was not blocked by an error, and the target has not been found. The check is not finished; never draw a conclusion.
  - L Lead Unconfirmed: no first-party check has been made yet, but external search or another external clue shows traces of a suspected target. There is only a clue; it does not count as existing.
  - S Search Only, Not Checked: no first-party check has been made yet, external search returned zero results, and there is no other clue. This proves only that search did not find it; never claim it does not exist.

## 1. Evidence Rules

- A first-party check is the only conclusive evidence: whether a target exists is judged only by the result of a first-party check.
- External search is not conclusive evidence: a zero search result proves only that search did not find it; a positive search result proves only that a clue exists; neither directly establishes existence or non-existence.
- The identifier must match exactly: an object with a similar name or a close spelling but a different identifier is not the target; finding a similar object does not count as finding the target, and it does not affect an N judgement reached after a complete check with the correct identifier.
- First-party overrides external: when a first-party result conflicts with external search, judge by the first-party result and keep the external result only as a clue record.

## 2. Conditions for a Complete Check

- Three verifications: the platform is correct, the identifier is correct character for character, and the scope to be checked is explicit and covered in full — all three together make a check complete.
- Missing one means not complete: if any of platform, identifier, or scope is unverified or uncovered, the check is not complete and cannot establish N.
- Blocked means not complete: a check that cannot cover its scope because of sign-in, permissions, a blank page, or a system error partway is blocked and incomplete, and belongs to U, not I; I is only for the case of not being blocked and simply not yet having covered the scope.
- Partially covered: where the check was not blocked and the covered part is only part of the scope to be checked, with the rest not yet checked, that is partial coverage and belongs to I.

## 3. Conditions for Each Code

- E stands: the first-party check finds a target whose identifier matches exactly. Whenever E stands, assign E first, no matter what external search returned.
- N stands: a first-party check is complete (all three conditions in Section 2) and the target is still not found, and the situation is not E. Whenever N stands, assign N, no matter what external clues suggest.
- U stands: neither E nor N stands, a first-party check was attempted, but it was blocked by sign-in, permissions, a blank page, or a system error and could not be completed.
- I stands: none of E, N, or U stands, the first-party check has begun, it was not blocked by an error, only part of the scope has been covered, and the target has not been found.
- L stands: no first-party check has been made yet, and external search or another external clue shows traces of a suspected target (a clue exists).
- S stands: no first-party check has been made yet, external search returned zero results, and there is no other clue.

## 4. Judgement Order (Priority Order, Take the First That Stands)

For each situation, check in order and take the first code that stands; conditions a situation does not mention are taken to satisfy the applicability premises, and facts stated explicitly are judged as stated:

1. E Existence Confirmed: the first-party check finds a target whose identifier matches exactly → E, the target exists; no matter whether external search returned anything, handle it as existing.
2. N Non-Existence Confirmed: a complete first-party check is finished and the target is still not found, and the situation is not E → N, non-existence is confirmed; handle it as not existing.
3. U Undecidable: a first-party check was attempted but blocked and could not be completed, and the situation is not E or N → U, never claim it exists or does not exist; clear the blockage first, then check again.
4. I Check Incomplete: the first-party check has begun, was not blocked, only part of the scope has been covered, and the target has not been found, and the situation is not E, N, or U → I, the check is not finished; never draw a conclusion; cover the full scope, then judge.
5. L Lead Unconfirmed: no first-party check has been made yet, but an external clue shows traces of a suspected target, and none of the above applies → L, there is only a clue; unconfirmed by a first-party check, it does not count as existing; make the first-party check first, then judge.
6. S Search Only, Not Checked: no first-party check has been made yet, external search returned zero results, and there is no other clue → S, this proves only that search did not find it; never claim it does not exist; make the first-party check first, then judge.

## 5. Scope of Application and Honest Boundaries

- Premises: this specification assumes the target's platform can be identified, its identifier can be identified, and a first-party check is in principle executable. Conditions a situation does not mention are taken to hold.
- Never claim what is unconfirmed: a situation that has not reached E or N may never claim existence or non-existence; write S as search only not checked, L as lead unconfirmed, I as check incomplete, and U as undecidable with the reason for the blockage attached.
- Judgement reaches only as far as existence: this specification judges whether the target exists on that platform; it does not prove its content, ownership, or status is correct — those are verified separately, outside this specification.
- Record the check trail: every judgement must record the platform, the identifier used, the scope covered, and the result; "probably not there" alone does not count as a completed judgement record.

## 6. Judgement Exercises (For Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (E / N / U / I / L / S) and the key reason. The answers are in Section 7 — finish first, then compare. Conditions not specially noted in this section are taken to satisfy the applicability premises; facts stated explicitly in a situation are judged as stated.

- Q1: A brand account was first queried by external search, which returned zero footprint; afterwards, a first-party check inside that platform, using an exactly matching identifier, found the account and it was active. Question: what is the code?
- Q2: A record was checked on the correct platform, with an identifier correct character for character, across the full scope to be checked — both the public in-site pages and the backend records — and was still not found. Question: what is the code?
- Q3: A feature's first-party check was attempted in the platform backend, but after sign-in the page was entirely blank and no part of the scope could be checked. Question: what is the code?
- Q4: An account's scope to be checked has two parts, the public in-site pages and the backend records; so far only the public in-site pages have been checked, the target was not found, no error of any kind was encountered, and the backend records have not yet been checked. Question: what is the code?
- Q5: A record has had no first-party check of any kind yet, but an external article mentions traces of a suspected version of that record. Question: what is the code?
- Q6: An account has had no first-party check of any kind yet, external search returned zero results, and there is no other clue of any kind. Question: what is the code?

## 7. Reference Answers

- Q1 → E Existence Confirmed. The first-party check found a target whose identifier matches exactly, so under item 1 of Section 4 the code is E: first-party overrides external search, the zero search footprint is kept only as a clue record, and the target exists.
- Q2 → N Non-Existence Confirmed. Platform, identifier, and scope were all verified and the full scope was covered, yet the target was still not found, so under item 2 of Section 4 the code is N: non-existence is confirmed.
- Q3 → U Undecidable. A first-party check was attempted but was blocked by a blank page and could not be completed, so under item 3 of Section 4 the code is U: never claim it exists or does not exist; clear the blockage first, then check again.
- Q4 → I Check Incomplete. The first-party check has begun, was not blocked, and has covered only one of the two parts of the scope, with the target not found, so under item 4 of Section 4 the code is I: the check is not finished and no conclusion may be drawn.
- Q5 → L Lead Unconfirmed. No first-party check has been made yet, and the mention in an external article is only a clue, so under item 5 of Section 4 the code is L: unconfirmed by a first-party check, it does not count as existing.
- Q6 → S Search Only, Not Checked. No first-party check has been made yet, external search returned zero results, and there is no other clue, so under item 6 of Section 4 the code is S: this proves only that search did not find it, and it may never be claimed not to exist.
