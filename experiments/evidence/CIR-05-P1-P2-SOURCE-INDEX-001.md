# CIR-05-P1-P2-SOURCE-INDEX-001 — Evidence reference index

**Status:** source index for the observation ledger; not a new owner acceptance  
**Research stage:** proposal; no claim promotion  
**Purpose:** make P1/P2 evidence locatable while distinguishing GitHub records from conversation-reported events

## P1 — Research CI integration

| Evidence item | Stable reference | Evidence class | Limit |
|---|---|---|---|
| P1 issue and scope | [research-core issue #7](https://github.com/CentralInfraResearch/research-core/issues/7) | GitHub issue record | The issue records requested scope, not implementation correctness |
| P1 implementation | [research-core PR #8](https://github.com/CentralInfraResearch/research-core/pull/8) | GitHub PR/merge record | This is the implementation PR; issue #7 is its task/specification. Read exact reviewed commit/tree and post-merge runs from the PR/API before reuse |
| Topic snapshot changes | Main-branch integrations listed below | GitHub commit/CI/artifact records | Artifacts have the retention and provenance properties of GitHub Actions artifacts |
| CIR-01 | [CI run 49144258583](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49144258583), artifact [16689097012](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49144258583/artifacts/16689097012) | GitHub run/artifact metadata | Artifact content must be downloaded and independently verified before making a content-digest claim |
| CIR-02 | [CI run 49144235406](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49144235406), artifact [16688524173](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49144235406/artifacts/16688524173) | GitHub run/artifact metadata | Same limitation |
| CIR-03 | [CI run 49144241189](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49144241189), artifact [16689012139](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49144241189/artifacts/16689012139) | GitHub run/artifact metadata | Same limitation |
| CIR-04 | [CI run 49144247024](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49144247024), artifact [16688154676](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49144247024/artifacts/16688154676) | GitHub run/artifact metadata | Same limitation |
| CIR-05 | [CI run 49144252715](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49144252715), artifact [16689285019](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49144252715/artifacts/16689285019) | Successful retry run/artifact metadata | Earlier attempt artifact [16688073720](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49144252715/artifacts/16688073720) must not be conflated with the successful attempt; retry timing was separately reviewed |

## P2 — Research MCP and transport correction

| Evidence item | Stable reference | Evidence class | Limit |
|---|---|---|---|
| P2 integration PR | [research-core PR #9](https://github.com/CentralInfraResearch/research-core/pull/9) | GitHub PR record | PR history includes failed and diagnostic attempts; do not report only the final success |
| Redirect finding correction | Commit `fcad8e1b4cd25c618ef111e47a776079b04b8791` on PR #9 | GitHub source/CI record as cited in prior review | Source review supported origin-scoped Authorization, HTTPS, and redaction controls; live integration was a separate gate |
| Final evidence note | [P2-F001 redirect transport evidence](https://github.com/CentralInfraResearch/research-core/blob/7d849930101bcdd270387ab18b00d80359891832/evidence/P2-F001-redirect-transport.md) | GitHub file at pinned revision | The cited review independently compared reported digest values with GitHub metadata and original CI logs; it did not download and rehash all artifacts |
| Live stdio result | P2 evidence note and corresponding CI references | Previously reported live-run evidence | The live attempt is documented by participants; this index does not independently replay it |
| Merge and post-merge CI | PR #9 and its post-merge Actions run | GitHub PR/Actions record | A main-branch live MCP probe was not independently verified in the cited review |

## Attribution and uncertainty rules

- A GitHub run, job, commit, PR state, or artifact ID is a platform record when directly fetched from GitHub.
- A digest comparison is described as independently compared when its values were compared against GitHub metadata/logs. Do not call it a fresh artifact download/hash unless the bytes were actually fetched and hashed.
- A conversational report of a 403, 401, sandbox condition, token rotation, or local command is participant-reported unless a corresponding retained source record exists.
- The 403 access event and 401 artifact-download event are separate observations from different execution contexts; preserve both without treating them as contradictory.
- Token-provider revocation/rotation remains `UNKNOWN` absent verifiable provider-side evidence. The owner stated that the other token would not be revoked; this is a decision report, not evidence of provider state.
- SGZ's approval and merge decision is distinct from ChatGPT's technical evidence review and Codex's implementation/execution reports.
- This index does not create owner evidence acceptance, prove token rotation, establish end-to-end MCP availability from every environment, or promote any claim.