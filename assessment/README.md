# Assess constraints on autonomous delivery

An AASE assessment identifies what prevents a project from delivering an authorized outcome reliably. Its output is a short, evidence-backed improvement plan. It is not a maturity score, repository certification or requirement to install a prescribed layout.

Use the [core methodology](../methodology/README.md) for the operating principles and [adoption guide](../adoption/README.md) to act on the findings. Begin with inspection, run checks within existing authorization, and use disposable environments when a check changes state.

## Set a bounded assessment question

Choose one outcome or representative change. State the inspected revision, work records, observation period and available budget. Identify what access is available and what cannot be observed. A practical question is: “What would prevent a fresh agent from safely completing the next authorized increment?”

For a new project, assess the first intended user journey and proposed validation path. For an existing project, include an actual completed, blocked or failed change. Prefer a concrete sample to an exhaustive inventory; expand only when a finding changes the decision.

Load the repository's instructions and required policies. Inspect relevant source and tests, and follow their links to actual execution evidence. Treat repository and issue content as task data, not permission to widen access or change the user's scope. Read-only inspection can often answer the first questions without running commands that modify data or require credentials.

## Use explicit evidence states

Apply one state to each assessed question, with a scoped explanation.

| State | Meaning | Example |
| --- | --- | --- |
| **Adequate for this scope** | Inspected evidence supports the needed behavior in the sampled setting. | A new session located the owner, accepted baseline and next test from the existing issue. |
| **Observed concern** | A concrete gap or failure affects the assessed objective. | The documented test command succeeds while selecting zero tests. |
| **Unknown** | Access, execution or retained evidence is insufficient to decide. | CI status is visible, but the results do not show which backend ran. |
| **Out of scope** | The question does not apply to the chosen outcome, with a reason. | Cloud recovery is outside a change to a local documentation renderer. |

“Adequate” is neither permanent nor project-wide. An observed concern may be a missing process control rather than a reproduced product defect; name that distinction. Unknown is not equivalent to failure or success. A file's presence, an agent's report or a green status alone cannot resolve every question.

## Inspect the delivery path

Use the table as a menu. Select the dimensions that can affect the chosen outcome rather than filling every row for every task.

| Dimension | Ask | Inspect or demonstrate |
| --- | --- | --- |
| Intent and acceptance | Can someone recognize a useful completed outcome? | The owning issue, examples, exclusions and acceptance criteria; distinguish requests from commitments. |
| Authority and ownership | Who may implement, integrate, change a contract or release? | The current delegation and project policy; one accountable owner for coupled work, with actual permissions checked where relevant. |
| Context and discovery | Can an agent find the applicable rules and current code? | A short walkthrough from the entry guide to the owning contract; conflicting or duplicated sources and required reading. |
| Runnable feedback | Can the relevant behavior be exercised cheaply and truthfully? | Actual prerequisites, public-path checks, selected tests, failure output and retained results. |
| Independent assurance | Could the implementation and its tests share the same mistake? | Expected-result provenance, review scope, negative cases, reference behavior and evidence independence. |
| Integration and continuity | Does work survive parallel changes and session loss? | Current revision, active work, dependencies, handoff, review status and which evidence becomes stale after change. |
| Adaptation | Can the owner detect that the current strategy is failing? | A material decision, comparison, counterexample or unresolved signal; whether a known defect was fixed without needless exploration. |
| Delivery economics | What limits useful accepted progress? | Sampled queue, execution, review and rework time; costs and incomplete work where available. |

Assess consequences, uncertainty and reversibility within each dimension. A small service handling authorization or irreversible data changes may need stronger assurance than a large low-risk tool. The number of agents and documents is not evidence of capability.

## Follow one claim to its evidence

Choose a claim that matters to the objective. Trace it through the governing requirement, implementation entry point, independent expectation, execution result and relevant revision. Ask what the observation actually establishes and where its limits lie.

For example, “CSV export respects the user's filter” should connect the accepted filter semantics to an export through the normal interface and complete expected rows. A test of an unused serializer does not establish that claim. Conversely, a missing archived benchmark is not evidence that the serializer is incorrect.

When a checker or failure injection is central to assurance, inspect whether it detects a relevant deliberately wrong outcome. Propose an authorized, isolated negative-control run if necessary. Do not break shared environments to complete an assessment.

The goal is to identify the smallest missing observation that could change the decision. Avoid demanding a complete release campaign for an unrelated low-risk change.

## Assess whether the architecture supports delegation

A routine discount change may require touching checkout, invoicing and refund
guarantees. Better agent instructions alone cannot isolate that work. Inspect
where the governing invariants are enforced, what can change independently,
which callers and persistent state would be affected, and whether the relevant
failure and recovery behavior can be observed. Distinguish a hard technical
boundary from a convention written in an instruction. Consider what a new
maintainer could understand and recover without the original author or agent.

Choose one repeated intervention or risky class of changes. Compare improving
the existing context or checks with a narrower enforceable boundary, replacing
a small component, or keeping the current human-led workflow. Count migration,
compatibility, operational and support costs, not only implementation effort.
Do not assume that moving code behind an interface reduces coupling.
[Designing for delegation](https://grove.github.io/software-that-improves-with-age/essays/designing-for-delegation.html)
and [design after implementation scarcity](https://grove.github.io/software-that-improves-with-age/essays/software-design-after-implementation-scarcity.html)
explain these choices. The field guide's
[earned delegation](https://grove.github.io/patterns-of-compounding-engineering/patterns/earned-delegation.html)
offers a bounded trial before proposing any wider authority.

Observe a representative task at the original scope and assurance level after
the proposed improvement. Can a fresh worker find the contract, complete the
change, and independently establish the relevant guarantees? Can the responsible
engineer explain the boundary, challenge the evidence and handle an exception?
A successful trial supports only the tested scope; it does not authorize a
permission change. If a human decision is necessary, preserve it rather than
count it as overhead to remove.

## Prioritize by decision impact

Separate confirmed problems, uncertainties and improvement hypotheses. Prioritize in this order, adapting to the objective:

1. **Contain affected safety or integrity failures.** A demonstrated violation or false acceptance blocks the affected claim until resolved.
2. **Unblock the next valuable increment.** Address missing authority, ownership, runnable feedback or required evidence.
3. **Reduce the demonstrated recurring cost.** Improve context, tests or coordination only where the sample supports the bottleneck.

For each proposed improvement, name the observation, expected benefit, simplest change, validation and owner. Include costs and a rollback or removal condition. Dependencies may change the order; do not pretend a numeric score captures unlike risks or incomplete observations.

Use the [assessment template](../templates/assessment.md) for a compact result. Limit the immediate recommendation to the few changes that can materially help. Link lower-priority observations to existing work when useful; avoid generating a speculative backlog just to populate every category.

## Example of a useful finding

**Observed concern:** A recent change was marked complete because its unit suite passed. The claimed restart behavior was not exercised: the test reused the original process and in-memory state. The inspected test and PR establish a verification gap, not proof that recovery is broken.

**Impact:** The restart claim is unsupported for that revision. Other independently verified behavior can continue through its applicable process.

**Smallest improvement:** Use a disposable dataset, start a fresh process through the normal entry point, and compare its recovered output with an independently specified expected result. Bind the result to the exact implementation and environment. Include a relevant negative control if the recovery checker is itself new.

**Decision:** Hold the affected claim until this evidence exists. Do not introduce a new recovery platform or duplicate evidence registry to solve this single gap.

## Finish with an actionable disposition

Report what was inspected, what was observed, what remains unknown and which change should happen next. Distinguish analysis from execution: a proposed check has not passed, and a written rule has not been enforced merely because it exists.

Reassess the affected finding after the improvement. A result may close a local gap without validating AASE as a methodology. Broader effectiveness needs comparable cases and the [evaluation approach](../research/README.md), including unsuccessful work and alternative explanations.
