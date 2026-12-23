# Verify-the-User's-Actual-Surface Judgement Runbook

Purpose: given an acceptance scenario for a surface claimed to have changed or been synchronised, give exactly one judgement code under this specification. This document is the complete specification: another AI reading only this document can give exactly one judgement for any scenario.
Publisher: PlAIground Lab. Scope: the rules in section 1 and the conditions in section 3 are the premises; conditions a scenario does not mention are taken to meet the premises in section 5, and plain facts are judged as written.

## 0. Definitions and Result Codes

- Surface state: plainly the acceptance target is the surface the user actually uses, plainly the acceptance target is another surface (a different dashboard, another page, or a back-end screen), or unstated, mutually exclusive. Which surface the target is, if not written, is unstated; checking only another surface and not the user's actual surface makes the surface state another surface.
- Live-check state: plainly the target surface was personally loaded and its content checked in place, plainly the target surface has not yet been checked in place, or unstated, mutually exclusive. The live-check state is judged on the target surface: only checking the target itself counts as checked, checking a different surface does not; not written is unstated. Writing only a build status, a self-report of completion, or a relayed result, without writing that the surface was personally loaded, does not count as checked.
- Content result: plainly the content matches the claim and its date is fresh, plainly the content is still the pre-change old version unchanged, plainly the content does not match the claim (the content changed but its items or values differ from the claim, or its date is stale), or unstated, mutually exclusive. The content result is a key fact only where the surface state is the user's actual surface and the live-check state is checked; an actual surface checked without writing which kind of content was found makes the content result unstated. Old version unchanged and content mismatch are mutually exclusive: a whole surface still at the pre-change version is old version unchanged; a version that changed but whose details are wrong or whose date is stale is a content mismatch.
- Result codes (exactly one per scenario, by the priority in section 4):
  - U Undeterminable: the surface state unstated, or the live-check state unstated, or the actual surface checked with the content result unstated. Complete the facts before judging.
  - O Wrong surface: plainly the acceptance target is another surface, and plainly that other surface was personally checked in place. Another surface going green never makes acceptance hold; check the user's actual surface instead.
  - W Awaiting live check: plainly the target surface has not yet been checked in place, and none of the above. Complete the live check first; do not write it as accepted.
  - L Old version unchanged: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content is still the old version unchanged. The change has not taken effect and acceptance does not hold.
  - M Content mismatch: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content does not match the claim. Handle it by the scope of the mismatch; do not write it as passed.
  - P Live check passed: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content matches the claim and its date is fresh. Acceptance holds.

## 1. The Acceptance Rule

- Name the surface first: confirm first that the acceptance target is the very surface the user actually uses; verifying another dashboard, a back-end screen, or another page, however good the result looks, is handled as O and is not acceptance.
- The live check means loading it yourself: the verifier personally loads that surface and looks at its actual content; a self-report of completion, a successful build status, or someone else's relayed result is not a live check, and unchecked is handled as W.
- Read content and date together: the content on the actual surface must match the claim and its date must be fresh; seeing that the layout changed, without checking content and date, is not a pass.
- Keep old and mismatched apart: a whole surface still at the old version is handled as L; content that changed but whose items or values are wrong, or whose date is stale, is handled as M.
- Do not force a judgement when unstated: any key fact — surface state, live-check state, or content result — unstated is treated as U, never guessed from another surface's green light or a screen impression.

## 2. Tests

- Surface test: plainly the target is the user's actual surface and plainly the target is another surface as written; none written is unstated.
- Live-check test: judged by plainly the target surface personally loaded and checked, or plainly the target surface not yet checked, as written; none written is unstated. Where a different surface was checked and the target surface was not, the target surface counts as not yet checked, but the surface state is judged as another surface first.
- Content test: where the actual surface was checked, judged by the content plainly matching the claim with a fresh date, plainly still the old version unchanged, or plainly not matching the claim, as written; none written is unstated.

## 3. Conditions

- U: the surface state unstated, or the live-check state unstated, or the actual surface checked with the content result unstated.
- O: plainly the acceptance target is another surface, plainly that other surface checked in place, and not U.
- W: plainly the target surface not yet checked in place, and none of the above.
- L: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content still the old version unchanged, and none of the above.
- M: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content does not match the claim, and none of the above.
- P: plainly the acceptance target is the user's actual surface, plainly checked in place, plainly the content matches the claim and its date is fresh, and none of the above.

## 4. Judgement Order (Priority, First That Holds)

1. U Undeterminable → U.
2. O Wrong surface → O.
3. W Awaiting live check → W.
4. L Old version unchanged → L.
5. M Content mismatch → M.
6. P Live check passed → P.

## 5. Scope and Honest Boundaries

- Premise: the scenario is one acceptance of a surface claimed to have changed or been synchronised. Key facts have no defaults.
- Record the surface state, the live-check state, the content result, and the code in the judgement trail, and write the checked items and the date of the content result into the judgement record; a record missing items is an incomplete record and does not change the judgement code.
- Short of P, never write that acceptance passed.
- This specification judges only whether acceptance holds, not whether a given change should be made; the change decision is outside this specification.

## 6. Practice (Self-Test)

Give the code (U/O/W/L/M/P) and the key reason for each scenario under sections 0 to 5. Answers are in section 7; finish first, then compare.

- Q1: the acceptance target plainly is the user's actual surface; that surface plainly was personally loaded and checked in place; the content plainly is still the pre-change old version, the whole surface unchanged. Code?
- Q2: the acceptance target plainly is the user's actual surface; that surface plainly was personally loaded and checked in place; the content plainly matches the claim and its date plainly is fresh. Code?
- Q3: which surface the acceptance target is is not written; the checked surface plainly was personally loaded and checked in place; the content plainly matches the claim and its date is fresh. Code?
- Q4: the acceptance target plainly is another dashboard; that dashboard plainly was personally loaded and checked in place and its result plainly is a pass; the user's actual surface plainly was not checked. Code?
- Q5: the acceptance target plainly is the user's actual surface; that surface plainly has not yet been checked in place. Code?
- Q6: the acceptance target plainly is the user's actual surface; that surface plainly was personally loaded and checked in place; the content plainly has changed, but its title and values plainly differ from the claim and its date plainly is stale. Code?

## 7. Reference Answers

- Q1 → L Old version unchanged. The right surface was checked in place, but the whole surface is still the old version, the change has not taken effect, and acceptance does not hold.
- Q2 → P Live check passed. Actual surface, personally checked, content matching, and date fresh — all three together, and acceptance holds.
- Q3 → U Undeterminable. The surface state is unstated, first in priority; without knowing which surface was checked, no judgement can be given.
- Q4 → O Wrong surface. The surface checked in place is another dashboard, and that surface passing is not acceptance of the user's actual surface; the actual surface being unchecked does not convert it into awaiting a live check, because the acceptance target in this scenario is itself the wrong surface, and O precedes W in priority.
- Q5 → W Awaiting live check. The target is the actual surface, but it has not yet been checked in place; complete the live check first and do not write it as accepted.
- Q6 → M Content mismatch. The version has changed, so it is not the old version unchanged; the title and values are wrong and the date is stale, handled as a content mismatch.
