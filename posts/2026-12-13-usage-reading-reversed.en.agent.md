# Usage Reading Checked Against the Original Interface Judgement Runbook

Purpose: given a usage-reading scenario, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the usage reading rules of Section 1 and the conditions of Section 3; conditions a scenario does not mention are taken to meet the premises of Section 5, and facts stated in plain words are judged as stated.

## 0. Definitions and Result Codes

- Anomalous jump: a plainly unreasonable, violent jump, or a used share changed by thirty percentage points or more against the last trusted reading, or used plus remaining deviating from one hundred by more than one percentage point — any one of these means an anomaly is present.
- No anomaly: the scenario states in plain words that there is no anomalous jump, or the facts stated in plain words are enough to confirm that none of the three above holds. A scenario from which neither an anomaly present nor no anomaly can be determined leaves whether there is an anomaly unstated.
- Original-interface check completed: actually inspecting the original interface for the same target, the same pool, and the same cycle, comparing the used and remaining labels field by field; only where all three samenesses and the field-by-field comparison hold is the check complete, and anything missing counts as a check not completed, handled as not checked. Checked, in this specification, always means the check completed.
- Matching: after a completed check, the dashboard's used and remaining match the original interface's labels and values field by field.
- Not matching: after a completed check, the dashboard's used or remaining does not match the original interface, including used and remaining reversed.
- Intent to decide or report: only a plainly stated intent to decide or report from that reading establishes the intent; a scenario that does not mention it is taken to have none.
- Result codes (exactly one per scenario, by the priority order of Section 4):
  - U Undetermined: the record cannot be read, or whether there is an anomaly is unstated, or an anomaly is present but whether it has been checked is unstated, or the check has been done but whether it matches is unstated, so the judgement cannot be completed. No anomaly with whether the check has been done unstated is not this case. Never force a judgement — complete the record, whether there is an anomaly, the check state, and whether it matches first.
  - E Reading error confirmed: the check has been done and the dashboard does not match the original interface, including used and remaining reversed, whether or not there is an anomaly. Take that reading out of use, fix the reading logic's field mapping, and restore it only after reverification.
  - B Unverified-reading decision blocked: an anomaly is present, the reading has not been checked, and plainly there is an intent to decide or report from that reading. Block the decision and the report, and check the original interface and the field mapping first.
  - W Waiting to be checked: an anomaly is present, the reading has not been checked, and there is no plainly stated intent to decide or report from that reading. Check the original interface first, and never decide or report from that reading before the check is complete.
  - V Anomaly verified real: an anomaly is present, the check has been done, and it matches. The anomaly is real — handle it by the verified reading.
  - P Normal and usable: there is no anomaly, and the reading has not been checked, or whether it has been checked is unstated, or the check has been done and it matches. The reading is normal and usable.

## 1. Usage Reading Rules

- The dashboard is a second-hand reading: the used and remaining on the dashboard are what the sync script grabbed by its field mapping; the labels of the original interface, for the same target, the same pool, and the same cycle, are the baseline for the check.
- Stop first on an anomalous jump: where a reading shows an anomalous jump, check it against the original interface and inspect the reading logic's field mapping first; before the check is complete, never decide or report from that reading.
- The thresholds are written down hard: a plainly unreasonable, violent jump, or a used share changed by thirty percentage points or more against the last trusted reading, or used plus remaining deviating from one hundred by more than one percentage point — any one of these establishes an anomalous jump.
- The check goes field by field: a completed check of the original interface counts only on actually inspecting the original interface for the same target, the same pool, and the same cycle, comparing the used and remaining labels field by field; looking at another target, another pool, or another cycle, or looking only at a total without comparing the labels, counts as a check not completed, handled as not checked.
- A mismatch takes the reading out of use: where the check is done and the dashboard does not match the original interface, including used and remaining reversed, the reading is taken out of use, the field mapping fixed, and the reading restored only after reverification, whether or not there is an anomaly; an erroneous reading is never kept in use under different words.
- Keep the unstated and the defaults apart: an unreadable record, whether there is an anomaly unstated, an anomaly present with whether it has been checked unstated, or a check done with whether it matches unstated, is handled as undetermined; a scenario that does not mention an intent to decide or report is taken to have none, and one that does not mention the record being unreadable is taken to have a readable record.
- The check-state boundary where there is no anomaly: where there is no anomaly, whether the check has been done being unstated is not judged undetermined — it is P; only where an anomaly is present does an unstated check state make the case U. But a check done with whether it matches unstated is U, whether or not there is an anomaly, and a check done and not matching is E, whether or not there is an anomaly.

## 2. Validity Tests

- Information test: the record can be read (a scenario that does not mention it being unreadable is taken to have a readable record), whether there is an anomaly can be determined, where an anomaly is present whether it has been checked is stated in plain words too, and where the check has been done whether it matches is stated in plain words too; a plainly unreadable record, or anything unstated, counts as unstated. No anomaly with whether the check has been done unstated does not count as unstated information.
- Anomaly test: a plainly unreasonable, violent jump, or a used share changed by thirty percentage points or more against the last trusted reading, or used plus remaining deviating from one hundred by more than one percentage point, any one holding, counts as an anomaly present; no anomalous jump stated in plain words, or facts stated in plain words enough to confirm that none of the three holds, counts as no anomaly; neither determinable counts as whether there is an anomaly unstated.
- Check test: actually inspecting the original interface for the same target, the same pool, and the same cycle, comparing the used and remaining labels field by field, counts as checked; plainly not checked, or another target, another pool, or another cycle looked at, or only a total looked at without comparing the labels, counts as not checked; whether it has been checked not stated in plain words counts as the check state unstated.
- Matching test: where the check has been done, the dashboard's used and remaining matching the original interface field by field counts as matching; used or remaining not matching, including used and remaining reversed, counts as not matching; whether it matches not stated in plain words counts as unstated.
- Intent test: a plainly stated intent to decide or report from that reading passes the intent; an intent to decide or report not mentioned is taken as none, and plainly no such intent fails it.

## 3. Conditions for Each Judgement

- U holds only when the record cannot be read, or whether there is an anomaly is unstated, or an anomaly is present but whether it has been checked is unstated, or the check has been done but whether it matches is unstated, so the judgement under Section 1 cannot be completed. No anomaly with whether the check has been done unstated is not U.
- E holds only when the check has been done and the dashboard does not match the original interface, including used and remaining reversed, whether or not there is an anomaly, and the case is not U.
- B holds only when an anomaly is present, the reading has not been checked, and plainly there is an intent to decide or report from that reading, and none of the above applies.
- W holds only when an anomaly is present, the reading has not been checked, and there is no plainly stated intent to decide or report from that reading, and none of the above applies.
- V holds only when an anomaly is present, the check has been done, and it matches, and none of the above applies.
- P holds only when there is no anomaly, and the reading has not been checked, or whether it has been checked is unstated, or the check has been done and it matches, and none of the above applies.

## 4. Judgement Order (Priority; Take the First That Holds)

Check each scenario in order and take the first code that holds; conditions a scenario does not mention are taken to meet the premises, and facts stated in plain words are judged as stated:

1. U Undetermined: the record cannot be read, or whether there is an anomaly is unstated, or an anomaly is present but whether it has been checked is unstated, or the check has been done but whether it matches is unstated → U; never force a judgement — complete the record, whether there is an anomaly, the check state, and whether it matches first. No anomaly with whether the check has been done unstated is never U.
2. E Reading error confirmed: the check has been done and the dashboard does not match the original interface, including used and remaining reversed, whether or not there is an anomaly, and not U → E; take that reading out of use, fix the reading logic's field mapping, and restore it only after reverification.
3. B Unverified-reading decision blocked: an anomaly is present, the reading has not been checked, and plainly there is an intent to decide or report from that reading, and none of the above → B; block the decision and the report, and check the original interface and the field mapping first.
4. W Waiting to be checked: an anomaly is present, the reading has not been checked, and there is no plainly stated intent to decide or report from that reading, and none of the above → W; check the original interface first, and never decide or report from that reading before the check is complete.
5. V Anomaly verified real: an anomaly is present, the check has been done, and it matches, and none of the above → V; the anomaly is real — handle it by the verified reading.
6. P Normal and usable: there is no anomaly, and the reading has not been checked, or whether it has been checked is unstated, or the check has been done and it matches, and none of the above → P; the reading is normal and usable.

## 5. Scope and Honest Boundaries

- Premise: this specification premises one usage reading awaiting judgement, with used and remaining on the dashboard and an original interface that can actually be inspected. A scenario that does not mention an intent to decide or report is taken to have none, and a record not mentioned as unreadable is taken as readable; a plainly unreadable record, or whether there is an anomaly unstated, or an anomaly present with whether it has been checked unstated, or a check done with whether it matches unstated, is U under Section 3. No anomaly with whether the check has been done unstated is P under Section 3, never U.
- The judgement trail is recorded: every reading judgement records the target, the pool, the cycle, the dashboard's used and remaining, whether there is an anomaly, whether the original interface has been checked, whether it matches, and the result code; the numbers alone are not a completed record.
- A reading never upgrades: the same erroneous reading quoted many times, or a dashboard displaying it ever so confidently, does not become a reading that matches the original interface; repetition and display do not change the field mapping.
- Anything unverified is never written as fact: U is written as undetermined with the missing items, E as a reading error confirmed with the taking out of use and the field-mapping fix, B as an unverified-reading decision blocked with the blocked decision or report, W as waiting to be checked with the original interface still to inspect.
- The judgement ends at the reading's credibility: this specification judges whether the reading has an anomaly, whether it has been checked against the original interface, and whether it matches, not how usage should be allocated, and not why the page was redesigned; those are handled separately.

## 6. Judgement Exercises (Self-Test)

For each scenario below, give, under Sections 0 to 5: the result code (U / E / B / W / V / P) and the key reason. Answers are in Section 7; finish first, then compare. Conditions not specially noted in this section are taken to meet the premises; facts stated in plain words are judged as stated.

- Q1: The record can be read; the scenario states in plain words that there is no anomalous jump, and plainly the original interface has not been checked. What is the code?
- Q2: The record can be read; the scenario states in plain words that the reading shows an unreasonable, violent jump and an anomaly is present, plainly the original interface has not been checked, and plainly there is an intent to report from that reading that usage is nearly full. What is the code?
- Q3: The record can be read; the scenario states in plain words that the reading shows an unreasonable, violent jump and an anomaly is present; the original interface has actually been inspected for the same target, the same pool, and the same cycle, the used and remaining labels compared field by field, the check completed, and plainly the dashboard's used and remaining are reversed against the original interface and do not match. What is the code?
- Q4: The record can be read; the scenario states in plain words that the reading shows an unreasonable, violent jump and an anomaly is present; the original interface has actually been inspected for the same target, the same pool, and the same cycle, the used and remaining labels compared field by field, the check completed, and plainly the dashboard matches the original interface field by field. What is the code?
- Q5: The record can be read; the scenario states in plain words that the reading shows an unreasonable, violent jump and an anomaly is present, plainly the original interface has not been checked, and plainly there is as yet no intent to decide or report from that reading. What is the code?
- Q6: The record can be read; the scenario states in plain words that the reading shows an unreasonable, violent jump and an anomaly is present; but whether the original interface has been checked is not stated in plain words. What is the code?

## 7. Reference Answers

- Q1 → P Normal and usable. Plainly no anomaly and not checked; by position 6 of Section 4 the code is P: the reading is normal and usable.
- Q2 → B Unverified-reading decision blocked. An anomaly is present, the reading has not been checked, and plainly there is an intent to report from that reading; by position 3 of Section 4 the code is B: block the report, and check the original interface and the field mapping first.
- Q3 → E Reading error confirmed. The check is completed, and the dashboard's used and remaining are reversed against the original interface and do not match; by position 2 of Section 4 the code is E: take that reading out of use, fix the field mapping, and restore it only after reverification.
- Q4 → V Anomaly verified real. An anomaly is present, the check has been done, and it matches field by field; by position 5 of Section 4 the code is V: the anomaly is real — handle it by the verified reading.
- Q5 → W Waiting to be checked. An anomaly is present, the reading has not been checked, and there is no plainly stated intent to decide or report; by position 4 of Section 4 the code is W: check the original interface first, and never decide or report from that reading before the check is complete.
- Q6 → U Undetermined. An anomaly is present, but whether it has been checked is unstated; by position 1 of Section 4 the code is U: never force a judgement — complete the check state first.
