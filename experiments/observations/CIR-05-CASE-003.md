# CIR-05-CASE-003 — Repository governance from proposal to serial rollout

**Prospective observation · Environment B · 2026-12-12–13**

**Engineering rollout: complete. Research observation: pending separate acceptance.** CIR-05 remains at `proposal`; no claim is promoted. This record describes one governance task and its retries, reviews, corrections, pilot and rollout. It does not treat the seven repositories or six rollout PRs as independent cases.

## Registration, scope and roles

[research-core issue #4](https://github.com/CentralInfraResearch/research-core/issues/4) registered this real repository-governance task before implementation. It specified a seven-repository inventory, desired state, a read-only audit, negative controls, an activation and rollback plan, and a separate SGZ decision before any live change.

The issue records the planned roles: ChatGPT specified and reviewed; Codex implemented, tested and corrected; SGZ retained acceptance authority. Coordination was manual. Participants reported no Factory Core, `@work` runtime or automatic orchestration. The issue's model and tool declarations are intake metadata, not independent proof of backend identity.

The task was bounded to repository governance in the existing CIR program. It did not authorize changes to research claims, schemas, validators or the five research topics. Live activation was initially prohibited and required a later explicit owner decision. Factory adoption remained HOLD throughout.

## Baseline and desired policy

The initial read-only inventory recorded seven public repositories, each with `main` as its default branch and no observed repository-local rulesets. The pinned initial revisions were:

| Repository | Initial main SHA |
| --- | --- |
| research-core | `2eaedc0a679dbf62988c8770b7fd07c91c34fa6f` |
| merkle-ci | `5c79af3a6c1d7141efcd91c872279240a2ed1ce4` |
| semantic-primitives | `a6b983262ab10cf6868b71c71f5ae4b7d57af0bd` |
| semantic-state | `e655f74328c416abc690fda1cd03dc59132b1061` |
| verifiable-state-transitions | `ef02e8c771b9bad25f769c70b499ad5d11f04f1a` |
| agentic-engineering | `dfdf2759cd24c08dd4188c2345752fc2a75120f5` |
| .github | `87e4eabc5fbbf9b80dd954d16ee5af95eda9fb19` |

The six existing engineering checks were observed as successful GitHub Actions `integrity` checks, app ID 15368. The `.github` repository had no workflow in its pinned tree. Organization ruleset enumeration returned HTTP 403 and classic branch protection reads returned HTTP 404. These stayed UNKNOWN; neither was treated as proof of absence. Repository-level readiness and the global inventory were kept as separate questions.

The versioned [desired manifest](https://github.com/CentralInfraResearch/.github/blob/c941c3ffa4ea2c40837f724617d036b21eb4f2d1/governance/desired.json) defines active `cir-main-v1` rules on `refs/heads/main`: pull requests required, deletion and non-fast-forward prohibited, no bypass actors. Six repositories require strict `integrity` with integration ID 15368. The `.github` repository retains a PR-only exception because its policy intentionally does not require a nonexistent `integrity` check; its `governance` workflow is advisory.

## Implementation and correction history

### Initial governance proposal

[.github PR #1](https://github.com/CentralInfraResearch/.github/pull/1) implemented the versioned policy, read-only collector and audit, tests, and activation/rollback runbook. The initial proposed HEAD was `fe545b782632b8ac43854598c3c0b43d34446e62`; its Actions run reported 31 passing regression tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49014816687)).

### REVIEW-001 — three findings

ChatGPT's review reported three issues:

| Finding | Reported issue | Correction |
| --- | --- | --- |
| F001 | Pinning the `.github` repository's own current revision creates a self-reference after merge. | Keep historical pins immutable; use an externally reviewed operational revision map. |
| F002 | The inventory preserved API UNKNOWNs, but could not represent a separate, evidence-based readiness assessment for one repository. | Add a repository-scoped technical observation and review record; do not overwrite global UNKNOWNs or accept an owner assertion as technical evidence. |
| F003 | Loose normalization could turn missing or malformed API fields into apparent compliance. | Validate field types and values strictly; unmodeled or malformed data remains UNKNOWN. |

The initial reviewer's probes were reported as local/synthetic because GitHub DNS resolution failed in that review environment. They established normalization behavior, not a live-service defect. Codex's subsequent implementation report says the full existing suite was run and that a transient `ModuleNotFoundError` caused a 48/49 run during correction; explicit module-path resolution was followed by 49/49. That intermediate failure is retained as a participant-reported event.

The revised [PR #1 head](https://github.com/CentralInfraResearch/.github/commit/d3a6489faadb0d2cfc2ad1d2e9b96b844e2789a7) passed 49 tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49016037206)). ChatGPT reported all three findings closed and recommended GO. SGZ accepted the implementation. PR #1 merged as [`07be4c1`](https://github.com/CentralInfraResearch/.github/commit/07be4c1ad07ae56e7b1167037477f997836e13f1), with 49/49 post-merge tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49016996717)).

### Pilot and model correction from live platform data

After separate owner authorization, the merkle-ci pilot created ruleset [29379720](https://github.com/CentralInfraResearch/merkle-ci/rules/29379720). It targeted only `main`, used an empty bypass list and required the strict `integrity` check. A documentation-only pilot PR exercised the PR path ([merkle-ci #2](https://github.com/CentralInfraResearch/merkle-ci/pull/2), [CI](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49020462417)).

A live ruleset response contained `dismissal_restriction` and `require_extra_approval_for_unattributed_changes`, which the accepted collector at `07be4c1` did not model. The collector conservatively reported unsupported/UNKNOWN. This was an observed representation gap, not evidence that the ruleset itself was invalid. SGZ explicitly redirected the fix to start from the accepted `07be4c1` main commit.

The correction preserved parameter presence and configured values separately from their current semantic effect. It modeled disabled dismissal restrictions, and the conditional extra-approval rule as inactive at zero required approvals and contextual when the count is positive. Unknown parameters and malformed or missing values remain UNKNOWN. The live pilot ruleset was not changed.

The first fix revision, `e370d11a55e3166860ccdf81276e4fcf87ab3556`, passed 54 tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49033762128)). ChatGPT then reported two evidence gaps:

- F001-A: CI did not verify the raw-byte digests of both saved API fixtures against fixed expected digests.
- F001-B: evidence did not include a reproducible full operational inventory and audit through the corrected collector.

The next revision, [`80f3a1ca835846a45a6a7e2b2a7610e5d22ec2cd`](https://github.com/CentralInfraResearch/.github/commit/80f3a1ca835846a45a6a7e2b2a7610e5d22ec2cd), added both checks and passed 56 tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49035214019)). ChatGPT reported both findings closed. SGZ accepted the change; [.github PR #2](https://github.com/CentralInfraResearch/.github/pull/2) merged as [`c941c3f`](https://github.com/CentralInfraResearch/.github/commit/c941c3ffa4ea2c40837f724617d036b21eb4f2d1), followed by 56/56 post-merge tests ([CI](https://github.com/CentralInfraResearch/.github/actions/runs/49036577564)).

The corrected operational audit interpreted both local and effective rules, found no modeled configuration drift for merkle-ci, and retained `classic:HTTP_404` and `org:HTTP_403`. The global inventory therefore remained UNKNOWN.

### Transport diagnosis

During rollout preparation, the Codex report described a transport UNKNOWN in the collector. A later diagnostic compared the same GET inside and outside the sandbox: the sandbox call failed without an HTTP status, while the outside call returned HTTP 200; Python subprocess was not an independent fault source, and authentication environments differed. The collector was not changed. A repeated inventory succeeded while preserving the organization 403 and classic 404.

This diagnosis is documented as a participant execution report. It separates failure to observe from an observed but unsupported platform response; the local execution environment was not independently inspected by ChatGPT.

## Owner decision and serial rollout

The PREPARE-002 package contained target observations for the six remaining repositories, a shared snapshot, policy digest, and rollback plan. SGZ reported independently checking package checksums, target digests, uploaded files, revisions and CI records. The private evidence package and owner review records are not reproduced here; this public narrative does not independently establish their custody or provenance.

After the explicit owner GO, the six repositories were activated serially. Before each creation, the live main SHA, unprotected state, local/effective rules and expected successful check were re-read. Each newly created ruleset was immediately read back, including active enforcement, target, bypass actors, rule types, required check and effective main rules. No mismatch triggered rollback. Main SHAs stayed unchanged.

| Repository | Ruleset ID | Required check | Readback |
| --- | ---: | --- | --- |
| merkle-ci (pilot) | 29379720 | integrity | active; unchanged |
| semantic-primitives | 29410204 | integrity | active; effective rules matched |
| semantic-state | 29410265 | integrity | active; effective rules matched |
| verifiable-state-transitions | 29410268 | integrity | active; effective rules matched |
| agentic-engineering | 29410270 | integrity | active; effective rules matched |
| research-core | 29410271 | integrity | active; effective rules matched |
| .github | 29410272 | none; approved PR-only exception | active; PR/deletion/non-fast-forward rules matched |

The six rollout PRs were documentation-only drafts and remain unmerged:

| Repository | Draft PR and check | Regression tests in CI | Targeted mutations |
| --- | --- | ---: | ---: |
| semantic-primitives | [#2](https://github.com/CentralInfraResearch/semantic-primitives/pull/2) · [CI](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49105185914) | 24 Core + 18 dependency | 18/18 |
| semantic-state | [#2](https://github.com/CentralInfraResearch/semantic-state/pull/2) · [CI](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49105437286) | 24 Core + 18 dependency | 18/18 |
| verifiable-state-transitions | [#2](https://github.com/CentralInfraResearch/verifiable-state-transitions/pull/2) · [CI](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49105475941) | 24 Core + 18 dependency | 18/18 |
| agentic-engineering | [#4](https://github.com/CentralInfraResearch/agentic-engineering/pull/4) · [CI](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49105520513) | 24 Core + 18 dependency | 18/18 |
| research-core | [#5](https://github.com/CentralInfraResearch/research-core/pull/5) · [CI](https://github.com/CentralInfraResearch/research-core/actions/runs/49105556249) | 24 Core + 18 dependency | 18/18 |
| .github | [#3](https://github.com/CentralInfraResearch/.github/pull/3) · [CI](https://github.com/CentralInfraResearch/.github/actions/runs/49105586391) | 56 governance | — |
| **Total** | **6/6 CI PASS** | **266/266** | **90/90** |

I inspected all six job logs. Each of the five code repositories ran 24 Core regression tests and 18 dependency regression tests; `.github` ran 56 governance tests. The five code repositories each exercised the same targeted set of 18 Core mutations, for 90/90 repeated kills, not 90 unique mutations. The prior review reported 248/248 total tests; its aggregate omits the 18 dependency tests visible in the research-core job log. This record uses the log-derived 266 count and preserves the discrepancy for review. The `.github` workflow is advisory and passed.

ChatGPT's ROLLOUT-REVIEW-001 reported direct API verification of all seven rulesets and main revisions and a GO within the observed scope. It also stated that it had not inspected the private execution package and could not access the effective-rules endpoint from its connector. In this documentation session, GitHub API reads independently confirmed all seven ruleset IDs active, the accepted main SHAs unchanged, and the required effective rules on the five standard targets and the `.github` exception. No prohibited push, force-push, deletion, or test merge was attempted. The negative server-side rejection behavior is therefore not directly demonstrated by these events.

## Error and correction events

| Event | Origin / detection / verification / correction | Evidence class |
| --- | --- | --- |
| F001–F003 in the initial governance model | ChatGPT review reported them; Codex implemented corrections; regression CI and later review checked them. Individual responsibility for their original presence is not established. | Conversation reports + versioned code and CI |
| Transient 48/49 import failure | Codex reported the failure during correction; its test run detected it; import resolution was corrected; 49/49 followed. | Participant report + successful CI; failed-run log not independently linked here |
| Live ruleset fields unsupported | GitHub API response supplied new information; the accepted collector returned UNKNOWN; documented API semantics informed the projection change; fixture, tests and read-only live replay followed. | Versioned fixture/code/CI and live-readback report |
| F001-A / F001-B | ChatGPT review identified fixture-integrity and end-to-end replay evidence gaps; Codex added checks; CI passed. | Review report + versioned tests and CI |
| Transport UNKNOWN | Codex diagnosed environment-dependent observation failure; direct GET comparison distinguished it from collector logic; collector stayed unchanged. | Participant execution report; sandbox environment not independently examined |

Unknown origin remains `unknown`; implementation role alone does not establish personal responsibility for a defect.

## Interpretation and limits

This prospective case records a sequence of detection and correction mechanisms: cross-agent review of architecture and normalization, a self-detected implementation/import error, evidence-driven correction of the platform model, evidence-pipeline fixes, and diagnosis of an observation-channel failure. In the live ruleset correction, the infrastructure state did not need to change for the system's representation of that state to improve.

These observations do not establish that one AI is generally better than another, that cross-review caused the outcomes, or that a CIC-like design was independently rediscovered. Participants knew the CIC conceptual background and built on each other's work. The governance specification did not require use of a CIC model; the distinctions arose while solving the operational problem, within that shared background.

The case was not a controlled experiment. There was no held-out mutation set, matched task, blinded assignment or independent replication. Review and implementation efforts, time, token use and cost are not available in comparable form. The mutation set was targeted and reused. CI proves the recorded jobs completed; it does not prove broad enforcement or scientific validity. Owner decisions were procedural and conversational, not cryptographic attestations.

The initial organization-level visibility limits remain unresolved: the inventory continues to report `org:HTTP_403` and `classic:HTTP_404` as UNKNOWN. Repository-level active rulesets do not convert the global inventory to MATCH.

## Cross-topic research candidates

These are hypotheses for later review, not new topics or established claims:

| Existing topic | Candidate connection |
| --- | --- |
| CIR-02 — Primitives | Heterogeneous observations, evidence and decisions may benefit from explicit typed representation. |
| CIR-03 — Forms/Engine | A global UNKNOWN can coexist with a narrower, evidence-supported readiness decision without overwriting the unknown state. |
| CIR-04 — Relay/Proof-chain | Observation, evidence, review, authorization and execution can remain distinct linked events. |
| CIR-05 — Factory | Routine collaborative engineering can expose system-level self-correction mechanisms before automation is introduced. |

## AI assistance and status

Codex drafted this document from public GitHub records and the relayed conversation; it also inspected the current rollout check logs and live ruleset readbacks. ChatGPT authored the intake and supplied the critical reviews reported above. SGZ made the owner decisions described in the conversation. Exact backend model versions, reasoning effort, human time and comparable token/cost data are not independently established for this case. No independent scientific review or acceptance of this observation is claimed here.

Engineering rollout: complete. Observation acceptance: pending. CIR-05 research stage: `proposal`. Factory: HOLD.
