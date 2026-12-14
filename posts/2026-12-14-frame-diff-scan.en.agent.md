# Per-Segment Frame-Difference Scanning Judgement Runbook

Purpose: given a frame-difference scanning scenario, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the per-segment frame-difference scanning rules of Section 1 and the conditions of Section 3; conditions a scenario does not mention are taken to meet the premises of Section 5, and facts stated in plain words are judged as stated.

## 0. Definitions and Result Codes

- Frames: a frame, in this specification, is a single picture of the film; a frame-to-frame difference is the difference between two adjacent frames within a segment, computed with one and the same difference metric.
- Scan complete: for every declared segment and every adjacent pair of frames within it (no sampling), the frame-to-frame difference computed with one and the same difference metric, the median of all of that segment's frame-to-frame differences taken as the baseline (with an even count, the median is the average of the two middle values), and the comparison made one by one; the declared cuts between segments count toward no segment. A scan plainly stated complete, with no fact to the contrary, is handled as complete.
- Scan incomplete: a scan attempted, but missing any one of the requirements for completion, including sampling only, a whole-film median only, a segment missed, or an inconsistent metric; the result does not count.
- The four scan states are mutually exclusive: complete, attempted but incomplete, not attempted, and unstated. A scenario from which which of the first three holds cannot be determined, including a scan attempted with whether the requirements are all met undeterminable, counts as unstated.
- Break: the scan complete, and any frame-to-frame difference exceeding four times the same segment's median; exactly four times is not a break, and where the median is zero any positive difference exceeds four times zero.
- Intent to release: only a plainly stated intent to judge the piece passed, release it, or publish it on the still-frame spot check or the existing results establishes the intent; a scenario that does not mention it is taken to have none.
- Result codes (exactly one per scenario, by the priority order of Section 4):
  - U Undetermined: the record cannot be read, or the scan state is unstated, or the scan is complete but whether any difference exceeds four times the same segment's median is unstated, so the judgement cannot be completed. Never force a judgement — complete the record, the scan state, and the over-the-multiple result first.
  - F Break confirmed: the scan is complete and any frame-to-frame difference exceeds four times the same segment's median, whether or not the stills passed. Reject it, do not release it, and run a fresh complete scan after the repair.
  - I Scan incomplete: a scan attempted but incomplete, whether or not there is an intent to release. The result does not count — rescan to the specification.
  - B Unscanned release blocked: no scan attempted, and plainly there is an intent to release. Block the release and run a complete scan first.
  - W Waiting to be scanned: no scan attempted, and no plainly stated intent to release. Run a complete scan first, and never release before the scan is complete.
  - P Scan passed: the scan is complete, every frame-to-frame difference does not exceed four times the same segment's median, the declared cuts excluded. The mechanical scan has passed.

## 1. Per-Segment Frame-Difference Scanning Rules

- A still-frame spot check is no basis for release: a spot check looks at single frames, while a jump lives in the difference between two adjacent frames; passed stills do not prove there is no break within a segment, and never stand in for a complete scan.
- Every segment, every pair, no sampling: the scan computes the frame-to-frame difference for every declared segment and every adjacent pair of frames within it, with one and the same difference metric; sampling only, a segment missed, or an inconsistent metric never counts as a completed scan.
- The baseline is the same segment's median: take the median of all of that segment's frame-to-frame differences as the baseline — with an even count, the median is the average of the two middle values — and then compare one by one; a whole-film median only never counts as a completed scan.
- Declared cuts are excluded: the declared cuts between segments count toward no segment; a large change at a cut is not a break within a segment, and the differences within segments are still judged one by one.
- Exceeding the multiple means a break: where the scan is complete and any frame-to-frame difference exceeds four times the same segment's median, that is a break, whether or not the stills passed; exactly four times is not a break. Where the median is zero, the judgement is literal: any positive difference exceeds four times zero and counts as a break.
- Keep the unstated and the defaults apart: an unreadable record, the scan state unstated, or a completed scan with whether any difference exceeds four times unstated, is handled as undetermined; a scenario that does not mention an intent to release is taken to have none, and one that does not mention the record being unreadable is taken to have a readable record.

## 2. Validity Tests

- Information test: the record can be read (a scenario that does not mention it being unreadable is taken to have a readable record), the scan state can be determined, and where the scan is complete whether any difference exceeds four times the same segment's median is stated in plain words too; a plainly unreadable record, or anything unstated, counts as unstated.
- Scan-state test: facts stated in plain words meeting every requirement for completion, or a scan plainly stated complete with no fact to the contrary, counts as complete; a scan attempted but plainly missing any one requirement, including sampling only, a whole-film median only, a segment missed, or an inconsistent metric, counts as attempted but incomplete; plainly no scan attempted counts as not attempted; which of the three holds undeterminable counts as unstated.
- Over-the-multiple test: where the scan is complete, any frame-to-frame difference exceeding four times the same segment's median counts as a break present; every frame-to-frame difference not exceeding four times the same segment's median counts as no break; whether any difference exceeds four times neither stated in plain words nor determinable from the facts stated in plain words counts as unstated.
- Boundary test: exactly four times does not count as exceeding; the declared cuts between segments count toward no segment and never enter the over-the-multiple comparison; where the median is zero, any positive difference exceeds four times zero, and where every difference is zero none exceeds.
- Intent test: a plainly stated intent to judge the piece passed, release it, or publish it on the still-frame spot check or the existing results passes the intent to release; an intent to release not mentioned is taken as none, and plainly no such intent fails it.

## 3. Conditions for Each Judgement

- U holds only when the record cannot be read, or the scan state is unstated, or the scan is complete but whether any difference exceeds four times the same segment's median is unstated, so the judgement under Section 1 cannot be completed.
- F holds only when the scan is complete and any frame-to-frame difference exceeds four times the same segment's median, whether or not the stills passed, and the case is not U.
- I holds only when a scan has been attempted but is incomplete, whether or not there is an intent to release, and none of the above applies.
- B holds only when no scan has been attempted and plainly there is an intent to release, and none of the above applies.
- W holds only when no scan has been attempted and there is no plainly stated intent to release, and none of the above applies.
- P holds only when the scan is complete, every frame-to-frame difference does not exceed four times the same segment's median, the declared cuts excluded, and none of the above applies.

## 4. Judgement Order (Priority; Take the First That Holds)

Check each scenario in order and take the first code that holds; conditions a scenario does not mention are taken to meet the premises, and facts stated in plain words are judged as stated:

1. U Undetermined: the record cannot be read, or the scan state is unstated, or the scan is complete but whether any difference exceeds four times the same segment's median is unstated → U; never force a judgement — complete the record, the scan state, and the over-the-multiple result first.
2. F Break confirmed: the scan is complete and any frame-to-frame difference exceeds four times the same segment's median, whether or not the stills passed, and not U → F; reject it, do not release it, and run a fresh complete scan after the repair.
3. I Scan incomplete: a scan attempted but incomplete, whether or not there is an intent to release, and none of the above → I; the result does not count — rescan to the specification.
4. B Unscanned release blocked: no scan attempted, and plainly there is an intent to release, and none of the above → B; block the release and run a complete scan first.
5. W Waiting to be scanned: no scan attempted, and no plainly stated intent to release, and none of the above → W; run a complete scan first, and never release before the scan is complete.
6. P Scan passed: the scan is complete, every frame-to-frame difference does not exceed four times the same segment's median, the declared cuts excluded, and none of the above → P; the mechanical scan has passed.

## 5. Scope and Honest Boundaries

- Premise: this specification premises one film awaiting judgement, with its segments and the cuts between them declared and frame-to-frame differences computable with one and the same metric. A scenario that does not mention an intent to release is taken to have none, and a record not mentioned as unreadable is taken as readable; a plainly unreadable record, or the scan state unstated, or a completed scan with whether any difference exceeds four times the same segment's median unstated, is U under Section 3.
- The judgement trail is recorded: every scan judgement records the number of segments, the difference metric, each segment's median, the largest multiple, and the result code; passed or not passed alone is not a completed record.
- A passed scan never upgrades: a passed scan proves only that there is no mechanical break within the segments, and does not mean the whole film looks good; a passed still-frame spot check, or a clean sampled result, never upgrades into a passed complete scan either.
- Anything short of P is never written as passed: U is written as undetermined with the missing items, F as a break confirmed with the rejection and the fresh complete scan after the repair, I as a scan incomplete with the missing requirement, B as an unscanned release blocked with the blocked release, W as waiting to be scanned.
- The judgement ends at the mechanical break: this specification judges whether there is a mechanical break, not the beauty of the picture and not whether the motion is natural; those still take a person watching the whole film, and are handled separately.

## 6. Judgement Exercises (Self-Test)

For each scenario below, give, under Sections 0 to 5: the result code (U / F / I / B / W / P) and the key reason. Answers are in Section 7; finish first, then compare. Conditions not specially noted in this section are taken to meet the premises; facts stated in plain words are judged as stated.

- Q1: The record can be read; for every declared segment and every adjacent pair of frames within it, the frame-to-frame difference has been computed with one and the same difference metric and compared one by one against the median of all of each segment's frame-to-frame differences, the declared cuts between segments counting toward no segment, the scan completed; and plainly every frame-to-frame difference does not exceed four times the same segment's median. What is the code?
- Q2: The record can be read; the scenario states in plain words that the still-frame spot check passed; for every declared segment and every adjacent pair of frames within it, the frame-to-frame difference has been computed with one and the same difference metric and compared one by one against the median of all of each segment's frame-to-frame differences, the declared cuts between segments counting toward no segment, the scan completed; and plainly one adjacent pair's difference is six times the same segment's median. What is the code?
- Q3: The record can be read; the scenario states in plain words that no scan has been attempted, and plainly there is an intent to judge the piece passed and release it on the still-frame spot check. What is the code?
- Q4: The record can be read; the scenario states in plain words that a scan has been attempted, but only one frame in every ten was sampled to compute differences, and not every adjacent pair of frames within the segments was computed; plainly the sampled result shows no difference exceeding four times the same segment's median. What is the code?
- Q5: The record can be read; the scenario states in plain words that no scan has been attempted, and plainly there is as yet no intent to judge the piece passed, release it, or publish it on the still-frame spot check or the existing results. What is the code?
- Q6: The record can be read; but the scan state is not stated in plain words, and whether it is complete, attempted but incomplete, or not attempted cannot be determined from the facts stated in plain words. What is the code?

## 7. Reference Answers

- Q1 → P Scan passed. The scan is complete, every frame-to-frame difference does not exceed four times the same segment's median, the declared cuts excluded; by position 6 of Section 4 the code is P: the mechanical scan has passed.
- Q2 → F Break confirmed. The still-frame spot check passed, but the scan is complete and one adjacent pair's difference is six times the same segment's median, exceeding four times; by position 2 of Section 4 the code is F: reject it, do not release it, and run a fresh complete scan after the repair.
- Q3 → B Unscanned release blocked. No scan has been attempted, and plainly there is an intent to judge the piece passed and release it on the still-frame spot check; by position 4 of Section 4 the code is B: block the release and run a complete scan first.
- Q4 → I Scan incomplete. A scan attempted, but only one frame in every ten sampled, missing the requirement of every adjacent pair of frames within the segments, nothing over the multiple caught or not; by position 3 of Section 4 the code is I: the result does not count — rescan to the specification.
- Q5 → W Waiting to be scanned. No scan has been attempted, and there is no plainly stated intent to release; by position 5 of Section 4 the code is W: run a complete scan first, and never release before the scan is complete.
- Q6 → U Undetermined. The scan state is unstated; by position 1 of Section 4 the code is U: never force a judgement — complete the scan state first.
