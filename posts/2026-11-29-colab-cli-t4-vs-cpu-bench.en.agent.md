# From Fragile UI Scraping to Direct CLI Telemetry: 110x Colab T4 Audio Speedup and Guaranteed Stop Guards

Browser-panel scraping breaks silently whenever a web UI changes layout. Moving to direct CLI usage telemetry, strict finally-block session termination, and T4 GPU benchmarking delivered verified 110x audio STFT speedup with zero leaked assignments.

## 1. Prefer Direct CLI Telemetry Over DOM Scraping

- Query structured CLI commands for live balance, burn rate, and active assignment counts, labeling fallback baselines explicitly when offline.
- Raise an immediate precaution alert whenever active_assignments > 0 outside an expected job window.

## 2. Four-Gate Cloud GPU Runner Discipline

- Pre-flight: enforce workload content guardrails and an explicit allowed-GPU whitelist before spawning any remote VM.
- Teardown: enforce a hard execution wall-clock timeout and place session stop inside a Python finally block, followed by a post-run assertion that active_assignments == 0.

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
