# pg-trickle: project-native engineering mechanisms

**Evidence status:** read-only repository observation on 2026-12-05.
Examined [pg-trickle revision a19ae71](https://github.com/trickle-labs/pg-trickle/commit/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9).
pg-trickle is a Rust/pgrx PostgreSQL extension that maintains stream tables
through differential view maintenance. Its correctness, durability and
performance risks shape its engineering environment.

We inspected selected instructions, role procedures, testing documentation and
qualification rules at that revision, and the tracked repository tree. No
AASE-named paths or APM manifests were found. This is evidence about tracked
files, not proof that developers have never used AASE or external skills.
No changes were made to pg-trickle, no checks were executed, no agent sessions
were observed, and no improvement attributable to AASE is claimed.

## What already exists

| AASE concern | Observed pg-trickle mechanism |
| --- | --- |
| Authority and stable commitments | [AGENTS.md](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/AGENTS.md) prioritizes correctness and durability over performance and reserves commits for explicit authorization; [CONTRIBUTING.md](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/CONTRIBUTING.md) establishes issue-first external contribution and maintainer invitation before opening PRs. |
| Discoverable context | The same entry instructions route task-specific work to relevant architecture, SQL, configuration and testing documents; [OpenWiki guidance](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/docs/agents/openwiki.md) describes optional source-backed retrieval. |
| Outcome ownership and recoverability | The [roadmap implementation skill](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/.github/skills/implement-roadmap-version/SKILL.md) describes continuing milestone work by consulting plans, changelog, branch state and item status. The [planning guidelines](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/plans/README.md) distinguish plans, gap analyses, reports and status documents. |
| Risk-specific verification | AGENTS.md selects unit, integration, light E2E, full E2E and other test recipes by change scope. It documents the actual infrastructure and the risk of stale images. |
| Evidence integrity | The [DVM negative controls](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/tests/corpus/dvm_negative_controls/README.md) specify semantic failure coordinates; infrastructure or comparator errors must not count as detection. Live database replay is distinguished from a structural check. |
| Bounded reassessment and decision authority | The [S1 qualification rules](https://github.com/trickle-labs/pg-trickle/blob/a19ae71b2ef8499da4fa19a7fbe60500d0e6aaa9/benchmarks/s1/README.md) distinguish temporary merge policy, release qualification and frozen performance targets. They require exact-revision comparisons and preservation of unsuccessful attempts. |

These are concrete artifacts, not generic AASE templates. They do not establish
that every worker follows the rules, that review independence is achieved or
that all [core obligations](../methodology/README.md) are satisfied.

## Example: assurance belongs in the domain

A differential maintenance error can return a plausible but incorrect stream
table, or silently use a fallback instead of the expected differential mode.
The project's negative-control corpus is designed to distinguish these failure
classes. Its documented checks require the expected failure class, phase,
cycle and mutation, and a passing uncorrupted baseline. The documentation
explicitly rejects an infrastructure error as successful detection.

An AASE-informed coding agent assessing this part of pg-trickle should preserve
that local mechanism. It should not create a parallel generic verification
registry. If a concrete change exposes an untested SQL operator, fallback or
recovery behavior, the candidate improvement might be a narrowly scoped
real-path regression in the existing corpus. Its acceptance would include the
actual failing-before and passing-after observations and the appropriate
database qualification. We did not run that experiment or observe a new gap.

## Example: adapt the policy without hiding evidence

The qualification documentation describes a temporary, owner-approved
2026-12-01 merge floor of 35 cases/minute, a separate 40/minute release floor
and an unchanged 60/minute target. It calls this an acceptance-policy change,
not a performance improvement. It retains the original failure and requires
all non-rate gates at both floors. The same record describes a predetermined
three-pair comparison of main and candidate, exact revisions, equivalent
environment and retention of all six attempts.

This illustrates a distinction central to AASE: choosing a strategy is not
the same as changing a commitment, and merging is not the same as qualifying
a release. The numbers describe the documented local policy at the inspected
revision, not a current benchmark measurement or independent confirmation
that any candidate passed. Another project should not inherit these thresholds.

## How an adoption assessment would proceed

Start from one authorized pg-trickle issue rather than a repository-wide
inventory. Follow its SQL contract, roadmap or issue, implementation, real
checks, review and integration evidence. Treat the existing mechanisms above
as candidates to preserve and evaluate, not as a conformance checklist.

| Decision | Candidate disposition for the sampled artifacts |
| --- | --- |
| Preserve | The project's native instructions, roadmap skill, test recipes, negative controls and qualification policy. |
| Adapt | Only if a real task demonstrates a specific weakness: improve the owning local instruction, test or recovery record. |
| Introduce | No additional AASE files, roles or tools are justified by this inspection. |
| Omit or defer | Defer wider coordination or context changes until evidence identifies a bottleneck. |

For a future pilot, choose a real issue with an observed verification or
continuity gap and an agreed owner. Compare the existing path with one
small local improvement, keeping acceptance and required assurance fixed.
Retain the actual commands, failing and passing results, review findings,
elapsed and available agent effort, and uncertainty in the existing issue
or PR. Use a fresh applicable task to evaluate whether the improvement lasts.
Reject added ceremony if it does not remove the demonstrated problem.

The current disposition is **no new AASE artifacts on the available evidence**.
This case illustrates the shape of a project-owned engineering environment,
not successful adoption or causal effectiveness. See the
[adoption guide](../adoption/README.md) for an assessment prompt.
