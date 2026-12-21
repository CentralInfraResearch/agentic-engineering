# CIR-05-CASE-004 — CIR-01 implementation and bounded trace-feasibility observation

**Case status:** descriptive development-process observation; not a confirmatory study  
**Task registration:** `CentralInfraResearch/merkle-ci#4`, opened 2026-12-13 14:51:14 UTC  
**Observation boundary:** issue #4, its implementation PRs #20–#22, and the bounded P2.5 trace-feasibility record  
**CIR-05-C001:** proposed; unchanged  
**External candidate access:** none reported in the scoped records  
**Factory integration:** HOLD

## Why this case is included

Issue #4 already used the label CIR-05-CASE-004 and specified synthetic-only implementation and conformance work for the CIR-01 DC-001 mechanism. This record treats that work as a case about how a research implementation and its feasibility boundary were developed and documented. It does not treat the synthetic controls as a CIR-01 confirmatory result or as evidence that the broader CIR-05 hypothesis is supported.

The issue predates the implementation work and fixes important scope limits. It does not contain a preregistered qualitative coding scheme for this CIR-05 case. The chronology below is reconstructed from repository and PR records; the thematic interpretation was written after the events and is therefore retrospective.

## Observed events

| Date (UTC) | Event | Source record | Scope note |
|---|---|---|---|
| 2026-12-13 | Issue #4 opened with synthetic-only implementation criteria; candidate execution and confirmatory measurement prohibited pending acceptance | [merkle-ci#4](https://github.com/CentralInfraResearch/merkle-ci/issues/4) | Issue body calls EXP-001 v1.2.0 accepted; the exact protocol file at its pinned revision says owner acceptance pending. This inconsistency is retained below. |
| 2026-12-18 | Synthetic decision-packet and independent post-validation axes work merged | [PR #20](https://github.com/CentralInfraResearch/merkle-ci/pull/20), merge `e6c0fb38b5bedb6d9a0eed9543058077a8360090` | Synthetic evaluator/control evidence only; not candidate measurement. |
| 2026-12-19 | Package initializer files were added to conservative static dependency closure, with an init-only change control | [PR #21](https://github.com/CentralInfraResearch/merkle-ci/pull/21), merge `0ed372362895bf7797d1210399c58bc114ff782a` | Synthetic control; does not establish complete runtime tracing. |
| 2026-12-19 | Runtime evidence and cost package, then targeted evidence-integrity corrections, merged | [PR #22](https://github.com/CentralInfraResearch/merkle-ci/pull/22), merge `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35` | Exact source boundary for the P2.5 feasibility work. Trace completeness remained `UNVERIFIABLE`; prediction eligibility remained false. |
| 2026-12-21 | Direct and network-unshared bubblewrap clock probes returned clock values while selected `strace` output was empty; P2.5 stopped at its first criterion with NO-GO | [P2.5 evidence package at Merkle CI commit `f5c61e3d8e3379854e5d615ec83ed35ed48e6577`](https://github.com/CentralInfraResearch/merkle-ci/tree/f5c61e3d8e3379854e5d615ec83ed35ed48e6577/experiments/evidence/CIR-01-P2.5-FEASIBILITY-001) | Raw outputs, commands and environment are preserved at this exact revision. The original unfiltered trace's exact command/time are UNKNOWN. |

## Evidence classes

### Observed events

- Issue creation, PR states, merge commits and repository revision identifiers are GitHub records and Git history.
- The implementation sequence included synthetic prediction/validation controls, static package initialization closure, runtime evidence binding and cost records, and targeted integrity fixes. PR descriptions and diffs identify these work packages.
- The P2.5 probe executed Python wall-clock and monotonic-clock calls in a direct process and under bubblewrap with `--unshare-net`; each recorded command returned exit code 0.
- The selected trace files for these two probes were empty. Standard output and the exact filtered commands are retained in the P2.5 archive.

### Verified evidence

- At source revision `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35`, `tools/runtime_trace.py` hard-codes `trace_completeness=UNVERIFIABLE` and `prediction_eligible=false`, and lists vDSO clock, mmap contents, inherited descriptors, event completeness, and process attribution among permanent gaps.
- The existing test `tests/test_runtime_trace.py::test_module_import_preopened_fd_and_clock_calls_are_declared_blind_spots` exercises pre-opened-FD, mmap and clock operations and expects the fail-closed eligibility state. Its existence is source evidence; the P2.5 archive does not represent a new full CI execution of that suite.
- Both P2.5 filtered clock probes show successful API results with zero bytes in the selected syscall stream. This demonstrates that the selected stream did not represent those operations in the recorded controls. It does not identify whether the calls used vDSO or another mechanism.
- A separate retained unfiltered trace contains three `getrandom` calls, but its original command and acquisition timestamp are UNKNOWN; it cannot support a complete-coverage claim.
- No candidate source, test, outcome, candidate CI run or preregistered commit-pair was inspected or executed for this work.

### Methodological inference

The controls show that a successful clock read may be absent from the selected syscall trace. Therefore, the absence of a matching trace event cannot be treated as evidence that the clock was not used. Under the unchanged DC-001 completeness gates, at least one runtime input class remains unaccounted for. The first P2.5 criterion—one actual synthetic test with a complete bounded runtime trace passing every unchanged gate—was not met. The appropriate conclusion is NO-GO for measurement readiness, with the affected trace class `UNVERIFIABLE`.

This finding concerns the observer and the bounded controls. It does not validate or falsify the predictive dependency-closure hypothesis, and does not establish failure of all possible bounded tracing designs. The alternative enforced dependency-contract approach in the P2.5 package is concept-only; no implementation or protocol amendment is proposed here.

## Protocol-acceptance provenance discrepancy

The issue body calls CIR-01-EXP-001 v1.2.0 accepted. The exact v1.2.0 file at source revision `1b848a77b0d19265e0bc80fad84e755895f6d878` instead carries `owner acceptance pending` and digest `647c73dc608fc572137f76420078266ee0ad1e6423de60da4cf9da71733b45c6`. The repository's `PROTOCOL-REVIEW-003` identifies itself as transcript-derived and not an authenticated GitHub review. Accordingly, this case does not resolve or upgrade protocol acceptance. A separate owner decision record is prepared in the Merkle CI P2.5 package and remains unsigned/pending.

## Validity limits

- One environment and one selected syscall filter were used for the P2.5 clock probes; environment fields not captured in the archive remain UNKNOWN.
- The empty trace establishes a mismatch between clock API success and this selected trace output. It does not establish the underlying clock implementation path.
- The retained commands do not show that all process, fixture, mmap, descriptor, entropy, filesystem and network cases passed. No such completeness claim is made.
- No independent researcher repeated these P2.5 controls. Existing repository CI and the P2.5 direct probes are distinct evidence families and should not be counted as independent replications of a complete-trace result.
- No active time, token, review-effort or cost data were collected for CASE-004. No agent-performance comparison, causal effect, or process-efficiency result is asserted.
- Issue #4 predated the implementation, but this case record's coding categories and narrative were prepared retrospectively.

## Relation to the manuscript

This case is included in the v0.16 manuscript as a fourth process observation, separate from the conversation-directed five-stream work package. The paper distinguishes observed repository events, preserved raw probe outputs, and methodological inference. It does not count CASE-004 as a fourth preregistered outcome study.

