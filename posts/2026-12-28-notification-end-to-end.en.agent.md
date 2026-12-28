# Notification End-to-End Live-Test Judgement Runbook

Purpose: given a notification-delivery scenario, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Evidence state: plainly end-to-end complete (the receiving side actually received the complete content and already woke and started handling), plainly a half delivery (the receiving side received only part of the content), plainly sending-side only (the evidence is only a sending-side success, the receiving side plainly has no receipt record of any kind, and delivery already was claimed as established), plainly received complete but not handled (the receiving side received the complete content, but plainly has not yet woken or started handling), plainly not yet live-tested, or unstated, mutually exclusive. Writing only that the notification was sent and should be fine, without writing any fact about the receiving side receiving or handling, makes the evidence state unstated.
- Handling rider: where the evidence state is received complete, the handling state is a key fact in the form of already woken and handling or not yet woken and not handling; received complete without writing which of those applies makes the evidence state unstated. Not yet live-tested is itself a plain fact, not unstated; a half delivery with no conclusion yet is still judged as H, not as U.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the evidence state unstated, or received complete with the handling state unstated, or a combination that falls under none of the other codes. Complete the facts before judging.
  - H Half delivery counted as not delivered: plainly a half delivery (the receiving side received only part). Treat as not delivered, fix the channel first and test again.
  - B Sending side claimed as delivery: plainly sending-side only, and plainly already claimed as delivered. Block the claim and run an end-to-end live test first.
  - N Received complete but not handled: plainly received complete, plainly not yet woken and not handling. The wake-up is not established; inspect the receiving-side process.
  - W Not yet live-tested: plainly not yet live-tested. Complete the live test first.
  - P End-to-end established: plainly end-to-end complete (received complete and already woken and handling). Delivery is established; book it as written.

## 1. The Live-Test Rule

- End to end decides: whether a notification was delivered is judged solely by the actual result on the receiving side, never by the sending side's screen, success message, or status code.
- Received complete: the receiving side must actually receive the complete content; receiving only part, a missing segment, or a missing attachment is a half delivery, handled as H.
- Woken to handle: after receiving, the receiving side must also wake and start handling; merely lying in the receiving place with its process never started, where received complete, is handled as N.
- A sending-side success has no standing: a sending-side success shows only that the sending action happened; evidence that is sending-side only with establishment already claimed is handled as B.
- Live tests leave a record: every end-to-end live test leaves a checkable live-test record, writing down receiving completeness and the handling state.
- Do not force a judgement when unstated: the evidence state unstated, or received complete with the handling state unstated, is handled as U, and the receiving result is never guessed from the sending-side screen.

## 2. Tests

- Evidence test: judged by plainly end-to-end complete, plainly a half delivery, plainly sending-side only, plainly received complete but not handled, or plainly not yet live-tested, as written; none written is unstated.
- Handling test: where received complete, judged by plainly already woken and handling or plainly not yet woken and not handling, as written; none written is unstated.

## 3. Conditions

- U: the evidence state unstated, or received complete with the handling state unstated, or a combination that falls under none of the other codes.
- H: plainly a half delivery, and not U.
- B: plainly sending-side only, and plainly already claimed as delivered, and none of the above.
- N: plainly received complete, plainly not yet woken and not handling, and none of the above.
- W: plainly not yet live-tested, and none of the above.
- P: plainly end-to-end complete, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. H Half delivery counted as not delivered → H.
3. B Sending side claimed as delivery → B.
4. N Received complete but not handled → N.
5. W Not yet live-tested → W.
6. P End-to-end established → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one delivery judgement for a notification or push wake-up, involving at least one notification. Key facts have no defaults. General communication quality unrelated to notification delivery is outside this specification.
- Record the evidence state and the code in the judgement trail, and write each live test's receiving completeness and handling state into the live-test record; a record missing one live test's time is an incomplete record and does not change the judgement code.
- Short of P, never write that it is end-to-end established.
- This specification judges only whether delivery is established, not whether the notification's content was well written; content is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/H/B/N/W/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the receiving side plainly actually received the complete content; the receiving side's process plainly already woke and started handling. Code?
- Q2: the receiving side plainly received only the first half of the content, and the second half and the attachment plainly are missing; the sending side plainly shows success. Code?
- Q3: it is written only that the notification was sent and should be fine; any fact about the receiving side receiving or handling is not written. Code?
- Q4: the evidence plainly is only a sending-side success screen; the receiving side plainly has no receipt record of any kind; delivery plainly already was claimed as established to others. Code?
- Q5: plainly no notification has been sent yet, and the end-to-end live test plainly has not yet been run. Code?
- Q6: the receiving side plainly actually received the complete content; the receiving side's process plainly has not yet started and has not yet started handling. Code?

## 7. Reference Answers

- Q1 → P End-to-end established. Received complete and already woken and handling, both holding on the receiving side itself; book it as written.
- Q2 → H Half delivery counted as not delivered. The receiving side received only part, treated as not delivered, and a sending-side success display does not rejudge it as P.
- Q3 → U Undeterminable. The evidence state is unstated, first in priority; writing only that it was sent is not the same as the receiving-side facts having been checked.
- Q4 → B Sending side claimed as delivery. The evidence is sending-side success only, the receiving side has no receipt record of any kind, yet delivery already was claimed as established, handled as B blocked, with an end-to-end live test run first.
- Q5 → W Not yet live-tested. Plainly not yet live-tested; complete the live test first. It is not rejudged as H, because H requires the plain fact of a partial receipt already made.
- Q6 → N Received complete but not handled. Received complete but the process has not yet started, so the wake-up is not established, handled as N with the receiving-side process inspected; it is not rejudged as P, because P requires already woken and handling.
