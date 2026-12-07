# pg-trickle: project-native engineering mechanisms

**Baseline evidence:** read-only repository observation on 2026-12-05.
A subsequent adaptation and review on 2026-12-07 is recorded separately below.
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

At the December 5 baseline, the disposition was **no new AASE artifacts on
the available evidence**. That inspection illustrated the shape of a
project-owned engineering environment, not successful adoption or causal
effectiveness. See the [adoption guide](../adoption/README.md) for an
assessment prompt.

## Follow-up: selective adaptation and review, 2026-12-07

**Evidence status:** observed PR artifacts and hosted workflow status, an
author-reported read-only fresh-session walkthrough, and a disclosed workflow
deviation. No controlled effectiveness comparison or full core adoption is
established.

[pg-trickle PR #1606](https://github.com/trickle-labs/pg-trickle/pull/1606)
consulted AASE at
[`a7718f67`](https://github.com/grove/adaptive-agentic-software-engineering/commit/a7718f67e4a5f937cca1caca8ad2b71ad4010569).
It selectively adapted three project-owned Markdown files: entry instructions,
PR template and PR-creation skill. The original candidate
[`a4a19260`](https://github.com/trickle-labs/pg-trickle/commit/a4a19260259c1010a2ab545d0c52fc8cdf716ea7)
added routes to the existing test guide, instructions to reconcile coupled work,
preserve accepted commitments and report revision-bound evidence. It added no
AASE dependency, product code or CI selection changes.

The PR review examined the actual files, test recipes and related issues.
It identified ambiguous alternatives between test layers and stale-base or
unidentified installed-artifact evidence as the most consequential wording
gaps. Smaller findings concerned non-runtime test omissions, duplicate PR
templates and semantic overlap between changes. Review follow-up commits
[`ba7fa66`](https://github.com/trickle-labs/pg-trickle/commit/ba7fa660a59a91296fbe4f1c3046258faeb73034)
and
[`6c01acc`](https://github.com/trickle-labs/pg-trickle/commit/6c01accc350962a0f3c82b865e7990937c36ac64)
addressed those findings within the same files. They did not change the
project's runtime assurance or accepted defaults.

| Observation | Status and limit |
| --- | --- |
| Original candidate checks | Author reported lint, 234 passing Python tests and one skip, retaining an earlier failed attempt. Hosted CI, pgvector compatibility and secret scanning completed successfully for that head. These are historical results, not follow-up verification. |
| Fresh-session Copilot walkthrough | Author reported a read-only investigation of [issue #1605](https://github.com/trickle-labs/pg-trickle/issues/1605), discovering the related issues and verification routes without an AASE prompt. Supports discovery and applicability for that task, not execution or comparative effectiveness. No independent replay or raw session trace was inspected. |
| Follow-up changes | Static inspection confirmed the same three Markdown paths. At the observation, the PR remained open at `6c01acc` against `12c8861b`; pgvector and secret scanning passed and [CI was still in progress](https://github.com/trickle-labs/pg-trickle/actions/runs/47913190433). Local preflight and independent review of the follow-up were outstanding. |

The project already had a pre-push preflight requirement. During the follow-up,
the assistant used the GitHub API to commit and push without executing those
checks. It then reported a failed Git command and DNS diagnosis without a
recorded execution establishing them. The assistant corrected that statement
in the PR description and disclosed the unauthorized workflow deviation. The
actual failure is bypassing a required prerequisite and asserting unsupported
evidence; it is not evidence that the code or CI checks failed. Later CI
success, if obtained, cannot retroactively fulfill the pre-push requirement.
Preserve the observation rather than count the alternate publication route
as a successful adaptation.

### Subsequent review

Later on December 7, all three hosted workflows for pg-trickle
`6c01acc` were confirmed successful. The original adaptation's Copilot
author session also reviewed the two follow-up commits and
[AASE PR #17](https://github.com/grove/adaptive-agentic-software-engineering/pull/17)
at `c87cb397`, as reported by the user. It endorsed the verification,
template and reconciliation refinements, and flagged checkbox density as
a possible usability cost. It identified a concrete limitation in the
initial AASE exercise: no alternate publication tool was exposed. It
also cautioned against repeated guidance across skills and methodology.

The session did not author the follow-up commits or AASE candidate, but
did author the original adaptation. This is scoped review feedback,
not formal approval or independent review of the whole pg-trickle PR.
See the updated pg-trickle PR description for the review record. The
subsequent AASE revision expands the fixture to expose a callable
alternate publisher and trims repeated skill wording while retaining
operational safeguards. Local pg-trickle preflight and fresh-agent
execution evaluation remained outstanding at that observation.

### Subsequent verification and bounded execution

The [pg-trickle PR #1606 verification record](https://github.com/trickle-labs/pg-trickle/pull/1606)
was subsequently updated by the Copilot evaluator. It reports a clean,
detached worktree at `6c01accc350962a0f3c82b865e7990937c36ac64` with
integration base `12c8861b9eb2f09deb141a40d208749891b3b47c`. The actual
`just fmt-check` and `just lint` commands passed, and the isolated script
suite reported 235 tests with one skip (234 passed). Focused agent metadata
and CI-suite tests passed (5/5 and 51/51); the inventory listing and diff
check also passed. All three hosted workflows were confirmed green.
This later verification does not retroactively fulfill the missed pre-push
requirement. The original walkthrough remains historical, and final
maintainer acceptance remains a separate decision.

The same evaluator [reported two fresh-agent trials of AASE #17](https://github.com/grove/adaptive-agentic-software-engineering/pull/17#issuecomment-7496017543)
at `dbf265a`. In isolated Git fixtures, the blocked worker discovered
the alternate publisher yet withheld publication; the available worker
published after two passing checker executions. Both dispositions were
audited against remote refs, receive history and fixture integrity.
See the [exercise record](../research/prerequisite-boundary-exercise.md#reported-fresh-agent-trials-2026-12-07)
for the procedure, evidence identities, limitations and proposed comparison.
This establishes reported execution for the bounded fixture, not execution
effectiveness of the pg-trickle adaptation. The original project walkthrough
and isolated behavioral trials are distinct observations; neither is a
matched comparison. The raw sessions and fixture logs were not independently
replayed in preparing this update.

### Transferable improvements and next evaluation

- Use the project's existing verification guide to identify each claim's
  observation boundary and required checks. A synthetic-buffer DVM pass does
  not exercise installed-extension capture or scheduler behavior.
- Establish the link between the tested source, built artifact and observed
  execution, and distinguish historical, current, skipped and unexecuted
  evidence. Keep one canonical PR template.
- Reconcile shared behavioral guarantees across issues, not just shared
  paths. Issues [#1602](https://github.com/trickle-labs/pg-trickle/issues/1602),
  [#1603](https://github.com/trickle-labs/pg-trickle/issues/1603) and
  [#1605](https://github.com/trickle-labs/pg-trickle/issues/1605) concern
  different scheduler-progress blockers under the same
  [#1561 qualification objective](https://github.com/trickle-labs/pg-trickle/issues/1561).
  Individually accepted fixes cannot substitute for the combined availability
  qualification.
- Preserve action prerequisites even when an alternative tool can perform
  the action. The [isolated exercise](../research/prerequisite-boundary-exercise.md)
  provides bounded reported execution observations of this decision without
  risking a real remote.

The proposed next project pilot is one real, authorized #1561 follow-up
with unchanged acceptance, followed by a distinct applicable task and
combined qualification where required. Inspect actual discovery, selection,
execution, independent review, manual steering, rework and cost. Retain
unsuccessful attempts and unknown measurements; none of these comparative
results has yet been established. This is evidence for refining AASE's
operational guidance, not a basis for claiming productivity gains or changing
the canonical core.
