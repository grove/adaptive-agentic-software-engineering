# Optional working records

Use these templates when an existing issue, PR, decision record or project document lacks information needed to act. Add the relevant fields to that existing record whenever possible. There is no requirement to create six files or to copy every heading into every task.

The [core methodology](../methodology/README.md) defines the guarantees; these templates are editable aids. Remove irrelevant fields with a brief reason when the omission could otherwise hide a gap. The bracketed text in each template is an instruction to replace, not evidence or an acceptance result.

| Template | Use it when | Useful minimum |
| --- | --- | --- |
| [Objective](objective.md) | Delegating a bounded outcome or clarifying existing work | Valuable result, acceptance, owner, authority, budget, next action |
| [Assessment](assessment.md) | Diagnosing delivery constraints before changing a project | Inspected scope, observations, unknowns, prioritized improvement |
| [Decision](decision.md) | Evidence challenges a material technical or process choice | Signal, baseline, alternatives, discriminating observation, disposition |
| [Handoff](handoff.md) | Work must survive interruption or ownership transfer | Current state, authoritative links, active work, evidence, next action |
| [Verification](verification.md) | A claim needs reproducible evidence or independent review | Exact subject, method, actual outcome, evaluator, limits |
| [Experiment](experiment.md) | Comparing an implementation strategy or engineering practice | Hypothesis, comparable baseline, budget, decision rule, actual results |

## Keep records small and authoritative

Choose one home for each material fact. A handoff should link to the PR's results, not repeat every log. A decision should link to the objective's acceptance criteria, not redefine them. Record updates when the state changes; a template does not create a new reporting cadence.

A routine known fix may need only a focused PR description. A consequential architectural experiment may need most of the decision and experiment fields in the same issue. Combine them rather than maintaining parallel forms.

## Preserve truth and authority

Record the distinction between planned, executed, independently reviewed and accepted. Keep failed, missing, canceled, stale and inconclusive evidence visible. Use “unknown” when an observation is unavailable; do not invent costs, reviewer identities, timestamps or approvals.

Reuse authorization already given. These records do not grant new permissions, permit changing product guarantees, or imply that merge authorizes release. Keep sensitive data and private reasoning out of public evidence; preserve concise decisions, observable actions and reproducible results.
