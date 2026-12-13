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


## Source-survey addendum (v0.2 · 2026-12-13)

### Existing evidence boundary

The three CIR-05 cases are repository-backed engineering observations, not a controlled comparison of AI systems. Their PRs, commit revisions, CI records, and review documents provide verifiable artifacts for particular events; attribution and portions of the interaction history remain participant reports. The cases share participants, conceptual background, and a manually coordinated Environment B workflow. Counts of findings or killed targeted mutations are not comparable measures of model quality.

### Initial related work (not a systematic review)

Recent empirical work studies different units and outcomes. The [METR randomized trial preprint](https://arxiv.org/abs/2507.09089) studies experienced open-source developers completing repository tasks with and without early-2025 AI tools; its task-level productivity design differs from these process-level, cross-agent correction observations. The [ESEM 2026 longitudinal study](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67) analyzes developer behavior before and after coding-agent adoption across repositories. It offers a useful comparison for behavioral measures, but does not make the present three cases causal evidence.

This is a starting map, not a systematic literature review. A full comparison should record study design, participant and task populations, agent autonomy, review/verification mechanisms, outcome measures, and threats to validity before drawing any relation to CIR-05-C001.


## v0.3 — Cross-case mechanism analysis

### Repeated process structure, different correction targets

Across the three registered engineering cases, work was externalized into versioned tasks and acceptance criteria, implemented in a repository branch, checked by automated controls and a second reviewer, and left for a separate owner decision. That common process did not make the technical problems equivalent. CASE-001 concerned test adequacy for an integrity validator; CASE-002 concerned byte-pinned dependency provenance and two targeted controls; CASE-003 included a governance model correction prompted by live platform responses, plus evidence, observation-channel, rollout-order, and documentation corrections. The case records and linked PR/CI revisions preserve these as distinct event sequences rather than one aggregate success score.

The observed mechanisms can be stated as a sequence:

`claim/specification → implementation → evidence → review → correction → revalidation → owner decision`.

The sequence is procedural, not automatically causal. In these cases, the reviewer could identify a gap, but evidence still had to establish whether it was a code defect, an absent test, an unavailable observation, or a documentation error. For example, an UNKNOWN caused by sandbox transport was not evidence that the remote repository lacked a ruleset; a successful CI result did not establish the completeness of a research claim; and a signed/digested archive did not establish who had authored or accepted its contents.

### What the observations support—and what they do not

The three cases show that the workflow can preserve attribution boundaries and correction history across source changes, CI runs, and owner decisions. They also show that later review can find errors in earlier summaries, including a test-count claim that was challenged and then checked against the original job logs. This supports a descriptive statement about traceability in these cases. It does not show that the process caused fewer defects, that cross-agent review is superior to single-agent review, or that the pattern generalizes to other teams or tasks.

The cases were not randomized, task-equivalent, blinded, or controlled. Participants knew the research context, tasks differed in size and technical content, and some measures were reconstructed after the event. The number of findings is not a quality ranking: discovery depends on the review scope, available evidence, and the kinds of faults deliberately examined. Future comparative work would need prospectively defined outcomes and consistent denominators; the present manuscript reports observations only. CIR-05-C001 remains proposed.
