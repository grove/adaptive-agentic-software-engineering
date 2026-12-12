# Verification and independent assurance

This guide operationalizes [core obligations C4–C7](README.md#core-obligations). Assurance is an argument about a particular claim, supported by observations and independent challenge. Choose methods for the failure being investigated and state what those methods leave unresolved.

## Begin with a claim and observation boundary

Translate an acceptance criterion into something an observer can distinguish from failure. Identify the actual caller, behavior and consequences. A component result can support a component claim; a public capability claim also needs the relevant public path.

For example, an import feature might promise that repeating a submitted job creates no duplicate records. A unit test of an identifier helper does not establish that promise. Observe two submissions through the real import boundary and independently inspect the resulting records. If the promise includes recovery, test interruption at the relevant durable boundary and inspect the recovered result. An in-memory test cannot establish a restart guarantee.

For documentation or agent instructions, the observation boundary is often a fresh worker performing a representative task. Checking that a required sentence exists establishes presence, not whether a worker can follow it. Keep mechanical checks and behavioral evaluations distinct.

### Distinguish engineering evidence from value evidence

An accepted engineering outcome can establish that a capability meets its
contract without establishing that exposing it is safe or that the intended
user or business outcome improves. A deployment or a favorable product metric
does not substitute for required implementation and operational assurance.

For product-directed work, connect the engineering evidence to the relevant
hypothesis and exposure or observation plan when those exist. Agree with the
responsible owners which instrumentation, integration evidence and operating
conditions the engineering work must supply. Report its actual revision,
tested scope, exclusions and remaining obligations. Do not declare an observed
customer benefit from an unexecuted experiment, a passing test suite or a
merged PR. Where value evaluation lies outside the engineering assignment,
return the evidence to its owner rather than inventing an acceptance gate
or silently assuming the outcome is known.

An internal engineering improvement may have its own meaningful acceptance
and not need a customer experiment. Use proportionate evidence for the claim
being made. [Adaptive Value Creation](https://github.com/grove/adaptive-value-creation/blob/e0be1849acfa975c087cb1132b1b354e4a39025b/adaptive-value-creation.md#6-different-evidence-different-learning)
develops the distinction between engineering, operational and product learning.

For a cross-project vocabulary and examples of engineering, value, capability
and human learning outcomes, see the optional
[Compounding Engineering synthesis](https://grove.github.io/compounding-engineering/start/compounding-organizations.html#shared-vocabulary).
The AASE core remains authoritative for the scope that adopts it. Distinguishing
these claims does not require four acceptance records or add an external
approval requirement.

## Derive expected behavior independently

An implementation and its test can agree because they repeat the same mistake. Select an expected result from a governing contract, a small independently reasoned example, a trusted external implementation, or a separate reference algorithm whose relevant assumptions are understood.

Independence has several dimensions:

| Dimension | Question to ask |
| --- | --- |
| Author or reviewer | Did a different investigator examine the actual change? |
| Reasoning context | Could the investigator derive behavior without being led to the author's preferred explanation? |
| Expected result | Was the expectation computed without reusing the candidate logic being evaluated? |
| Observation | Did the checker observe the actual system, rather than a manufactured success record? |
| Execution | Which revision, environment and path ran, and can another reviewer inspect that evidence? |

A second agent, another model vendor or a fresh session can help challenge reasoning. None alone establishes an independent oracle. A separate reviewer also cannot compensate for a test that observes the wrong path. State which forms of independence were achieved and which were not.

## Choose the lowest effective layer

| Claim or risk | Useful starting evidence | Important limit |
| --- | --- | --- |
| Pure transformation | Exact examples and property tests with independent expectations | They do not establish integration or external effects. |
| Public behavior | Contract cases through the ordinary interface | Happy-path cases do not cover failure and recovery. |
| State, retry or recovery | Controlled faults, durable reopen, independent state observations | A process restart may not simulate the promised machine or storage failure. |
| Security or isolation | Boundary-specific negative cases and appropriate expert review | Passing sampled attacks is not a general security proof. |
| Performance or resource bound | Reproducible workload, matched guarantees, measured resource use | Synthetic workloads or a single run do not establish production percentiles. |
| Protocol invariant | A model or proof with explicit assumptions and implementation mapping | The result covers the modeled or proved system and assumptions. |
| Agent instruction quality | A fresh worker on a realistic task, with inspected actions and outcome | A successful prompt is not evidence across tasks, tools or models. |

Combine layers when a claim crosses their boundaries. Keep fast, focused local
feedback; select broader pre-integration checks by the affected contract.
Success at one layer does not discharge a required check at another merely
because both are green. An alternative method must establish the required
claim at the relevant boundary, within the project's assurance policy.
Expensive exploration can run separately when it is not a prerequisite to the
claim being accepted. Use existing commands before adding a new harness.

Where workers repeatedly choose the wrong layer, extend the project's existing
test guide with a small claim-to-check map: the affected behavior or risk,
actual commands and prerequisites, observation boundary, what the result does
and does not establish, and which local or integration checks remain required.
For example, synthetic component inputs may establish transformation behavior
without exercising the installed application's input capture, transactions or
background workers. Route agents to the map from their entry instructions and
PR procedure. Keep it aligned with actual runners and CI selection; do not
create a separate matrix for a project whose existing instructions suffice.

## Bind evidence to the actual candidate

Reconcile source, build and execution identities to the extent the claim
depends on them. For a Git PR, inspect the actual target and published head,
fetch the intended base, check working-tree state, record head and base SHAs,
and compare the committed diff from their merge base. A stale local branch or
a diff including unpublished edits is not necessarily the PR being reviewed.
If a test used a dirty tree, identify its relevant tracked and untracked inputs
or retain an inspectable patch; do not report it as a clean-commit result.

When the observed system is a built binary, package, container or deployment,
a source SHA or a mutable image tag alone does not identify what ran. Establish
the relevant source-to-build-to-execution link using existing build manifests,
digests, attestations or a verified rebuild, and record the configuration and
inputs that matter. Check reused artifacts for staleness. If the link is
unknown, bound the claim accordingly rather than assuming the latest build was
installed. This need not become a separate provenance system for source-only
or low-risk work.

## Check that verification can detect failure

For critical assertions and changes to test selection, oracles or evidence gates, demonstrate sensitivity to relevant defects. Introduce a controlled violation or supply an invalid observation and confirm that the intended check rejects it. First establish that the unmodified baseline passes.

Examples include omitting a selected test, presenting a stale result, suppressing an expected side effect, or changing a production calculation. Choose a control that exercises the actual claimed boundary. A checker rejecting an obviously false standalone fixture says little about whether it detects a defect in the production path.

Not every low-risk edit needs a new mutation campaign. Preserve useful existing negative controls and add the smallest discriminating control for a concrete assurance gap. Keep controls isolated, and do not merge an intentionally broken production implementation.

## Retain an evidence record

Use the existing PR and linked artifacts. For each material claim retain enough to answer:

- **Identity:** source revision, relevant integration base or parents, artifact or binary identity where it matters.
- **Conditions:** environment, dependencies, configuration, workload, inputs and randomness or fault schedule as applicable.
- **Method:** actual command or reproducible procedure, observation boundary and independent expectation.
- **Result:** observed output and status, including failed attempts and meaningful counterexamples.
- **Limits:** omitted cases, unsupported profiles, unavailable evidence and assumptions.
- **Assessment:** who reviewed which claim, examined revision, findings and disposition.

Link authoritative run records instead of duplicating full logs. Preserve a stable minimal record if hosted artifacts will expire and the claim requires longer-lived evidence. Redact secrets and sensitive data; disclose when access restrictions prevent an independent reviewer from inspecting a result.

Record evidence states accurately, using the project's existing vocabulary
where it distinguishes these cases. `Passed` means the named check actually ran
successfully. `Failed` means execution returned a failure; distinguish a product
assertion from an infrastructure problem. `Skipped` means a runner omitted a
check or case; `pending` means a known check awaits completion; `not run` means
it was not attempted. `Not applicable` needs a scope or policy reason.
`Missing`, `canceled`, `stale` and `inconclusive` are distinct limits. No
nonpassing result satisfies a required check. Retain exact commands or
procedures, observed counts and exits when available, including earlier
failures. Do not invent a command, failure cause or a zero count when evidence
is unavailable. Diagnose failures and retry only when the cause and policy
justify it.

## Review and integrate the actual change

Give the reviewer access to the minimum evidence handoff, in the existing issue or PR:

- Governing acceptance contract, applicable constraints, review scope and budget.
- Exact candidate head and integration base (or equivalent artifact identities), actual diff and affected behavioral paths.
- Known risks and unresolved questions, including limitations and relevant failure cases.
- Executed checks, actual results and evidence locations, with missing, failed or stale evidence distinguished.
- The contract, reference or independent examples from which expected behavior can be derived; identify where the current oracle may share candidate assumptions.

Link existing records rather than create a form or copy logs. The reviewer derives expectations from the governing contract and raw evidence before relying on the author's explanation or preferred solution, where practical. A handoff is not a verdict: independently inspect the actual path, evidence and gaps, and identify the checks actually executed. If required inputs cannot be recovered, report the missing evidence and do not clear the affected claim.

Review depth follows risk. Distinguish discretionary feedback during an agent's
work from required independent assurance at meaningful engineering boundaries.
Let the owner choose the internal feedback cadence; repeated self-confirmation
or review of every intermediate action is not additional evidence by itself.
Retain earlier review when a dependency, irreversible action, applicable policy
or material risk requires it. A final review cannot repair a missed required
precondition. When evaluating a simpler review cadence, keep required evidence,
independence and approval boundaries fixed.

A small correction may need a focused diff and regression review. Shared invariants, durable formats, permissions, critical dependencies and verification policy need broader scrutiny of their affected boundaries. Do not manufacture independence by relabeling the implementation agent's own conclusions.

At integration, reconcile the current head and base with reviewed and tested content. Concurrent changes can introduce an interaction absent from either branch's test run. Revalidate the changed interaction and obtain required current evidence. Reuse unaffected evidence when its identity and scope remain valid; indiscriminately rerunning every campaign is not the objective.

Inspect the resulting integrated revision and relevant checks. Contain regressions using the existing project policy, allowing unrelated work to continue where isolation is established. Keep integration, capability acceptance and release decisions distinct. A capability is supported only within its declared, authorized envelope.

## Measure assurance without encouraging theater

Track recurring defect classes, time to actionable failure, review delay, escaped failures and missing evidence for advertised claims. Test counts and review-comment counts are activity measures. Their increase does not demonstrate increased confidence.

When evaluating AASE, hold acceptance and assurance comparable across baseline and candidate. A cheaper process that silently omits recovery cases has changed the question. The [research protocol](../research/README.md) governs how AASE proposes to evaluate its own recommendations. The [source register](../references/README.md) distinguishes source prescriptions and reports from locally observed results.
