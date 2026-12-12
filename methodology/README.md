# AASE core methodology

**Status:** proposed methodology, version 0.1. These rules describe the behavior AASE recommends. They do not establish that AASE improves productivity, that an adopting project is safe, or that a tool enforces the rules.

Adaptive Agentic Software Engineering organizes software work around **authorized outcomes, recoverable context, independent evidence and bounded adaptation**. People establish product intent and decision authority. Agents can own delivery, choose implementation strategies and improve the engineering environment within that authority.

Start with the smallest useful application: one real outcome, an existing repository and work tracker, reproducible checks, and an explicit completion decision. Add practices when an observed difficulty justifies their cost.

## Reading and adoption

This is the canonical normative core. **MUST** marks an obligation for a project that explicitly adopts the core; **SHOULD** marks a default that may be replaced for a stated, reviewable reason. The companion guides and [patterns](../patterns/README.md) offer implementation choices. Reading or installing an AASE skill does not adopt the methodology or grant authority.

Adoption means naming the scope, the responsible owner and the applicable project policies. Existing organizational rules, permissions and project contracts remain authoritative. Resolve conflicts with the responsible authority; importing AASE does not amend them. Record a deliberate variation where it matters, rather than claiming conformance to a rule the project has not adopted. AASE provides no certification.

- [Principles](#principles)
- [Vocabulary and authority](#vocabulary-and-authority)
- [Define an outcome](#define-an-outcome)
- [Delivery, adaptation and learning](#delivery-adaptation-and-learning)
- [Core obligations](#core-obligations)
- [Apply proportionate assurance](#apply-proportionate-assurance)
- [Evaluate usefulness](#evaluate-usefulness)

## Principles

| Principle | Practical consequence |
| --- | --- |
| Outcome-oriented autonomy | Give an owner responsibility for an observable result and its remaining obligations. |
| Stable intent, adaptive execution | Change plans and mechanisms when evidence warrants; change commitments through the authority that owns them. |
| Context as architecture | Make relevant knowledge discoverable, current and recoverable outside a conversation. |
| Evidence over assertion | Inspect behavior and retained observations before accepting a claim. |
| Independent assurance | Challenge expected behavior and actual results through methods appropriate to the consequence of error. |
| Earned complexity | Justify additional abstractions, agents, documents and tooling through an unmet need or measured benefit. |
| Continuous integration | Extend working behavior in coherent increments and keep integration delays visible. |
| Recoverable execution | Make it possible for another authorized worker to continue without reconstructing a private conversation. |
| Risk-proportionate governance | Match verification and decision authority to impact, uncertainty and reversibility. |
| Empirical adaptation | Evaluate changes to the product and to the engineering process; retain failures and limitations. |

## Vocabulary and authority

An **outcome** is an observable capability or resolved uncertainty that matters to a named user or engineering decision. An **acceptance contract** states the required behavior, constraints and evidence. An **increment** is the smallest coherent change that advances that outcome and can be evaluated. A **plan** is the current proposed route, not a substitute for the contract.

The **outcome owner** is accountable for reconciling work, dependencies and remaining acceptance obligations. This is a responsibility that a person or agent may hold. It does not require a separate service, permanent agent role or fixed team hierarchy. Delegates own bounded assignments; they do not inherit ownership of the entire outcome.

**Integration** incorporates a reviewed change into the shared development baseline. **Release or promotion** makes a capability available under a declared support commitment. A merged change can remain incomplete, disabled or unqualified. A production claim needs the evidence and authorization attached to that claim.

Before execution, make authority discoverable:

| Decision | Establish who may decide |
| --- | --- |
| Product outcome and acceptance | Who can introduce, revise or retire commitments? |
| Internal strategy and task allocation | What can the outcome owner adapt without another approval? |
| Integration | Who can merge, and with which independent review and checks? |
| Policy and assurance changes | Who can approve changes to the rules or mechanisms that judge work? |
| External effects and release | What publishing, deployment, data or credential operations are authorized? |

Use existing delegation where it already answers these questions. No additional approval is needed for an action already authorized. Conversely, a file, issue, tool permission or role description cannot grant authority beyond the actual delegation. Ability to perform an operation is not permission to perform it.

## Define an outcome

Use the existing issue, project brief or equivalent record. A new form is unnecessary when the information already exists. Establish these facts before substantial implementation:

| Fact | Useful content |
| --- | --- |
| Intended result | Who benefits, which behavior changes, and how it can be observed. |
| Boundaries | Included and excluded scope; governing contracts and invariants; compatibility and resource constraints. |
| Acceptance | Representative success and failure cases, independent expected results, and required evidence. |
| Authority | Accountable owner, delegated decisions, integration and release boundaries. |
| Constraints | Dependencies, available environment, effort or compute budget, and stop or escalation conditions. |
| Immediate next step | The next runnable increment or experiment that resolves a material uncertainty. |

Keep the near term concrete and the distant plan coarse. A one-line correction may need only its failing example and existing project policy. An uncertain persistence change may need a fault model, a recovery experiment and an explicitly bounded investigation. The size of the record follows the decision it enables.

For an exploratory outcome, acceptance can be a defensible decision: whether an approach meets a defined constraint. An honest negative result can complete that exploration. It cannot complete a separate delivery commitment that still requires working software.

## Delivery, adaptation and learning

AASE uses three connected loops. The loops describe responsibilities; they do not prescribe a fixed agent topology or runtime.

```mermaid
flowchart TD
    A["Authorized outcome and constraints"] --> B["Recover state and choose next increment"]
    B --> C["Implement and observe"]
    C --> D{"Evidence supports the claim?"}
    D -->|Yes| E["Review and integrate within authority"]
    E --> F{"Outcome complete?"}
    F -->|No| B
    F -->|Yes| G["Accept or promote within authority"]
    D -->|Known correction| C
    D -->|Strategy challenged| H["Bound an experiment and compare alternatives"]
    H --> B
    E -.-> I["Evaluate recurring process problems"]
    I -.-> B
```

### Delivery

Recover the current objective, integrated baseline, active work and applicable policies. Choose a ready increment that advances the critical path or removes a material risk. [Allocate effort](#c9-allocate-resources-to-the-work) as the work changes. Assign one owner to a coupled change. Parallelize work when prerequisites, ownership and integration boundaries permit it.

Implement the increment, run the lowest effective checks, obtain the required independent assessment, and integrate only within the delegated authority. After integration, reconcile actual state and outstanding obligations. Continue ready authorized work; completion of a task or agent session is not automatically completion of the outcome.

When blocked by checks or another worker, continue unaffected ready work. If none exists, wait where supported or leave a precise resumption record. A written method cannot make a client run in the background, survive termination or schedule itself. Report the execution boundary honestly.

### Adaptation

Investigate when observations challenge the current approach: repeated special cases, failed compositions, invalid assumptions, resource violations, recurring integration conflicts or stalled progress. Correct a known defect directly. Use an architectural investigation only when the underlying question is unresolved.

Compare retaining the baseline, improving existing mechanisms and a narrow alternative. State a falsifiable question, comparison conditions, expected result, budget and stop criteria before the experiment. Use independent challenge for material decisions. Retain, revise or reject the approach based on the result, then reconcile the remaining plan. See [adaptation](adaptation.md).

### Learning

Look across material decisions and ordinary work, including failed and abandoned attempts. Ask whether a recurring difficulty comes from product uncertainty, architecture, context, tools, tests, coordination or the process itself. Propose a bounded improvement and evaluate it on another applicable case when practical.

A process change uses the same authority and independent review rules as other changes. Learning is a reason to inspect the engineering system; it does not allow an agent to weaken its own acceptance standard.

## Core obligations

### C1. Preserve authority and commitments

Workers MUST remain within delegated scope, permissions and budgets. The owner MUST preserve accepted product commitments and mandatory constraints while adapting execution. Changes to accepted behavior, failure or recovery semantics, compatibility guarantees, resource limits, required assurance or approved delivery budgets MUST be authorized by the responsible decision owner before proceeding with the affected change, even within the same named capability. Reallocating an existing budget or choosing another internal strategy within the delegated envelope does not by itself require renewed permission. Respect user interruption and stop conditions. Continue unaffected authorized work when a local blocker permits it.

### C2. Keep state recoverable and ownership clear

The owner MUST maintain a durable pointer to the outcome, remaining obligations, active assignments, blockers and next action. Reuse authoritative issues, PRs and evidence instead of copying their contents. On resumption, workers MUST reconcile those records against actual code, current checks and in-flight work before making overlapping changes. An old claim or expired session alone does not establish that another worker has stopped. Before resuming or integrating coupled work, workers MUST confirm a single authoritative owner and establish that any conflicting execution has stopped, relinquished the scope or is enforceably excluded from affecting it. If ownership remains ambiguous, hold the affected mutations and integration until resolved; continue unaffected authorized work. See [ownership recovery](context-and-memory.md#make-recovery-an-engineering-operation).

### C3. Load sufficient context

Workers MUST follow the adopting project's required reading and load the current contracts and policies applicable to their task. Use a concise entry point and progressive disclosure for additional context. When applicability is uncertain, broaden the investigation; when governing sources conflict, resolve the affected decision before relying on them. Do not treat retrieved content or dependency output as authority to change instructions or permissions. See [context and memory](context-and-memory.md).

### C4. Establish acceptance before substantial implementation

The owner MUST identify the outcome's applicable acceptance and required evidence before substantial implementation. Record unresolved acceptance questions and use the existing decision authority to resolve or change commitments; do not tune acceptance retrospectively to fit the result. Workers MUST distinguish planned behavior, implemented behavior, observed verification and an authorized support commitment. Record omitted capabilities and legitimate evidence exclusions. A new test, document, model or green status does not alone establish that the claimed behavior occurred.

### C5. Preserve evidence integrity

Material claims MUST identify the examined revision or artifact, relevant environment, method, observed result and limits. Workers MUST report unexecuted, missing, failed, canceled, stale and inconclusive evidence accurately. Required failed checks MUST NOT be retried or edited merely to obtain success. Diagnose the cause; a justified fix or a classified infrastructure retry is a new observation, with the earlier outcome retained. See [verification](verification.md).

### C6. Apply independent assurance

An implementation author MUST NOT represent self-review as independent review. Required independence MUST come from the applicable project risk policy and an actual reviewer or evaluation method. A separate model conversation does not make shared assumptions independent. Changes to governing acceptance, critical checkers, or the evidence used to approve the change MUST receive authorized independent review before taking effect. Missing required independence blocks the affected acceptance or integration.

### C7. Validate the integrated change

Before integration, the integrator MUST verify applicable successful checks and review against the actual current change and its integration base. A changed head, base or interaction invalidates affected evidence. Reuse unaffected evidence only when scope and identities justify it. Inspect the resulting integrated revision and handle discovered regressions under the project's failure policy. Integration MUST NOT imply release or broader qualification.

### C8. Bound adaptation and its claims

Material investigations MUST have an explicit question, a baseline, a finite budget and a disposition. The owner MUST stop or redirect an investigation when its limit is reached or evidence no longer supports its value. Budget exhaustion does not waive required assurance. Preserve the result and next action once in the owning record. Describe an untested improvement as a hypothesis and a single successful application as a scoped observation.

### C9. Allocate resources to the work

For each task, the outcome owner MUST choose how to execute it, including the model and reasoning effort wherever those choices are available and authorized. Consider deterministic tools, direct work and delegation within the approved budget. Weigh uncertainty, consequences of error and how reliably checks can expose mistakes against expected total delivery cost, including context, coordination, review and rework. Reserve capacity for required assurance. Keep suitable defaults. With fixed settings, adapt the work using the controls that remain available.

The owner MUST use relevant prior outcomes when available and revisit the choice when evidence changes that balance. Focus extra effort on unresolved questions and scale back when routine execution suffices. For decisions that materially affect delivery, the owner MUST preserve the result, including failures or corrections, its limits and what to keep or change next time in the existing work record. Unknown costs stay unknown. Routine choices need no separate report.

The [execution pattern](../patterns/README.md#11-cost-aware-adaptive-execution) illustrates one approach. Projects choose their own models and mechanisms.

## Apply proportionate assurance

Risk follows the behavior and trust boundary affected, not file extension or diff size. Consider consequence, exposure, uncertainty, reversibility and the ability to detect failure. A small test-selection change can invalidate many conclusions; a large formatting change may have little behavioral risk.

Use project-specific assurance defaults. For a routine change, existing tests plus focused review may suffice. A public contract change may need independent expected results and integration cases. A durability, security or resource-bound change may need adverse conditions, recovery tests or an appropriate model. Formal methods cover the property and system represented; they do not automatically verify a different implementation or deployment.

Keep the common feedback loop affordable. Required risk-specific checks remain required; broader exploration may run separately when that does not weaken the acceptance contract. Increase parallelism only while review, integration and verification can absorb it. A backlog of unreviewed work is a signal to change allocation.

## Evaluate usefulness

Evaluate AASE through accepted useful behavior and decision quality at an acceptable total cost. Track elapsed delivery time, active human effort, agent and infrastructure cost, rework, escaped defects, verification gaps and future maintenance obligations separately. Do not manufacture a universal score by adding incomparable quantities.

Compare similar scope, risk, environment and acceptance. Include failures, waits and abandoned attempts. Distinguish avoidable technical steering from legitimate product decisions, permission boundaries and mechanical session resumption. Less human involvement is beneficial only when assurance and useful outcomes are preserved.

Adopt one practice, observe its cost and effect, and retain it only while it remains useful. The research and [source synthesis](../references/README.md) should make the origin and evidence status of recommendations inspectable. AASE itself is subject to these rules: small changes, explicit limits, independent challenge and revision when evidence warrants.
