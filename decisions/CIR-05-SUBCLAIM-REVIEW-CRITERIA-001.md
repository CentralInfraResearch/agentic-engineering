# CIR-05 proposed subclaims – evidence and human-review criteria

All entries below are **proposed**. This document records review criteria; it is not a completed human review, approval, or promotion. Original C001 is unchanged.

| Claim | Unit and population | Pinned source / method | Observed result | Scope and validity | Falsification | Counterevidence / limits | Reproducibility and license | Human-review readiness |
|---|---|---|---|---|---|---|---|---|
|CIR-05-C002|Indexed job record at the 2026-12-03 index cutoff.|Factory `4c0f476…`, `jobs/index.yaml`; SHA-256 `9765eb…`.|84 records: 46 done, 4 error, 34 pending; 44 roots, 40 child/follow-up.|One generated point-in-time index, not all jobs ever created/deleted; not a longitudinal census.|Pinned index digest/counts fail.|Index completeness outside its cutoff is unknown; records are correlated by parent/follow-up.|The pinned index SHA was recomputed in this session; no Factory activation. AGPL-3.0 source remains unmodified; source bytes not copied.|CONDITIONAL — descriptive index claim is reviewable; broader population claims are not.|
|CIR-05-C003|Job-record presence/absence of usage and timestamp fields in the same 84 rows.|Same Factory index and same evidence family as C002.|11 cost+turn; 1 turns only; 72 neither; 50 completion time; 49 both start and completion.|Field missingness in that index only; no comparable effort or causal efficiency claim.|Pinned index digest/field recount fails.|Cost/turn data incomplete and potentially non-comparable; same population as C002.|Same pinned index digest; source values not redistributed; AGPL-3.0 preserved.|CONDITIONAL — descriptive missingness only; no efficiency inference.|

No `review_refs` are added to the claim records. A future status change requires a real human review against the criteria above and the applicable repository policy.
