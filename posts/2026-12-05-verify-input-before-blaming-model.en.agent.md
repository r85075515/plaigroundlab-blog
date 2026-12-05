# Input Verification and Defect Attribution Runbook

Purpose: given a defect-attribution situation for a generation or processing pipeline, produce the single judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements that take the evidence rules of Section 1 and the conditions of Section 3 as premises; a condition a situation does not mention is treated as meeting the applicability premises of Section 5, and a fact stated in plain words is judged as stated.

## 0. Definitions and Result Codes

- Input: the reference image, prompt, parameter set, or other material fed into a generation or processing pipeline; a defect in the pipeline's output may come from the input, or from the pipeline itself.
- Approved reference: the one version of the input that has been approved as the standard; whether an input is good is judged only against the approved reference, never against an impression or a retelling.
- Derivative version: a version produced from the original by regenerating, re-encoding, cropping, face-swapping, upscaling, or any other processing; a derivative is not the original, however similar it looks.
- Input verification: complete only when all three checks are done — provenance tracing (where this input came from, and whether it is the approved original or a derivative), comparison against the approved reference (compared item by item, with match or deviation recorded), and quality checks (measurable items such as resolution, corruption, and missing parts, checked and recorded).
- Controlled rerun: running the pipeline once more with the verified input under exactly the same conditions as the original run, to observe whether the same defect recurs.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - I Input defect: input verification is complete, and its results show the input itself deviates from the approved reference or fails the quality checks. The defect is charged to the input; fix the input and rerun, and never judge the pipeline or model defective on this basis.
  - U Undetermined: verification of the input was attempted, but provenance cannot be traced, the approved reference is missing, or the evidence conflicts, so whether the input is good cannot be confirmed. Stop and attribute nothing; complete the evidence first, then judge.
  - W Input not verified: input verification is not yet complete, and none of the blockers under U has been encountered — it simply has not been checked yet. Any conclusion about the pipeline or model is void; complete input verification before any attribution.
  - M Pipeline defect: input verification is complete and the input passes, and a controlled rerun reproduces the same defect. The defect is charged to the pipeline or model and handled as a pipeline defect.
  - N Defect not reproduced: input verification is complete and the input passes, and a controlled rerun does not reproduce the same defect. The pipeline or model must not be judged defective; record it as not reproduced and keep the original records for observation.
  - P Output passes: input verification is complete and the input passes, and the output has been checked against the specification with no defect reported. Pass, deliverable.

## 1. Evidence Rules

- Verify the input first, attribute second: before input verification is complete, any conclusion that "the pipeline is broken" or "the model is no good" is only a guess and has no standing as a judgement.
- Only the approved reference counts: whether an input deviates is judged by the result of actually comparing it against the approved reference; feeling that it looks off, or inferring a bad input backwards from a bad output, does not complete a comparison.
- Derivatives must be declared: if an input is a derivative version, the way it was derived must be written in the record; using one as the original on the strength of a similar appearance, without declaring it, means provenance tracing is not complete.
- An output defect is not evidence about the input: a defective output proves only that the output is defective; it cannot prove the input was bad, and it cannot prove the pipeline was bad either — attribution must meet the conditions of Section 3 item by item.

## 2. Classification and Completion Tests

- Provenance test: provenance tracing is complete only when the input's direct source can be named and it is judged to be the approved original or a stated kind of derivative.
- Comparison test: the comparison is complete only when the input has been compared item by item against the approved reference and the matching or deviating items recorded; merely saying "it looks the same" does not count.
- Quality test: the quality check is complete only when measurable items such as resolution, corruption, and missing parts have actually been measured or read and recorded.
- Rerun test: a controlled rerun must use the verified input under exactly the same conditions as the original run; a rerun with a changed input or changed conditions is not a controlled rerun, and its result has no standing for an M or N judgement.

## 3. Conditions for Each Judgement

- I holds when: all three parts of input verification are complete, and any one of their results shows the input deviating from the approved reference or failing the quality checks.
- U holds when: verification was attempted, but provenance cannot be traced, the approved reference is missing, or the pieces of evidence conflict with each other, so whether the input is good cannot be confirmed, and the situation is not I.
- W holds when: input verification is not yet complete, no blocker such as untraceable provenance, a missing reference, or conflicting evidence has been encountered, and the situation is not I or U.
- M holds when: all three parts of input verification are complete and all pass, a controlled rerun has been completed, and the same defect recurs in the rerun — all three together.
- N holds when: all three parts of input verification are complete and all pass, a controlled rerun has been completed, and the same defect does not recur in the rerun.
- P holds when: all three parts of input verification are complete and all pass, the output has been checked against the specification, and no defect has been reported.

## 4. Judgement Order (Priority; Take the First That Applies)

Check each situation in order and take the first code that applies; a condition a situation does not mention is treated as meeting the applicability premises, and a fact stated in plain words is judged as stated:

1. I Input defect: input verification is complete, and its results show the input deviating from the approved reference or failing the quality checks → I, charge the defect to the input, fix the input and rerun, and never judge the pipeline or model defective on this basis.
2. U Undetermined: verification was attempted, but provenance cannot be traced, the approved reference is missing, or the evidence conflicts, so whether the input is good cannot be confirmed, and the situation is not I → U, stop and attribute nothing; complete the evidence first, then judge.
3. W Input not verified: input verification is not yet complete and no blocker has been encountered, and the situation is not I or U → W, any conclusion about the pipeline or model is void; complete input verification before any attribution.
4. M Pipeline defect: input verification is complete and all of it passes, and a controlled rerun reproduces the same defect, and the situation is none of the above → M, charge the defect to the pipeline or model and handle it as a pipeline defect.
5. N Defect not reproduced: input verification is complete and all of it passes, and a controlled rerun does not reproduce the same defect, and the situation is none of the above → N, the pipeline or model must not be judged defective; record it as not reproduced and keep the original records for observation.
6. P Output passes: input verification is complete and all of it passes, the output has been checked against the specification with no defect reported, and the situation is none of the above → P, pass, deliverable.

## 5. Scope and Honest Boundaries

- Premise: this specification takes as its premise that the defect situation is awaiting judgement and the states of the input and the approved reference are listed as the situation states them in plain words. Anything a situation does not mention is treated as holding.
- Keep the verification trail: every attribution must record the provenance result, the comparison result, the quality-check result, and the result code; writing only "the model is no good" or only "the input was the problem" never counts as a completed record.
- Earlier wrong conclusions must be retracted: if a conclusion was drawn earlier, before the input was verified, and completed verification does not agree with it, the original conclusion must be retracted in plain words and the correction recorded; a wrong conclusion must not be left standing in the record.
- No attribution without verification: a situation that has not reached I, M, N, or P must never be written up as attributed; U is written as undetermined with the blocked items attached, and W as not verified with the missing steps attached.
- Judgement reaches only the attribution layer: this specification judges whether a defect is charged to the input, to the pipeline, or recorded as not reproduced; it does not judge the pipeline's overall quality on other tasks, which are separate decisions outside this specification.

## 6. Judgement Exercises (for Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (I / U / W / M / N / P) and the key reason. The answers are in Section 7 — finish first, then compare. A condition not specially noted in this section is treated as meeting the applicability premises; a fact stated in plain words in a situation is judged as stated.

- Q1: A pipeline's output shows a facial deviation. The checker completes all three parts of input verification: provenance tracing shows what was fed in was a derivative version regenerated from the original, comparison against the approved reference shows that derivative's facial features already deviate from the approved reference, and the quality check is recorded. Question: what is the code?
- Q2: A pipeline's output shows a deviation, and the checker attempts to trace the input's provenance, but the provenance record is missing and cannot be traced, and the approved reference itself cannot be found either, so whether the input is good cannot be confirmed. Question: what is the code?
- Q3: A pipeline's output shows a deviation, and the person in charge looks at the output and concludes on the spot that the model has drifted; nobody has yet done the input's provenance tracing, comparison against the approved reference, or quality checks, and no blocker of any kind has been encountered. Question: what is the code?
- Q4: A pipeline's output shows a seam defect. All three parts of input verification are complete and all pass; a controlled rerun with the verified input under exactly the same conditions as the original run is completed, and the same seam defect appears again. Question: what is the code?
- Q5: A pipeline's output shows a one-off colour anomaly. All three parts of input verification are complete and all pass; a controlled rerun with the verified input under exactly the same conditions as the original run is completed, and the colour anomaly does not appear again. Question: what is the code?
- Q6: A pipeline's output is finished. All three parts of input verification are complete and all pass, the output has been checked against the specification, and no defect of any kind has been reported. Question: what is the code?

## 7. Reference Answers

- Q1 → I Input defect. Input verification is complete, and the comparison against the approved reference shows the input itself already deviates from the approved reference, so under item 1 of Section 4 the judgement is I: charge the defect to the input, fix the input and rerun, and never judge the pipeline or model defective on this basis.
- Q2 → U Undetermined. Verification was attempted, but provenance cannot be traced and the approved reference is missing, so whether the input is good cannot be confirmed; under item 2 of Section 4 the judgement is U: stop and attribute nothing, complete the evidence first, then judge.
- Q3 → W Input not verified. None of the three parts of input verification has been done and no blocker has been encountered, so under item 3 of Section 4 the judgement is W: the conclusion about the model is void, and input verification must be completed before any attribution.
- Q4 → M Pipeline defect. Input verification is complete and all of it passes, and the controlled rerun reproduces the same defect, so under item 4 of Section 4 the judgement is M: charge the defect to the pipeline or model and handle it as a pipeline defect.
- Q5 → N Defect not reproduced. Input verification is complete and all of it passes, and the controlled rerun does not reproduce the same defect, so under item 5 of Section 4 the judgement is N: the pipeline or model must not be judged defective; record it as not reproduced and keep the original records for observation.
- Q6 → P Output passes. Input verification is complete and all of it passes, and the output has been checked against the specification with no defect reported, so under item 6 of Section 4 the judgement is P: pass, deliverable.
