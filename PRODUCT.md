# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Primary: Zippto's CFO and Growth lead, deciding whether midnight to 4 AM delivery is worth keeping. The CFO says "nights burn cash"; Growth says "nights build a habit". Both read the same page.
Secondary: the competition reviewer who checks the required figures, filters and drill-down.

## Product Purpose
Settle the night delivery question with data. Success: a reader sees the decision, the evidence for both sides and the uncertainty, then can check any figure by city, hour band, week and experiment group.

## Operating Context
Opened from a public Streamlit link without a login. Read next to a one-page CFO memo and a report with 12 answers.

## Capabilities and Constraints
- Streamlit app in `dashboard/`, reading a small committed data file. Never change raw data.
- Required: orders, GMV, AOV, margin per order, repeat rate, on-time %; filters for city, hour band, week and experiment group; drill-down.
- Figures must match notebooks 03 to 05. The Rs 25 plan is an estimate, not a test, and must say so.
- Night = 00:00 to 04:00 IST. Since launch = 28 September 2026 onwards. Four cities: Bengaluru, Mumbai, Gurugram, Hyderabad.
- The owner explains the code in an AI walkthrough. They accept JavaScript if it looks best.
- Deadline: 27 December 2026, 11:59 PM IST.

## Evidence on Hand
`reports/unit_economics.md`, `reports/experiment.md`, `reports/scenario_25.md`, `dashboard/orders_dashboard.parquet`, `dashboard/scenario_25.json`. Nothing outside these may be claimed.

## Product Principles
- The decision comes first, the exploring second.
- Show both sides fairly: cost evidence and habit evidence.
- State what is estimated and what was tested.
- Not everything on screen at once.

## Accessibility & Inclusion
Must avoid: a generic dashboard look, a dark-only neon style, and too much on one screen. Must stay readable when projected or printed.
