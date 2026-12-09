# Sample-First Judgement Runbook

Purpose: given a sample-first scenario before bulk production, return the single judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements that take the sample-first rules in Section 1 and the conditions in Section 3 as their premise; a condition a scenario does not mention is treated as meeting the applicability premise in Section 5, and a fact stated in plain words is judged as stated.

## 0. Definitions and Result Codes

- Sample: one complete finished segment produced under the frozen specification, in the same form as the final delivery; exactly one segment, no more.
- Frozen specification: the single specification shared by the sample and the batch, written down hard at sample judgement; changing any item in it that affects the product's direction, content, or form after judgement counts as a material change; wording polish that does not affect direction, content, or form is not a material change.
- Final judgement: the final judge personally watches the sample's final form in full and states, in plain words, pass or no pass; watching only part of it, a judgement relayed by someone else, or an automated check result alone do not count as a final judgement.
- A sample counts when: it is a single segment, it is in final form, it follows the frozen specification, and the specification has had no material change after its pass — all four must hold; missing any one, the sample does not count.
- Release of bulk: bulk counts as released only when the sample counts and the final judgement is a plain-words pass; bulk started without release always counts as bulk without a sample.
- Result codes (exactly one per scenario, judged in the priority order in Section 4):
  - U Undetermined: any of whether a sample exists, the sample's form, the judge's identity, and the final-judgement result is unstated, so judgement cannot be completed. No forced judgement; complete the information first and judge again.
  - N Bulk-without-a-sample interception: there is no sample, yet bulk production has started or has been proposed. Intercept the bulk, and first make one sample segment under the frozen specification.
  - D Sample does not count: the sample is not a single segment, not in final form, does not follow the frozen specification, or the specification changed materially after its pass. The sample does not count; remake the sample under the frozen specification.
  - F Return for redo: the sample counts, and the final judge has personally watched it in full and stated no pass in plain words. No bulk allowed; revise the specification first, make a new sample, and judge it again.
  - W Awaiting final judgement: the sample counts, but the final judge has not yet watched it in full or has not yet stated a judgement. Bulk must not start early; wait for the final judge in person.
  - P Pass and release: the sample counts, and the final judge has personally watched it in full and stated a pass in plain words. Release bulk under the frozen specification.

## 1. Sample-First Rules

- Sample before bulk: before every batch of bulk production, one sample segment must be produced under the frozen specification; with no sample, no bulk may start.
- The sample is the final form: the sample must be one complete segment in its final delivery form; where the product is a motion product, the sample must be presented in motion — stills, screenshots, and written descriptions do not count as a sample.
- The final judge judges in person: the sample is watched in full, in person, by the final judge, who states the judgement in plain words; a judgement by anyone else, and a pass from an automated check, do not count as a final-judgement pass.
- A pass is what releases bulk: bulk may start only on a plain-words pass by the final judge, with no material change to the specification after that pass; missing either one, bulk must not start.
- No pass means return: a sample that does not pass goes back first — revise the specification, make a new sample, judge it again; never start bulk carrying a rejected sample.

## 2. Establishment Tests

- Existence test: the scenario states in plain words whether a sample exists; only then is the existence information complete — unstated counts as unstated.
- Form test: the sample is one complete segment, in the same form as the final delivery, a motion product presented in motion; only then does the form hold — stills, screenshots, written descriptions, or incomplete fragments all fail the form.
- Specification test: the sample follows the frozen specification, and the specification has had no material change after its pass; only then does the specification hold — any failure means it does not hold.
- Final-judgement test: the final judge personally watches the sample's final form in full and states the result in plain words; only then is the final judgement complete — a judge who is not the final judge in person, a partial watch, or an unstated result all count as an incomplete final judgement.
- Sample-counts test: single segment, final form, follows the frozen specification, no material change after its pass — all four must pass for the sample to count.

## 3. Conditions for Each Judgement

- U holds when: any of whether a sample exists, the sample's form, the judge's identity, and the final-judgement result is unstated, so that judgement cannot be completed under Section 1.
- N holds when: there is no sample, yet bulk production has started or has been proposed, and the case is not U.
- D holds when: a sample exists, but any of the four counting conditions does not hold, and the case is not U or N.
- F holds when: the sample counts, the final judgement is a plain-words no pass, and the case is not U, N, or D.
- W holds when: the sample counts, the final judgement is not yet complete, and the case is not U, N, D, or F.
- P holds when: the sample counts, the final judgement is a plain-words pass, and no case above holds.

## 4. Judgement Order (Priority, Take the First That Holds)

For each scenario, check in order and take the first code that holds; a condition a scenario does not mention is treated as meeting the applicability premise, and a fact stated in plain words is judged as stated:

1. U Undetermined: any of whether a sample exists, the sample's form, the judge's identity, and the judgement result is unstated → U; no forced judgement, complete the information first and judge again.
2. N Bulk-without-a-sample interception: there is no sample, yet bulk has started or has been proposed, and the case is not U → N; intercept the bulk, and first make one sample segment under the frozen specification.
3. D Sample does not count: any of the four counting conditions does not hold, and the case is not U or N → D; the sample does not count, remake the sample under the frozen specification.
4. F Return for redo: the sample counts, the final judgement is a plain-words no pass, and no case above holds → F; no bulk allowed, revise the specification first, make a new sample, and judge it again.
5. W Awaiting final judgement: the sample counts, the final judgement is not yet complete, and no case above holds → W; bulk must not start early, wait for the final judge in person.
6. P Pass and release: the sample counts, the final judgement is a plain-words pass, and no case above holds → P; release bulk under the frozen specification.

## 5. Scope and Honest Boundaries

- Premise: this specification takes "bulk production awaiting judgement, with the sample and final-judgement states listed in plain words in the scenario" as its premise. Anything a scenario does not mention is treated as holding; where any of whether a sample exists, the sample's form, the judge's identity, or the judgement result is not listed in plain words, judge it U under Section 3.
- Keep a record of every judgement: for every sample judgement, record the specification version, the sample's form, the judge, and the result code; writing only "submitted for review" does not count as a completed record.
- A sample is exactly one segment: making several segments in place of a final judgement, or calling a small batch a sample, does not count as sample-first.
- Never write unreleased as released: a scenario that does not reach P must never be written as bulk released; for U write undetermined with the missing items, for N write bulk-without-a-sample interception with the interception handling, for D write sample does not count with the failing items, for F write return for redo with the revision handling, and for W write awaiting final judgement with who is being waited for.
- The judgement covers release only: this specification judges whether bulk may start; it does not judge whether the product itself is good, how the specification should be revised, or the final judge's taste — those are handled elsewhere and are outside this specification.

## 6. Judgement Exercises (For Self-Testing)

For each scenario below, give, under Sections 0 to 5: the result code (U / N / D / F / W / P) and the key reason. The answers are in Section 7 — finish first, then compare. A condition not specially noted in this section is treated as meeting the applicability premise; a fact stated in plain words in a scenario is judged as stated.

- Q1: One complete sample segment is produced under the frozen specification, in the same form as the final delivery — a motion product, presented in motion; the final judge personally watches it in full and states a pass in plain words, the specification has no material change after the pass, and bulk production is now proposed. Question: what is the code?
- Q2: One complete sample segment is produced under the frozen specification, in the same form as the final delivery; the final judge personally watches it in full and states no pass in plain words, and the team proposes revising the specification first and making a new sample. Question: what is the code?
- Q3: One complete sample segment is produced under the frozen specification, in the same form as the final delivery; the final judge has not yet watched the sample and has given no judgement at all, and the team proposes waiting for the judgement before starting bulk. Question: what is the code?
- Q4: There is no sample at all, and the team has already started bulk production directly; all other information is stated in plain words. Question: what is the code?
- Q5: For a motion product, only still screenshots are submitted as the sample, the form information is stated in plain words, and the team declares that this sample has passed review. Question: what is the code?
- Q6: A scenario is submitted for judgement, but whether a sample exists is not stated in plain words, and the judge's identity is also not stated in plain words. Question: what is the code?

## 7. Reference Answers

- Q1 → P Pass and release. The sample counts and the final judgement is a plain-words pass, judged P at position 6 in Section 4: release bulk under the frozen specification.
- Q2 → F Return for redo. The sample counts and the final judgement is a plain-words no pass, judged F at position 4 in Section 4: no bulk allowed, revise the specification first, make a new sample, and judge it again.
- Q3 → W Awaiting final judgement. The sample counts and the final judgement is not yet complete, judged W at position 5 in Section 4: bulk must not start early, wait for the final judge in person.
- Q4 → N Bulk-without-a-sample interception. There is no sample, yet bulk has started, judged N at position 2 in Section 4: intercept the bulk, and first make one sample segment under the frozen specification.
- Q5 → D Sample does not count. A motion product submitted only as still screenshots fails the form, judged D at position 3 in Section 4: the sample does not count, remake a motion sample under the frozen specification.
- Q6 → U Undetermined. Whether a sample exists and the judge's identity are both unstated, judged U at position 1 in Section 4: no forced judgement, complete the information first and judge again.
