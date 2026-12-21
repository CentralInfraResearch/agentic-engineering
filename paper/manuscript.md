# Evidence-Gated Agentic Engineering: Four Observational Cases

**Working manuscript v0.17 · 2026-12-21**
**Proposed author for owner confirmation:** Gábor Zoltán Sinkó (per `CITATION.cff`; confirmation pending)
**Claim:** CIR-05-C001 — proposed  
**Study design:** Four bounded engineering-process observations; not a controlled comparison
**Status:** Draft; not peer reviewed

## Abstract

This paper describes four bounded CentralInfraResearch engineering-process observations. CASE-001 concerned an integrity gate, CASE-002 dependency pinning, CASE-003 repository governance, and CASE-004 the development and synthetic feasibility testing of a predictive per-test dependency-closure prototype. CASE-004 was created as an implementation task before that work began, but its qualitative event coding was not separately preregistered. The records include test-adequacy gaps, specification and representation issues, evidence and observation-channel problems, execution-procedure deviations, and documentation corrections.

The records support a bounded descriptive conclusion: selected task, code, review, CI, correction, and owner-decision events can be connected to repository evidence, while some attribution and interaction details remain participant-reported. CASE-004's bounded feasibility probe failed its first completeness criterion because clock calls returned while the selected syscall trace was empty; it is not a predictive-reuse or efficacy result. The cases do not establish that externalized criteria or cross-agent review caused better outcomes, that one model outperforms another, or that the process generalizes. A later conversation-directed work package across five research streams is reported separately and was not separately preregistered. CIR-05-C001 remains proposed. No confirmatory result is available.

## 1. Introduction

Long-running engineering work distributes requirements, implementation decisions, evidence, and acceptance across people, tools, and revisions. This creates a practical question: can an agent-independent record of tasks, acceptance criteria, code changes, validation, review, correction, and owner decisions make engineering work more consistent and inspectable over time?

This paper examines four engineering-process observations from the CentralInfraResearch (CIR) project. CASE-001–003 arose from routine repository work; CASE-004 tracks a bounded synthetic implementation-feasibility task. The first three used externalized task instructions and acceptance criteria, versioned repository changes, automated CI, critical review, and separate owner decisions. CASE-004's issue specified synthetic-only implementation work and prohibited candidate access pending review. Work was manually coordinated in Environment B. Participants knew the CentralInfraCore (CIC) conceptual background and built on each other’s work.

The cases were not designed as a controlled comparison. CASE-001 was documented retrospectively; CASE-002 and CASE-003 were prospectively registered; the CASE-004 implementation task was opened before its work, but the case's qualitative coding was retrospective and its protocol-acceptance status is disputed in the source records. They provide observations about process and evidence, not estimates of treatment effects.

### Research question

**How do externalized tasks, acceptance criteria, versioned evidence, cross-agent review, and separate owner decisions operate during routine engineering work, and what correction events can be verified in the resulting records?**

The broader claim, CIR-05-C001, asks whether agent-independent externalization of knowledge and acceptance criteria improves long-horizon engineering consistency. The four observations do not answer that causal question. The claim remains proposed, and this paper reports no confirmatory result.

## 2. Related work

Prior studies examine different units, interventions, and outcomes.

The [METR randomized trial](https://arxiv.org/abs/2507.09089v2) randomly allowed or disallowed early-2025 AI tools for 246 repository tasks completed by 16 experienced open-source developers, measuring task-completion time. Its unit is a developer-task and its treatment is tool availability. The February 2026 [METR methods update](https://metr.org/blog/2026-02-24-uplift-update/) reports that a later, larger experiment produced an unreliable signal because developers increasingly declined tasks requiring work without AI. The update bounds the later result to its design and tool period; it does not erase the earlier trial. Neither study evaluates the multi-stage, manually coordinated workflow documented here, with externalized acceptance criteria, cross-agent implementation and review, repository CI evidence, and separate owner decisions.

The ESEM 2026 longitudinal study covers 669 developers across 103 repositories, examines 11 behavior metrics, and uses 228 control developers in a difference-in-differences analysis. It reports no evidence that productive coding effort fell with agent adoption; documentation and testing activity increased, while review became faster, less detailed, and more permissive in patterns also seen among control repositories ([Hamza, Siemon & Awan, 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67)). Its unit is developer behavior before and after repository-level adoption, rather than individual defect-finding episodes or a manually coordinated cross-agent case.

[CodeAgent](https://aclanthology.org/2024.emnlp-main.632/) evaluates an automated multi-agent code-review system on tasks including change/message inconsistency, vulnerability introduction, style adherence, and revision suggestions. CIR-05 instead records human-directed engineering cycles in which AI roles alternate across specification, implementation, review, and correction, with CI and owner gates.

These works are relevant context, but their units, interventions, and outcomes differ. This paper does not claim that the CIR workflow is superior to the approaches studied in those publications.

### Organizational memory and agent-context studies limit broad claims

Externalized organizational knowledge is a mature research area. Walsh and Ungson model organizational memory as information retained from an organization’s history and retrieved for present decisions, with storage locations and acquisition, retention, and retrieval processes (1991, [DOI 10.5465/AMR.1991.4278992](https://doi.org/10.5465/AMR.1991.4278992)). Nevo and Wand connect organizational memory information systems to transactive memory, emphasizing directories that help members locate distributed knowledge (2005, [DOI 10.1016/j.dss.2004.03.002](https://doi.org/10.1016/j.dss.2004.03.002)). The ScienceDirect record and abstract were accessible, but the complete article text was not retrieved in this review. These works rule out novelty claims for externalized organizational memory alone.

Recent coding-agent evidence is mixed and task-dependent. METR’s randomized controlled study of experienced open-source developers on familiar repositories reported that early-2025 AI tools increased task completion time in that setting; the result does not directly test Factory’s acceptance/evidence lifecycle (Becker et al., 2025, [arXiv:2507.09089v2](https://arxiv.org/abs/2507.09089v2)). The AGENTS.md evaluation reports that repository context files did not generally improve task success and increased inference cost by over 20% on average, despite changing exploration and testing behavior (Gloaguen et al., 2026, [arXiv:2602.11988v3](https://arxiv.org/abs/2602.11988v3)). This is a direct counterexample to the simple proposition that adding persistent repository context necessarily improves agent outcomes.

The ESEM 2026 observational study analyzes 669 developers across 103 repositories and 11 metrics, with 228 control developers drawn from repositories without agent activity; it reports no evidence of reduced productive effort in its setting and changes in documentation/testing activity (Hamza et al., 2026, [DOI 10.4230/LIPIcs.ESEM.2026.67](https://doi.org/10.4230/LIPIcs.ESEM.2026.67)). Its population and outcomes differ from a hand-curated engineering-process case series. The bounded CIR-05 question is therefore descriptive: how task state, acceptance conditions, review decisions, and evidence are externalized and carried across executor changes. The 84-record reconstruction does not establish population completeness, causal effect, productivity, or superiority over simpler instructions; its selection and missing effort fields remain material limitations.


### Gap-closure finding: persistent agent memory and methodological harnesses already have close competitors

Two recent preprints materially narrow the candidate contribution. Díaz, Pérez, and Gil-Borrás propose an eight-mechanism methodological harness that explicitly includes persistent shared knowledge, executable and normative specifications, structured consultation, evidence-based acceptance, and graduated autonomy. Their repository-mining study analyzes 5,435 of 116,211 AIDev repositories and reports that at least one mechanism appears in a reweighted 21.7% of the population (65.3% in the most visible stratum), while multi-mechanism configurations are rare; crucially, the study does not measure whether the harness improves outcomes (arXiv:2609.32014v1, §§2–6, [full preprint](https://arxiv.org/abs/2609.32014v1)). This is a close conceptual competitor and makes a broad “first evidence-gated agentic engineering harness” claim untenable, while its observational adoption question differs from the present case study.

Zhang et al.'s MemoSync is a closer empirical counterexample to claims that co-managed persistent memory cannot affect coding outcomes. In a between-subject study of 132 participants across two related full-stack projects and four sessions, MemoSync yielded significantly higher task performance than automatic-memory and static-file baselines; a one-week deployment involved nine developers (arXiv:2611.24165v1, §§4–8, [full preprint](https://arxiv.org/abs/2611.24165v1)). The authors note that the projects shared a technology stack, so harmful transfer across dissimilar projects remains untested, and the complete system comparison does not isolate individual mechanisms. MemoSync evaluates memory co-management and task performance, not the linked lifecycle of task state, acceptance criteria, review decisions, CI evidence, and owner acceptance across executor changes. The remaining CIR-05 contribution must therefore be descriptive and bounded to that lifecycle in the reconstructed cases; no comparative efficacy, productivity, or novelty claim is supported without a controlled prospective study. Both sources are arXiv preprints in the versions reviewed, not treated here as peer-reviewed findings.

## 3. Method and design

### 3.1 Cases and workflow

The observational unit is an engineering task and its documented event sequence. CASE-002 included implementation in five topic repositories, but those repositories shared a task, implementation, and tests; they are deployment instances, not five independent cases. CASE-004's unit is the synthetic implementation/feasibility work package and its recorded revisions and controls, not a candidate test or project-level measurement. The four documented cases are not a census of all eligible work: no complete intake register captures every task considered, started, abandoned, excluded, or left unselected during the observation period. Case selection mechanisms and the denominator of eligible tasks are therefore unknown.

The observed process can be represented as:

`specification → implementation → evidence → review → correction → revalidation → owner decision`

This is a description of the workflow, not a causal model. A review finding was not treated as an established implementation defect until evidence characterized it. An absent test, an unavailable observation, a code defect, and a documentation error are different event types.

### 3.2 Evidence and attribution

Repository commits, pinned source files, CI records, test results, and versioned case documents support specific claims about revisions and recorded job outcomes. Conversation records and owner-decision records support parts of the interaction history and role attribution. The owner supplied task selection, domain knowledge, acceptance decisions, and coordination; these are substantive influences, not a neutral background. Their contribution is not measured separately from the AI tools or workflow. These sources do not, by themselves, prove causal contribution or independent scientific validity. Where origin or responsibility is not established, attribution remains uncertain.

The case documents and source revisions are linked in the References. CASE-002 is linked at the reviewed commit; CASE-003 at its merged documentation commit; CASE-004 at its implementation issue, merged source revisions, and separately archived P2.5 raw controls. The later five-stream observation has a separate source-indexed record.

### 3.3 Interpretation

Findings and mutation counts are reported only within their stated test sets and scopes. They are not combined into an agent-performance score. The cases differed in task, review scope, controls, evidence availability, and timing.

## 4. Implementation and source basis

The cases arose from work in the existing CIR repositories. Their records describe versioned task instructions, repository branches and pull requests, automated integrity or regression checks, review findings, corrective commits, and owner decisions. CASE-003 additionally used live GitHub observations and repository governance rulesets. CASE-004 used local synthetic Python clock probes and source-level controls; it did not inspect or run the registered external candidate.

The paper’s implementation-level statements are bounded by the linked case records and their cited repository and CI sources. A successful CI run verifies the checks that ran at a specified revision; it does not establish that the check suite is complete or that a research claim is valid. Similarly, a digest can establish byte identity relative to a value, but it does not alone identify who produced or accepted the content.

## 5. Results and evidence

### 5.1 CASE-001 — Core integrity gate

A real integrity-gate task was identified for retrospective observation. The recorded cycle reports that Codex review and targeted mutation controls exposed six test gaps. Subsequent tests killed all 18 targeted mutations while the validator and schemas remained unchanged. The mutation set was targeted and had no held-out portion. Time, token, and comparable cost data are unavailable. This case is not an independent replication.

### 5.2 CASE-002 — Dependency pinning

One dependency-pinning task was implemented across five topic repositories. Review identified two missing negative controls in the dependency checker: an isolated upstream-worktree comparison and a Git replacement-object control. The corrective tests addressed both. The cycle also recorded a clarification to the specification and separate owner acceptance. The five deployments shared the implementation and tests, limiting their independence.

### 5.3 CASE-003 — Repository governance

A governance model was implemented, reviewed, corrected using live GitHub API observations, and rolled out under separate owner authorization. The event record includes architecture, normalization, evidence, transport, execution-pacing, and documentation-attribution corrections.

The rollout reached seven active repository rulesets. The organization-wide inventory remained UNKNOWN where access was unavailable even while repository-specific rulesets could be read back. Negative server-side rejection behavior was not directly demonstrated. Timestamp review also showed that later activations proceeded before all prior CI jobs had completed. This was documented as a procedural deviation; its cause remains unknown.

### 5.4 CASE-004 — Predictive closure implementation and bounded trace feasibility

**Observed events.** The `merkle-ci#4` issue was opened on 2026-12-13 with the title “CIR-05-CASE-004 — Implement predictive DC-001 closure with synthetic controls.” Its body restricted the work to implementation and synthetic conformance and prohibited candidate access pending review. The implementation then proceeded through PR #20 (merged as `e6c0fb38b5bedb6d9a0eed9543058077a8360090`), PR #21 (merged as `0ed372362895bf7797d1210399c58bc114ff782a`), and PR #22 (merged as `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35`). The sequence included synthetic prediction/validation controls, package-initializer dependency closure, runtime-evidence binding and cost records, and targeted integrity corrections. A later bounded P2.5 probe tested whether the existing observer could establish the protocol's runtime-completeness gate.

**Verified evidence.** The issue and merged commits are repository records. At the pinned `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35` source, `runtime_trace.py` permanently reports `trace_completeness=UNVERIFIABLE` and `prediction_eligible=false`; its source-level control exercises clock, mmap, and pre-opened-FD blind spots. The P2.5 archive preserves the direct and network-unshared bubblewrap commands, environment record, standard output, selected syscall traces, and SHA-256 manifest. In both clock probes, Python returned wall and monotonic clock values while the selected `strace` output was empty. This establishes an observer gap for these probes; it does not identify the clock implementation path. The earlier unfiltered trace has only three `getrandom` lines, and its exact original command/time are UNKNOWN. No candidate code, test, outcome, candidate CI, or commit-pair was accessed or executed.

**Methodological inference.** Because a relevant clock input can be used without appearing in the selected syscall trace, absence of such a trace event cannot satisfy the runtime-completeness criterion. The first P2.5 acceptance condition therefore failed and the feasibility task stopped with NO-GO. This is evidence against readiness of the current observer within the tested bounded setup, not evidence for or against the DC-001 reuse hypothesis. The proposed enforced dependency-contract approach in the P2.5 record is concept-only and has not been implemented or evaluated.

The issue text calls EXP-001 v1.2.0 accepted, while the exact protocol file at the referenced revision says owner acceptance is pending. A transcript-derived review record is not an authenticated GitHub review. The protocol-acceptance decision is therefore not treated as verified by this case; an owner decision record remains pending. The issue's pre-work timing registers the implementation scope, but no qualitative coding scheme for this case was preregistered.

### 5.5 Cross-case patterns

Across CASE-001–004, correction targets included implementation, test design, specification, representation, evidence integrity, observation environment, execution procedure, and reporting. This taxonomy is descriptive and was refined during case documentation.

The records show why evidence type matters. In CASE-002, an isolated negative control was needed because a combined test could let a changed local file mask the missing upstream-worktree check. In CASE-003, a sandbox transport error was diagnosed separately from remote repository state, so the collector was not changed merely because one observation channel failed. Later, rollout timestamps exposed a process deviation even though the rollout completed. Subsequent review also corrected an earlier test-count statement against the original CI job logs.

These examples show that technical events and claims about those events can themselves require correction. They do not show that the workflow caused fewer defects or that cross-agent review is superior to same-agent or human-only review.

### 5.6 Later five-stream work package: separate, non-preregistered observation

After CASE-001–003, a conversation-directed work package advanced five existing research streams in parallel. It is separate from CASE-004, was not separately preregistered, and is not treated as a controlled comparison. Its source-indexed event record preserves successful characterizations, blocked work, failed attempts, and attribution limits ([CIR-RESEARCH-OBS-001](https://github.com/CentralInfraResearch/agentic-engineering/blob/b01d661e5ca2517b8e30b838df33b32a38d407b1/experiments/evidence/CIR-RESEARCH-OBS-001.md)).

In CIR-02, a second source audit produced five additional source-backed contrast candidates and an adjudication against seven earlier candidates. The audit was single-coder and non-blind; the candidate list is not a frozen denominator, and no CIC mapping or measurement followed.

In CIR-03, source review found that Forms materializes origin metadata, while the pinned L2 bridge forwards values only and the Engine adapter reconstructs inputs as Authored. A value-only/origin-aware comparison remained blocked by the upstream path and the absence of a source-defined origin-sensitive oracle. No substitute semantics were introduced.

In CIR-04, runnable controls against pinned source characterized three serialization/root-equality hypotheses. They establish the tested function-level equalities, not accepted-object reachability, consumer-level meaning, or a security consequence.

In CIR-01, a bounded synthetic positive/negative control passed in CI. A byte-verified static closure combined with a test-supplied closed-world receipt yielded `REUSE` for an unchanged child, then `RERUN` after an imported source change, followed by the expected failing child run. The test asserts the imported module’s source path and disables Python bytecode caching; a controlled follow-up found that rapid same-size source replacement with bytecode caching enabled had allowed the child to keep passing. The earlier attempts are retained in CI history: an initial failure ([run 49169516022](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169516022)), a syntax error ([run 49169971112](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169971112)), a changed-dependency child that unexpectedly passed ([run 49170176096](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49170176096)), and the earlier syntax and collector investigations ([runs 49168954054](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49168954054), [49169187024](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169187024), [49169385473](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169385473)). The final bounded result does not establish complete or authenticated runtime dependency evidence. The real OS tracer continues to report incomplete coverage and is ineligible for prediction; Click measurement remains on hold.

The CIR-05 event record distinguishes platform records from participant statements and keeps the earlier HTTP 403 access event separate from the later artifact-download HTTP 401. The owner reported that the earlier broad token would not be revoked; that statement is not provider-side evidence. Token-provider status, rotation, and actual exposure remain UNKNOWN. These five workstreams had different tasks and evidence, so their event counts must not be compared as agent performance.

## 5.7 Historical evidence integration

At the pinned Factory snapshot, `jobs/index.yaml` listed 84 indexed job records: 44 parentless records and 40 child/follow-up records. Their states were 46 `done`, four `error`, and 34 `pending`. The index was generated on 3 December 2026 and is not a census of every task ever created or deleted. Eleven records contained both cost and turn data, one had turns only, and 72 had neither. Fifty records had completion times; 49 had both start and completion times. Retries, follow-up jobs and nested attempts are related observations, not independent tasks. Error and resumed cases, including wrapper-finalization failures and usage-limit interruptions, remain part of the history. This source supports a bounded point-in-time description of the indexed workflow and its missingness, not a longitudinal account by itself, causal efficiency, or agent-independence claim. The token-provider state remains unknown.

The item-level provenance, scope, relation, source revision, deduplication family and limitations are recorded in [the historical evidence dossier](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/artifacts/CIR-05-E001-dossier.json). The dossier is an evidence index, not a substitute for the pinned upstream records. Raw upstream SHA-256 values not available in this pass remain marked UNKNOWN.

A separate review-level extraction examined seven selected `review.md` files from the same pinned Factory index. They document heterogeneous events: a failed run and resume followed by correction of reviewer claims; a negative-control rollback that caused two tests to fail; a defect found on a real OCI path; a review with no additional agent or independent human reviewer; a skipped specification gate; and an audit in which only two of nine claimed gaps were independently checked. The selection is purposive and these seven records cannot estimate how often such events occurred. The index's decimal sum of recorded costs is USD 134.3395561999999992, while its declared rounded total is USD 134.3396; this is rounding, not an additional cost. A separate Forms-oracle record has unreconciled cost/turn values, and one POC-A2 review reports 149 tests against a local 150-pass result; these values are kept separate.

## 6. Discussion

The strongest supported conclusion is descriptive: in four bounded engineering-process observations, versioned task and acceptance artifacts, repository changes, CI runs, reviews, corrections, and separate owner decisions formed inspectable event sequences. CASE-004 additionally shows a synthetic feasibility stop when a relevant clock read was not represented in the selected trace. The records preserve uncertainty and failed events, including procedural deviations and later corrections to summaries.

This does not establish that externalization or cross-review produced the observed corrections. The participants shared context, the tasks were not matched, and review effort and evidence availability differed. The owner’s expertise and coordination may explain part of the observed process, but the available records cannot separate that effect. A later reviewer may detect an issue because of the review scope or a targeted control, not because of a general capability difference between agents. CASE-004 demonstrates a limitation of the selected tracer in its bounded probes; it does not establish that an alternative observer will solve completeness. The five-stream work adds examples of research-specific engineering and source analysis but does not provide a comparison condition. The shared CIC conceptual background also creates a possible common-mode bias: apparent conceptual coherence across topics is an interpretive hypothesis, not proof of an independently discovered common mechanism.

Repository and CI evidence strengthens traceability for selected technical events. It does not settle attribution, causal contribution, or the completeness of an observation. For example, an UNKNOWN caused by a transport failure cannot be interpreted as a negative observation of the remote system; a passing test suite cannot establish research completeness; and a digest does not prove authorship or human acceptance.

## 7. Limitations

This is a small observational study with four non-independent process observations and no complete denominator of all eligible, abandoned, excluded, or unselected tasks. There is no matched A/B/C comparison, blinded assignment, held-out task set, independent replication, or comparable time, token, or cost data. Owner expertise, task selection, review effort, and coordination are part of the observed intervention context and are not independently measured. CASE-001 is retrospective; CASE-002 and CASE-003 were prospectively registered; CASE-004's implementation task preceded its work, but the case coding was retrospective and the protocol acceptance record is unresolved. The P2.5 NO-GO concerns observer readiness only and does not provide evidence for or against reuse safety. Later research work must not be reclassified as preregistered. Measurement awareness may have changed later cycles. Participants knew the CIC conceptual background and built on each other’s work, so the cases do not demonstrate independent rediscovery.

Mutation results concern targeted sets rather than held-out mutations. The five-repository CASE-002 rollout shares implementation and tests. CASE-003’s server-side rejection behavior was not directly demonstrated, and the cause of the CI-pacing deviation is unknown. Some role attribution and interaction history rely on participant records. The later five-stream work was conversation-directed and non-preregistered; CIR-02 lacks a frozen denominator, CIR-03’s origin-aware path remains blocked, CIR-04’s controls are characterization rather than security-impact evidence, and CIR-01’s positive reuse result relies on a synthetic closed-world receipt. CASE-004's P2.5 result is a bounded observer-completeness NO-GO; it neither validates nor falsifies reuse safety. The real tracer’s coverage remains incomplete. The token-provider state is UNKNOWN.

The related-work discussion is selective, not a systematic review. The qualitative scores in the conversation-sourced critical review are reviewer judgments without a measurement rubric; they are not reported here as empirical results. The paper does not provide confirmatory evidence for CIR-05-C001.

## 8. Conclusion

Four bounded observations comprise three naturally arising engineering cases (CASE-001–003) and one separately characterized synthetic implementation-feasibility observation (CASE-004). Together they provide repository-linked records of external task and criterion recording, review, correction, validation, and separate owner decisions. CASE-004 adds a synthetic feasibility stop: the selected tracer missed a successful clock read, so the completeness gate remained unpassed. These observations show that event sequences can be made inspectable while retaining failed attempts, unknowns, and attribution limits. They do not establish causal benefit, comparative agent performance, reuse safety, or generalizability.

CIR-05-C001 remains proposed. No confirmatory result is available. A future study would need prospectively defined eligible-task intake, retained unsuccessful and excluded cases, comparable effort and cost capture, and outcomes specified before results are known. Any A/B/C comparison would also need matched tasks, models, information access, budgets, and assignment rules.

## AI assistance and authorship

The proposed sole author is Gábor Zoltán Sinkó, following `CITATION.cff`; owner confirmation is pending. OpenAI Codex (GPT-6) drafted the CASE-004 observation record from the pinned issue, pull requests, source revisions, and preserved P2.5 evidence, and prepared the v0.17 manuscript corrections and source-based bibliography checks. ChatGPT provided the task framing and review directions recorded in the conversation. AI systems are not authors. No independent scientific review or final owner approval of this candidate is claimed; the factual and interpretive content remains subject to human author review.

## Reproducibility

The repository contains the aggregate census and reconstruction script, but not a second copy of the source YAML. The two census-derived JSON files must be excluded from an external distribution package until their licensing status is cleared. A prior local execution, recorded on 2026-12-14 at 18:43 UTC, fetched the script from the CIR-05 PR #11 branch at HEAD `e798a61f95a1bc911286776db493c4e712ba91fa` and ran `python3 rebuild_census.py` against the pinned source bytes. The local script SHA-256 was `a086d19385597cd253b6b4cca0581cbb63cd1ff1fc210116981dd07aca10e94f`; the source commit, Git blob, and raw SHA-256 are recorded below. The run reported a successful Git-blob check and an 84-record output semantically equal as parsed JSON to the included census; the raw JSON bytes differ in key ordering. The generated output and a machine-readable execution record are preserved in `paper/supplementary/CIR-05-reproducibility/`. This was a local historical execution, not a CI run or independent reproduction; Python/PyYAML versions and further environment details are UNKNOWN. This v0.17 candidate did not rerun the script; the execution record’s `current_manuscript_revision: v0.15` describes the earlier record context, not this candidate. It does not execute Factory jobs or replay historical work.

The task-population description is pinned to `CentralInfraCore/cic-factory@4c0f4763c92ec74353e8eaa75cf6883f7b2b6946:jobs/index.yaml` (generated 2026-12-03 21:55:13 UTC; Git blob `f0dc73753355a6ddf64af0be862d43cc0c4ace10`; raw SHA-256 `9765eb5e6a2747acaff13f08b13329f05d4f60bef1b9b968a1cd3890a940bd19`) and the corresponding factory-core specification at `6edef71`. The index contains 84 job records: 44 without a parent and 40 child/follow-up records. Its recorded states are 46 done, four error, and 34 pending at the snapshot time. Parent links resolve within the indexed population.

Cost and duration fields are incomplete: 11 records contain both cost and turn data, one additional record has turn data only, and 72 have neither. Completion timestamps exist for 50 records; both start and completion exist for 49. These timestamps are not active effort measures. Pending records are right-censored at the snapshot; error is a heterogeneous state, and done indicates the Factory output/review gate rather than independent quality. The four case studies have distinct sampling frames; CASE-002's five repositories share an implementation and are not five independent cases. Later five-stream observations are retrospective, not preregistered. Token-provider status and rotation remain UNKNOWN.

The supplementary directory contains the aggregate 84-record census, a reconstruction script, and instructions to obtain the source bytes from the pinned upstream commit; it does not duplicate the raw YAML. The script verifies the Git blob before counting. Seven selected `review.md` records are described in the dossier as qualitative examples, not a random sample. Two discrepancies remain open: Forms-oracle cost/turn accounting and POC-A2's 149-versus-150 test count. The package does not recover omitted, rejected, deleted, or unindexed work. CASE-004's raw P2.5 trace, exact preserved commands, captured environment, control ledger, and SHA-256 manifest are preserved in the linked Merkle CI evidence package. Its NO-GO and exact reopening conditions are recorded there. These files preserve a bounded synthetic observer test, not a candidate measurement or complete-trace attestation.

## Supplementary Artifacts

The v0.17 repository package contains `paper/supplementary/CIR-05-LITERATURE-REVIEW-002.json`, the review records `paper/supplementary/CIR-05-publication-candidate-v0.17/finding-matrix.md` and `rights-inventory.md`, and the five files in `paper/supplementary/CIR-05-reproducibility/`: `README.md`, `index-census.json`, `rebuild-execution-2026-12-14.json`, `rebuild-output-2026-12-14.json`, and `rebuild_census.py`. The four case records are linked below at fixed revisions. The pinned upstream `jobs/index.yaml` is not redistributed because its source repository declares AGPL-3.0; it is referenced by exact commit, Git blob, and raw SHA-256, and the rebuild script verifies that Git blob before counting. Python and PyYAML versions for the historical run are UNKNOWN. The package does not contain a complete intake register, all raw Factory records, or evidence of independent reproduction. Missing values and source-access limits are retained; no costs are imputed.

## References

- CASE-001 source record at the reviewed revision: [CIR-05-CASE-001.md](https://github.com/CentralInfraResearch/agentic-engineering/blob/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations/CIR-05-CASE-001.md).
- [CASE-002 prospective observation at its reviewed commit](https://github.com/CentralInfraResearch/agentic-engineering/blob/2f5bb057688ddf72a8d705820980c03d086c0119/experiments/observations/CIR-05-CASE-002.md).
- [CASE-003 merged documentation](https://github.com/CentralInfraResearch/agentic-engineering/blob/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations/CIR-05-CASE-003.md).
- [CASE-004 observation record](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/experiments/observations/CIR-05-CASE-004.md), [implementation merge](https://github.com/CentralInfraResearch/merkle-ci/commit/0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35), and [P2.5 evidence package](https://github.com/CentralInfraResearch/merkle-ci/tree/f5c61e3d8e3379854e5d615ec83ed35ed48e6577/experiments/evidence/CIR-01-P2.5-FEASIBILITY-001).
- [CIR-RESEARCH-OBS-001 source-indexed event record](https://github.com/CentralInfraResearch/agentic-engineering/blob/b01d661e5ca2517b8e30b838df33b32a38d407b1/experiments/evidence/CIR-RESEARCH-OBS-001.md).
- [CIR-REVIEW-001 conversation-sourced critique and disposition](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/experiments/evidence/CIR-REVIEW-001.md).
- [METR February 2026 methods update](https://metr.org/blog/2026-02-24-uplift-update/).
- Tang, X., Kim, K., Song, Y., Lothritz, C., Li, B., Ezzini, S., Tian, H., Klein, J., & Bissyandé, T. F. (2024). CodeAgent: Autonomous Communicative Agents for Code Review. *Proceedings of EMNLP 2024*, 11279–11313. [Publisher record and DOI](https://aclanthology.org/2024.emnlp-main.632/).

### Additional literature reviewed

- Walsh, J. P., & Ungson, G. R. (1991). Organizational Memory. *Academy of Management Review*, 16(1), 57–91. https://doi.org/10.5465/AMR.1991.4278992.
- Nevo, D., & Wand, Y. (2005). Organizational memory information systems: a transactive memory approach. *Decision Support Systems*, 39(4), 549–562. https://doi.org/10.1016/j.dss.2004.03.002.
- Hamza, M., Siemon, D., & Awan, W. N. (2026). Does Working with AI Agents Change How Developers Code, Test, and Review? *ESEM 2026*, LIPIcs 394, Article 67, 67:1–67:13. [Publisher full text and DOI](https://doi.org/10.4230/LIPIcs.ESEM.2026.67).
- Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089v2. https://arxiv.org/abs/2507.09089v2.
- Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., & Vechev, M. (2026). Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? arXiv:2602.11988v3. https://arxiv.org/abs/2602.11988v3.
- Díaz, J., Pérez, J., & Gil-Borrás, S. (2026). Methodological Harness in Agentic Software Engineering: An Empirical Study on Mining Software Repositories. arXiv:2609.32014v1. https://arxiv.org/abs/2609.32014v1.
- Zhang, B., Li, J., Luo, C., Tang, Y., Zhang, W., Piao, S., Liu, D., Ma, S., & Ma, X. (2026). MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts. arXiv:2611.24165v1. https://arxiv.org/abs/2611.24165v1.

