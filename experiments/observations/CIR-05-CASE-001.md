# CIR-05-CASE-001 — Cross-agent review of the research-core integrity gate

**Retrospective observation · Environment B · 2026-12-12**
Technical review GO was reported at the observation cutoff. Owner approval
was pending and [PR #2](https://github.com/CentralInfraResearch/research-core/pull/2)
was a draft. This record concerns test sensitivity. CIR-05-C001 remains proposed.

## How the case arose

[Issue #1](https://github.com/CentralInfraResearch/research-core/issues/1)
requested a real integrity gate. Research use was identified after the work.
The classification follows the [method decision](../../decisions/CIR-05-D001.md)
retrospectively. There was no prospective protocol or assigned comparison arm.

According to the participant account, ChatGPT prepared the initial implementation.
The human relayed assignments and review results between AI sessions and retained
decision authority. Codex reviewed the patch, selected 18 mutations and then
expanded the tests against those known mutations. ChatGPT reported checking
the revised source and CI logs without rerunning the suite. This exchange
provides technical feedback, with no independent replication or scientific review.

The issue, acceptance criteria, commits, CI and evidence were externalized.
Coordination was manual. Participants reported no Factory Core, @work runtime
or automatic orchestration. Use of CIC MCP knowledge for this task is unverified.
Tool attribution and coordination details come from the conversation.

## Recorded outcomes

| research-core revision | Regression tests | Mutations detected | Survivors |
| --- | ---: | ---: | --- |
| [db051fe7](https://github.com/CentralInfraResearch/research-core/actions/runs/49003735874) | 14/14 | 12/18 | M08, M11, M13, M14, M15, M18 |
| [2309bf95](https://github.com/CentralInfraResearch/research-core/actions/runs/49006223462) | 24/24 | 18/18 | None |

The first CI run executed regression tests only. The first mutation count
comes from a later replay against the original suite. The second CI run
included both checks. The [revision comparison](https://github.com/CentralInfraResearch/research-core/compare/db051fe7b4337bf9ae5e822860316a8004b42262...2309bf956cbf9ab3ff452e05c5e47ea2a5e3cb8a)
leaves the validator and three schemas unchanged.

[Replay instructions and finding map](https://github.com/CentralInfraResearch/research-core/blob/2309bf956cbf9ab3ff452e05c5e47ea2a5e3cb8a/evidence/README.md)
· [Before](https://github.com/CentralInfraResearch/research-core/blob/2309bf956cbf9ab3ff452e05c5e47ea2a5e3cb8a/evidence/before.json)
· [After](https://github.com/CentralInfraResearch/research-core/blob/2309bf956cbf9ab3ff452e05c5e47ea2a5e3cb8a/evidence/after.json)

The six findings covered decision agreement, contradicted status, digest
coverage, claim references, filesystem boundaries and empty test discovery.
The last was a separate runner check. The digest finding covered two survivors.

## Limits

This is one selected case. The tests targeted known mutations, with no held-out
set. The observed gain cannot isolate the effect of externalization, reviewer,
additional effort or automation. Comparable cost, time and token measurements
are unavailable. No claim about general defect detection follows.
