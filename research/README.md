# Evaluate whether a practice helps

AASE is a proposal with executable examples, not an established productivity
result. This protocol helps a project decide whether one practice is worth its
cost in that project's conditions. The [validation record](validation.md) reports
what has actually been checked in this repository; the [roadmap](roadmap.md)
identifies the evidence still needed.

## Choose a decision, then a comparison

Start from an observed problem: repeated technical steering, stale handoffs,
escaped defects, slow review, or an expensive verification path. Distinguish the
observation from its proposed cause. A pause might reflect missing authority,
missing context, a runtime limit, or a legitimate product decision. Those require
different remedies.

Change one practice when practical. Compare the existing process with the smallest
candidate that might improve it. Keep both conditions' acceptance and required
assurance equivalent. A candidate that finishes faster by dropping a requirement
does not demonstrate more efficient delivery of that requirement.

Use the optional [experiment record](../templates/experiment.md) or an existing
issue. Before a run, record:

1. The observed problem, proposed explanation and decision to make.
2. The baseline and candidate, with exact code, instruction and configuration identities.
3. Comparable tasks and their acceptance, known difficulty and consequential failure cases.
4. Assignment, run order, planned repetitions, finite effort budget and stopping rules.
5. Measurements, unacceptable regressions, a useful improvement threshold and an inconclusive outcome.
6. The evaluator, evidence to retain, and a further case not used to tune the candidate.

Choose thresholds for the project. A useful pilot could ask whether a recoverable
objective reduces avoidable technical steering without increasing defects or
total effort. That is a testable hypothesis, not a claimed result. Avoid selecting
the threshold after seeing which measurement improved. Preserve dated amendments
and report post hoc analysis as such.

## Design a fair local pilot

**Work from the same starting state.** Record the base commit, dependencies,
environment, tools, permissions, model identifier where exposed, instruction and
skill versions, and relevant resource limits. Unknown provider details stay
unknown. Reset task state between trials without reusing a prior solution.

**Use comparable tasks.** Paired tasks or repeated runs from the same snapshot can
help, but repeating a task with a person or agent that remembers the solution
introduces carryover. Use fresh contexts where appropriate and randomize or
counterbalance condition order. Describe matching judgments and unavoidable
differences. A before/after case study is useful but supports a weaker causal claim.

**Keep evaluation separate from implementation.** Derive expected behavior from
the accepted contract, a suitable independent reference, or a reviewer who did
not author the solution. Where practical, assess outputs without knowing their
assigned process. A fresh conversation can reduce context leakage; it does not
remove shared model assumptions. Record what independence actually means.

**Include difficult cases.** Ordinary work alone can miss the condition a practice
was intended to address. Include relevant interruption, failure, concurrency,
resource and integration cases. Use narrowly targeted negative controls to check
whether important assertions can detect known wrong behavior. A killed mutant
supports that assertion, not complete correctness.

**Keep a further case for evaluation.** Do not tune the candidate on every available
case and call all of them independent tests. Record any evaluator advice given
during development. Report a held-out case as exposed once its answer has informed
the candidate. Budget for unsuccessful and inconclusive attempts as well as wins.

**Evaluate the usable result.** Inspect the actual artifact and required integration
path. A passing component test, plausible plan, generated file or merged PR is not
automatically an accepted outcome. Conversely, a bounded investigation can succeed
by rejecting an approach when its declared objective was to resolve that question.

## Measure without hiding trade-offs

Keep measures separate. Report per-run values and spread where the sample allows;
do not compress dollars, defects and elapsed time into a universal maturity score.

| Measure | Record | Interpretation limit |
| --- | --- | --- |
| Accepted outcome | Acceptance result and scope; incomplete or abandoned work | Test count and code volume are not substitutes |
| Elapsed delivery time | Consistent start/end boundaries; waits included | Also separate queue and execution time where available |
| Human effort | Active minutes and purpose of intervention | Product decisions are not automatically avoidable overhead |
| Agent and infrastructure cost | Available billed cost or usage, including review and failed runs | Token counts across models are not interchangeable cost |
| Rework | Corrections, reopened work and causes, with a stable definition | More review findings can reflect better detection |
| Defects and evidence gaps | Severity, affected acceptance and observation window | No observed defect is not proof of no defects |
| Recovery | Time and assistance needed to reconcile state and continue | A clean restart is easier than ambiguous in-flight work |
| Maintenance burden | Additional artifacts, tools and ownership work | Initial setup cost and ongoing cost belong in the comparison |

Classify interventions by purpose: product clarification, permission boundary,
technical steering, infrastructure repair, or mechanical session resumption.
Record combinations when necessary. Do not label a runtime restart a reasoning
failure, or hide repeated technical rescue as ordinary supervision.

Missing measurements are **unknown**, not zero. Retain canceled, failed,
budget-exhausted and abandoned runs in the denominator, with their dispositions.
Explain exclusions and when they were decided. A broad claim based only on the
successful cases is misleading even when those cases are reproducible.

## Make a bounded decision

Compare the candidate with the baseline on the measures that motivated the change,
while checking required assurance and unacceptable harm. Consider alternative
explanations: task selection, model change, evaluator coaching, environment
improvement, prior learning, or shifted work to another person.

Choose one disposition:

- **Retain:** benefit and cost justify this practice within the observed scope.
- **Narrow:** it helps a particular task class or risk level; state the boundary.
- **Reject:** it does not solve the problem well enough, or introduces unacceptable cost or harm.
- **Inconclusive:** the observations cannot distinguish the options; keep the justified baseline or fund a bounded next test.

Do not invent statistical certainty for a small convenience sample. A descriptive
case report can still teach something when it names the conditions, failures and
alternative explanations. Broader effectiveness claims need repeated independent
observations and a design adequate for the claim.

## Publish an inspectable case report

Give readers the objective and contract, baseline and candidate identities, exact
procedure, all run dispositions, observed measurements, findings, decision and
claim limits. Link reproducible scripts and sanitized evidence. Do not publish
credentials, private transcripts or proprietary data to make a report appear
complete. State when privacy prevents independent reproduction.

Compare the next applicable case with the original finding. If a practice stops
helping, remove or revise it through its existing owner. AASE's own templates,
skills and rules are candidates for this same evaluation.
