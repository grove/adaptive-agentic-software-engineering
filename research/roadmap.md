# Research and development roadmap

The immediate deliverable is a usable **v0.1 proposal**. It can support a real
pilot while making its evidence limits explicit. Future work should answer
observed needs instead of adding a framework in advance.

## The v0.1 reference

| Component | Purpose |
| --- | --- |
| [Core and companion guides](../methodology/README.md) | Common vocabulary, authority, recoverable work, verification and bounded adaptation |
| [Source register and synthesis](../references/README.md) | Traceable extraction from primary sources with claims separated from observations |
| [Assessment](../assessment/README.md) and [adoption](../adoption/README.md) | A bounded first improvement in an existing or new project |
| [Patterns](../patterns/README.md) and [templates](../templates/README.md) | Conditional practices and optional short records |
| [Six skills](../skills/README.md) | Operational instructions for adoption, assessment, delivery, review, reassessment and recovery |
| [Specialist briefs](../agents/README.md) | Bounded architecture, verification, performance and failure-reproduction assignments |
| [Case studies](../case-studies/README.md) | Project-native mechanisms and reported adaptive decisions |
| [Worked examples](../examples/README.md) | Observable behavior, adverse controls and realistic decision boundaries |
| [Repository checks](../tools/README.md) | Affordable checks for navigation, metadata and the executable example |
| [Evaluation protocol](README.md) and [validation record](validation.md) | Honest local evidence and a route to field evaluation |

This package is not a released orchestration service, a background scheduler,
a runtime compatibility certification, or a measured improvement claim.

## Next: use AASE on real work

Start with the [Rockstream2 field case](rockstream2-field-case.md), which describes
reported adaptive decisions, recovery and a rejected optimization in a source
project. This is retrospective evidence about the underlying practices, not a
new AASE adoption trial or a causal claim about AASE.

The [pg-trickle case study](../case-studies/pg-trickle.md) examines existing
project-native engineering mechanisms. Neither case establishes a causal AASE
benefit. Prioritize agent-driven project adaptation over installer maintenance.

The next useful observation is one real authorized objective in a project
without an established agent operating model. Use the [adoption quick start](../README.md#adapt-aase-to-your-project)
and the project's current workflow and verification. Observe whether a fresh
session discovers the adapted practice without an AASE-specific prompt. Keep acceptance unchanged.
Observe useful outcomes, interruptions, avoidable steering and total effort
where available. If a material question calls for a comparison, use the
[research protocol](README.md). Do not require a controlled experiment before
doing useful work.

Follow the improvement into a second, distinct task. For example, if a missed
interaction led to a [regression test](../examples/delivery/README.md#turn-a-missed-interaction-into-a-regression-test),
observe whether the next worker runs it and acts on a failure without prompting.
Track review corrections, human intervention and upkeep through integration.
For a new project, start with the first user journey. In a mature project,
include the possibility that the existing checks already suffice.

The [first prompt comparison](adoption-prompt-comparison.md) covered adequate
checks, a coverage gap and a new project. Try an interrupted task next. Can a
fresh worker recover ownership and the remaining checks when the integration
base has moved? Keep authority and assurance fixed. Measure actual effort
where available. Fewer reported documents alone cannot establish lower cost.

Do not extend AASE's framework or tooling speculatively. Retain, narrow or reject
practices in response to actual use. The previous synthetic experiment and its
calibration are preserved on the [archive branch](https://github.com/grove/adaptive-agentic-software-engineering/tree/archive/g1-synthetic-smoke-test);
no participant trials ran. It is not part of the maintained toolkit and is not
an adoption prerequisite.

## Then: revise from evidence

Prefer changes supported by repeated use or a demonstrated defect. Possible work,
conditional on that evidence, includes:

| Observed constraint | Candidate response | Evidence to seek |
| --- | --- | --- |
| Users cannot find the next instruction | Simplify navigation or combine documents | Fresh-worker task success with less rediscovery |
| A skill repeatedly stops at an already authorized action | Clarify the continuation rule | Uncoached cases that continue and still respect genuine boundaries |
| Recovery duplicates active work | Improve reconciliation or add an enforced ownership mechanism | Interruption cases including delayed or ambiguous workers |
| An integration base changes after checks pass | Reassess which results still apply | Paired base changes where one invalidates a result and the other leaves it usable |
| Repeated patches fail to resolve the same constraint | Compare the current design with one bounded alternative | A decision grounded in unchanged acceptance, including when to keep the original design |
| Required evidence is too costly to run often | Separate fast feedback from full qualification | Equal acceptance with measured lower total feedback cost |
| More agents increase integration delay | Reduce parallelism or assign review capacity | Comparable outcomes and full elapsed/effort measurements |
| A model or runtime change may make guidance redundant | Test removal or a native replacement | [Matched harness ablation](harness-ablation-pilot.md) at equivalent acceptance and assurance |

Add client adapters or tooling only after an observed need. Preserve portable
semantics and make enforcement claims specific to the actual runtime. Do not
create an AASE-specific tracker when an existing issue or PR suffices.

## Evaluate standing delegation

**Status: research hypothesis, not an adopted practice.** The
[owner-with-delegates pattern](../patterns/README.md#2-outcome-owner-with-bounded-delegates)
identifies a possible coordination bottleneck, not an observed field result.
Start with an actual outcome where the organization of work may constrain
progress, such as delayed assignments or slow response to new dependencies.
Check competing explanations and try existing practices first.

Use the [research protocol](README.md) for successive matched comparisons,
changing one decision mechanism at a time where practical:

- **Discovery:** compare owner-discovered tasks with worker-proposed tasks;
  keep assignment authority with the owner in both conditions.
- **Allocation:** if assignment remains a constraint, compare owner assignment
  with workers claiming ready work under standing delegation; keep discovery
  and peer coordination arrangements equivalent.
- **Adaptation:** if fixed coordination becomes a constraint, compare fixed
  coordination, owner-directed adaptation and workers initiating and deciding
  organizational changes within delegated authority. Match the starting
  configuration, disturbances and available choices; include simplification
  or a return to single-agent execution. Record who identifies the problem,
  proposes changes and decides them.

Use existing project mechanisms and comparable starting state, models,
resource envelopes, acceptance and assurance. Preserve the
[core obligations](../methodology/README.md#core-obligations), including
enforceable ownership, budget reconciliation and capacity for independent
assurance. Confirm actual authority and runtime support for the candidate;
hold contested work or fall back to owner coordination when needed.
Assess [C9](../methodology/README.md#c9-allocate-resources-to-the-work) before
a trial and obtain an explicit authorized variation if the candidate conflicts
with it. This proposal grants no authority.

Predeclare thresholds for useful improvement and unacceptable regressions.
Include ordinary work and relevant interruption or dependency changes.
Measure accepted outcomes, owner coordination effort, elapsed time, total
cost (including reorganization and review), rework and assurance gaps.
For example, reject a candidate that violates authority or required
assurance, or saves owner effort at a higher total cost without a
predeclared compensating benefit. Retain failed and inconclusive runs.

The longer-term question is whether workers can improve their own
organization while the outcome owner remains accountable, rather than
whether owner-directed adaptation or a decentralized queue alone helps.
Consider a narrow C9 clarification only if evidence supports the practice
and the current rule prevents it. No methodology change is a valid result.

## Contribution priorities

The most valuable next contributions are a failed adoption with a clear cause, a
reproducible case report, a simpler practice that performs as well, or a concrete
ambiguity in the instructions. Changes to the core, acceptance or checkers need
the independent review described in [CONTRIBUTING.md](../CONTRIBUTING.md).

Keep proposed work distinct from adopted commitments. Maintainers decide future
scope from the evidence and available capacity; this roadmap does not authorize
an agent to pursue every item indefinitely.
