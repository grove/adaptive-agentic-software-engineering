# Adaptation and learning

This guide explains the adaptation and learning loops in the [core](README.md#delivery-adaptation-and-learning). Adaptation changes the route to an authorized outcome. Learning changes a working practice after examining its effects. Both preserve the current authority, constraints and acceptance until those are changed through their owners.

## Recognize a material signal

An observation can challenge the current strategy without proving that a redesign is needed.

| Signal | Question worth investigating |
| --- | --- |
| Every required combination adds a special case | Is a shared representation or composition rule missing? |
| Locally passing components fail together | Which interface assumption or integration boundary is wrong? |
| Work grows with unrelated data | Does the algorithm meet the declared workload and resource contract? |
| Repeated rewrites or conflicting changes | Are ownership, decomposition or dependency readiness wrong? |
| Review or CI queues grow while output increases | Should capacity move from implementation to completion and assurance? |
| A worker repeatedly stops despite ready authorized work | Is continuation state missing, or is execution limited by the client? |
| The same failure survives new instructions | Is the instruction actionable, discoverable and supported by tools? |
| A model, client or tool upgrade changes the cost or capability of a practice | Does the practice still solve a current problem, or does it duplicate a native capability? |

First distinguish a known correction from an unresolved structural question. Fix and verify a known defect directly. An incident may require immediate containment before investigation. Repeatedly convening an architecture review for ordinary fixes adds delay without resolving uncertainty.

A passing build is not evidence that a planned component is worth creating.
Check for existing capabilities and unnecessary work even when the tests pass.
But do not turn every routine task into a search for alternatives. A quick
correction from a knowledgeable colleague may cost less than independent agent
investigations; longer autonomous work and repeated structural misses may
justify the latter. Similar-looking components can serve different lifecycles,
failure domains or operational needs. Preserving separation is a legitimate
result. Some constraints are tacit: keep autonomous changes reversible and
within known boundaries, and seek the responsible decision owner when a
consequential trade-off cannot be established by evidence.

## Investigate without committing to a redesign

Pin the observed baseline, affected contract and remaining outcome. Separate facts from explanations. Give a fresh investigator enough raw evidence to derive an explanation before supplying the author's favored solution when practical. Ask for source locations, counterexamples, assumptions and a bounded comparison.

Consider three options: preserve the current mechanism, improve or consolidate it, and introduce a narrower alternative. Include the cost of migration, independent verification, reversibility and future maintenance. Reuse proven work where compatible. A prettier abstraction or successful isolated prototype does not establish a better route to the whole outcome.

Make the decision explicit before experimenting:

| Decision element | Example |
| --- | --- |
| Question | Can the existing parser composition express the next two required formats without duplicate validation? |
| Baseline | Current integrated parser, exact revision and known supported formats. |
| Comparison | Existing extension versus one shared validation step, under the same behavior contract. |
| Independent result | Contract-derived accepted and rejected examples, including a further case chosen by a reviewer. |
| Budget | A finite time or compute allowance that includes implementation and evaluation. |
| Decision criteria | Retain the change only if required cases compose and error behavior remains correct; otherwise keep the baseline. |
| Stop condition | Budget reached, required evidence unavailable, or the proposed mechanism introduces an unresolved contract conflict. |

These are illustrative decisions, not universal thresholds. Use a few lines in the owning issue when that is enough. Do not create a parallel governance register.

## Run a discriminating experiment

Choose the smallest runnable experiment that could show the proposal is wrong. Match relevant guarantees and conditions. Preserve independent expectations and applicable adverse cases. Where the claim is generalization, evaluate a required composition that did not shape the initial solution. Where the claim is speed, account for preparation, integration and verification costs as well as the timed operation.

An experiment may yield retain, revise, reject or inconclusive. Inconclusive is a useful boundary on knowledge. It is not permission to continue indefinitely or to present a speculative improvement as accepted. At budget exhaustion, stop the discretionary investigation, retain the safe baseline where possible, and record the next discriminating observation needed. Required acceptance obligations remain binding.

Obtain independent review appropriate to the decision before integration. Updating a skill, checker or policy uses the same change discipline as product code. A proposal cannot authorize itself by modifying the rule that would have rejected it.

## Continue toward the outcome

After the decision, reconcile changed dependencies, assignments and acceptance obligations. Retire failed scratch work, superseded plans and competing mechanisms when safe. Link reusable assets instead of assuming a closed experiment was wasted. Choose the next ready action that advances or de-risks the authorized outcome.

If the outcome remains achievable under existing authority, continue. If it requires a new public commitment, a missing prerequisite, unavailable independent evidence or resources beyond the authorized budget, record the specific blocker and decision required. Keep unrelated authorized work moving. Do not reduce a delivery requirement merely to close the outcome.

### When the outcome itself needs reconsideration

A technical finding may challenge the product hypothesis or another discipline's
binding decision rather than the current implementation strategy. For example,
an existing mechanism might satisfy the user's need without the proposed
feature, or measurement limitations might make the intended product experiment
uninterpretable. Preserve the authorized commitments while presenting the
finding, evidence, alternatives, consequences and the decision needed to the
responsible owner. Ask for reconsideration only where it matters; do not make
ordinary local choices depend on product approval.

If the owner revises or retires the outcome, reconcile affected scope,
acceptance, budgets, assignments and evidence with that authorization. An
authorized decision not to build can be a valuable discovery result without
being an implementation success. Preserve rejected alternatives and remaining
uncertainty. Do not assume that the engineering owner acquires authority over
product hypotheses, operational exposure or business commitments through
technical competence alone.

The local adaptation loop can continue within its mandate while the
cross-disciplinary decision is pending. If the limiting capacity is elsewhere,
reduce or sequence dependent work rather than increase the queue; consider
independent authorized work. [Adaptive Value Creation](https://github.com/grove/adaptive-value-creation)
studies these interactions without imposing one common process on each discipline.

## Learn from the engineering process

Retain material decision traces in existing records:

1. **Signal:** what was observed, when, by whom, at which revision, and which explanation was still uncertain.
2. **Comparison:** baseline, alternatives, independent expectation, budget and decision criteria recorded before the experiment.
3. **Disposition:** actual evidence, retained or rejected approach, remaining gaps and next action.
4. **Outcome and cost:** later integrated behavior, total available effort, waiting and rework, including failed attempts.
5. **Learning:** a transferable lesson or a hypothesis requiring another case; no change is a valid conclusion.

Record recovered history as retrospective. Do not present a later explanation as a prediction made before the result. Keep private reasoning and transcripts out of public records; reproducible actions, inputs, findings and decisions are the useful evidence.

Sample ordinary work as well as striking successes. Distinguish technical steering, mechanical restarts, product decisions and permission boundaries. A tool's execution limit is different from an agent deciding to stop, although both can consume human time. Missing intervention data is unknown rather than zero.

For a proposed process improvement, hold outcome scope, risk and acceptance comparable. Use fresh contexts for behavioral evaluations, with a normal task request that does not coach the expected detection or solution. Include a routine case where adaptation is unnecessary and failure cases where evidence or budget is unavailable. Evaluate a distinct case before claiming broad applicability. See the [research protocol](../research/README.md).

### Direct learning at a constraint

Before improving a practice, follow the work from the need to the accepted
outcome. Identify the current constraint, which may be context, discovery,
review, integration, access or a scarce decision rather than implementation.
If implementation is already waiting on assurance, producing more candidates
may only increase the queue. Compare improving the current activity with
removing a recurring dependency through an explicit contract, a reliable check,
a simpler boundary or a standing decision grant. Do not remove an interaction
that protects a real commitment or required independent assurance. Account for
work shifted elsewhere, upkeep and the valuable work displaced by the investment.

Learning can be subtractive. When a model or tool improves, replay a small
representative task with a discretionary rule or procedure removed. Include
cases that formerly needed it and ordinary cases it may have slowed down.
If the required outcome and assurance are preserved and the burden falls,
propose retiring the rule through its owner. Do not disable a governing check
or change the evaluation standard to justify the experiment.

A material model, client or tool change is an opportunity to reassess existing
scaffolding, not a requirement to audit every task or a reason to remove rules
on reputation alone. Distinguish governing commitments from discretionary
procedures and compensations for earlier model limitations. Inspect the actual
loaded instructions, tool interfaces and delegation behavior; the repository's
intended configuration may not match the runtime. Look for repeated checks,
scripted reasoning, fixed sequences, overlapping tools, required delegation
without an independent-assurance need, and artificial effort cues. Prefer a
simpler native or general-purpose mechanism when it serves the same need within
the existing permission and isolation boundaries. Keep narrow tools that enforce
a real boundary or demonstrably improve outcomes.

Compare removal, replacement and retention against the same acceptance and
assurance on representative work, including the original failure mode and a
further case not used to tune the alternative. Account for any work displaced
to a reviewer or another tool. Record the affected model/client configuration,
reason for retaining or retiring the practice, and how to restore it if needed.
Make retained guidance conditional where appropriate, explaining its purpose
and applicability. Use the [harness ablation pilot](../research/harness-ablation-pilot.md)
when a cross-model comparison is worth the cost.

For unattended work, an existing issue, log or scoped reporting tool can expose
missing context, misleading resource signals, broken tools or unnecessary
instructions to the learning loop. Preserve observations and their limits;
reports are evidence for investigation, not permission to change the harness.
Do not introduce a separate reporting system without a demonstrated need.

### Look beyond recurring savings

A retained test, decision or tool is an asset; a capability is something an
authorized worker can reliably do with such assets under stated constraints.
An asset can earn recurring returns without making other capabilities easier
to develop. For a material learning investment, ask what different capability
could inherit it, what would need adapting, and what previously impractical
work might then be feasible. A second useful capability may be cheaper to
develop without repaying the initial investment. Distinguish that observation
from net payoff or sustained compounding. See
[evaluating capability inheritance](../research/README.md#evaluate-capability-inheritance).
A routine fix need not create a new capability or a separate learning record.

The desired improvement is observable: better decisions, less avoidable rework, lower total cost or stronger assurance for useful outcomes. More autonomous activity, longer plans and more agents are not outcomes in themselves. The [source synthesis](../references/README.md) identifies the practices that informed this proposal; their inclusion is a hypothesis about transferability, not proof that they compose into an effective method.
