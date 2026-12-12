# CIR-05-CASE-002 — Pinning research-core across five topic repositories

**Prospective observation · Environment B · 2026-12-12**

One engineering task produced five merged PRs. All five initial CI runs passed.
Cross-review identified two checks that could be removed without failing the
topic tests. Two new controls detected both omissions in local replay. The
dependency checker itself stayed unchanged during correction.

**Decision boundary.** SGZ accepted the engineering changes. Review and
acceptance of this observation remain separate and pending. CIR-05 remains
at `proposal` and CIR-05-C001 remains `proposed`.

## Intake and scope

[research-core issue #3](https://github.com/CentralInfraResearch/research-core/issues/3)
registered the task at 18:25:58 UTC before implementation. This narrative
was assembled after the merges under [CIR-05-D001](../../decisions/CIR-05-D001.md).
The unit of observation is the task, including its retries. The five deployments
share code and tests. They are not five independent cases.

The issue specified the initial revisions, roles and AC01–AC07. It required
a fixed dependency lock, offline validation, actual upstream comparison,
regression and mutation checks, negative controls, five reviewed changes
and preservation of research scope. The dependency is
[research-core 2eaedc0](https://github.com/CentralInfraResearch/research-core/commit/2eaedc0a679dbf62988c8770b7fd07c91c34fa6f)
with [successful main CI](https://github.com/CentralInfraResearch/research-core/actions/runs/49009719150).

## GitHub records

Each cell links the exact revision and its successful Actions run. PR checks
used the proposed HEAD. The final column records separate push checks on main.

| Engineering PR | Initial main | First implementation | Reviewed fix | Merged main |
| --- | --- | --- | --- | --- |
| [merkle-ci #1](https://github.com/CentralInfraResearch/merkle-ci/pull/1) | [554235f](https://github.com/CentralInfraResearch/merkle-ci/commit/554235f21f7655a2fe32a2b461c3d99c7aa85588) [CI](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/48262948645) | [4d470b9](https://github.com/CentralInfraResearch/merkle-ci/commit/4d470b9658b05a80e757dfee7646555654eb6dad) [CI](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49010433893) | [3cf8a8b](https://github.com/CentralInfraResearch/merkle-ci/commit/3cf8a8b03fc23b4f2445003d8fb5ff37a2428136) [CI](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49011512854) | [5c79af3](https://github.com/CentralInfraResearch/merkle-ci/commit/5c79af3a6c1d7141efcd91c872279240a2ed1ce4) [CI](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49012352804) |
| [semantic-primitives #1](https://github.com/CentralInfraResearch/semantic-primitives/pull/1) | [a7fa55f](https://github.com/CentralInfraResearch/semantic-primitives/commit/a7fa55f5d52063d80c42009ccdf1ee11b8e79657) [CI](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/48262971039) | [b2bd517](https://github.com/CentralInfraResearch/semantic-primitives/commit/b2bd517484f08d3887d8d047d3b6d51a8ce75065) [CI](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49010436804) | [aa620d2](https://github.com/CentralInfraResearch/semantic-primitives/commit/aa620d29a18ef579052b9c476b4a00799e2acbd5) [CI](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49011514996) | [a6b9832](https://github.com/CentralInfraResearch/semantic-primitives/commit/a6b983262ab10cf6868b71c71f5ae4b7d57af0bd) [CI](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49012376004) |
| [semantic-state #1](https://github.com/CentralInfraResearch/semantic-state/pull/1) | [ec9dbcf](https://github.com/CentralInfraResearch/semantic-state/commit/ec9dbcf79a9746e96918dc7ad9d78d2a6dfc984d) [CI](https://github.com/CentralInfraResearch/semantic-state/actions/runs/48262988382) | [ba70e5d](https://github.com/CentralInfraResearch/semantic-state/commit/ba70e5d16da8ca8f22a1e20d5e46646956deea81) [CI](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49010438688) | [795371e](https://github.com/CentralInfraResearch/semantic-state/commit/795371e417e749c58e916870ee26c0729db8b09e) [CI](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49011518781) | [e655f74](https://github.com/CentralInfraResearch/semantic-state/commit/e655f74328c416abc690fda1cd03dc59132b1061) [CI](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49012371774) |
| [verifiable-state-transitions #1](https://github.com/CentralInfraResearch/verifiable-state-transitions/pull/1) | [f0ecec4](https://github.com/CentralInfraResearch/verifiable-state-transitions/commit/f0ecec45c0428e49cc7a39f6e901c5d749cff3b3) [CI](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/48263004697) | [1dc63dc](https://github.com/CentralInfraResearch/verifiable-state-transitions/commit/1dc63dc2a2bc1c90ab31ffb6b74f0e8d8214d09c) [CI](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49010441784) | [b02856b](https://github.com/CentralInfraResearch/verifiable-state-transitions/commit/b02856bd35253228f6ed09b223e8359301792006) [CI](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49011522082) | [ef02e8c](https://github.com/CentralInfraResearch/verifiable-state-transitions/commit/ef02e8c771b9bad25f769c70b499ad5d11f04f1a) [CI](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49012381267) |
| [agentic-engineering #2](https://github.com/CentralInfraResearch/agentic-engineering/pull/2) | [6cf8eb6](https://github.com/CentralInfraResearch/agentic-engineering/commit/6cf8eb68ff41773a17138bb43ff74a57bd2d7890) [CI](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49009733197) | [176267e](https://github.com/CentralInfraResearch/agentic-engineering/commit/176267e13e0d4b655de464bdd7518f723e51e68d) [CI](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49010443062) | [4e2febd](https://github.com/CentralInfraResearch/agentic-engineering/commit/4e2febd6eb0823535b7c5cccf399cf41083a9b8b) [CI](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49011526148) | [90373a3](https://github.com/CentralInfraResearch/agentic-engineering/commit/90373a3dd398645323b3f59b13e459a214442a11) [CI](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49012367274) |

The [lock](https://github.com/CentralInfraResearch/agentic-engineering/blob/176267e13e0d4b655de464bdd7518f723e51e68d/research-core.lock.json)
records four SHA-256 values. The [checker](https://github.com/CentralInfraResearch/agentic-engineering/blob/176267e13e0d4b655de464bdd7518f723e51e68d/tools/check_core.py)
separates local file integrity from comparison with a trusted checkout.
CI verifies the source HEAD and compares both worktrees with pinned Git blobs.
The [fix diff](https://github.com/CentralInfraResearch/agentic-engineering/compare/176267e13e0d4b655de464bdd7518f723e51e68d...4e2febd6eb0823535b7c5cccf399cf41083a9b8b)
changes only the dependency tests and replay instructions. Those two files
have identical Git blobs across all five corrected branches.

| Phase | Topic tests per repo | Core tests per repo | Total passing executions | Core mutations detected |
| --- | ---: | ---: | ---: | ---: |
| First implementation | 16 | 24 | 200/200 | 90/90 |
| Corrected PRs | 18 | 24 | 210/210 | 90/90 |
| Post-merge | 18 | 24 | 210/210 | 90/90 |

Each 90/90 represents the same 18 targeted Core mutations repeated five
times. These runs do not measure checker mutation sensitivity. The corrected
and post-merge logs show both new regression tests passing.

## Participant account and decision sequence

The following attribution and review decisions come from the relayed
conversation and intake. GitHub records confirm commits, merges and runs.
They do not independently establish who reasoned about a defect or record
the full human decision process.

1. ChatGPT specified the task. Codex implemented and tested it. SGZ relayed
   the handoffs manually. Participants reported no Factory, @work or automatic
   orchestration. Factory adoption remained on hold.
2. **AC02 clarification.** Codex flagged that retaining bootstrap behavior
   would conflict with adopting Core's rejection of empty claim sets.
   ChatGPT confirmed that semantic identity meant identity with the accepted
   Core snapshot. The bootstrap validator gained that check. The three
   schemas remained unchanged at version 0.1.0.
3. **REVIEW-001 — HOLD.** ChatGPT reported two medium AC05 test gaps.
   Its initial probes used synthetic repositories and selected logic because
   GitHub DNS resolution failed in its container. It did not run the full
   suites. Neither finding established a functional defect in the checker.
4. **FIX-001.** Codex confirmed both gaps against the original complete topic
   suites, added the controls below and repeated the probes. The first
   reviewed revisions already contained the gaps. Individual responsibility
   for their origin is unknown.
5. **REVIEW-002 — GO.** ChatGPT reported checking the corrected tests,
   reproduction instructions and five Actions logs. It accepted both fixes
   technically without rerunning the local mutations or inspecting the full
   local archive. No blocking findings remained.
6. **Owner decision.** SGZ explicitly authorized all five engineering merges.
   Codex performed the merges after verifying the reviewed heads. Codex
   checked the post-merge logs and ChatGPT reported checking them separately.
   No scientific acceptance follows from that authorization.

## Local confirmation and correction

These are Codex implementation-session results from temporary Git repositories.
The [replay procedure](https://github.com/CentralInfraResearch/agentic-engineering/blob/4e2febd6eb0823535b7c5cccf399cf41083a9b8b/CORE_DEPENDENCY.md#case-002-fix-001-targeted-replay)
and [regression controls](https://github.com/CentralInfraResearch/agentic-engineering/blob/4e2febd6eb0823535b7c5cccf399cf41083a9b8b/tests/test_dependency.py#L184-L210)
are versioned. Local transcripts are not part of this document.

| Probe | Original suite, each repo | Corrected suite, each repo |
| --- | --- | --- |
| F001 — keep source read, remove comparison with pinned blob | 16 passed, mutant survived | Only test_upstream_worktree_only failed |
| F002 — remove Git replacement suppression | 16 passed, mutant survived | Only test_git_blob_replacement failed |

**F001.** The original control changed both worktrees. A local mismatch could
mask the loss of the upstream comparison. The new control first validates
the fixture, changes only the upstream working file and checks that the
topic, lock and original blob still agree.

**F002.** The original fixture had no replacement object. The new fixture
maps a Git blob to altered bytes matching both working files and the updated
lock. An independent ordinary Git read must first see the replacement.
The checker must still use the original blob and reject the mismatch.

With the original checker all 18 topic tests passed in each repository.
Each mutant failed exactly one assertion because the expected ValueError
was absent. Detection changed from 0/2 to 2/2 per repository.

## Attempt record and limitations

- Local topic baselines passed six tests each. The first implementation pass
  ran 15 tests per topic. An expected Git diagnostic from a negative fixture
  prompted an explicit checkout guard. CLI exit checks and an unborn HEAD
  control followed. The second pass ran 16 tests per topic. A matching edit
  to file and lock passed local-only verification and failed against the
  actual pinned source as intended.
- The initial baseline lookup returned no runs. Filtering by push located
  all five. No task exclusion, abandoned implementation or failed unmodified
  suite was reported. Expected mutant failures are retained above.
- Tools reported for implementation were Codex CLI 0.177.3, Git, Python,
  shell, GitHub MCP and Actions. Codex session metadata reported
  `gpt-6.3-astra`. Intake reported ChatGPT GPT-6.2 for specification.
  Exact backend versions and reasoning effort are unverified. CIC knowledge
  MCP use was reported absent for this task.
- The reported initial local baseline-to-commit window was 18:27:05–18:29:36
  UTC. Total task duration, human effort, comparable tokens and costs are
  unknown. No coordination change was reported.
- Unlike [CASE-001](CIR-05-CASE-001.md), this case was registered prospectively
  and reversed the implementation and review roles. Both corrections targeted
  known mutations. There was no held-out set, matched task or independent
  replication. Awareness of observation may have affected behavior.
  Finding counts cannot rank models or isolate the effect of cross-review.
