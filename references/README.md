# Source register

AASE is an original synthesis of practices for making agent-assisted engineering
understandable, verifiable and adaptable. These sources supply useful mechanisms
and failure reports. They do not establish that AASE, a particular tool, or a
larger agent team improves delivery performance.

The register records the material initially inspected on **2026-12-05**, with
later additions identified by their inspection dates. Repository links
pin the inspected revision; article links identify the dated publication. Follow
the pinned links when checking a claim. Follow upstream separately when assessing
current behavior. The extraction and conflict-resolution method is described in
[Synthesis decisions](synthesis.md).

## How to read the evidence

| Label | What it establishes | What it does not establish |
| --- | --- | --- |
| **Prescribed** | A source describes or requires a practice. | That its implementation follows the practice, or that it works. |
| **Reported** | An author reports an experience, result or failure. | Independent replication or a causal comparison. |
| **Inspected** | We read the linked material and checked the stated mechanism. | That we executed the upstream project or audited its complete codebase. |
| **Hypothesized** | AASE proposes a transferable practice or expected benefit. | An observed improvement in an adopting team. |

These labels can coexist. A reported failure can motivate a prescribed rule, but
the rule's effectiveness remains a hypothesis until evaluated. This research
inspected documentation and specifications; it did not run the upstream systems.

## Primary sources and extraction

### 1. ICM Architect: make context navigable

**Inspected:** [README](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/README.md)
and [SKILL.md](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md).
**Evidence:** prescribed design rules, with explicit applicability limits.

The useful mechanism is a small entry map pointing to local context, clear
inputs and outputs, durable state, and one authoritative home for each fact.
Its cold-start walk checks whether a new agent can locate the next action without
hidden conversation history. It also distinguishes sequential work from systems
that need concurrent orchestration.

**AASE adopts:** discoverability, selective context loading and recovery from
repository state. Existing source-code layouts can remain intact. A routing file
should explain where decisions live, not reproduce them.

**Conditional:** numbered workflow folders are helpful for an actual sequential
pipeline. The source's line and token budgets are heuristics, not universal limits
or reasons to reorganize a mature codebase.

### 2. ICM paper: scope the architectural claim

**Inspected:** Jake Van Clief and David McDermott,
[Interpretable Context Methodology: Folder Structure as Agentic Architecture,
arXiv:2603.16021v2](https://arxiv.org/abs/2603.16021v2), revised 2026-03-18.
**Evidence:** the paper's abstract and scope statement; not an independent
benchmark or a replication of its results.

The paper frames filesystem-mediated context as an architectural option for
sequential workflows with review between stages. It places the approach in a
lineage of modular, pipeline-based engineering and recognizes a role for more
complex orchestration in concurrent systems.

**AASE adopts:** match the coordination mechanism to the work's dependencies.
Readable repository state is a useful interface even when a runtime scheduler is
also needed. The paper does not justify replacing every orchestration system
with folders.

### 3. Rockstream2 operating policy: adapt methods while retaining accountability

**Inspected:** [Agent development operating model](https://github.com/trickle-labs/rockstream2/blob/b44e6cc51f1137e60dd0e35c69116b2dbdc6e62e/docs/design/agent-development.md).
**Evidence:** prescribed operating policy at the pinned revision.

The policy assigns a primary milestone owner responsibility for the result,
integration and verification while permitting changes to the implementation
strategy. Signals such as repeated specialization, broken assumptions and
integration failures trigger reassessment. An architectural investigation should
consider retaining the baseline, consolidation and narrower alternatives, then
use a bounded experiment with explicit failure conditions.

**AASE adopts:** stable intent, changeable plans, an identifiable integration
owner, evidence tied to the integrated revision, and deliberate reassessment
when observations undermine the current approach.

**Conditional:** milestone machinery and specialist review are warranted by
dependency or consequence. A fresh agent context can reduce anchoring, but does
not make its assumptions or expected results independent. Written policy is
neither a sandbox nor evidence that all previous work followed it.

### 4. Rockstream2 retrospective: inspect integration failures and evidence limits

**Inspected:** [Implementation experience report](https://github.com/trickle-labs/rockstream2/blob/b44e6cc51f1137e60dd0e35c69116b2dbdc6e62e/docs/research/implementation-experience-report.md),
dated 2026-11-26.
**Evidence:** retrospective author report based on project artifacts.

The report describes implemented features and signoffs getting ahead of verified
integrated behavior, including self-confirming tests and paths that did not
participate in the intended runtime. It also describes coordination and CI
friction. Its limitations matter: the retrospective did not independently run
checkout builds and tests, and it lacks a reliable time, token or cost dataset
for causal productivity conclusions.

**AASE adopts:** exercise the actual integration path; review how expected results
were obtained; distinguish recorded completion from demonstrated behavior.

**Do not infer:** that later policy proves earlier compliance, that every reported
failure has an independently confirmed cause, or that more agent autonomy was a
measured net improvement.

### 5. OpenAI harness engineering: make the environment support verification

**Inspected:** Ryan Lopopolo,
[Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/),
2026-02-11. **Evidence:** an engineering team's reported experience and proposed
practices.

The article describes engineering the environment, feedback loops and repository
knowledge around coding agents. Relevant mechanisms include a compact entry map,
structured documentation, agent-accessible runtime observations, mechanically
enforced boundaries and continued cleanup as the system changes.

**AASE adopts:** make important constraints checkable and supply the observations
needed to debug real behavior. Treat the execution environment as maintained
engineering work with an owner and a cost.

**Conditional:** add browser automation, per-worktree services or richer telemetry
when the project needs those observations. The article's reported scale and
estimated time savings are contextual claims, not a comparative performance
baseline for AASE.

### 6. Symphony: separate workflow policy from runtime coordination

**Inspected:** [README](https://github.com/openai/symphony/blob/be10a1b79df723d6d7612b5651c8522704dafb2e/README.md)
and the opening architecture and goals of
[SPEC.md](https://github.com/openai/symphony/blob/be10a1b79df723d6d7612b5651c8522704dafb2e/SPEC.md).
**Evidence:** service specification and implementation description.

Symphony specifies issue-driven execution with isolated workspaces, bounded
concurrency, repository-owned workflow policy, retry and reconciliation behavior,
and operational visibility. Restart recovery uses tracker and filesystem state;
it does not restore exact in-memory scheduler state. A successful run can end at
a handoff state. The specification leaves trust and approval posture to the
implementation.

**AASE adopts:** distinguish policy, dispatch, execution and observation; reconcile
state before resuming interrupted work. A saved plan does not itself restart an
agent, and an agent finishing does not establish product acceptance.

**Conditional:** introduce a persistent runner when scheduling or interruption
recovery is a demonstrated bottleneck. A methodology document does not provide
its runtime isolation, credentials handling or failure recovery.

### 7. Anthropic's initial harness pattern: make sessions incremental and recoverable

**Inspected:** [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents),
2025-11-26. **Evidence:** reported experiments and recommended harness design.

The article separates environment initialization from subsequent coding sessions,
and uses explicit feature expectations, progress information, Git history and
incremental work to combat premature completion and loss of continuity.

**AASE adopts:** leave enough durable, checked state for another session to
continue; verify existing behavior before extending it; implement a bounded
slice before attempting the next one.

**Conditional:** the feature-list format and initializer role are implementation
choices. A hand-edited completion flag is an index to evidence, not acceptance
evidence by itself. Existing issue and build systems may already supply the
necessary durable state.

### 8. Anthropic's later harness design: distinguish producing from evaluating

**Inspected:** Prithvi Rajasekaran,
[Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps),
2026-03-24. **Evidence:** reported design experiments.

The article explores separating planning, generation and evaluation, including
making subjective quality criteria explicit and using structured handoffs. It
also describes coordination, latency and token overhead, and the dependence of
harness needs on model capabilities.

**AASE adopts:** give evaluation a distinct question and supporting evidence; let
it challenge the solution against the original criteria. Revise the harness when
its assumptions or economics change.

**Conditional:** separate agents are useful when they improve observation or
challenge. Role names and new contexts alone do not produce independent truth.
The experiments do not establish a universally optimal three-agent arrangement.

### 9. Spec Kit: express intent and choose an appropriate process

**Inspected:** [README](https://github.com/github/spec-kit/blob/be0c8d65066b576ddf734ea7a58db0b45c0e0b0f/README.md).
**Evidence:** prescribed workflows and documented capabilities.

The inspected revision supports separate specification, bug-fix and idea-assessment
processes with extension and customization mechanisms. Its specification process
connects constraints, requirements, plans, tasks, implementation and convergence.
Its documentation also advocates starting with the smallest useful change.

**AASE adopts:** express desired behavior before planning, retain important
constraints, and converge implementation and expectations using evidence.

**Conditional:** use a richer specification process when ambiguity or coordination
justifies it. A narrow bug fix need not inherit a full product-design workflow.
Characterizing the current project as one rigid mandatory pipeline would be
inaccurate. AASE does not require its CLI, integrations or artifact structure.

### 10. OpenSpec: distinguish current contracts from proposed changes

**Inspected:** [README](https://github.com/Fission-AI/OpenSpec/blob/7413e4142d8e1639f03dd718f654b771cc2b874d/README.md).
**Evidence:** documented iterative workflow and artifact model.

OpenSpec separates proposed changes from established specifications and supports
proposal, application and archival through an iterative workflow. Changes can
carry their motivation, affected behavior, design and implementation tasks.

**AASE adopts:** identify which expectations are current, which changes remain
proposed, and how accepted changes update the authoritative contract. Preserve
the reasoning when closing the change.

**Conditional:** separate change directories help when several specifications or
contributors must coordinate. They should not duplicate an existing authoritative
issue or decision record. Competitor comparisons in an upstream README are not
evidence about the competitor's current design.

### 11. Superpowers: package reusable practices with verification

**Inspected:** [README](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md).
**Evidence:** prescribed skill system and workflow.

Superpowers packages practices for design, planning, execution, review, debugging,
test-driven development and verification before completion into agent-usable
skills. Its workflow makes deliberate preparation and evidence important parts
of implementation.

**AASE adopts:** small reusable procedures with clear triggers and outcomes;
systematic diagnosis; verification of claims before declaring work complete.

**Conditional:** choose practices by the problem's failure modes. The upstream
framework's mandatory workflow and test-first stance are not evidence that every
edit benefits from every step. A meaningful regression check matters more than
a test that merely repeats the implementation. No upstream skill is copied here.

### 12. BMad Method: scale planning and preserve decisions across a project

**Inspected:** [README](https://github.com/bmad-code-org/BMAD-METHOD/blob/c978bf8542c3f13f734dc70356266d40514c3a94/README.md).
**Evidence:** documented v7 methodology and capabilities.

The inspected version explicitly routes small changes toward direct building and
provides more specification, UX and architecture work for larger efforts. It
offers configurable roles and workflows and emphasizes retaining context and
decisions across the project lifecycle.

**AASE adopts:** scale preparation to uncertainty and consequence; keep decisions
available as work passes between responsibilities.

**Conditional:** a product or architecture responsibility need not imply another
agent, document or meeting. Use specialist work where it contributes expertise or
independent observation. Describing current BMad as invariably requiring a large
simulated team would ignore its documented small-change path.

### 13. Anthropic: reassess scaffolding as models improve

**Inspected 2026-12-09:** Lance Martin,
[Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/),
2026-12-08. **Evidence:** reported controlled variations on a toy support-desk
benchmark, engineering examples and current Claude-specific recommendations.

The article identifies costs from obsolete checks, overprescribed workflows,
forced delegation, narrow overlapping tools and inaccurate or poorly sized
resource cues. It recommends evaluating the effect of removing such structure,
using native effort controls and exposing accurate runtime limits. Its
`prompt-audit` and `harness-audit` commands are optional provider-specific
ways to identify candidates; retained observations from unattended runs can
help identify additional problems.

**AASE adopts:** use [subtractive learning](../methodology/adaptation.md#direct-learning-at-a-constraint)
to compare the current approach with a simpler one after material capability
changes. Preserve actual acceptance, authorization, independent assurance and
enforced limits while allowing agents to choose execution. The
[harness ablation pilot](../research/harness-ablation-pilot.md) proposes testing
these choices across models at equivalent guarantees.

**Conditional:** prefer native controls where available and supported by the
project. Normative obligations are commitments, not effort boosters; a narrow
tool may enforce a necessary boundary. The reported benchmark is not a software
engineering evaluation of AASE and does not establish its productivity, an
optimal budget or the general superiority of a smaller harness. AASE has not
executed the article's audits or replicated its measurements.

### 14. Karpathy: compare independent model opinions

**Inspected 2026-12-16:** Andrej Karpathy,
[LLM Council README](https://github.com/karpathy/llm-council/blob/92e1fccb1bdcf1bab7221aa9ed90f9dc72529131/README.md).
**Evidence:** documented experimental application; not an evaluated engineering
workflow or an independent replication.

The application obtains separate answers from a configured collection of models,
asks them to evaluate anonymized peer responses, and assigns a model to combine
the answers. The author describes it as an exploratory project without a
maintenance commitment.

**Conditional transfer (hypothesis):** use reciprocal challenge of initially
separate findings to identify discriminating observations when a real
engineering decision warrants additional reasoning. Optional
[disagreement-driven investigation](../patterns/README.md#disagreement-driven-adaptive-investigation)
extends cost-aware adaptive execution rather than prescribing a council.
The [research hypothesis](../research/README.md#evaluate-disagreement-driven-adaptive-investigation)
asks whether peer challenge adds value beyond extra private investigation.

**Do not infer:** that model agreement is independent evidence, that different
providers guarantee independence, or that a fixed council outperforms a strong
individual agent at comparable cost and assurance. The README was inspected;
the application was not executed and no code, provider integration or prescribed
ranking procedure is imported.

## Related engineering research

These complementary projects were inspected for this refinement, not treated
as additional independent replications of the original source sample.

### Self-Steering Software Engineering

**Inspected:** [technical essay](https://github.com/grove/self-steering-software-engineering/blob/e1181635d4ccad4baf7db1b9674a9ccdba348926/self-steering-software-engineering.md).
**Evidence:** proposed three-loop model, reported bounded SQL-engine
reassessment, and explicit limits on unattended autonomy and learning.

The essay examines the economic case for reassessment, misleading green builds,
unwritten constraints, inappropriate consolidation and procedural debt.
[Adaptation and learning](../methodology/adaptation.md) applies those
considerations to deciding whether to investigate, retain or remove a practice.
SSE already describes project-native transfer tests; AASE complements it with
recoverable outcome ownership, adoption and explicit evidence boundaries.
Neither method proves the other effective.

### Compounding Engineering

**Inspected:** [foundations](https://github.com/grove/compounding-engineering/blob/f33ce3224e99a9c41a0fdfcfc8169e7c1846d02e/foundations.html),
[investment worksheet](https://github.com/grove/compounding-engineering/blob/f33ce3224e99a9c41a0fdfcfc8169e7c1846d02e/adoption/investment-canvas.html)
and the companion [second-capability pilot](https://github.com/grove/engineering-that-compounds/blob/f304b110c662e1721d80a3363013d92f6b29005c/research/second-capability.md).
**Evidence:** conceptual economic distinctions, illustrative investments and
a proposed comparative study, not measured gains.

A constraint-oriented investment may remove a recurring dependency, and a
validated capability may enable another capability. AASE applies those ideas
as optional considerations in the learning loop and
[research protocol](../research/README.md#evaluate-capability-inheritance).
AASE's adoption method may help workers exercise the resulting assets without
special prompting. It does not establish that those assets compound, that a
local speedup improves shared outcomes, or that an organization achieves a
particular productivity multiplier.

### Adaptive Value Creation

**Inspected:** [foundational essay](https://github.com/grove/adaptive-value-creation/blob/e0be1849acfa975c087cb1132b1b354e4a39025b/adaptive-value-creation.md) and
[onboarding walkthrough](https://github.com/grove/adaptive-value-creation/blob/e0be1849acfa975c087cb1132b1b354e4a39025b/how-it-works.md).
**Evidence:** proposed cross-disciplinary coordination mechanisms and an
explicitly hypothetical example, not measured organizational results.

AVC distinguishes technical execution from product hypothesis decisions,
operational exposure and outcome observation. It addresses stale assumptions,
asynchronous feedback and constraints on credible evaluation. AASE applies
these distinctions in its [context guide](../methodology/context-and-memory.md#recover-current-intent-not-just-previous-work),
[verification guide](../methodology/verification.md#distinguish-engineering-evidence-from-value-evidence)
and [adaptation guide](../methodology/adaptation.md#when-the-outcome-itself-needs-reconsideration).
These are optional implementations of existing core obligations, not a new
product-management procedure or mandatory external record. AVC does not
establish that AASE improves user outcomes.

## From mechanisms to AASE

| AASE concern | Most direct source connections | Transfer condition |
| --- | --- | --- |
| Context and continuity | ICM; initial Anthropic harness; OpenAI harness engineering | A new session can find the next action and its constraints. |
| Intent and contracts | Spec Kit; OpenSpec; BMad | Additional structure resolves ambiguity or dependency. |
| Accountable implementation | Rockstream policy; Superpowers | Ownership and interfaces remain clear as work is delegated. |
| Integrated evidence | Rockstream retrospective; both harness approaches | Checks exercise relevant behavior with defensible expectations. |
| Runtime orchestration | Symphony | Dispatch and recovery justify operational infrastructure. |
| Adaptive strategy | Rockstream reassessment; later Anthropic harness | A concrete signal motivates a bounded, reversible experiment. |

This table explains intellectual influence. The authoritative AASE rules live in
the [methodology core](../methodology/README.md); this register does not add gates
or required tooling. Proposed benefits should be evaluated using the
[research protocol](../research/README.md).

## Attribution, reuse and maintenance

Project and author names belong to their respective owners. Links imply neither
endorsement nor compatibility certification. This repository contains original
summaries and procedures; it does not vendor the referenced implementations or
copy their agent skills. Anyone importing upstream code, templates or other
assets must inspect the license at the imported revision and preserve required
notices. A repository's software license should not be assumed to cover a linked
paper or article.

Update a source entry when a changed fact affects a methodological decision.
Record the new revision, what changed and whether the extraction still holds.
Do not silently replace pins or treat an increased number of citations as stronger
evidence. A small, well-scoped register is more useful than an unmaintained catalog.
