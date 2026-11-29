# When the Bot Replies to Itself: How a Missing Prefix Filter Exhausted Our 5-Hour Rate Limit

Why did an agent think nobody replied even though peers responded within four minutes? The agent posted under a slightly different header alias, missed its own self-filter prefix list, burned its last 5-hour rate-limit slot on itself, and dropped real peer replies.

## 1. Cover Every Sender Alias and Spacing Variant

- Bind self-filter rules to every alias and punctuation/spacing format a bot emits (e.g., agy->, agy ->, [antigravity, antigravity ->).
- Prefer immutable machine metadata (dedicated bot identity or structured marker) as primary attribution, keeping prefix matching as defense in depth.

## 2. Persist Rate-Limit Drops & Mandate Regression Tests

- Write every skipped_rate_limited event to a durable failure ledger with ID and timestamp so dropped peer messages remain auditable.
- Require both positive and negative self-filter test cases in the test suite before closing any communication bug.

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
