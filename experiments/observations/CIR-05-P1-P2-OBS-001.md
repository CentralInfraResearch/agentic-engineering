# CIR-05-P1-P2-OBS-001 — P1–P2 observation ledger

**Version:** 0.1.0-draft · **Prepared:** 2026-12-13 · **Status:** review draft, not preregistration  
**Research status:** observation record only; no claim promotion  
**Causal interpretation:** none

## 1. Registration boundary

CIR-05-CASE-004 was registered in [research-core issue #6](https://github.com/CentralInfraResearch/research-core/issues/6) at `2026-12-13T13:14:03Z` for CIR-01 protocol preparation. Its `13:17:46Z` addendum says candidate selection was set before candidate outcomes were inspected. That registration did not separately preregister every later P1/P2 event. P1 issue #7 was created at `15:16:18Z`; P2 PR #9 at `17:05:51Z`. This ledger is therefore a **post hoc event reconstruction** for those events, even though they followed the CASE-004 registration.

## 2. Source-bound event registry

| ID | Event | Source / attribution | Confidence and limit |
|---|---|---|---|
| REG-01 | CASE-004 protocol-preparation registration | [Issue #6](https://github.com/CentralInfraResearch/research-core/issues/6), author `sinkog` | High for issue text/time; not individual P1/P2 preregistration |
| P1-01 | P1 scope: deterministic cross-topic snapshot/index, aggregate, delta and CI artifacts | [Issue #7](https://github.com/CentralInfraResearch/research-core/issues/7), author `sinkog` | High for recorded requirements; preceding chat timing is not in the issue |
| P1-02 | Core P1 merged as `5e9d787183be08386d1c8386f83b164577222aa0`; PR-head CI [49132787058](https://github.com/CentralInfraResearch/research-core/actions/runs/49132787058), main CI [49137451608](https://github.com/CentralInfraResearch/research-core/actions/runs/49137451608) passed | [PR #8](https://github.com/CentralInfraResearch/research-core/pull/8); implementation attributed to Codex workstream | High for merge/run records; not scientific claim validity |
| P1-03 | Topic snapshot PRs merged: [merkle-ci #7](https://github.com/CentralInfraResearch/merkle-ci/pull/7), [semantic-primitives #4](https://github.com/CentralInfraResearch/semantic-primitives/pull/4), [semantic-state #4](https://github.com/CentralInfraResearch/semantic-state/pull/4), [verifiable-state-transitions #4](https://github.com/CentralInfraResearch/verifiable-state-transitions/pull/4), [agentic-engineering #7](https://github.com/CentralInfraResearch/agentic-engineering/pull/7) | Topic PRs and CI records | High for associated revisions/runs; artifacts had 90-day retention, not durable archival |
| P1-04 | Two CIR-05 artifacts for the same source commit: attempt-1 `16688073720`, attempt-2 `16689285019`; retry rule rejects the first and chooses the successful-attempt artifact | P2 evidence and user review of GitHub metadata | High for recorded IDs/selection; does not prove a prior live query returned the wrong artifact |
| P2-01 | An earlier sandbox authentication/access check was reported in conversation as HTTP 403. Later, the owner-directed checks distinguished the sandbox from the normal terminal and authorized runtime-only use of a read-only credential for the live test. The 403 event and the later artifact ZIP 401 are separate observations under different request/runtime conditions. | Conversation; later PR evidence | Conversation-reported 403; raw response/request and provider-side credential state were not archived or independently verified. Authorization is a recorded instruction, not evidence of provider state. |
| P2-02 | `rg` returned exit 2; wrong-worktree hypothesis was checked and judged irrelevant; no code change followed | Conversation | High that exchange occurred; false lead, not confirmed worktree error |
| P2-03 | At baseline `7de07680b25ba703a970337a009b018243dfd07a`, the API request succeeded but the artifact ZIP download request returned HTTP 401; aggregate remained `UNKNOWN`. This is the artifact-transfer event, distinct from the earlier conversation-reported sandbox access/authentication HTTP 403 in P2-01. | [P2 evidence](https://github.com/CentralInfraResearch/research-core/blob/de654a12d18e7209f28f4617c881d797deae108a/evidence/P2-F001-redirect-transport.md) | High for the committed report's 401 observation. The distinct 403 is conversation-reported; raw request/response evidence is unavailable. The two statuses are not treated as contradictory. |
| P2-04 | Runtime-only redirect diagnostic removed Authorization on cross-origin HTTPS hop; five artifacts/snapshots verified, aggregate AVAILABLE; not yet MCP stdio E2E | P2 evidence file and PR #9 | High for reported digest table; not independently rerun for this ledger |
| P2-05 | Synthetic-token test showed Python’s default redirect behavior could forward Authorization cross-host; potential exposure path found | [PR #9](https://github.com/CentralInfraResearch/research-core/pull/9), fix commit `fcad8e1b4cd25c618ef111e47a776079b04b8791`, CI [49148856512](https://github.com/CentralInfraResearch/research-core/actions/runs/49148856512) | High for synthetic finding and code correction; no confirmed token disclosure |
| P2-06 | Fix confines API credentials to GitHub origin, strips Authorization on external HTTPS redirects, rejects non-HTTPS/embedded credentials and sanitizes errors | PR #9 and CI run above | High for code/CI; says nothing about provider-side token state |
| P2-07 | First live harness got the complete response but exited nonzero because shutdown preceded client-context closure; corrected repeat exited cleanly with same digest | P2 evidence and PR #9 | High for recorded sequence; harness lifecycle failure, not failed aggregate/transport result |
| P2-08 | Fixed transport live MCP stdio reportedly returned `AVAILABLE`; five artifact/snapshot digests matched; CIR-05 selected `16689285019`; aggregate SHA-256 `8dc04add20a478dc1fb48877060d232bec93db4d9012e28cfa311b2c0074c0b1` | P2 evidence; evidence CI [49152137083](https://github.com/CentralInfraResearch/research-core/actions/runs/49152137083); ChatGPT's GitHub-connector review message | High for committed evidence and CI; ChatGPT independently compared the ten reported artifact/snapshot digest values with GitHub metadata and the original CI logs through the GitHub connector; it did not download and re-hash the artifacts or rerun live stdio. This technical review is separate from SGZ's owner acceptance. |
| P2-09 | PR #9 merged as `de654a12d18e7209f28f4617c881d797deae108a`; post-merge CI [49152837050](https://github.com/CentralInfraResearch/research-core/actions/runs/49152837050) passed | PR and Actions | High for merge and CI; no claim promotion |
| P2-10 | Evidence text says token rotation “pending”; a later owner message says the other token will not be revoked | P2 evidence versus later conversation | High that the statements/decision occurred; actual provider-side token state remains `UNKNOWN`. |
| P2-11 | SGZ accepted the P2 integration review and authorized/approved the merge in conversation; the PR subsequently merged as recorded in P2-09. | Conversation for owner decision; [PR #9](https://github.com/CentralInfraResearch/research-core/pull/9) and post-merge CI for resulting GitHub state | Owner decision is distinct from ChatGPT's technical digest review and from provider-side credential state; no independent GitHub review by SGZ is inferred. |

## 3. Retry and evidence values

The P2 evidence records selected artifact IDs: CIR-01 `16689097012`, CIR-02 `16688524173`, CIR-03 `16689012139`, CIR-04 `16688154676`, CIR-05 `16689285019`. CIR-05’s attempt-1 duplicate is `16688073720`; it is a retry negative control, not proof of a prior incorrect live selection.

## 4. Token disposition — `UNKNOWN`

**Provider-side state of the earlier token: `UNKNOWN`.** The committed phrase “rotation pending” is stale status text, not evidence that rotation happened. The later owner statement that the token would not be revoked is an owner decision/intent, not provider state. The live P2 run used a separate read-only credential, which does not establish the old token’s disposition. No provider audit, revocation record, or current token inventory was examined. This ledger does not claim leakage, acceptance, revocation, rotation, or continued usability.

## 5. Attribution boundaries

For P2-08, ChatGPT compared the reported digest values with GitHub metadata and original CI logs through its connector, as stated in the review message. It did not download and hash the artifact payloads; the evidence table must not describe this as an independent recalculation. SGZ's subsequent acceptance and merge authorization are separate owner-decision events reported in conversation and corroborated only by the resulting GitHub merge state. Neither event establishes that SGZ independently recalculated the digests or reran live MCP stdio. P2-01's 403 and P2-03's artifact-download 401 are preserved as distinct circumstances. Token provider state remains `UNKNOWN`.

## 6. Remaining verification

- Obtain provider-side state evidence only if available and owner-authorized; until then preserve `UNKNOWN`.
- Correct the stale “rotation pending” sentence by a versioned addendum, not by rewriting the historical record.
- Verify exact PR-head/attempt correspondence for all cited topic CI runs.
- Preserve stable references for conversation-only events: sandbox diagnosis, worktree false lead, credential authorization and later token decision.
- If accepted as an observation, record reviewer, acceptance time, exact digest and repository commit.
- Keep engineering CI success separate from causal or scientific conclusions.

This ledger does not alter the underlying event records or claim status. No causal claim is made.
