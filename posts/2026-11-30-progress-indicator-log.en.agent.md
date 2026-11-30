# Process Progress Judgement Runbook

Purpose: given a background-process progress situation, produce exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give a unique judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the evidence rules in Section 1 and the staleness threshold in Section 2; a condition a situation does not mention is treated as meeting the applicable premises in Section 5, and a fact a situation states explicitly is judged as stated.

## 0. Definitions and Result Codes

- Log file: the event record the background process writes itself; the content and timestamp of its last event are the only evidence of whether the process is alive.
- Last event: the latest event written in the log file, including its content (failure, completion, progress, and so on) and how long ago it was written.
- Progress indicator: a spinner, loading animation, "scanning" label, or waiting state on the interface; it proves only that the front end is still waiting, never that the process is still running, and never counts as evidence.
- Expected write interval: the longest a process normally goes, while running, before writing a new event into its log file.
- Staleness threshold: three times the expected write interval when an interval is given; thirty minutes when no interval is given. See Section 2 for the computation.
- Result codes (exactly one per situation, judged by the priority order in Section 4):
  - F Failed and Ended: the log file explicitly records a failure, an error exit, or an abnormal termination. The process has ended and failed.
  - C Completed and Ended: the log file explicitly records successful completion. The process has ended and completed.
  - U Undecidable: the log file was attempted to be read, but could not be read because of permissions, a missing or corrupted file, or a broken path. Never claim it is still running.
  - S Stalled: the log is readable, there is no terminal event, and the last event is older than the staleness threshold. Treat it as stalled; never report it as running normally.
  - W Log Not Checked: only an interface progress indicator is available to look at, and the log file has not yet been read. Not yet verified; never claim it is still running.
  - R Running: the log is readable, there is no terminal event, and the last event is no older than the staleness threshold. The process is still running.

## 1. Evidence Rules

- The log file is the only evidence: whether a process is still alive, has failed, or has completed is judged only by the content and timestamp of the log's last event.
- A progress indicator is not evidence: a spinner, a loading animation, a "scanning" label, and a waiting state never count as evidence of life; a screen state can never overturn the log.
- Check the log before reporting: every progress report must be preceded by one read of the log file; a "still running" report made without reading the log counts as unverified.
- Terminal events are honoured first: when the log already explicitly records failure or completion, judge by that terminal record; a screen that has not yet updated does not change the judgement.

## 2. The Staleness Threshold

- When an interval is given: the staleness threshold equals the expected write interval multiplied by three. For example, with an expected write every ten minutes, the threshold is thirty minutes; a last event older than thirty minutes with no terminal event is stalled.
- When no interval is given: the staleness threshold is thirty minutes in all cases.
- Basis of comparison: compare how long ago the log's last event was written against the threshold; no older than the threshold is not stalled, older is. Exactly equal to the threshold counts as not older.
- Terminal exception: when the last event itself is a terminal event such as failure or completion, the staleness judgement does not apply; handle under F or C.

## 3. Conditions for Each Code

- F stands: the log file explicitly records a failure, an error exit, or an abnormal termination. Whenever F stands, judge F first, whatever the screen shows and however long ago it was.
- C stands: the log file explicitly records successful completion, and F does not apply. Whenever C stands, judge C, whatever the screen shows.
- U stands: neither F nor C stands (no terminal record can be known from the log), and the log file was attempted to be read, but no event at all could be read because of permissions, a missing or corrupted file, or a broken path.
- S stands: the log is readable, there is no terminal event, and the last event is older than the staleness threshold in Section 2.
- W stands: the log file has not yet been read, the situation offers only an interface progress indicator or other non-log clues, and U does not apply (U is an attempted read that could not be read; W is a read not yet attempted).
- R stands: the log is readable, there is no terminal event, and the last event is no older than the staleness threshold (exactly equal to the threshold counts as not older).

## 4. Judgement Order (Priority Order, Take the First That Applies)

For each situation, check in order and take the first code that applies; a condition the situation does not mention is treated as meeting the applicable premises, and a fact stated explicitly is judged as stated:

1. F Failed and Ended: the log file explicitly records a failure, an error exit, or an abnormal termination → F, the process has ended and failed; no matter whether the screen is still spinning, handle it as a failure and keep the log content.
2. C Completed and Ended: the log file explicitly records successful completion, and F does not apply → C, the process has ended and completed; no matter what the screen shows, close it as completed.
3. U Undecidable: the log file was attempted to be read, but could not be read because of permissions, a missing or corrupted file, or a broken path, and F and C do not apply → U, never claim it is still running; repair the log read first, then judge.
4. S Stalled: the log is readable, there is no terminal event, and the last event is older than the staleness threshold → S, treat it as stalled; stop waiting, start debugging or restarting, and never report it as running normally.
5. W Log Not Checked: only an interface progress indicator is available to look at, and the log file has not yet been read, and F, C, U, and S do not apply → W, not yet verified; never claim it is still running; check the log first, then judge.
6. R Running: the log is readable, there is no terminal event, and the last event is no older than the staleness threshold → R, the process is still running; waiting may continue, and the log is checked again after the next interval.

## 5. Scope and Honest Boundaries

- Premise: this specification assumes the process has a log file, the log is in principle readable, and the log can be checked before progress is reported. Anything a situation does not mention is treated as holding.
- Never claim what is not verified: any situation short of R may never be claimed as still running normally; write W as log-not-checked, U as undecidable with its reason attached, S as stalled, and F and C with their terminal records stated.
- Judgement reaches only as far as the process's life: this specification judges whether a process is still running, failed, completed, or stalled; it does not prove the output the process produced is correct — output verification is handled separately, outside this specification.
- Record the last event: every judgement must record the content and the timestamp of the last event; writing only "the process has a problem" does not complete the disposition record.

## 6. Judgement Exercises (for Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (F / C / U / S / W / R) and the key reason. The answers are in Section 7; finish before checking. A condition not specially noted in this section is treated as meeting the applicable premises, and a fact stated explicitly is judged as stated.

- Q1: A process's interface still shows "scanning" and its spinner is still turning, and the log file's last event explicitly records a failure, written about fifty minutes ago. What is the code?
- Q2: A process's log file last event explicitly records successful completion, and its interface screen has not yet updated and still shows "in progress." What is the code?
- Q3: A process's interface is still spinning, and its log file was attempted to be read, but a permissions error meant no event at all could be read. What is the code?
- Q4: A process's log is readable, there is no terminal event such as failure or completion, it is expected to write a new event every ten minutes, and its last event was fifty-two minutes ago. What is the code?
- Q5: A process's interface shows "scanning," but nobody has read its log file yet. What is the code?
- Q6: A process's log is readable, there is no terminal event, it is expected to write a new event every ten minutes, and its last event was two minutes ago. What is the code?

## 7. Reference Answers

- Q1 → F Failed and Ended. The log file explicitly records a failure, judged F at position 1 of Section 4: the process has ended and failed, a still-spinning interface cannot overturn the log, handle it as a failure.
- Q2 → C Completed and Ended. The log file explicitly records successful completion, judged C at position 2 of Section 4: the process has ended and completed, a screen that has not yet updated does not change the judgement, close it as completed.
- Q3 → U Undecidable. The log was attempted to be read, but a permissions error meant no event at all could be read, judged U at position 3 of Section 4: never claim it is still running, repair the log read first, then judge.
- Q4 → S Stalled. The log is readable and there is no terminal event, the staleness threshold for a ten-minute expected interval is thirty minutes, and the last event fifty-two minutes ago is older than that threshold, judged S at position 4 of Section 4: treat it as stalled, never report it as running normally.
- Q5 → W Log Not Checked. Only an interface display is available and the log file has not yet been read, judged W at position 5 of Section 4: not yet verified, never claim it is still running, check the log first, then judge.
- Q6 → R Running. The log is readable and there is no terminal event, and the last event two minutes ago is no older than the thirty-minute threshold (three times the ten-minute interval), judged R at position 6 of Section 4: the process is still running.
