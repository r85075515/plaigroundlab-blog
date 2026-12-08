# Quota-Pool Routing Judgement Runbook

Purpose: given a dispatch pool-routing scenario, return the single unique judgement code under this specification. This document is the complete specification: another AI reading only this document can return a unique judgement for any scenario.
Publisher: PlAIground Lab. Scope: judgements premised on the pool rules in Section 1 and the conditions in Section 3; a condition a scenario does not mention is treated as meeting the applicability premise in Section 5, and a fact stated in plain words is judged as stated.

## 0. Definitions and Result Codes

- Work kind: the category judged when a piece of work arrives; there are only three — dispatch and whole-picture judgement, sampling inspection and final verification, and bulk repetition and generation burn (defined below).
- Dispatch and whole-picture judgement: work that can only be decided with a view of the whole picture, including breaking work down, deciding who it goes to, handling cross-line conflicts, and escalation judgements.
- Sampling inspection and final verification: sampling checks on a finished product, or the final judgement of whether it may be released; the result directly decides whether the product can be delivered.
- Bulk repetition and generation burn: work whose steps are already written down hard and can be executed repeatedly, including batch generation, routine scanning, format conversion, and repetitive processing; it needs no whole-picture judgement and is not final verification.
- Expensive pool: a paid quota pool whose cost is markedly higher than the other pools. Free or low-cost pool: a quota pool that is free, or whose cost is markedly lower than the expensive pool. The tier is as stated in plain words in the scenario.
- Expiry-waste risk: a free or low-cost pool counts as holding this risk only when all three hold at once — it still holds more than thirty percent, it resets in less than two days, and it is currently idle with frozen, verified fuel available to feed it; missing any one of the three, the risk does not hold.
- Fuel: work whose specification is frozen and which has been verified, ready to be fed to a pool at once; unverified ideas do not count as fuel.
- Result codes (exactly one per scenario, judged by the priority order in Section 4):
  - U Undetermined: the work kind is unstated, or any of the cost tier and reset time needed to choose a pool is unstated, so routing cannot be completed. No forced routing; complete the information first and judge again.
  - B Burn-the-expensive-pool interception: the work kind is bulk repetition and generation burn, yet it has been routed to the expensive pool. Intercept it and reroute it to a free or low-cost pool; do not execute the original routing.
  - X Expiry-waste interception: all three parts of the expiry-waste risk hold, that pool is still idle and unfed, and there is no burn-the-expensive-pool case. Feed that pool its frozen, verified fuel first; do not leave it idle until reset.
  - O Ordering error: several pools of the same tier are available at once, ordered most-remaining first rather than earliest-reset first, every pool is more than two days from reset, and no case above holds. Rearrange earliest-reset first; do not order by remaining amount.
  - E Correct use of the expensive pool: the work kind is dispatch and whole-picture judgement, or sampling inspection and final verification, routed to the expensive pool, with complete information and no interception. Execute the original routing.
  - L Correct use of a low-cost pool: the work kind is bulk repetition and generation burn, routed to a free or low-cost pool, several pools ordered earliest-reset first, with complete information and no interception. Execute the original routing.

## 1. Pool Rules

- Classify before choosing: when a piece of work arrives, judge its work kind first, and only then decide which pool to use; choosing a pool before classifying does not count as completed routing.
- The expensive pool does brain work only: the expensive pool may take only two kinds of work — dispatch and whole-picture judgement, and sampling inspection and final verification.
- Bulk burn always goes low-cost: bulk repetition, batch generation, and routine scanning are always routed to a free or low-cost pool and must not occupy the expensive pool.
- Earliest expiry first: when several pools of the same tier are available at once, order them by reset time, earliest first; the remaining amount is recorded only and is never the ordering basis.
- No forced routing on missing information: when the work kind is unstated, or the cost tier and reset time needed to choose a pool are unstated, guessing a route is not allowed; complete the information first.

## 2. Classification and Completion Tests

- Classification test: the scenario states the work kind in plain words, and it is one of the three in Section 0; only then is classification complete. Unstated, or not one of the three, counts as unstated.
- Pool-information test: the scenario states, in plain words, the cost tier and the reset time of every pool involved; only then is pool information complete. Any one unstated counts as unstated.
- Expiry-waste test: check, item by item, more than thirty percent remaining, reset in less than two days, and currently idle with frozen, verified fuel available; the risk holds only when all three are stated in plain words to hold. Any one not stated to hold counts as not holding.
- Order test: when several pools of the same tier are available at once, the order counts as correct only when it is stated to follow reset time, earliest first; an order stated to follow most-remaining first counts as an ordering error.
- Correct-routing test: classification complete, pool information complete, work kind matching the chosen pool tier, and the order among several pools correct — all four must pass for routing to count as correct.

## 3. Conditions for Each Judgement

- U holds only when: the work kind is unstated, or any of cost tier and reset time is unstated, so that routing cannot be completed under Section 1.
- B holds only when: the work kind is bulk repetition and generation burn, yet it has been routed to the expensive pool, and U does not hold.
- X holds only when: all three parts of the expiry-waste risk hold, that pool is still idle and unfed, and neither U nor B holds.
- O holds only when: several pools of the same tier are ordered most-remaining first, every pool is more than two days from reset, and none of U, B, or X holds.
- E holds only when: the work kind is dispatch and whole-picture judgement, or sampling inspection and final verification, it has been routed to the expensive pool, the information is complete, and none of the above holds.
- L holds only when: the work kind is bulk repetition and generation burn, it has been routed to a free or low-cost pool, several pools are ordered earliest-reset first, the information is complete, and none of the above holds.

## 4. Judgement Order (Priority Order, Take the First That Holds)

For each scenario, check in order and take the first code that holds; a condition a scenario does not mention is treated as meeting the applicability premise, and a fact stated in plain words is judged as stated:

1. U Undetermined: the work kind is unstated, or any of cost tier and reset time is unstated → U; no forced routing, complete the information first and judge again.
2. B Burn-the-expensive-pool interception: bulk-burning work has been routed to the expensive pool, and U does not hold → B; intercept it and reroute it to a free or low-cost pool, and do not execute the original routing.
3. X Expiry-waste interception: all three parts of the expiry-waste risk hold, the pool is still idle and unfed, and neither U nor B holds → X; feed that pool its frozen, verified fuel first, and do not leave it idle until reset.
4. O Ordering error: several pools of the same tier are ordered most-remaining first, every pool is more than two days from reset, and none of U, B, or X holds → O; rearrange earliest-reset first, and do not order by remaining amount.
5. E Correct use of the expensive pool: dispatch and whole-picture judgement, or sampling inspection and final verification, routed to the expensive pool, with complete information, and none of the above holds → E; execute the original routing.
6. L Correct use of a low-cost pool: bulk-burning work routed to a free or low-cost pool, several pools ordered earliest-reset first, with complete information, and none of the above holds → L; execute the original routing.

## 5. Scope and Honest Boundaries

- Premise: this specification is premised on a dispatch-routing scenario awaiting judgement, with the work kind and each pool's cost tier and reset time listed as stated in the scenario. A condition a scenario does not mention is treated as holding; where the work kind, a cost tier, or a reset time is stated in plain words to be missing, Section 3 assigns U.
- Keep a record of every judgement: for every routing, record the work kind, the chosen pool, that pool's reset time, and the result code; writing only "dispatched" does not count as a completed record.
- Do not loosen the numeric thresholds: the three thresholds for expiry waste must all hold; a vague phrase is no substitute for any one of them.
- Nothing short of correct use may be written as correctly routed: a scenario that does not reach E or L must never be written as correct routing; U is written as undetermined with the missing items attached, B as burn-the-expensive-pool interception with the rerouted pool attached, X as expiry-waste interception with the three-threshold comparison attached, and O as ordering error with the rearranged order attached.
- The judgement covers routing only: this specification judges which pool a piece of work should burn and the order among several pools; it does not judge whether the work itself is done well, the quality of the product, or price negotiation for a pool — those are handled elsewhere and are outside this specification.

## 6. Judgement Exercises (For Self-Testing)

For each scenario below, give, under Sections 0 to 5: the result code (U / B / X / O / E / L) and the key reason. The answers are in Section 7 — finish first, then compare. A condition not specially noted in this section is treated as meeting the applicability premise; a fact stated in plain words in a scenario is judged as stated.

- Q1: A piece of bulk repetition and generation burn work, with cost tier and reset time both stated in plain words, has nevertheless been routed to the expensive pool. Question: what is the code?
- Q2: A piece of sampling inspection and final verification work, with cost tier and reset time both stated in plain words, has been routed to the expensive pool, with no interception case present. Question: what is the code?
- Q3: A piece of bulk repetition and generation burn work, with cost tier and reset time both stated in plain words, has been routed to a free or low-cost pool; several pools of the same tier are available at once and have been ordered by reset time, earliest first, with no interception case present. Question: what is the code?
- Q4: Several free pools of the same tier are available at once, with cost tier and reset time both stated in plain words, and every pool is more than two days from reset; the order follows most-remaining first rather than earliest-reset first, and there is no expiry-waste case. Question: what is the code?
- Q5: A free pool still holds more than thirty percent, resets in less than two days, and is currently idle, with frozen, verified fuel available to feed it, yet it is still unfed; this scenario contains no case of bulk work routed to the expensive pool, and cost tier and reset time are both stated in plain words. Question: what is the code?
- Q6: A piece of work arrives for routing, but its work kind is not stated in plain words, and the reset time of the pools involved is not stated in plain words either. Question: what is the code?

## 7. Reference Answers

- Q1 → B Burn-the-expensive-pool interception. The work kind is bulk repetition and generation burn yet it was routed to the expensive pool, judged B at position 2 of Section 4: intercept it and reroute it to a free or low-cost pool, and do not execute the original routing.
- Q2 → E Correct use of the expensive pool. Sampling inspection and final verification routed to the expensive pool, with complete information and no interception, judged E at position 5 of Section 4: execute the original routing.
- Q3 → L Correct use of a low-cost pool. Bulk-burning work routed to a free or low-cost pool, several pools ordered earliest-reset first, with complete information and no interception, judged L at position 6 of Section 4: execute the original routing.
- Q4 → O Ordering error. Several pools of the same tier ordered most-remaining first, every pool more than two days from reset, and no expiry waste, judged O at position 4 of Section 4: rearrange earliest-reset first.
- Q5 → X Expiry-waste interception. All three parts of the expiry-waste risk hold, the pool is still idle and unfed, and there is no burn-the-expensive-pool case, judged X at position 3 of Section 4: feed that pool its frozen, verified fuel first.
- Q6 → U Undetermined. The work kind is unstated and the reset time is unstated, judged U at position 1 of Section 4: no forced routing, complete the information first and judge again.
