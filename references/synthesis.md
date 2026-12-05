# How the synthesis becomes useful

The useful output of this research is a set of decisions an engineering team can
apply and evaluate. AASE therefore extracts mechanisms and their limits from the
[source register](README.md), then expresses a small operating model. It does not
combine every upstream ceremony into one process.

## Extraction method

For each candidate practice, answer six questions:

1. **Problem:** What observed failure or unmet need does it address?
2. **Mechanism:** What action changes the information, incentives, execution or
   feedback available to the team?
3. **Preconditions:** What must already be true for that mechanism to help?
4. **Cost:** What preparation, latency, maintenance or coordination does it add?
5. **Evidence:** Is the source prescribing it, reporting experience, or presenting
   a comparison? What did this repository actually inspect?
6. **Decision:** Under what signal should a team adopt, revise or remove it?

This prevents a named agent role or a new file format from becoming a requirement
merely because it appears in several projects. Agreement among documentation
authors is a reason to investigate, not independent replication.

The initial source sample is purposive: the two projects that motivated AASE,
primary descriptions of execution harnesses, and representative specification and
skill methodologies. It is not a systematic review of all agent frameworks.
Repository revisions are pinned; mutable articles are identified by title and
publication date. The register states inspected scope, including partial
specification and abstract reads. No upstream benchmark was rerun.

## Decisions that resolve competing approaches

The decisions below are **AASE hypotheses and design choices**. The links identify
the source material that motivated each question; they do not claim the sources
already validate the resulting synthesis.

| Tension | AASE decision | Evidence that could change the decision |
| --- | --- | --- |
| Rich context versus scarce attention | Keep a short entry map and load the owning context for the task. Add missing information where it belongs. | Repeated cold starts cannot find required constraints, or context maintenance costs exceed the errors it prevents. |
| Detailed specification versus rapid iteration | Preserve intent and important constraints; choose planning depth according to uncertainty and consequence. | Misunderstanding causes rework, or routine changes spend disproportionate time updating unused artifacts. |
| One accountable owner versus parallel agents | One owner integrates a coupled outcome. Delegate bounded work only when dependencies and review costs permit it. | Parallel work improves elapsed time without unacceptable integration failures, rework or reviewer burden. |
| Autonomous execution versus controlled authority | Continue within existing authorization; make external actions and escalation boundaries explicit. Enforce permissions in tools and runtime. | A recurring blocked action reveals unclear delegation, or execution exceeds the intended boundary. |
| Fresh reviewers versus independent evidence | Separate review responsibility where valuable, and separately establish how expected behavior was derived. | Review repeats the implementation's assumptions or misses faults that independent observations expose. |
| Durable files versus runtime automation | Use existing durable project records first. Add a scheduler when dispatch or recovery warrants one. | Interrupted work repeatedly loses ownership, or dispatch overhead dominates useful engineering. |
| Stable process versus adaptation | Change process in response to a concrete failure or opportunity, with a baseline and an observable decision rule. | The trial does not improve the target outcome, creates unacceptable costs, or no longer addresses the current constraint. |

The context decision draws on [ICM](README.md#1-icm-architect-make-context-navigable)
and [OpenAI's harness experience](README.md#5-openai-harness-engineering-make-the-environment-support-verification).
The planning decision draws on the current small-change and iterative paths in
[Spec Kit](README.md#9-spec-kit-express-intent-and-choose-an-appropriate-process),
[OpenSpec](README.md#10-openspec-distinguish-current-contracts-from-proposed-changes)
and [BMad](README.md#12-bmad-method-scale-planning-and-preserve-decisions-across-a-project).
Ownership and reassessment draw on
[Rockstream's policy](README.md#3-rockstream2-operating-policy-adapt-methods-while-retaining-accountability).
The distinctions around evaluation and runtime follow the limitations recorded
for [Anthropic's later harness](README.md#8-anthropics-later-harness-design-distinguish-producing-from-evaluating)
and [Symphony](README.md#6-symphony-separate-workflow-policy-from-runtime-coordination).

## Example: from repeated patches to a bounded architectural decision

Consider a hypothetical service whose agent-written integrations keep adding
special cases. Individual checks pass, but combining integrations causes repeated
failures. This example is a proposed use of AASE, not a report about an upstream
project or a measured result.

**Extract the signal.** Record the concrete failing behavior and affected paths.
Distinguish an implementation defect from a mismatch between the architecture
and the required composition. Count examples only after defining what qualifies;
do not infer a pattern from the number of files changed.

**Retain the baseline.** State what the current design handles correctly and what
the latest change was intended to achieve. The existing implementation remains a
candidate. This makes it harder for an investigation to become a justification
for a replacement already selected.

**Compare a small set of alternatives.** Repair the existing boundary, consolidate
duplicated behavior, or test a narrower new abstraction. For each option, identify
compatibility obligations, affected interfaces and an expected observation that
could disconfirm it. An investigator may work in a fresh context to challenge
framing, but still needs access to the same authoritative constraints.

**Run one bounded experiment.** Exercise a representative composition and an
independently specified failure case. Preserve a known-good path. Decide the
success and stop conditions before seeing the outcome, including acceptable
engineering and runtime costs. Record the tested revision and environment.

**Integrate or reject.** The owner evaluates the combined behavior and the cost of
the approach, not merely whether the delegated task produced its promised files.
Accept, narrow or abandon the proposal; keep the failed observation visible. A
successful experiment earns the next justified step, not an unrestricted rewrite.

This illustrates the translation from source practice to usable method: a trigger,
an owner, alternative actions, evidence, and a decision with bounded consequences.
It also shows why a source-inspired checklist alone would be insufficient.

## Keep the method small enough to maintain

A team can place intent, decisions, evidence and resumption notes in its existing
issue, PR and documentation systems. Optional templates make missing information
visible; they should not create a second ledger or a new approval requirement.
Separate an artifact when it has a different owner, lifecycle or retrieval need.
Otherwise, a section in an existing record may suffice.

Responsibilities likewise need not map one-to-one to agents. A developer can plan
and implement a routine change; a reviewer can inspect the result. A consequential
contract change may justify separate investigation and evaluation. A task with
tightly shared state may be cheaper to execute serially even when many agents are
available. These are design decisions to test locally, not rankings of the
upstream projects.

The same discipline applies to AASE itself. Its source summaries are explanatory;
the [core](../methodology/README.md) owns requirements. A change to a template or
skill must not quietly add a new obligation. If a proposed practice requires a
new service or persistent agent, account for its operational ownership before
calling it a lightweight process improvement.

## Evaluate outcomes before expanding adoption

Start with a bounded pilot and comparable work. Define the unit of analysis and
the baseline, then record delivered outcomes, escaped defects, rework, elapsed
time, human effort and available execution costs. Note missing data rather than
substituting token counts, PR totals or task checkboxes for productivity.

Use the [research protocol](../research/README.md) for evaluation design. Important
confounders include task difficulty, developer experience, model and tool changes,
repository familiarity, and changing acceptance criteria. Small pilots can reveal
operational defects without supporting causal claims. A trial can also justify
removing a practice: preserving every ceremony would defeat the adaptive premise.

The current release supports navigation, consistent decisions and a reviewable
adoption experiment. Its documentation checks and example demonstrations establish
bounded properties of these artifacts. They do not establish that AASE improves
software delivery. That remains an explicit, testable hypothesis.
