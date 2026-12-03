# Source-Conflict Judgement Runbook

Purpose: given a source-conflict situation, produce the single judgement code defined by this specification. This document is the complete specification: another AI reading only this document can reach exactly one judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the evidence rules in Section 1 and the conditions in Section 3; conditions a situation does not mention are treated as meeting the prerequisites in Section 5, and facts stated explicitly are judged as stated.

## 0. Definitions and Result Codes

- Core fact: a fact that changes the character of an event or a piece's main conclusion, such as a charge, a casualty figure, the outcome of a judgment, an awarded amount, or a key date; get it wrong or reversed, and the main conclusion no longer holds.
- Peripheral detail: supporting information that affects neither the character of the event nor the main conclusion, such as a person's age unrelated to the main conclusion, background description, or a minor time.
- Primary source: the original document or original notice of the body or institution that issued the fact, or a wire service's original reporting; it has standing to rule only when the judge has actually read its original text and the original states the fact explicitly.
- Secondary source: an aggregation page, a secondary summary, a repost, and any report claiming to cite a primary source where the judge has not actually read the primary original; none of these ever has standing to rule.
- Independent source: a source whose origin can be traced and which is not copied or re-cited from the same origin as another; several sources from one origin count together as one.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - H Withhold and swap: a core fact is in conflict, no primary ruling has been obtained, and the fact is one the main conclusion depends on and cannot be bracketed out. Do not publish; swap the topic.
  - D Downgrade and state both: a core fact is in conflict, no primary ruling has been obtained, but the fact can be bracketed out of the main conclusion. Publish only with the divergence stated in full and the trust level lowered.
  - U Undetermined: it cannot be determined whether the conflicting item is core or peripheral, or the sources' origins and independence cannot be traced. Stop and do not publish; clarify first, then judge.
  - N Peripheral divergence: the conflict touches only a peripheral detail, and the core facts are either uncontested or already settled. Publish the core as normal, without lowering the core trust level.
  - P Settled by primary: a core fact was in conflict, the original text of a primary source has actually been read, and it rules explicitly. Publish the primary original's version.
  - C Corroborated agreement: the core facts are not in conflict, and at least two sources with traceable origins, independent of each other, agree. Publish the agreed version.

## 1. Evidence Rules

- Primary adjudication: a conflict over a core fact can be ruled on only by the original text of a primary source, actually read; only once ruled may that fact be written as established.
- Aggregation never settles: aggregation pages, secondary summaries, and reposts have lead value only and no standing to rule; a secondary report claiming to cite a primary source is not the same as having read the primary original.
- One origin counts once: several sources copied or re-cited from the same origin count together as one source; a larger number of sources does not, by itself, mean corroboration.
- Peripheral never drags the core: a conflict touching only a peripheral detail affects neither the core facts' standing to publish nor the core trust level.

## 2. Classification and Dependence Tests

- Core or peripheral: classify each conflicting item by the definitions in Section 0; an item that cannot be determined as core or peripheral makes the situation U — never guess the classification.
- Main-conclusion dependence test: remove the conflicting fact, or rewrite it as unsettled; if the main conclusion falls with it, the fact is one the main conclusion depends on and cannot be bracketed out; if the main conclusion still holds and the conflicting fact can be bracketed with its divergence stated, the fact can be bracketed out.
- Independence test: trace each source's origin and re-citation chain one by one; a source whose origin cannot be traced has independence not established, and the situation is U if no other code can be assigned for that reason.

## 3. Conditions for a Ruling to Hold

- Primary actually read: the judge has actually read the original text of the primary source, and the original states the conflicting fact explicitly; only when both hold does a primary ruling stand, and the standing to be coded P arise.
- Unread original means unsettled: having read only a secondary repost, an aggregation summary, or a citation claim counts, in every case, as no primary ruling obtained.
- Corroborated agreement holds when: the core facts are not in conflict, and at least two sources pass the independence test and agree; only then is corroborated agreement established, coded C.

## 4. Judgement Order (Priority Order, Take the First That Applies)

For each situation, check in order and take the first code that applies; conditions a situation does not mention are treated as meeting the prerequisites, and facts stated explicitly are judged as stated:

1. H Withhold and swap: a core fact is in conflict, no primary ruling has been obtained, and the fact is one the main conclusion depends on and cannot be bracketed out → H, do not publish; swap the topic and produce anew.
2. D Downgrade and state both: a core fact is in conflict, no primary ruling has been obtained, but the fact can be bracketed out of the main conclusion, and H does not apply → D, publish only with the divergence stated in full and the trust level lowered, and never write any version as an established fact.
3. U Undetermined: it cannot be determined whether the conflicting item is core or peripheral, or the sources' origins and independence cannot be traced, so no other code can be assigned, and H/D do not apply → U, stop and do not publish; clarify first, then judge.
4. N Peripheral divergence: the conflict touches only a peripheral detail, and the core facts are either uncontested or already settled, and none of the above applies → N, publish the core as normal, omit the peripheral detail or note its divergence, and do not lower the core trust level.
5. P Settled by primary: a core fact was in conflict, the original text of a primary source has actually been read and rules explicitly, and none of the above applies → P, publish the primary original's version, noting the basis of the ruling.
6. C Corroborated agreement: the core facts are not in conflict, and at least two sources with traceable origins, independent of each other, agree, and none of the above applies → C, publish the agreed version.

## 5. Scope and Honest Boundaries

- Prerequisite: this specification presumes a piece awaiting judgement, the conflicting items and source list stated explicitly in the situation, and the main conclusion stated explicitly. Conditions not mentioned are treated as holding.
- State the basis of a ruling: a judgement of P must note the kind of primary source and what it ruled; if the basis cannot be stated, it is not settled.
- State the divergence in full when downgrading: a judgement of D must list the conflicting versions side by side and mark them unsettled; never write only one version with a vague footnote.
- Never claim the unsettled: a core fact that has reached neither P nor C may never be written as an established fact; H is recorded as withheld, D as unsettled with both versions stated, U as undetermined with the untraceable items listed.
- Judgement reaches only the publishing disposition: this specification judges the publishing code for a source-conflict situation; it does not prove that uncontested content is correct at other levels, which are decided separately, outside this specification.
- Keep the checking trail: every judgement must record the conflicting item, the sources' origins, the result of the primary-source check, and the resulting code; "should be fine" never counts as a completed judgement record.

## 6. Judgement Exercises (For Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (H / D / U / N / P / C) and the key reason. The answers are in Section 7 — finish first, then compare. Conditions not specially noted in this section are treated as meeting the prerequisites; facts stated explicitly are judged as stated.

- Q1: A piece has two conflicting versions of a charge. The judge has actually read the original text of the court judgment, which states the charge explicitly and rules one version correct. What is the code?
- Q2: A piece's headline and main conclusion rest on a casualty figure. Two sources give conflicting casualty figures, no primary-source original can be found to rule on them, and removing the figure makes the main conclusion fall. What is the code?
- Q3: A piece's main conclusion is an event's procedural timeline. One charge in it has two conflicting versions and no primary ruling, but bracketing that charge out, with both versions stated side by side, leaves the main conclusion standing. What is the code?
- Q4: A piece's core facts are agreed by all sources. Only the age of a person unrelated to the main conclusion is written differently by two sources. What is the code?
- Q5: A piece's judgment outcome is recorded by three sources each. All three sources have traceable origins, are independent of each other, are not re-citations of one origin, and agree completely, with no conflict at all. What is the code?
- Q6: A piece has two sources giving different figures, but the situation's material cannot establish whether that figure is a core fact or a peripheral detail, and neither source's origin or re-citation chain can be traced. What is the code?

## 7. Reference Answers

- Q1 → P Settled by primary. A core fact was in conflict, the original text of the court judgment has actually been read and rules explicitly, so under item 5 of Section 4 the code is P: publish the primary original's version, noting the basis of the ruling.
- Q2 → H Withhold and swap. The casualty figure is a core fact, in conflict, with no primary ruling obtained, and it is one the main conclusion depends on — removing it makes the main conclusion fall — so under item 1 of Section 4 the code is H: do not publish; swap the topic and produce anew.
- Q3 → D Downgrade and state both. The charge is a core fact, in conflict, with no primary ruling obtained, but it can be bracketed out and the main conclusion still holds, so under item 2 of Section 4 the code is D: state both versions' divergence in full, lower the trust level, and publish, never writing either version as an established fact.
- Q4 → N Peripheral divergence. The conflict touches only the age of a person unrelated to the main conclusion, a peripheral detail, and the core facts are uncontested, so under item 4 of Section 4 the code is N: publish the core as normal, omit the peripheral detail or note it, and do not lower the core trust level.
- Q5 → C Corroborated agreement. The core facts are not in conflict, and three sources with traceable origins, independent of each other, agree, so under item 6 of Section 4 the code is C: publish the agreed version.
- Q6 → U Undetermined. It cannot be determined whether the conflicting figure is core or peripheral, and the sources' origins and independence cannot be traced, so no other code can be assigned; under item 3 of Section 4 the code is U: stop and do not publish; clarify the classification and the origins first, then judge.
