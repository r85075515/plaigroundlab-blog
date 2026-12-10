# Approval Original-Words Judgement Runbook

Purpose: given an approval scenario for an approval-requiring action, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the original-words rules of Section 1 and the conditions of Section 3; conditions a scenario does not mention are taken to meet the premises of Section 5, and facts stated in plain words are judged as stated.

## 0. Definitions and Result Codes

- Approval-requiring action: an action involving spending, subscriptions, external commitments, or anything irreversible; routine reversible work is outside this specification.
- Original-words record: content the approver personally wrote or said, kept in its original form and traceable word for word; anything excerpted and rewritten by someone else is no longer the original words.
- Checkable source: the location and time of the original words are stated, and a verifier following them finds the original record and can compare its content; "agreed verbally" alone is not a source.
- Relay: a statement by someone other than the approver that "they already agreed," or a summary, rewrite, or inference from the original words; a relay is a lead, never evidence.
- Valid evidence: the approver's own words, kept in original form, a checkable source, and scope covering this action — all four must hold; missing any one, the evidence does not count.
- Result codes (exactly one per scenario, by the priority order of Section 4):
  - U Undetermined: whether the action requires approval, whether approval evidence exists, or the source of the evidence is unstated, so the judgement cannot be completed. Never force a judgement — complete the information first.
  - N No-approval interception: there is plainly no approval evidence and no request has been sent, yet execution is proposed or already started. Intercept execution and put the request to the approver in person first.
  - R Relay interception: the evidence is only a third party's relay, summary, or rewrite, or original words are claimed with no checkable source. The evidence does not count — go back to the approver for the original words.
  - S Out of scope: the approver's original words and a checkable source both hold, but this action exceeds the action, amount or scale cap, or conditions the words state. Never execute the excess — go back to the approver for a fresh approval.
  - W Awaiting the approver: the approval request has been sent and the approver has not yet replied. Execution must not start early, and silence is not consent.
  - P Released: all four evidence conditions hold. Execute within the scope of the words and record the source in the ledger.

## 1. Original-Words Rules

- Evidence means original words: the evidence must be a record of the approver's own original words; a third party's relay, summary, rewrite, or inference is not approval.
- Original words carry a checkable source: every approval records where the original words live and when; claimed original words with no source count as a relay.
- Scope ends where the words end: the words approve the action and scope they state; a different action, an amount or scale beyond the stated cap, or an unmet condition all count as out of scope, never to be stretched by interpretation.
- Silence is not consent: a request sent and not yet answered is not yet approved; absence of objection, past agreement to something similar, and other people's opinions never imply consent.
- The ledger field is not evidence: a ledger that says approved, with a blank source field or one pointing only to the relayer, still has no valid evidence.

## 2. Validity Tests

- Existence test: the scenario states in plain words the action category, whether evidence exists, and the source of the evidence; anything unstated counts as unstated.
- Original-words test: the evidence is the approver's own original content kept in original form; a relay, summary, rewrite, or inference fails this test.
- Source test: the location and time of the original words are stated and traceable for comparison; no source, or a source pointing only to the relayer, fails this test.
- Scope test: this action, its amount or scale, and its conditions all fall inside the scope the words state; any excess fails this test.
- Valid-evidence test: the approver's own words, original form, a checkable source, and covering scope — all four must pass for the evidence to count.

## 3. Conditions for Each Judgement

- U holds only when the action category, the existence of evidence, or the source of the evidence is unstated, so the judgement under Section 1 cannot be completed.
- N holds only when there is no evidence at all and no request sent, yet execution is proposed or already started, and the case is not U.
- R holds only when the evidence is only a relay, summary, or rewrite, or original words are claimed with no checkable source, and the case is not U or N.
- S holds only when the original words and source hold but the action exceeds their stated scope, and the case is not U, N, or R.
- W holds only when the request has been sent and the approver has not yet replied, and none of U, N, R, or S applies.
- P holds only when all four evidence conditions hold and none of the above applies.

## 4. Judgement Order (Priority; Take the First That Holds)

Check each scenario in order and take the first code that holds; conditions a scenario does not mention are taken to meet the premises, and facts stated in plain words are judged as stated:

1. U Undetermined: action category, existence of evidence, or source of evidence unstated → U; never force a judgement — complete the information first.
2. N No-approval interception: no evidence at all and no request sent, yet execution proposed or started, and not U → N; intercept execution and put the request to the approver in person first.
3. R Relay interception: evidence only a relay, summary, or rewrite, or claimed original words with no checkable source, and not U or N → R; the evidence does not count — go back to the approver for the original words.
4. S Out of scope: original words and source hold, action beyond their scope, and none of the above → S; never execute the excess — go back to the approver for a fresh approval.
5. W Awaiting the approver: request sent, approver not yet replied, and none of the above → W; execution must not start early, and silence is not consent.
6. P Released: all four evidence conditions hold, and none of the above → P; execute within the scope of the words and record the source in the ledger.

## 5. Scope and Honest Boundaries

- Premise: this specification premises an approval-requiring action awaiting judgement, with the state of the evidence stated in plain words in the scenario. What a scenario does not mention is taken to hold; where the action category, the existence of evidence, or the source of the evidence is plainly unstated, the case is U under Section 3.
- The judgement trail is recorded: every approval judgement records the action, the evidence source, and the result code; "approved" alone is not a completed record.
- A relay never upgrades: the same relayed sentence quoted by many members does not become original words; repetition does not change the nature of evidence.
- Anything short of release is never written as approved: U is written as undetermined with the missing items, N as no-approval interception with the interception handling, R as relay interception with the evidence defect, S as out of scope with the excess items, W as awaiting the approver with whom it awaits.
- The judgement ends at release: this specification judges whether an action may execute, not whether the action is worth doing or whether the approver should agree; those are handled separately.

## 6. Judgement Exercises (Self-Test)

For each scenario below, give, under Sections 0 to 5: the result code (U / N / R / S / W / P) and the key reason. Answers are in Section 7; finish first, then compare. Conditions not specially noted in this section are taken to meet the premises; facts stated in plain words are judged as stated.

- Q1: An approval-requiring spend; the ledger carries the original record of the approver's own words, location and time both traceable for comparison, and this action and amount fall entirely inside the scope the words state. Execution is now proposed. What is the code?
- Q2: An approval-requiring spend; the ledger's approval field says agreed, the source points only to another member's relay, and no original words of the approver can be found anywhere. The team proposes execution. What is the code?
- Q3: The approver's original words and a checkable source both hold, and the words state an amount cap; the spend now proposed exceeds that cap, with all other information stated in plain words. What is the code?
- Q4: An approval-requiring spend plainly has no approval evidence at all and no request has been sent, yet the team has directly started execution, with all other information stated in plain words. What is the code?
- Q5: The approval request has been sent to the approver in person, the approver has not yet replied, and the team proposes to wait for the reply before executing, with all other information stated in plain words. What is the code?
- Q6: A scenario arrives for judgement, but whether the action requires approval is not stated in plain words, and whether approval evidence exists is not stated either. What is the code?

## 7. Reference Answers

- Q1 → P Released. All four evidence conditions hold; by position 6 of Section 4 the code is P: execute within the scope of the words and record the source in the ledger.
- Q2 → R Relay interception. The evidence is only a third party's relay, with no original words of the approver found; by position 3 of Section 4 the code is R: the evidence does not count — go back to the approver for the original words.
- Q3 → S Out of scope. The original words and source hold, but the amount exceeds the cap the words state; by position 4 of Section 4 the code is S: never execute the excess — go back to the approver for a fresh approval.
- Q4 → N No-approval interception. No evidence at all and no request sent, yet execution already started; by position 2 of Section 4 the code is N: intercept execution and put the request to the approver in person first.
- Q5 → W Awaiting the approver. The request has been sent and the approver has not yet replied; by position 5 of Section 4 the code is W: execution must not start early, and silence is not consent.
- Q6 → U Undetermined. The action category and the existence of evidence are both unstated; by position 1 of Section 4 the code is U: never force a judgement — complete the information first.
