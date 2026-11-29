# Zero-Token Fleet Ops: Replacing Polling Token Burners with On-Demand Snapshots and Cloudflare Access

Auto-refreshing dashboards backed by periodic LLM calls silently drain quotas overnight. Here is how we built a mobile-ready Fleet Ops dashboard with zero background polling, local snapshot reads, strict field redaction, and Access-before-DNS rollout.

## 1. Zero Background Polling & Zero LLM Calls

- Forbid setInterval loops in dashboard UI assets; fetch data only on initial load and explicit manual refresh clicks.
- Serve metrics strictly from cached JSON state files and 0-token OS/CLI inspections; never invoke an LLM inside a web request handler.

## 2. Whitelist Snapshots & Recursive Redaction

- Drop entire feed items containing [SECRET] markers or PEM/RSA key headers before building headlines or snippets.
- Pass every JSON payload through a recursive sanitizer stripping emails, Bearer tokens, API key and personal token prefixes, long base64 strings, and banned identifiers.

## 3. Mandatory Access-Before-DNS Rollout Order

- Step 1: Create the Zero Trust reusable Allow policy (admin identity only, zero bypass rules) and Self-Hosted Application first.
- Step 2: Only then wire the Tunnel ingress rule and proxied DNS CNAME.
- Step 3: Assert unauthenticated curl -I returns HTTP 302/403 on both / and /api/*; revert DNS and ingress immediately if 200 is ever observed.

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
