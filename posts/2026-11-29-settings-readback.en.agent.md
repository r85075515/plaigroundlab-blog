# Settings Readback Judgement Runbook

Purpose: given a settings-saving situation, produce exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give a unique judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the three-stage verification in Section 1 and the evidence rules in Section 2; a condition a situation does not mention is treated as meeting the applicable premises in Section 5, and a fact a situation states explicitly is judged as stated.

## 0. Definitions and Result Codes

- Intended value: the target value this save is meant to store, written down hard before judging, as the basis of every comparison. With no intended value there is no match to speak of.
- Write: sending the intended value into the backend for saving. A success report from the writing end proves only that the request was accepted, not that the saved value is correct.
- Readback: immediately after writing, reading the value of the same setting key, for the same object, back through a backend read path, and comparing it with the intended value.
- Reload: reading the value of the same key once more, by reopening, refreshing the session, or using another independent read path, and comparing it with the intended value.
- Result codes (exactly one per situation, judged by the priority order in Section 4):
  - F Write Failed: the write operation itself explicitly reported failure or was rejected. Not saved.
  - U Undecidable: a backend readback was attempted, but no value could be obtained because of permissions, a service error, or a broken path. Never claim it is saved.
  - D Readback Mismatch: a backend readback value was obtained, but it does not match the intended value. Not saved, no matter what the screen shows.
  - R Reload Mismatch: the immediate readback matches the intended value, but the reload readback does not match the intended value. The save is not stable; not saved.
  - W Not Yet Read Back: the write has been sent, or the screen shows it as saved, but no backend readback has been performed yet. Not yet verified; never claim it is saved.
  - S Verified: the write succeeded, the backend readback matches the intended value, and the reload readback still matches the intended value. All three stages passed; the save counts as complete.

## 1. The Three-Stage Verification Model

- Stage one (write): send the intended value. A write success message is only a clue that the request was accepted, never evidence of saving.
- Stage two (readback): immediately read the same key, for the same object, back through a backend path and compare. A match passes this stage; a mismatch goes to D.
- Stage three (reload): read once more by reopening, refreshing the session, or using an independent path, and compare. An immediate match followed by a reload mismatch goes to R; a reload that still matches passes this stage.
- Division of labour among the three stages: the write governs whether the value was sent in, the readback governs what the backend currently holds, and the reload governs whether what was saved is stable. A failed write goes to F, an unobtainable value to U, a readback mismatch to D, a reload mismatch to R, no readback yet to W, and all three stages passed to S.

## 2. Evidence Rules

- The backend readback is the only evidence: what the screen displays, what the front-end form holds, and the writing end's success message are none of them evidence of saving.
- Same key, same object: both the readback and the reload must read the very setting key that was written, for the very same object; reading the wrong key, or another object's value, does not count as a valid readback even if it matches, and is treated as no valid readback yet performed, handled under W (if a readback was attempted and that key could not be read because of a path problem, handle under U instead).
- The intended value is written down first: the comparison basis is the intended value written down before judging; a target value restated afterwards does not count as the intended value.

## 3. Conditions for Each Code

- F stands: the write operation explicitly reported failure or was rejected. Whenever F stands, judge F first, whatever the screen or any readback shows.
- U stands: the write did not explicitly fail, and a backend readback was attempted, but no value could be obtained because of permissions, a service error, or a broken path.
- D stands: the write did not explicitly fail, a backend readback value was obtained, and that value does not match the intended value (a default, an old value, or any other value all count as a mismatch).
- R stands: the write did not explicitly fail, the immediate readback matches the intended value, and a reload readback value was obtained but does not match the intended value.
- W stands: the write did not explicitly fail, and no backend readback has been performed yet (or there is only a screen display and a success message, with no valid readback).
- S stands: the write succeeded, the immediate readback matches the intended value, and the reload readback still matches the intended value — all three present.

## 4. Judgement Order (Priority Order, Take the First That Applies)

For each situation, check in order and take the first code that applies; a condition the situation does not mention is treated as meeting the applicable premises, and a fact stated explicitly is judged as stated:

1. F Write Failed: the write operation itself explicitly reported failure or was rejected → F, not saved; fix the write method, write again, and verify again.
2. U Undecidable: a backend readback was attempted, but no value could be obtained because of permissions, a service error, or a broken path, and F does not apply → U, never claim it is saved; repair the readback path first, then judge.
3. D Readback Mismatch: a backend readback value was obtained, but it does not match the intended value → D, not saved, no matter what the screen shows; write through the backend and verify again.
4. R Reload Mismatch: the immediate readback matches the intended value, but a reload readback value was obtained and does not match the intended value → R, the save is not stable and does not count as saved; find the cause, write again, and verify again.
5. W Not Yet Read Back: the write has been sent, or the screen shows it as saved, but no backend readback has been performed yet, and F, U, D, and R do not apply → W, not yet verified; never claim it is saved; do the readback and the reload, then judge.
6. S Verified: the write succeeded, the backend readback matches the intended value, and the reload readback still matches the intended value → S, all three stages passed; the save counts as complete.

## 5. Scope and Honest Boundaries

- Premise: this specification assumes the intended value has been written down, the write result can be confirmed, and a backend read path exists in principle. Anything a situation does not mention is treated as holding.
- Never claim what is not verified: any situation short of S may never be claimed as saved, complete, or in effect; write W as unverified, and U as undecidable with its reason attached.
- Verification reaches only as far as the readback: S proves only that the value the backend holds matches the intended value; it does not prove downstream systems have applied the new value — application and effect are verified separately, outside this specification.
- Record the gap: both D and R require recording the actual value read alongside the intended value; writing only "the setting was wrong" does not complete the disposition record.

## 6. Judgement Exercises (for Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (F / U / D / R / W / S) and the key reason. The answers are in Section 7; finish before checking. A condition not specially noted in this section is treated as meeting the applicable premises, and a fact stated explicitly is judged as stated.

- Q1: A settings page shows the new value as saved, but the value obtained by backend readback is still the default and does not match the intended value; the write operation did not report failure. What is the code?
- Q2: A setting was written successfully, the immediate backend readback matches the intended value, and a reload readback still matches the intended value. What is the code?
- Q3: A setting's write has been sent and the writing end reported success, and the screen also shows it as saved, but no backend readback has been performed yet. What is the code?
- Q4: A setting was written successfully and the immediate backend readback matches the intended value, but after reopening, the reload readback value obtained is the old value and does not match the intended value. What is the code?
- Q5: A setting's write operation itself explicitly reported failure and was rejected. What is the code?
- Q6: A setting's write did not report failure, and a backend readback was attempted, but a service error meant no value at all could be read. What is the code?

## 7. Reference Answers

- Q1 → D Readback Mismatch. A backend readback value was obtained and does not match the intended value (still the default), judged D at position 3 of Section 4: not saved, the new value on screen cannot overturn the backend readback, write through the backend and verify again.
- Q2 → S Verified. The write succeeded, the immediate readback matches, and the reload readback still matches — all three stages passed, judged S at position 6 of Section 4: the save counts as complete.
- Q3 → W Not Yet Read Back. The write was sent, with a success message and a screen display, but no backend readback has been performed yet, judged W at position 5 of Section 4: not yet verified, never claim it is saved.
- Q4 → R Reload Mismatch. The immediate readback matches, and the reload readback obtained the old value, which does not match the intended value, judged R at position 4 of Section 4: the save is not stable and does not count as saved.
- Q5 → F Write Failed. The write operation itself explicitly reported failure and was rejected, judged F at position 1 of Section 4: not saved, fix it, write again, and verify again.
- Q6 → U Undecidable. The write did not report failure, and a readback was attempted, but a service error meant no value could be read, judged U at position 2 of Section 4: never claim it is saved, repair the readback path first, then judge.
