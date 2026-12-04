# Link Live-Test Judgement Runbook

Purpose: given a link-checking situation, produce the single judgement code defined by this specification. This document is the complete specification: another AI reading only this document can reach exactly one judgement for any situation.
Publisher: PlAIground Lab. Scope: judgements premised on the evidence rules in Section 1 and the conditions in Section 3; conditions a situation does not mention are treated as meeting the prerequisites in Section 5, and facts stated explicitly are judged as stated.

## 0. Definitions and Result Codes

- Link deliverable: a finished piece carrying links as its sources; every link in the piece is judged individually.
- Cited claim: the statement in the piece that a link is cited to support; a link has standing as a source only when its content matches the cited claim.
- Patched-together fake URL: a link that looks as if it came from a real institution or a real page format, but does not exist when actually opened.
- Content mismatch: a link opens successfully, but the opened content's title or topic does not match the cited claim.
- Redirect: a link reports a redirect status and finally lands on another URL; judgement is made on the final page.
- Disputed link: a link already flagged as in dispute, or once reported not found by any tool; a double check must be completed before it is judged.
- Result codes (exactly one per situation, judged in the priority order of Section 4):
  - F Fake blocked: the double check by two tools both report not found. Block it; swap the whole citing section for a new topic and produce anew, with no release.
  - M Content mismatch: the link opens successfully, but its content's title or topic does not match the cited claim. Remove the link; count the claim as having no source.
  - U Undetermined: tool results conflict with each other, or blocked access prevents reading whether the page exists or what it contains. Stop and do not deliver; recheck and clarify first, then judge.
  - W Test incomplete: only the status was checked and the content was not, or a disputed link has completed only a single-tool check. Finish the steps first, then judge; never deliver first.
  - R Verified after redirect: the link redirects and lands on a final page, the final page opens successfully, and its content matches the cited claim. Pass, but update the link to the final URL.
  - P Passed live test: the link opens directly and successfully, with no redirect, and its content's title and topic match the cited claim. Pass, deliverable.

## 1. Evidence Rules

- Link by link: every link is opened and judged individually; sampling a few never counts as verifying the rest.
- Status plus content: a live test holds only when both are checked — the response status shows the page exists, and the opened content's title and topic match the cited claim; either one alone does not count as complete.
- Appearance is not evidence: a domain that looks authoritative, a correct path format, and clean spelling count only as leads, never as a substitute for actually opening the link.
- Follow a redirect to the end: where there is a redirect, the object of judgement is the final page, not the original link's redirect response itself.

## 2. Classification and Completed Tests

- Fake test: the same link opened or fetched by two mutually independent methods, both reporting not found, is what establishes a fake URL.
- Content test: the checker has actually read the opened page's title and topic, compared them item by item against the cited claim, and recorded match or mismatch; only then is the content check complete.
- Completed-test state: only a situation that states explicitly that the checking steps are all present (status and content both checked; for a disputed link, the double check also completed) may proceed to a judgement of R or P.

## 3. Conditions for a Judgement to Hold

- F holds when: the link serves as a delivery source, the double check is completed, and both tools report not found — all three together.
- M holds when: the link opens successfully, the content check is completed, and the check's result is that the title or topic does not match the cited claim.
- U holds when: tool results conflict with each other, or access is blocked, timed out, or otherwise prevents reading whether the page exists or what it contains, so no other code can be assigned.
- W holds when: the test steps are not all present — only the status checked and the content not, or a disputed link with only a single-tool check completed — and F / M / U do not apply.
- R holds when: the link has a redirect, the final page has been followed to, the final page opens successfully, and the content check is completed with a match.
- P holds when: the link has no redirect, opens directly and successfully, and the content check is completed with a match.

## 4. Judgement Order (Priority Order, Take the First That Applies)

For each situation, check in order and take the first code that applies; conditions a situation does not mention are treated as meeting the prerequisites, and facts stated explicitly are judged as stated:

1. F Fake blocked: the double check by two tools both report not found → F, block it, swap the whole citing section for a new topic and produce anew, with no release.
2. M Content mismatch: the link opens successfully, but the opened content's title or topic does not match the cited claim, and F does not apply → M, remove the link, count the claim as having no source.
3. U Undetermined: tool results conflict with each other, or blocked access prevents reading whether the page exists or what it contains, so no other code can be assigned, and F / M do not apply → U, stop and do not deliver; recheck and clarify first, then judge.
4. W Test incomplete: only the status was checked and the content was not, or a disputed link has completed only a single-tool check, so the test steps are not all present, and none of the above applies → W, finish the steps first, then judge; never deliver first.
5. R Verified after redirect: the link redirects and lands on a final page, the final page opens successfully, and its content matches the cited claim, and none of the above applies → R, pass, update the link in the finished piece to the final URL and record the redirect chain.
6. P Passed live test: the link opens directly and successfully, with no redirect, and its content's title and topic match the cited claim, and none of the above applies → P, pass, deliverable.

## 5. Scope and Honest Boundaries

- Prerequisite: this specification presumes a link awaiting judgement, the cited claim stated explicitly, and the checking steps and tool results stated explicitly in the situation. Conditions not mentioned are treated as holding.
- Keep the checking trail: every link must record the opening method, the status, the content-check result, and the result code; writing only "the link is fine" never counts as a completed record.
- State the final URL for a redirect: a judgement of R must record the original link, the final URL, and the content-check result; a finished piece not updated to the final URL does not count as a completed delivery.
- Never claim the unverified: a link that has reached neither R nor P may never be written as a verified source; F is recorded as blocked with a topic swap, M as removed, U as undetermined with the blocked items listed, W as incomplete with the missing steps listed.
- Judgement reaches only link standing: this specification judges whether a link can serve as a delivery source; it does not prove that the cited claim itself is correct at other levels, which are decided separately, outside this specification.

## 6. Judgement Exercises (For Self-Testing)

For each situation below, give, under Sections 0 to 5: the result code (F / M / U / W / R / P) and the key reason. The answers are in Section 7 — finish first, then compare. Conditions not specially noted in this section are treated as meeting the prerequisites; facts stated explicitly are judged as stated.

- Q1: A link serving as a source is opened and fetched by two mutually independent methods; the double check is completed, and both report not found. What is the code?
- Q2: A link opens directly and successfully; the checker has actually read the opened page and completed the content check, and the result is that the page's title and topic are about something else and do not match the cited claim. What is the code?
- Q3: A link opened by the first tool reports not found; opened by the second tool, access is blocked and times out, so whether the page exists and what it contains can both not be read, and the two tools' results conflict with each other and cannot corroborate each other. What is the code?
- Q4: An ordinary link (not a disputed link) has been checked and opens successfully; the checking record records only the status, and the opened page has not yet actually been read and no content check has yet been done. What is the code?
- Q5: A link reports a redirect; the checker has followed it to the final page, the final page opens successfully, and the content check is completed, with title and topic matching the cited claim. What is the code?
- Q6: A link has no redirect and opens directly and successfully, and the content check is completed, with title and topic matching the cited claim. What is the code?

## 7. Reference Answers

- Q1 → F Fake blocked. The double check is completed and both tools report not found, judged F at priority 1 in Section 4: block it, swap the whole citing section for a new topic and produce anew, with no release.
- Q2 → M Content mismatch. The link opens successfully, the content check is completed, and its result is that the title and topic do not match the cited claim, judged M at priority 2 in Section 4: remove the link, count the claim as having no source.
- Q3 → U Undetermined. The two tools' results conflict with each other, and blocked access prevents reading whether the page exists or what it contains, so no other code can be assigned, judged U at priority 3 in Section 4: stop and do not deliver; recheck and clarify first, then judge.
- Q4 → W Test incomplete. Only the status was checked and no content check has yet been done, so the test steps are not all present, judged W at priority 4 in Section 4: complete the content check first, then judge; never deliver first.
- Q5 → R Verified after redirect. The link has a redirect, the final page opens successfully, and the content check matches, judged R at priority 5 in Section 4: pass, update the link in the finished piece to the final URL and record the redirect chain.
- Q6 → P Passed live test. The link has no redirect, opens directly and successfully, and the content check matches, judged P at priority 6 in Section 4: pass, deliverable.
