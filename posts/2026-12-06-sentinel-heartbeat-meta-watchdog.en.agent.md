# Monitoring-Channel Registry and Heartbeat Judgement Runbook

Purpose: given the state of a monitoring channel, produce the single judgement code under this specification. This document is the complete specification: another AI reading only this document can give a unique judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements that rest on the evidence rules in Section 1 and the conditions in Section 3; a condition a situation does not mention is treated as meeting the applicable premise in Section 5, and a fact stated in plain words is judged as stated.

## 0. Definitions and Result Codes

- Monitoring channel: one sentinel line that watches a target and reports its state on a regular cycle.
- Registry: the list of every monitoring channel that is supposed to exist; registration is complete when the registry carries the channel and all four fields — watched target, expected heartbeat interval, owner, and expected output — are present.
- Automatic discovery: a list produced automatically from the channels that actually exist; discovery reconciliation means comparing the discovered list against the registry channel by channel and recording the channels unique to each side.
- Heartbeat record: a proof-of-life record, carrying a timestamp, that a sentinel leaves at its registered expected interval; heartbeat age is the length of time from the last heartbeat timestamp to the moment of checking; an age no greater than twice the expected interval counts as fresh, and greater than twice counts as timed out.
- Meta-watchdog: a zero-LLM dead script above all sentinels that checks channel by channel every hour; it reads each channel's heartbeat record against the registry, computes its age, and opens a ticket and escalates on a timeout.
- Known failure: a state in which the sentinel has itself sent a failure notice, or a failure has been detected and ticketed; the repair deadline is twenty-four hours from the moment the ticket opens; repair is complete when the failure has been cleared and the meta-watchdog has afterwards read a new heartbeat record and confirmed its age is back inside the fresh range.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - G Registry gap: reconciliation shows the channel is not in the registry, or is registered with any of the four fields missing. Complete the registration before any talk of trust, and none of its earlier all-clears are to be believed.
  - U Undetermined: registration is complete, but the heartbeat record is corrupted, its timestamps conflict, or a source cannot be read, so heartbeat freshness cannot be confirmed. Stop and judge no health; fix the reading and the records first, then judge.
  - W Not yet complete: registration is complete and the sources are readable, but this round's heartbeat check has not yet run, or a known failure is still inside its repair deadline without completed recovery verification. It must never be written as healthy; complete the check or the recovery verification first, then judge.
  - O Repair overdue: the known failure's repair deadline has passed, and repair is not yet complete. Escalate, and the owner must state a new completion time and the reason for the blockage.
  - S Silent death: the heartbeat age is greater than twice the expected interval, the sentinel sent no failure notice at all during that period, and this channel has no ticketed known failure. Open a ticket and escalate at once, and everything this channel watched counts as unmonitored from its last heartbeat onward.
  - P Healthy pass: registration is complete, the heartbeat is fresh, and there is no open known failure. Pass, and this channel's reports may be believed.

## 1. Evidence Rules

- Register first, trust second: a monitoring channel that has not entered the registry, or whose registry fields are incomplete, has no standing for any all-clear it reports to be believed.
- The list is judged by discovery reconciliation: which channels should exist is judged by reconciling the registry against the results of automatic discovery; a channel appearing on only one side is a gap, and it must never be assumed either not to exist or already to be monitored.
- A heartbeat counts only by its timestamp: whether a sentinel is still alive is judged solely by the heartbeat records it leaves at its registered interval and the timestamps in them; a sentinel claiming to be running, or its watched target merely looking normal, is not heartbeat evidence.
- The meta-watchdog is zero-LLM: reconciling registrations, reading heartbeat timestamps, computing ages, and opening tickets on timeouts are mechanical checks against written thresholds, run by a dead script; an AI is involved only in the repair, after a ticket escalates.
- Silence is not health: no alarm, no error, and no news never add up to a healthy channel; health holds only when registration is complete, the heartbeat is fresh, and no known failure is still open.

## 2. Classification and Completion Tests

- Registration test: the registry carries this channel, and all four fields — watched target, expected heartbeat interval, owner, and expected output — are present; only then is registration complete.
- Reconciliation test: the automatically discovered list has been compared against the registry channel by channel, and the channels unique to each side have been recorded; only then is discovery reconciliation complete. No comparison, or a comparison source that cannot be read, does not count.
- Heartbeat test: the meta-watchdog has, in this round, read this channel's heartbeat record, obtained its last timestamp, and computed its heartbeat age; only then is the heartbeat check complete. Not yet reached in the round, or a record that cannot be read, does not count.
- Freshness test: a heartbeat age no greater than twice the registered expected interval counts as fresh; greater than twice counts as timed out.
- Repair test: the failure has been cleared, and the meta-watchdog has afterwards read a new heartbeat record and confirmed its age is back inside the fresh range; only then is repair complete. Changing a setting, restarting a process, or not yet having read a new heartbeat does not count. The repair deadline is twenty-four hours from the moment the ticket opens.

## 3. Conditions for Each Judgement

- G holds when: discovery reconciliation is complete, and it shows this channel is not in the registry, or is registered with any of the four fields missing.
- U holds when: registration is complete, but the meta-watchdog's attempt to read the heartbeat record or a reconciliation source meets a corrupted record, conflicting timestamps, or an unreadable source, so heartbeat freshness cannot be confirmed, and G does not apply.
- W holds when: registration is complete and the sources are readable, but this round's judgement is not yet complete — the meta-watchdog has not yet run this channel's heartbeat check for this round, or a known failure has been ticketed, is still inside its twenty-four-hour repair deadline, and has not yet completed recovery verification — and G and U do not apply.
- O holds when: registration is complete, the heartbeat check is complete, the known failure's repair deadline has passed, and repair is not yet complete, and none of G, U, and W apply.
- S holds when: registration is complete, the heartbeat check is complete, the heartbeat age is greater than twice the expected interval, the sentinel sent no failure notice at all during that period, and this channel has no ticketed known failure, and none of the above apply.
- P holds when: registration is complete, the heartbeat check is complete, the heartbeat is fresh, and there is no open known failure, and none of the above apply.

## 4. Judgement Order (Priority Order, Take the First That Holds)

For each situation, check in order and take the first code that holds; a condition a situation does not mention is treated as meeting the applicable premise, and a fact stated in plain words is judged as stated:

1. G Registry gap: reconciliation shows the channel unregistered, or its registry fields incomplete → G, complete the registration before any talk of trust, and none of its earlier all-clears are to be believed.
2. U Undetermined: registration is complete, but the heartbeat record is corrupted, its timestamps conflict, or a source cannot be read, so freshness cannot be confirmed, and G does not apply → U, stop and judge no health; fix the reading and the records first, then judge.
3. W Not yet complete: registration is complete and the sources are readable, but this round's heartbeat check has not yet run, or a known failure is still inside its repair deadline without completed recovery verification, and neither G nor U applies → W, it must never be written as healthy; complete the check or the recovery verification first, then judge.
4. O Repair overdue: the known failure's repair deadline has passed and repair is not yet complete, and none of the above apply → O, escalate, and the owner must state a new completion time and the reason for the blockage.
5. S Silent death: the heartbeat age is greater than twice the expected interval, the sentinel sent no failure notice, and there is no ticketed known failure, and none of the above apply → S, open a ticket and escalate at once, and everything this channel watched counts as unmonitored from its last heartbeat onward.
6. P Healthy pass: registration is complete, the heartbeat is fresh, and there is no open known failure, and none of the above apply → P, pass, and this channel's reports may be believed.

## 5. Scope and Honest Boundaries

- Premise: this specification rests on the premise that a channel's state is to be judged, and the states of registration, heartbeat, and failure are listed in plain words in the situation. Anything a situation does not mention is treated as holding.
- Keep the judgement trail: every channel, every round, records its registration state, heartbeat timestamp and age, check result, and result code; writing only "all normal" never counts as a completed record.
- A silent death must be backdated: a channel judged S must state the time of its last heartbeat plainly, and mark everything it watched after that time as unmonitored; that period's all-clears must not be left standing in the record.
- Anything short of a judgement must never be written as healthy: a situation that does not reach P must never be written as healthy; G is written as a gap with its missing items, U as undetermined with its blocked items, W as not yet complete with its missing steps, O as overdue with its deadline, and S as a silent death with its last heartbeat time.
- Judgement reaches only the channel-health layer: this specification judges whether a monitoring channel itself can be trusted; it does not judge the business content of what that channel watches, which is decided separately, outside this specification.

## 6. Judgement Exercises (For Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (G / U / W / O / S / P) and the key reason. The answers are in Section 7; finish first, then compare. A condition not specially noted in this section is treated as meeting the applicable premise; a fact stated in plain words in a situation is judged as stated.

- Q1: Discovery reconciliation is complete, and it finds a monitoring channel that actually exists but is not in the registry. Question: what is the code?
- Q2: A channel's registration is complete. The meta-watchdog tries to read its heartbeat record, but the record is corrupted and its timestamps conflict, so heartbeat freshness cannot be confirmed. Question: what is the code?
- Q3: A channel's registration is complete and its sources are readable, but the meta-watchdog has not yet run this channel's heartbeat check for this round, and nobody has yet read its heartbeat record for this round. Question: what is the code?
- Q4: A channel's registration is complete and its heartbeat check is complete; its known failure has been ticketed, its twenty-four-hour repair deadline has already passed, and the failure has still not been cleared — repair is not yet complete. Question: what is the code?
- Q5: A channel's registration is complete, the meta-watchdog has completed this round's heartbeat check, and the heartbeat age is greater than twice the registered expected interval; the sentinel sent no failure notice at all during that period, and this channel has no ticketed known failure. Question: what is the code?
- Q6: A channel's registration is complete, the meta-watchdog has completed this round's heartbeat check, the heartbeat age is within twice the expected interval and counts as fresh, and there is no open known failure. Question: what is the code?

## 7. Reference Answers

- Q1 → G Registry gap. Reconciliation is complete and shows the channel is not in the registry, judged G at position 1 of Section 4: complete the registration before any talk of trust, and none of its earlier all-clears are to be believed.
- Q2 → U Undetermined. Registration is complete, but the heartbeat record is corrupted and its timestamps conflict, so freshness cannot be confirmed, judged U at position 2 of Section 4: stop and judge no health; fix the reading and the records first, then judge.
- Q3 → W Not yet complete. Registration is complete and the sources are readable, but this round's heartbeat check has not yet run, judged W at position 3 of Section 4: it must never be written as healthy; complete the check first, then judge.
- Q4 → O Repair overdue. The known failure's repair deadline has passed and repair is not yet complete, judged O at position 4 of Section 4: escalate, and the owner must state a new completion time and the reason for the blockage.
- Q5 → S Silent death. The heartbeat check is complete, the heartbeat age is greater than twice the expected interval, the sentinel sent no failure notice, and there is no ticketed known failure, judged S at position 5 of Section 4: open a ticket and escalate at once, and everything this channel watched counts as unmonitored from its last heartbeat onward.
- Q6 → P Healthy pass. Registration is complete, the heartbeat is fresh, and there is no open known failure, judged P at position 6 of Section 4: pass, and this channel's reports may be believed.
