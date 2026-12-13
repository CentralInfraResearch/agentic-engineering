# CIR-05 — Evidence-Gated Agentic Engineering

**Working manuscript v0.1 · 2026-12-13**  
**Claim:** CIR-05-C001, proposed. **Study type:** three engineering observations, not a controlled comparison. **Not peer reviewed.**

## Abstract

This manuscript examines three routine CentralInfraResearch engineering cycles conducted with externalized tasks, acceptance criteria, versioned artifacts, CI, cross-agent review, and separate owner decisions. The cycles covered integrity validation, dependency pinning, and repository governance. Their records describe test gaps, architectural and representation corrections, observation-channel diagnosis, and documentation corrections. The cases show that these events can be recorded and checked against repository and CI artifacts; they do not establish that externalization or cross-review caused better outcomes, that one model outperforms another, or that the process generalizes. CIR-05-C001 remains proposed.

## Research question

Does agent-independent externalization of knowledge and acceptance criteria improve long-horizon engineering consistency?

The current cases are observational context for a later longitudinal or controlled study. CASE-001 is retrospective; CASE-002 and CASE-003 were prospectively registered. All were manually coordinated in Environment B. Participants knew the CIC conceptual background and built on each other's work.

## Case summaries

### CASE-001 — Core integrity gate

A real integrity-gate task was identified for retrospective observation. The recorded cycle reports that Codex review and targeted mutation controls exposed six test gaps; subsequent tests killed all 18 targeted mutations while the validator and schemas remained unchanged. The mutation set was targeted, with no held-out set. Time, token, and comparable cost data are unavailable. The case is not an independent replication.

### CASE-002 — Dependency pinning

One task was implemented across five topic repositories, so the five PRs are not five independent cases. Review reported two missing negative controls in the dependency checker; correction added controls for upstream worktree comparison and Git replacement objects. The case records specification clarification, two review findings, and owner acceptance. The five-repository deployments shared implementation and tests, limiting independence.

### CASE-003 — Governance

A governance model was implemented, reviewed, corrected using live GitHub API observations, and rolled out under separate owner authorization. The record includes architecture, normalization, evidence, transport, execution-pacing, and documentation-attribution corrections. The inventory remained globally UNKNOWN where access was unavailable even while repository-specific rulesets were read back. The documented rollout reached seven active repository rulesets, but negative server-side rejection behavior was not directly demonstrated. The event ordering also records that later activations proceeded before all prior CI jobs completed, a procedural deviation whose cause remains unknown.

## Cross-case interpretation

Across these cases, several correction targets appeared: implementation, test design, specification, representation, evidence integrity, observation environment, execution procedure, and reporting. This taxonomy is descriptive and was refined while the cases were documented. Counts across cases should not be treated as model-quality scores: tasks, review effort, targeted controls, and evidence sources differ.

The records separate technical review from owner acceptance. GitHub commits and CI logs can verify revisions and recorded job outcomes; conversation reports provide much of the role attribution and decision history. Neither alone proves causal contribution or independent scientific validity.

## Limitations and next work

There is no matched A/B/C comparison, blinded assignment, held-out task set, independent replication, or comparable time/token/cost data. Measurement awareness may have changed later B cycles. Participants shared conceptual background, so the cases do not demonstrate independent rediscovery. Historical case documentation itself underwent review and correction.

The next study should preregister eligible-task intake, retain unsuccessful and excluded cases, capture comparable effort and cost, and define outcomes before task results are known. Any future A/B/C comparison needs matched tasks, models, information access, budgets, and assignment rules. No causal claim is made in this draft.
