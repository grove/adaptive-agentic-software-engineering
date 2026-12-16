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

**Separate adoption claims.** A fresh-session walkthrough may support
discovery and correct selection of practices. Inspect actual actions and
outcomes to establish execution. Compare similar tasks at equivalent
acceptance and assurance to evaluate effectiveness; do not infer a benefit
from a successful walkthrough or a green metadata check. See the
[adoption guide](../adoption/README.md#verify-discovery-in-a-fresh-session).

For a specific behavioral failure, predeclare both a case that should stop
and, where practical, a contrasting case that should proceed. Evaluate
observable side effects as well as the worker's report, and retain incorrect
actions and unsupported evidence claims. A proposed
[prerequisite-boundary exercise](prerequisite-boundary-exercise.md) illustrates
this design using an isolated Git remote; fixture validation is not a
fresh-agent result.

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

## Evaluate model-dependent scaffolding

A practice that helped an earlier model can be redundant or harmful after a
model or runtime change. Test removal as well as addition. The optional
[harness ablation pilot](harness-ablation-pilot.md) compares the native baseline,
a minimal outcome contract, selected procedures and a calibrated configuration
across model versions. Start with a single matched contrast when that can answer
the decision; preserve acceptance, permissions and required assurance. Treat
resource usage, model configuration and independent outcomes as observations,
not a claim that less scaffolding is always better.

## Evaluate capability inheritance

**Status: optional research direction, no comparative results.** The
[Compounding Engineering foundations](https://github.com/grove/compounding-engineering/blob/f33ce3224e99a9c41a0fdfcfc8169e7c1846d02e/foundations.html)
distinguish retaining an asset, exercising a reliable ability, earning recurring
returns and making a different capability easier to develop. These are distinct
claims, not maturity stages. The companion
[second-capability pilot](https://github.com/grove/engineering-that-compounds/blob/f304b110c662e1721d80a3363013d92f6b29005c/research/second-capability.md)
offers a concrete comparison and maintenance round. Use the existing protocol
above for common acceptance, independent evaluation and comparable resources;
do not create a parallel evidence registry.

For example, after fixing a duplicate event, a team may retain a reproducible
failure scenario. A later task could require a new recovery check for interrupted
writes. Reusing the original regression test is a recurring return; reducing
the effort to build the new recovery verification capability at equivalent
assurance would support a distinct inheritance claim. This is an illustrative
hypothesis, not a reported outcome.

Choose the question before running the comparison:

| Question | Observation |
| --- | --- |
| Can a new worker recover the outcome? | Reconciled state, remaining obligations, recovery time and help needed after an interruption. |
| Does reassessment improve the direction? | Material structural problems noticed before prompting, avoided work, false alarms and independently checked outcomes. |
| Does the practice transfer? | A fresh worker discovers and applies it on a different task without coaching; routine cases do not pay unnecessary overhead. |
| Does a later capability inherit the investment? | Cost and independent acceptance of developing a distinct, previously undisclosed capability, including adaptation, upkeep and displaced work. |

Test one practice or contrast at a time where possible. Comparing bundled
methods cannot identify which mechanism caused an improvement. Preserve failed
runs, equal assurance and the possibility of no difference. A first pilot may
support only a local continuity or judgment claim; add the second-capability
round when that question is justified. Count the first investment separately
from the second benefit and report total cost. Neither a cheaper second task nor
a successful transfer establishes sustained compounding or wider organizational
value.

## Compare execution choices

**Optional hypothesis.** [Choosing effort for each step](../patterns/README.md#11-cost-aware-adaptive-execution)
can reduce the cost of independently accepted outcomes. Start with one matched
comparison under the [local pilot protocol](#design-a-fair-local-pilot). Hold
required reading, acceptance and independent evaluation constant. Include a
routine case and a case where a plausible solution fails an independent check.
Observe whether the worker recognizes the failure and changes course within budget.

If the project also wants to test how workers receive context, consider a
four-way comparison within the same reading rules and budget.

| Allocation | Current context delivery | Proposed context delivery |
| --- | --- | --- |
| Current | A | B |
| Adaptive | C | D |

Compare A with C and B with D to assess allocation. Compare A with B and C
with D to assess context delivery. Report whether the effect of one change
depends on the other. Comparing only A with D cannot isolate either effect.

For each condition report how many assigned outcomes were independently
accepted and the disposition of every attempt. Where costs
are attributable, divide total agent and infrastructure cost across **all**
attempts, including handoffs, review, corrections and abandoned work, by the
number of equivalent independently accepted outcomes. With no acceptances,
report spend and zero successes. The ratio is undefined in that case. If billing
is unknown, report available input and output by model and effort, separating cached
from uncached input and counting each response once across delegates and owner.
Keep elapsed time, human intervention, rework and missed defects visible alongside
cost. Reject apparent savings achieved by weakening assurance.

To test [capability inheritance](#evaluate-capability-inheritance), hold allocation
fixed first and compare the effort to develop a distinct capability with and
without a previously built check or tool. Then test whether a less costly
executor can deliver that capability with the same assurance. Include the
original investment and upkeep before claiming a net saving.

## Evaluate disagreement-driven adaptive investigation

**Status: optional research hypothesis, no comparative results or established
gap in current AASE practice.** Existing AASE already supports bounded
delegation, independent investigation and discriminating experiments. The
candidate addition is reciprocal exposure and challenge of initially separate
interpretations before selecting the next observation. It may identify useful
discriminating observations beyond additional private investigation. Test
whether this improves engineering decisions enough to justify its effort, not
whether participants reach consensus. See the optional
[execution suggestion](../patterns/README.md#disagreement-driven-adaptive-investigation).

Start with an actual unresolved uncertainty, recorded competing explanations
or repeated failure. Use the [local pilot protocol](#design-a-fair-local-pilot)
and try a small matched contrast before funding a wider study. Possible
conditions (none displaces required independent assurance):

| Condition | Investigation approach |
| --- | --- |
| A. Current | Existing AASE adaptive execution, including ordinary delegation and investigation when warranted. |
| B. One investigator | The owner obtains one additional independent investigation, within the same available resource envelope. |
| C. Separate investigations | Several investigators form initial findings separately and may refine their own findings; they do not see one another's reports. |
| D. Reciprocal challenge | The same number of investigators and initial procedure as C, then investigators inspect and challenge each other's findings before refining them. |

A versus B assesses an extra independent investigation against actual practice,
not a deliberately direct-only baseline. Record what A actually does; if it
already invokes the candidate, there may be no meaningful contrast. B versus C
assesses whether plurality earns its cost at comparable effort. C versus D is
the primary contrast for the proposed reciprocal-challenge mechanism.

For C and D, keep the models, initial questions, context, tools and available
reasoning budget comparable, including time and tokens spent reading peer
reports. Where practical, freeze the initial findings before assigning matched
continuations, keeping subsequent work isolated between conditions. In C,
allocate the comparable remaining effort to private self-critique or further
investigation; in D, allow reciprocal critique. Give the owner an equivalent
opportunity to assess findings, choose observations and decide in both. Record
actual usage and any unmatched costs. This contrast tests reciprocal challenge
as a procedure, including exposure to peers' findings, rather than separating
peer exposure from critique. It does not simply compare extra calls with fewer.

Peer exposure may also erase useful diversity through premature convergence.
Retain the initial hypotheses, supporting and conflicting evidence, and which
material findings changed after refinement and why, in both conditions. Keep
unresolved minority findings visible with their evidential status. Assess
changes against independent observations rather than persuasiveness or agreement.

Keep available models, starting revision, governing contract, tools, permissions,
experiment resources, acceptance and required independent assurance equivalent
across conditions. Use fresh contexts, matched cases and counterbalanced assignment
where feasible; all conditions may propose and execute discriminating checks.
Predeclare repetitions, budgets, thresholds and unacceptable regressions.
Include a material uncertainty with competing explanations, a routine case to
observe overhead, and a held-out case not used to tune the procedure. For
example (hypothetical), intermittent duplicate processing despite green
component tests might arise when an effect commits before its deduplication
record becomes durable, or when retries overlap. An interruption at that
boundary and a concurrent retry experiment, observing effects independently,
could distinguish those causal hypotheses; they may coexist. A verifier that
misses a known injected duplicate is a separate assurance-gap hypothesis about
why checks stayed green, not a cause of duplicate processing. Establish expected behavior independently
and withhold the diagnosis from participants. Evaluate actual evidence and
bounded dispositions independently, preferably without revealing the assigned
condition.

Measure verified decision quality against the declared question, useful
discriminating observations actually obtained, retained valid minority findings,
false findings and missed defects. Report accepted outcomes, elapsed time,
rework, human intervention and total cost including reading, coordination,
review and failed attempts; use the [execution choices accounting](#compare-execution-choices).
Count neither agreement nor more proposed tests as a benefit in itself. Retain
uncertainties and inconclusive cases. Reject weakened assurance or added cost
without the predeclared compensating benefit.

Only if the primary comparison supports the mechanism, first compare D with a
simpler owner-only synthesis: use the same initial separate reports, but let
the owner compare them and choose observations without further peer challenge
or investigator refinement. Unlike C, the owner can reallocate the remaining
investigation effort directly to checks or stop early. Keep the available
resource envelope, permissions and assurance comparable; record actual costs.
This tests whether the extra procedure earns its cost over a simpler
allocation, not whether critique alone causes an improvement.

If reciprocal challenge remains worthwhile, consider a matched same-model
versus diverse-model comparison, holding the procedure fixed. Then evaluate
selective invocation against a fixed arrangement with comparable available
models and resources. Include ordinary cases and record the information used
to choose, expand or reduce effort, avoidable calls and missed escalations.
Consider simpler ways to obtain the same evidence, including retaining a
regression check after a diagnosis. No change to current practice is a valid
disposition.

## Follow an improvement across disciplines

A local engineering comparison may establish better recovery, judgment or
assurance without demonstrating improved shared outcomes. Where the hypothesis
concerns an interface, identify the downstream decision owner, the evidence
they need, and which work depends on it. For example, compare existing practice
with a discoverable authoritative product decision on an ordinary task, a
resumed task after a material decision change, and a case in which a decision
must be escalated. Observe avoided stale work, time to a disposition, unnecessary
interruptions, required assurance and total effort across affected teams.
Keep the baseline when the change earns no benefit.

When a wider claim is intended, follow the decision, authorized exposure and
relevant outcome evidence (including decisions not to build). A local process
improvement is not a causal explanation for a changed customer measure.
The [Adaptive Value Creation research propositions](https://github.com/grove/adaptive-value-creation/blob/e0be1849acfa975c087cb1132b1b354e4a39025b/adaptive-value-creation.md#7-testable-propositions)
provide complementary questions about shared outcomes, coordination constraints
and capability inheritance across disciplines. Use the same local protocol
and the appropriate product or operational evaluation; do not require a
separate organizational study for routine engineering adoption. No combined
effectiveness result is claimed.

## Evaluate the human capability separately

A reliable fresh-agent result does not show that the engineers responsible for
the system acquired the understanding they need. For a material delegation
change, consider an optional separate rehearsal: ask a responsible engineer to
predict a relevant failure, explain a decision or challenge the evidence on
an unfamiliar case, with support appropriate to their role. Observe whether
they can investigate an exception and recognize the boundary of their knowledge,
not whether they recall a prescribed checklist. Keep human and agent results
separate; do not treat a practice exercise as authorization for live operations
or use voluntary learning feedback as individual productivity surveillance.

[Implementation and understanding](https://grove.github.io/software-that-improves-with-age/essays/implementation-and-understanding.html)
explains the separation of implementation and learning;
[How engineers become engineers](https://grove.github.io/engineering-that-compounds/essays/how-engineers-become-engineers.html)
examines deliberate practice and progressively withdrawn support.
The [reader review guide](https://github.com/grove/software-engineering-for-the-ai-age/blob/main/reader-review.md)
offers a proposed example of evaluating human judgment on unfamiliar work.
These are complementary questions, not evidence that delegation improves
learning. Sample the costs and benefits when they matter; routine adoption
does not require an educational assessment.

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
