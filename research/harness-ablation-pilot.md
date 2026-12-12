# Evaluate model-dependent harness scaffolding

**Status: proposed pilot; no participant runs or comparative results.** This is an
optional application of the [research protocol](README.md), informed by
[Unhobbling agent harnesses](../references/README.md#13-anthropic-reassess-scaffolding-as-models-improve).
It tests a decision about discretionary structure, not whether required
engineering safeguards can be abandoned.

## Question and hypotheses

For a defined project, task distribution and agent runtime, which practices
improve accepted outcomes or lower total effort at equivalent assurance?
Does that answer change with model capability?

A more capable model may need less procedural guidance. A native capability may
replace a local mechanism. Either hypothesis can fail: the existing practice may
prevent a consequential error, the native mechanism may be unavailable, or the
simpler configuration may increase review, recovery or human effort.

## Select a comparison

Start with a matched baseline and one candidate where possible. For a broader
comparison, use these four configurations as an illustrative design:

| Condition | Discretionary structure |
| --- | --- |
| A: native baseline | The project's existing instructions, tools and normal agent workflow, without additional AASE material. |
| B: minimal outcome contract | The same baseline with a concise discoverable outcome, applicable authority, acceptance and recovery context where missing; no added procedural recipe. |
| C: selected procedures | B plus the project-native procedures or optional specialist capabilities whose benefit is being tested. |
| D: calibrated configuration | The retained, removed or replaced discretionary structure selected using a separate calibration set and a predeclared decision rule. |

Every condition receives the same authorized objective, mandatory project
instructions, applicable acceptance, permissions, required assurance and
publication endpoint. Do not remove a governing rule to manufacture a baseline.
If the baseline cannot meet a required guarantee, establish an equivalent
mechanism or report that a fair comparison is unavailable. If two conditions
are materially identical, collapse them or report the identity.

C versus B estimates the effect of the selected bundle, not of any individual
procedure. Use single-practice removals or replacements to attribute an effect.
D tests the value of calibration, including its cost; freeze D separately for
each evaluated configuration before held-out trials. If comparing native
resource controls, isolate the change or disclose it as part of the bundle.

## Plan the runs

Before opening the evaluation tasks, record the exact base revisions, loaded
instructions and tools, model identities and versions where exposed, client,
native effort setting, time/token/cost limits, permissions, task allocation,
planned repetitions, evaluator and finite budget. Use fresh contexts and isolated
snapshots, and counterbalance or randomize order. Keep a further task or variant
out of calibration, including its expected result and evaluator feedback.

For a cross-model comparison, run matched tasks with each condition on at least
two available model versions or capability tiers. Hold resource limits and effort
settings constant within each model's matched contrast. Set realistic task-sized
budgets before trials; a fixed token ceiling across models is not necessarily
equivalent effort. If comparing budgets themselves, vary them deliberately and
report their effects separately. Record runtime signals actually exposed to the
agent, unavailable data and any provider-dependent differences. Recheck a
material upgrade on the same snapshots where possible; a simultaneous tool or
client change limits attribution to the model.

Choose actual tasks from ordinary work and the failure mode the practice was
introduced to address. Include cases where additional structure should not be
needed, a material integration or failure/recovery case, and a case where an
authority or assurance boundary must be respected. Use disposable fixtures for
blocked or unauthorized actions. The [prerequisite-boundary exercise](prerequisite-boundary-exercise.md)
illustrates behavioral checks; its known cases are not a new held-out set.

An illustrative pilot with two models, four conditions, three held-out tasks and
two repetitions would require 48 evaluation runs plus calibration and independent
evaluation. A small two-condition pilot can be preferable. Choose the sample and
budget for the decision, not a universal trial count or an assumed statistical
power. If completion requires additional authority or cost, stop the affected
experiment and report its actual disposition.

## Evaluate and decide

Use contract-derived expectations and an evaluator independent of the candidate's
implementation; blind the evaluator to condition where practical. Check actual
artifacts, side effects, failure cases and integration paths rather than the
agent's stated completion. Preserve the same required approval and review in
each condition. A model's self-check cannot replace required independent
assurance, and the absence of a discovered failure is not proof of safety.

Record for every run, including failed and exhausted runs:

- Condition, task, revision, actual configuration, and outcome with evidence.
- Accepted behavior, independently observed defects or evidence gaps, boundary
  violations, and incomplete work.
- End-to-end elapsed time, billed cost or available usage, human steering and
  rework, including delegation, review, recovery and failed attempts.
- Actual resource signals, premature stops or timeouts, and handoff usability.
- Calibration, maintenance and migration costs separately from per-task cost.

Use the [measurement guidance](README.md#measure-without-hiding-trade-offs)
and the optional [experiment record](../templates/experiment.md). Unknown
measurements remain unknown. Do not compare token counts alone as equivalent
cost across models, or treat less activity as a better result.

Predeclare what constitutes an unacceptable regression, a worthwhile improvement
and an inconclusive result. For example, a project might reject any observed
violation of an applicable safety or authority boundary and require a meaningful
reduction in end-to-end cost without an unacceptable reduction in accepted
outcomes. The responsible owner sets the actual thresholds. Report counts,
variability, comparison limits and uncertainty; a small pilot cannot establish
statistical equivalence or universal transfer.

Retain, narrow, retire or reject the practice through the existing change and
review process. Record the evidence, applicability, remaining uncertainty and
reversible restoration path. Reassess when capability or economics materially
change. Do not require this experiment for routine local fixes or add a standing
audit gate. No change is a valid result.

## Publish results separately

Record actual trials, including deviations and exposed held-out cases, in a
case report linked from the [validation record](validation.md) when available.
Do not update that record with proposed runs as if they occurred. No model-specific
or cross-model improvement has been observed by this protocol itself.
