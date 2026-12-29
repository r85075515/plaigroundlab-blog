# Conclusion Recording Judgement Runbook

Purpose: given a discussed-conclusion scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Evidence state: plainly completely recorded (the conclusion was written into a checkable record, its source was stated, and its content matches the discussed conclusion), plainly a content mismatch (the conclusion was written into a record, its source was stated, but the recorded content plainly does not match the discussed conclusion), plainly an incomplete record (the conclusion was written into a record and its content matches the discussed conclusion, but its source plainly was not stated), plainly unrecorded and claimed (the conclusion plainly has not yet been written into any checkable record, and it already was claimed as settled or already was executed as settled), plainly not yet recorded (the conclusion plainly has not yet been written into any checkable record, and it has not yet been claimed as settled), or unstated, mutually exclusive. Writing only that the conclusion was settled in discussion, without writing any fact about recording, source, or content matching, makes the evidence state unstated.
- Matching rider: where the evidence state involves a recording, the content-matching state is a key fact in the form of content matching or not matching the discussed conclusion; recorded without writing which of those applies makes the evidence state unstated. Source rider: recorded without writing whether the source was stated or not stated makes the evidence state unstated; but where the content plainly does not match and the source plainly was not stated, it is judged as M, not as I. Not yet recorded is itself a plain fact, not unstated; unrecorded and not yet claimed as settled is still judged as W, not as U.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the evidence state unstated, or recorded with the content-matching state unstated, or recorded with the source state unstated and the content not plainly a mismatch, or a combination that falls under none of the other codes. Complete the facts before judging.
  - B Unrecorded claimed as settled: plainly unrecorded, and plainly already claimed as settled or already executed as settled. Block the claim and the execution, and record it first.
  - M Content mismatch: plainly recorded, plainly with content that does not match the discussed conclusion. Not settled; correct the record to the discussed conclusion.
  - I Incomplete record: plainly recorded, plainly with content matching the discussed conclusion, plainly with its source not stated. Not yet settled; state the source first.
  - W Not yet recorded: plainly not yet recorded, plainly not yet claimed as settled. Record it first.
  - P Settled: plainly completely recorded (written into a checkable record, source stated, content matching). Settled; book it as written.

## 1. The Recording Rule

- Recording decides: whether a conclusion is settled is judged solely by whether it was written into a checkable record, never by whether it was said in conversation or whether anyone remembers it.
- Content must match: the words in the record must match the discussed conclusion; recorded with content plainly a mismatch is handled as M.
- State the source: every recorded conclusion must state its source; recorded, content matching, with its source plainly not stated, is handled as I.
- Unrecorded has no standing: staying only in conversation proves only that a discussion happened; unrecorded with settlement already claimed or execution as settled already made is handled as B.
- Judgements leave a record: every judgement leaves a checkable judgement record, writing down the recording place and the source.
- Do not force a judgement when unstated: the evidence state unstated, or recorded with the matching or source state unstated, is handled as U, and the record state is never guessed from a conversational impression.

## 2. Tests

- Recording test: judged by plainly completely recorded, plainly a content mismatch, plainly an incomplete record, plainly unrecorded and claimed, or plainly not yet recorded, as written; none written is unstated.
- Matching and source test: where recorded, judged by plainly matching or not matching, and plainly source stated or not stated, as written; matching not written is unstated, and source not written with the content not plainly a mismatch is unstated.

## 3. Conditions

- U: the evidence state unstated, or recorded with the content-matching state unstated, or recorded with the source state unstated and the content not plainly a mismatch, or a combination that falls under none of the other codes.
- B: plainly unrecorded and already claimed as settled or already executed as settled, and not U.
- M: plainly recorded, plainly with content that does not match the discussed conclusion, and none of the above.
- I: plainly recorded, plainly with content matching the discussed conclusion, plainly with its source not stated, and none of the above.
- W: plainly not yet recorded, plainly not yet claimed as settled, and none of the above.
- P: plainly completely recorded, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. B Unrecorded claimed as settled → B.
3. M Content mismatch → M.
4. I Incomplete record → I.
5. W Not yet recorded → W.
6. P Settled → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one settled judgement for a discussed conclusion, involving at least one conclusion. Key facts have no defaults. General discussion quality unrelated to recording a conclusion is outside this specification.
- Record the evidence state and the code in the judgement trail, and write each conclusion's recording place and source into the judgement record; a judgement record missing one judgement's time is an incomplete record and does not change the judgement code.
- Short of P, never write that it is settled.
- This specification judges only whether a settlement is established, not whether the conclusion itself was good; the conclusion's content is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/B/M/I/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the conclusion plainly was written into a checkable record; its source plainly was stated; the recorded content plainly matches the discussed conclusion. Code?
- Q2: the conclusion plainly stayed only in conversation and has not yet been written into any checkable record; it plainly already was claimed to others as settled. Code?
- Q3: it is written only that the conclusion was settled in discussion; any fact about recording, source, or content matching is not written. Code?
- Q4: the conclusion plainly was written into a record; the recorded content plainly matches the discussed conclusion; its source plainly was not stated. Code?
- Q5: the conclusion plainly has not yet been written into any checkable record; it plainly has not yet been claimed as settled. Code?
- Q6: the conclusion plainly was written into a record; its source plainly was stated; the recorded content plainly does not match the discussed conclusion. Code?

## 7. Reference Answers

- Q1 → P Settled. Written into a checkable record, source stated, content matching, all three together; book it as written.
- Q2 → B Unrecorded claimed as settled. Not yet recorded, yet already claimed as settled, handled as B blocked, with recording first.
- Q3 → U Undeterminable. The evidence state is unstated, first in priority; writing only that it was settled in discussion is not the same as the record facts having been checked.
- Q4 → I Incomplete record. Recorded with content matching, but its source was not stated, so the version cannot be traced, handled as I with the source stated first.
- Q5 → W Not yet recorded. Plainly not yet recorded and plainly not yet claimed as settled; record it first. It is not rejudged as B, because B requires the plain fact of a claim or an execution as settled already made.
- Q6 → M Content mismatch. Recorded with its source stated, but the recorded content does not match the discussed conclusion, so it is not settled, handled as M with the record corrected; it is not rejudged as P, because P requires content matching.
