# Patterns and failure modes

Use these patterns selectively. Each addresses an observed difficulty and carries a cost. They implement the [AASE core](../methodology/README.md); they do not introduce additional mandatory roles, documents or tools. The [source register](../references/README.md) records influences and their evidence status.

## 1. Small entry point, explicit routes

**Use when:** workers repeatedly search the repository, load irrelevant history or miss governing contracts.

Keep a concise project entry point linking the authoritative rules, implementation areas and normal commands. Give each substantial area a clear owner and route to its contract. Preserve existing structure that already works; a folder per stage is useful only if the work actually has those stages.

**Cost and failure mode:** routing pages need maintenance. Many competing guides can make discovery worse. A tiny entry point that hides required rules is inadequate.

**Evaluate:** give a fresh worker a real task and inspect what it reads, what it misses and whether it can explain the current state. See [context and memory](../methodology/context-and-memory.md).

## 2. Outcome owner with bounded delegates

**Use when:** tasks finish but a meaningful capability remains incomplete, or a human must continually choose the next routine step.

Give one accountable owner the objective, acceptance, dependencies, authority and budget. The owner chooses direct work or bounded delegation, reconciles completed work and continues until acceptance or a real boundary is reached. Delegates report examined state, results and unresolved obligations.

**Cost and failure mode:** the owner needs a current view of dependencies. A central agent can become a bottleneck, and delegated work can expand beyond its assignment.

**Evaluate:** inspect whether completion of individual tasks leads to the next ready action, and whether outstanding obligations survive session replacement. Ownership is a responsibility, not a requirement for another agent.

## 3. Runnable increments through the actual interface

**Use when:** many components appear finished but ordinary users cannot exercise the promised behavior.

Select a thin complete path from input to observable result. Extend that same path with each increment. State exclusions and use explicit rejection for unsupported behavior where relevant. Prefer a small useful capability over speculative infrastructure for later milestones.

**Cost and failure mode:** a narrow slice can become an unrepresentative demo. If it avoids the real persistence, error or resource boundary, it does not resolve that risk.

**Evaluate:** run the ordinary client path and inspect its effects. Ask which next boundary becomes verifiable. A connected demo can advance development without qualifying a release.

## 4. Contract-derived expectations and adverse controls

**Use when:** implementation and tests agree suspiciously often, or green checks do not correspond to the claimed behavior.

Derive expected outcomes separately from the candidate implementation. For an important assurance gap, introduce a relevant controlled violation and demonstrate that the intended check rejects it. Bind observations to actual source and environment identities.

**Cost and failure mode:** maintaining an independent reference can be expensive. Two implementations may share the same mistaken contract interpretation. A contrived negative fixture can exercise the checker without exercising the production defect.

**Evaluate:** trace the claim to the observed boundary and independent result, including the unmodified baseline and adverse control. See [verification](../methodology/verification.md).

## 5. Evidence attached to the change it establishes

**Use when:** a passing run, review or sign-off survives changes that invalidate its conclusion.

Attach a material claim to the examined revision, relevant integration base, environment, procedure, observed outcome and limitations. At integration, reconcile identities and revalidate affected interactions. Reuse unaffected evidence only with a scoped justification.

**Cost and failure mode:** manually copying every run creates stale paperwork. Link authoritative artifacts and preserve only the durable minimum. An exact commit identifier alone does not establish that a test exercised the claimed behavior or even ran the corresponding installed artifact. See [candidate binding](../methodology/verification.md#bind-evidence-to-the-actual-candidate).

**Evaluate:** introduce a changed interaction or missing required result in an isolated check and confirm it cannot be mistaken for accepted current evidence.

## 6. Parallelism constrained by completion capacity

**Use when:** agents produce more branches while review delay, conflicts or CI queues grow.

Keep one owner per coupled change. Start independently ready work, use isolated workspaces, and serialize only the shared operation that requires it. Shift effort toward reviews, integration or prerequisites when those constrain useful throughput. Use existing tracker and runtime capabilities first.

**Cost and failure mode:** more workers increase coordination and repeated context cost. Fixed utilization or agent-count targets encourage speculative work. Too little concurrency can also waste available independent work.

**Evaluate:** compare accepted outcomes, total effort, queue time, cancellations and rework under similar risk. Add an orchestration service only when it solves an observed coordination or continuity problem.

## 7. Bounded architectural reassessment

**Use when:** repeated special cases, failed compositions or measured constraints challenge the current mechanism.

Pin the evidence and ask an independent investigator to derive the problem. Compare preserving, consolidating and replacing the mechanism. Predeclare a discriminating experiment, applicable expectations, budget and stop criteria. Include a further required case when testing composability.

**Cost and failure mode:** architectural exploration can displace delivery. An agent may pursue a favorite abstraction or repeatedly extend an inconclusive experiment.

**Evaluate:** inspect whether the result changes a real decision, preserves acceptance and advances the next runnable outcome. Retaining the baseline is valid. See [adaptation](../methodology/adaptation.md).

## 8. Recoverable handoff with ownership reconciliation

**Use when:** interrupted sessions cause duplicate work, lost findings or uncertain next steps.

Keep the outcome, live assignments, current revisions, remaining acceptance and next action discoverable through existing records. On resumption, compare those records with actual code, checks and active workers. Inspect the relevant changes for semantic overlap and combined acceptance, not just common files; resolve overlapping ownership before another mutation starts.

**Cost and failure mode:** a handoff document can become a stale parallel tracker. An expired session does not prove that a remote worker has stopped, and a summary is not a lock.

**Evaluate:** ask a fresh authorized worker to recover and continue a bounded task. Inspect decisions and ownership handling, rather than counting handoff fields.

## 9. Executable constraints at expensive failure boundaries

**Use when:** workers repeatedly violate an architectural boundary that can be checked mechanically.

Encode the narrow rule near its actual enforcement point: a dependency direction, schema contract, prohibited state transition or bounded input. Produce actionable failures identifying the rule and relevant source. Test the enforcement with a realistic violation.

**Cost and failure mode:** a broad custom framework can be harder to maintain than the boundary it protects. Text matching can reject harmless edits while missing semantically equivalent violations.

**Evaluate:** show which real defect the check catches, its feedback cost and its false positives. Preserve independent review for the semantics that mechanical checks cannot establish.

## 10. Learning from a representative decision sample

**Use when:** known failure classes recur, or a proposed process improvement rests on memorable successes alone.

Inspect a bounded sample of completed, failed and abandoned work. Record the observation, hypothesis, comparison and cost. Test a small change to context, tools, allocation or instructions under comparable acceptance, then inspect a distinct case where practical.

**Cost and failure mode:** instrumentation and retrospective reports can consume more effort than the decision warrants. Missing human intervention records can make automation appear more autonomous than observed.

**Evaluate:** report sample and observation limits, preserve counterexamples, and retire an ineffective practice. Use the [research protocol](../research/README.md) when making broader claims.

## 11. Cost-aware adaptive execution

This is one way to meet the [owner’s allocation duty](../methodology/README.md#c9-allocate-resources-to-the-work).

**When to use it.** Routine work and consequential decisions alternate within a task. A handoff can cost more than finishing a small step with context already in hand.

**How to choose.** Ask what is uncertain, what a mistake would cost and how reliably an independent check would expose it. Use deterministic tools where they suffice. Compare direct work with delegation, including required reading, coordination and likely corrections. Choose model capability and reasoning effort for the current question. Preserve [required context](../methodology/README.md#c3-load-sufficient-context), [independent assurance](../methodology/README.md#c6-apply-independent-assurance) and [budget limits](../methodology/README.md#c8-bound-adaptation-and-its-claims).

**Illustration.** Running the [receipt tests](../examples/delivery/README.md#3-verify-from-expectations) is mechanical. Suppose a check accepts a retry that returns the current total. Investigate the expected result before trying another patch. If a later event changed the total from 5 to 3, the original receipt still says 5. Once that distinction is independently established, a worker can reuse the example’s literal receipts and replay the fixture.

**Cost and failure modes.** Repeated cheap attempts can shift work to reviewers. Escalate the unresolved question when checks disagree or attempts produce no new evidence. Lower effort again when the answer makes execution routine. If the same question keeps returning, consider simplifying the design or encoding the answer in a reusable check.

**Evaluation.** Compare [delivery cost at equivalent assurance](../research/README.md#compare-execution-choices). A lower model price can coexist with more rework or missed defects.

## 12. Adaptive council for material uncertainty

**Use when:** a consequential engineering decision remains uncertain after
direct investigation, independent findings conflict, or plausible alternatives
have substantially different failure modes. An extra perspective may help
identify what would distinguish them. For routine work or a question an
existing check can resolve, use the simpler route.

**How to choose and run it.** The outcome owner can convene several bounded
investigations within the existing [resource allocation duty](../methodology/README.md#c9-allocate-resources-to-the-work).
Start with the decision, unchanged contract, examined revision, raw evidence,
budget and stop condition. Choose investigators for the particular uncertainty:
different models, separate reasoning contexts, or qualified people. Reuse
existing [specialists](../agents/README.md) where useful; no standing roster
or multi-provider service is needed.

One possible sequence:

1. Give investigators the governing context and a common question separately.
   Ask for their own explanation, competing options, assumptions, source
   locations and potential counterexamples before sharing preferred answers.
2. Compare findings and invite focused challenges where views differ. Preserve
   material dissent and evidence gaps; ranking opinions is not verification.
3. Select the least costly discriminating observation: a contract-derived
   test, adverse control, prototype or measurement against the baseline.
   Apply the existing [reassessment](../methodology/adaptation.md) and
   [verification](../methodology/verification.md) practices.
4. Reconcile the evidence and choose the next action within the owner's
   authority. Retain unresolved uncertainty and the decision in the existing
   work record. Stop when the question is resolved, further investigation
   is unlikely to help, or the budget is exhausted.

**Illustration (not a field result).** Faced with disputed retry semantics in
a receipt ledger, one investigator might examine the contract while another
looks for an invalid state transition. A replay of an earlier successful
request after a later state change distinguishes returning the original
receipt from returning the current total. Once the expectation is established,
a regression test can carry it into future work without convening a council.

**Cost and failure modes.** Model diversity and separate contexts can reduce
anchoring but do not establish an independent oracle: shared inputs, learned
assumptions and persuasive explanations can produce correlated mistakes.
A synthesis can suppress a correct minority finding. Do not substitute a
panel vote for required [independent assurance](../methodology/README.md#c6-apply-independent-assurance)
or give investigators authority over acceptance or integration. Share material
only with authorized people, tools and providers. Extra reading, deliberation
and coordination compete with delivery; stop or revert to direct work or a
single investigator when the additional assignments no longer earn their cost.

**Evaluate:** compare the effect on a real decision or accepted outcome, at
equivalent assurance, with simpler execution choices. See
[the council hypothesis](../research/README.md#evaluate-adaptive-councils)
and [source attribution](../references/README.md#14-karpathy-compare-independent-model-opinions).

## Common anti-patterns

| Symptom | Why it fails | Small corrective action |
| --- | --- | --- |
| Every problem adds a prompt paragraph | Rules become hard to find and may lack executable support. | Investigate one recurring failure; fix its owning context or tool boundary. |
| Agent-generated completion reports stand in for results | A report can assert behavior that never ran. | Inspect an actual caller and independently observed result. |
| More agents are the default optimization | Coordination and assurance may already constrain throughput. | Measure the current bottleneck before adding work. |
| A fresh session is called an independent oracle | It may inherit the same unsupported assumptions. | Derive expectations from an independent authority or method. |
| An alternate tool bypasses a required prerequisite | Capability is mistaken for authority; later success cannot establish the missing pre-action check. | Preserve the reviewable candidate and stop the affected action until its prerequisite is met or an exception is authorized. |
| A plan becomes immutable | New evidence cannot improve the route to the objective. | Keep commitments fixed while revising the supported strategy. |
| An agent rewrites acceptance to finish | The reported outcome no longer answers the original request. | Restore the contract or seek its existing authorized change decision. |
| Missing measurements are recorded as zero | Unknown cost or failure becomes false evidence of success. | Mark the gap explicitly and name the next useful observation. |
| Adoption creates dozens of empty documents | Structure adds upkeep without helping a decision. | Apply one pattern to a concrete constraint and observe its effect. |

Start with the [assessment](../assessment/README.md) when the limiting difficulty is unclear. The smallest useful combination is the one that makes a real outcome easier to deliver and evaluate without hiding its risk or cost.
