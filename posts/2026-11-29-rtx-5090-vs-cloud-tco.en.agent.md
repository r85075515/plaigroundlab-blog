# Buy an RTX 5090 or Rent Cloud GPUs? A 36-Month TCO & Workload Break-Even Model

Buying a $2,900+ GPU workstation makes financial sense at high utilization, while bursty workloads belong on hourly rentals. Here is the exact 36-month TCO and break-even equation behind ComputeQuote's RTX 5090 ROI scenario matrix.

## 1. The 36-Month Net TCO Formula

- Local CapEx = GPU street price + supporting host rig (CPU, RAM, high-wattage PSU, chassis).
- Monthly power cost = (load_watts / 1000) * weekly_hours * 4.333 * kwh_rate.
- Local 36-month net TCO = CapEx + (36 * monthly_power) - (CapEx * 3yr_resale_pct).

## 2. Break-Even Decision Rule

- Monthly cloud spend = weekly_hours * 4.333 * cloud_hourly_rate. When monthly_cloud > monthly_power, break-even month M* = CapEx / (monthly_cloud - monthly_power).
- Choose local ownership when M* falls safely inside your active workload window (<= 24 months); choose cloud rental with strict idle auto-terminate when workload hours remain sporadic.

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
