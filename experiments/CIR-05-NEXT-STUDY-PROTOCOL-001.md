# CIR-05 — EVIDENCE-INTEGRATION-001: next-study protocol draft

**State:** draft for review; not preregistered; no experiment authorized or executed.

## Historical evidence and claim boundary

The existing record can support a bounded descriptive longitudinal engineering case study after task relationships and missingness are coded. It cannot support causal efficiency or agent-independent claims. The token-provider state remains UNKNOWN.

## Minimum future study

Use a descriptive census of the pinned 84-root snapshot, retaining error/pending/retry/follow-up and missing-data states. Do not infer unregistered/deleted population or causal effects. For a future efficacy claim, pre-register matched tasks, fixed models/tools/budgets, independent review criteria, and complete time/token/correction logs; treat that as a separate prospective study.

## Required record before execution

- Exact repository, source commit, workflow/run and artifact IDs; preserve raw artifacts and compute SHA-256 from downloaded bytes.
- Freeze eligibility, exclusions, unit of analysis, grouping/deduplication, outcomes and stopping/adjudication rules before seeing new outcomes.
- Separate implementation and integration checks from empirical outcomes and generalization claims.
- Record failed, skipped, timeout, unavailable and UNVERIFIABLE observations; do not silently remove them.
- Treat reruns/retries over the same source population as repeated executions, not new independent units.
- Keep the existing claim status proposed until a separate scientific review and owner decision.

## Open decisions

- 84 indexed roots are not all ever-created/deleted/unregistered tasks
- At least 34 pending at index time; denominator is task-state snapshot, not completed study cases
- Only 12 have cost+turn data, one turns-only; most lack comparable effort metrics
- Retries and follow-up child jobs are correlated with root tasks
- No control group or matched alternative workflow; no causal efficiency claim

Sample size, candidate selection and success thresholds remain unfrozen. This draft must be reviewed and version-pinned before any confirmatory data collection.
