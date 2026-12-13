# CIR-05 — Evidence-Gated Agentic Engineering

**Working manuscript v0.8 · 2026-12-13**

**Claim:** CIR-05-C001, proposed. **Study type:** three engineering observations, not a controlled comparison. **Not peer reviewed.**

## Abstract

This manuscript examines three routine CentralInfraResearch engineering cycles conducted with externalized tasks, acceptance criteria, versioned artifacts, CI, cross-agent review, and separate owner decisions. The cycles covered integrity validation, dependency pinning, and repository governance. Their records describe test gaps, architectural and representation corrections, observation-channel diagnosis, and documentation corrections. A later conversation-directed five-stream work package is discussed separately as a non-preregistered observation, not as a fourth CASE. The records show that these events can be linked to repository and CI artifacts; they do not establish that externalization or cross-review caused better outcomes, that one model outperforms another, or that the process generalizes. CIR-05-C001 remains proposed.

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

The v0.2 source survey identified the METR randomized trial, the ESEM 2026 longitudinal study, and CodeAgent as potentially relevant comparisons. This was an initial bibliography map, not a systematic review; the detailed comparison, including the studies' units, interventions, outcomes, and limits, is provided in v0.5 below.


## v0.3 — Cross-case mechanism analysis

### Repeated process structure, different correction targets

Across the three registered engineering cases, work was externalized into versioned tasks and acceptance criteria, implemented in a repository branch, checked by automated controls and a second reviewer, and left for a separate owner decision. That common process did not make the technical problems equivalent. CASE-001 concerned test adequacy for an integrity validator; CASE-002 concerned byte-pinned dependency provenance and two targeted controls; CASE-003 included a governance model correction prompted by live platform responses, plus evidence, observation-channel, rollout-order, and documentation corrections. The case records and linked PR/CI revisions preserve these as distinct event sequences rather than one aggregate success score.

The observed mechanisms can be stated as a sequence:

`claim/specification → implementation → evidence → review → correction → revalidation → owner decision`.

The sequence is procedural, not automatically causal. In these cases, the reviewer could identify a gap, but evidence still had to establish whether it was a code defect, an absent test, an unavailable observation, or a documentation error. For example, an UNKNOWN caused by sandbox transport was not evidence that the remote repository lacked a ruleset; a successful CI result did not establish the completeness of a research claim; and a signed/digested archive did not establish who had authored or accepted its contents.

### What the observations support—and what they do not

The three cases show that the workflow can preserve attribution boundaries and correction history across source changes, CI runs, and owner decisions. They also show that later review can find errors in earlier summaries, including a test-count claim that was challenged and then checked against the original job logs. This supports a descriptive statement about traceability in these cases. It does not show that the process caused fewer defects, that cross-agent review is superior to single-agent review, or that the pattern generalizes to other teams or tasks.

The cases were not randomized, task-equivalent, blinded, or controlled. Participants knew the research context, tasks differed in size and technical content, and some measures were reconstructed after the event. The number of findings is not a quality ranking: discovery depends on the review scope, available evidence, and the kinds of faults deliberately examined. Future comparative work would need prospectively defined outcomes and consistent denominators; the present manuscript reports observations only. CIR-05-C001 remains proposed.


## v0.4 — Case-level evidence and comparative literature

### Evidence ledger across the three cases

| Case | Verified engineering unit | Reported correction sequence | Interpretation boundary |
| --- | --- | --- | --- |
| CASE-001 | One research-core integrity-gate PR and its CI history | Six test-adequacy findings; targeted mutation result improved from 12/18 to 18/18 while the validator remained unchanged | Targeted mutations were not held out; this is not an independent replication |
| CASE-002 | One dependency-pinning task implemented through five repository PRs | Two missing controls were added for upstream worktree comparison and Git replacement objects; five repo CI histories were reviewed | Five PRs are deployment instances of one shared change, not five independent cases |
| CASE-003 | One governance task, pilot, rollout, and documentation PR | Architecture, normalization, evidence, transport, pacing, and reporting corrections appeared across the cycle | The rollout reached seven protected repositories, but the record includes a CI-pacing deviation and does not establish a controlled treatment effect |

The repository records give concrete examples of correction rather than one aggregate “AI quality” score. In CASE-002, an isolated negative control was needed because the original combined test could let a changed local file mask the missing upstream-worktree check. In CASE-003, a sandbox transport error was diagnosed separately from the remote ruleset state; the collector was not changed when its behavior was correct for the failed observation channel. Later, rollout timestamps showed that several subsequent activations preceded completion of prior CI jobs. This was documented as an execution-procedure deviation, while its cause remained unknown.

The cases also expose a measurement distinction: repository commits, workflow logs, and test outputs can verify selected technical events; they cannot alone prove who originated a conceptual finding or whether a human made a decision. Those attributions use the versioned conversation and owner-decision record, with uncertainty retained where attribution is not independently established.

### Relation to existing AI-software-engineering studies

The closest studies examine different units and interventions. The [METR randomized trial](https://arxiv.org/abs/2507.09089) randomly allowed or disallowed early-2025 AI tools for 246 repository tasks completed by 16 experienced open-source developers, measuring task-completion time. Its unit is an individual developer-task and its treatment is tool availability. The February 2026 [METR methods update](https://metr.org/blog/2026-02-24-uplift-update/) says a later, larger experiment produced an unreliable signal because developers increasingly declined tasks that required working without AI. This does not erase the earlier trial; it bounds both results to their respective designs and tool periods. Neither study evaluates a multi-stage workflow with externalized acceptance criteria, cross-agent implementation/review, repository CI evidence, and a separate owner decision.

The ESEM 2026 longitudinal study covers 669 developers across 103 repositories, examines 11 behavior metrics, and uses 228 control developers in a difference-in-differences analysis. It reports no evidence that productive coding effort fell with agent adoption; documentation and testing activity increased, while review became faster, less detailed, and more permissive in patterns also seen in control repositories ([Hamza, Siemon & Awan, 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67)). Its unit is developer behavior before and after repository-level adoption, not individual defect-finding episodes or a manually coordinated cross-agent case. The results are relevant context for behavioral outcomes, but do not validate or contradict the present cases' descriptive event records.

[CodeAgent](https://aclanthology.org/2024.emnlp-main.632/) evaluates an automated multi-agent code-review system on review tasks such as change/message inconsistency, vulnerability introduction, style adherence, and revision suggestions. CIR-05 instead records human-directed engineering cycles in which AI roles alternate across specification, implementation, review, and correction, with CI and owner gates. CodeAgent's benchmark outcomes therefore do not measure the process-level traceability or correction sequences reported here. Across all three comparisons, the distinction is in unit, treatment, and outcome—not an asserted superiority of CIC's workflow.

### What can be claimed now

The strongest supported statement is descriptive: in these three cases, versioned task and acceptance artifacts, repository changes, CI runs, external review, correction records, and distinct owner decisions formed an inspectable event sequence. The records include failures and later corrections to the manuscript's own counts and attribution. They do not show that the workflow caused fewer defects, that cross-agent review is better than same-agent or human-only review, or that one model outperforms another.

A future comparison would need a prospectively defined eligible-task intake rule, comparable task and tool budgets, frozen outcome measures, retained unsuccessful tasks, cost/time capture, and consistent denominators. The three existing cases remain observations; CIR-05-C001 remains proposed and no research status changes.

## v0.5 revision note

Added the pinned CASE-002 observation record; corrected the ESEM 2026 comparison with its sample, design, and findings; included METR's later methods update; and distinguished the CIC cases from the cited studies by unit, treatment, and outcome. The earlier v0.2 literature note is now a short historical pointer to this consolidated comparison. No causal claim or research-status promotion is introduced.

## Cross-stream research work observed during the current cycle

A later conversation-directed work package advanced five existing research streams in parallel. This package was not separately preregistered as a new CIR-05 case, and its outcomes are not treated as a controlled comparison. The records preserve both successful characterizations and blocked or failed attempts. The source-indexed event record is [CIR-RESEARCH-OBS-001](https://github.com/CentralInfraResearch/agentic-engineering/blob/b01d661e5ca2517b8e30b838df33b32a38d407b1/experiments/evidence/CIR-RESEARCH-OBS-001.md).

The CIR-02 source audit produced five additional source-backed contrast candidates and an adjudication against seven earlier candidates. It was single-coder and non-blind; the candidate list is not a frozen denominator and no CIC mapping or measurement followed. The CIR-03 source review found that Forms materializes origin metadata but the pinned L2 bridge forwards values only; the Engine adapter reconstructs inputs as Authored. The requested value-only/origin-aware comparison therefore remains blocked by the upstream path and the absence of a source-defined origin-sensitive oracle. No substitute semantics were introduced.

CIR-04 added runnable, pinned-source characterization controls for three serialization/root-equality hypotheses. They establish the tested function-level equalities, not accepted-object reachability, consumer-level meaning, or a security consequence. CIR-05 added a source-indexed event record that distinguishes platform records from participant statements and keeps the token-provider state UNKNOWN.

CIR-01's bounded synthetic positive/negative control subsequently passed in CI: a byte-verified static closure with a test-supplied closed-world receipt yielded `REUSE` for an unchanged child, then `RERUN` after an imported source change, followed by the expected failing child run. The test disables bytecode caching; this resolved the earlier unexpectedly passing changed-dependency control, while the initial failure, syntax error, `__file__` collector rejection, and intervening passing-child attempts remain in CI history. The result is synthetic and does not establish complete or authenticated runtime dependency evidence. The real OS tracer continues to report incomplete coverage and is ineligible for prediction; Click measurement remains on hold.

These observations illustrate the kinds of implementation, source-model, and evidence-boundary issues recorded in this work, but do not establish that the collaboration process caused their discovery or correction. The five streams have different tasks and evidence; their counts must not be compared as agent performance.

## v0.6 revision note

Added an initial cross-stream, explicitly non-preregistered observation from the ongoing CIR-RESEARCH work package, including source-grounded outcomes and limitations. No claim status changes or causal conclusion were introduced.

## v0.7 revision note

Updated the cross-stream record after the CIR-01 synthetic predictive-control CI passed. Preserved the failed attempts and bounded the result to the test-supplied closed-world fixture; no claim promotion or causal conclusion was introduced.

## v0.8 revision note

Clarified in the abstract that the later five-stream work package is not a fourth CASE and is not separately preregistered. Linked its source-indexed event record; claim status remains proposed.

**References:** [CASE-001 source record](https://github.com/CentralInfraResearch/agentic-engineering/tree/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations); [CASE-002 prospective observation at its reviewed commit](https://github.com/CentralInfraResearch/agentic-engineering/blob/2f5bb057688ddf72a8d705820980c03d086c0119/experiments/observations/CIR-05-CASE-002.md); [CASE-003 merged documentation](https://github.com/CentralInfraResearch/agentic-engineering/blob/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations/CIR-05-CASE-003.md); [METR randomized trial](https://arxiv.org/abs/2507.09089); [METR February 2026 methods update](https://metr.org/blog/2026-02-24-uplift-update/); [CodeAgent, EMNLP 2024](https://aclanthology.org/2024.emnlp-main.632/); [ESEM 2026 developer behavior study](https://drops.dagstuhl.net/entities/document/10.4230/LIPIcs.ESEM.2026.67).
