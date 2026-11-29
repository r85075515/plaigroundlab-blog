# A $0 Circuit Breaker for LLM API Spend: Gross Billing Budgets, Pub/Sub, and Local Heartbeat Locks

Default Cloud Billing budgets often net out credits before firing alerts, and multiple environments frequently share a single billing account. Here is our exact zero-cost circuit breaker combining EXCLUDE_ALL_CREDITS budgets, free-tier Pub/Sub, a 15-minute local heartbeat lock, and automatic API disablement.

## 1. Always Budget on Gross Spend (EXCLUDE_ALL_CREDITS)

- Set creditTypesTreatment=EXCLUDE_ALL_CREDITS on every Cloud Billing Budget so percentages measure gross consumption before promotional credits are applied.
- Trigger automated shutoff at 85% of the credit limit (e.g., $8.50 on a $10.00 credit) to absorb multi-hour GCP billing reporting latency.

## 2. Zero-Cost Alert Bus & Dedicated Subscriptions

- Route budget alerts strictly to a Pub/Sub topic and pull subscriptions (well inside the 10 GB/month free tier), avoiding paid Cloud Functions or Cloud Build triggers.
- Assign each watcher host its own dedicated Pub/Sub subscription so --auto-ack on one machine never steals alerts needed by another.

## 3. Bidirectional Fail-Closed Enforcement

- On threshold breach from either Pub/Sub or same-month billing snapshots, write a local hard-stop lock file and run gcloud services disable generativelanguage.googleapis.com --force.
- Before any billable API call, the client verifies: (a) no active lock file, (b) watcher heartbeat age <= 900 seconds, and (c) max(local_ledger, billed_topline) + estimated_cost <= cap.

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
