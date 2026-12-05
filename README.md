# Adaptive Agentic Software Engineering

**Stable intent. Adaptive execution. Verified outcomes. Continuous learning.**

Adaptive Agentic Software Engineering (AASE) is a methodology for giving agents
responsibility for meaningful software outcomes. People establish the purpose,
constraints and decision authority. Agents organize the work, deliver runnable
increments, verify their results, and change their approach when evidence shows
that a better approach is needed.

AASE makes that responsibility recoverable across sessions and reviewable by
someone who did not do the work. It applies to an individual developer, a team,
or an existing engineering organization, with assurance scaled to the actual risk.

**AASE is a reference methodology, not a project dependency.** Coding agents
use it to improve a project's own engineering environment: its instructions,
context, feedback loops, work records, review and tooling. The project owns
and evolves the result; ordinary development need not consult AASE again.

**Status: v0.1 proposal.** This repository contains a usable core, adoption
procedures, case studies and a runnable worked example. It does not establish that AASE improves productivity
or software quality. [Validation](research/validation.md) separates the checks
performed here from the field evidence still needed.

## The operating idea

An authorized objective has stable acceptance conditions and an adaptable plan.
One accountable owner keeps the next useful outcome moving. That responsibility
may be held by a person or agent; it does not require a permanent hierarchy of
agent personas.

The owner runs three connected loops:

1. **Delivery:** understand the current state, choose a ready increment, implement,
   verify and integrate within the delegated authority.
2. **Adaptation:** investigate a material problem with the approach, compare a
   bounded alternative against the current approach, and act on the result.
3. **Learning:** inspect recurring delivery failures and test a change to the
   engineering environment or practice on a further case.

```mermaid
flowchart TD
    O["Authorized objective and acceptance"] --> D["Deliver runnable increment"]
    D --> V["Verify behavior and integration"]
    V --> I["Integrate within authority"]
    I --> N{"Objective complete?"}
    N -->|No| D
    N -->|Yes| H["Present evidence for acceptance"]
    V -->|Structural problem| A["Bounded reassessment"]
    A -->|Evidence supports a change| D
    A -->|Baseline holds| D
    I -->|Recurring pattern| L["Evaluate a practice change"]
    L -->|Retain or reject on evidence| D
```

Each loop has a budget and a legitimate blocked state. Finishing a subtask is a
reason to reconcile progress and continue; an exhausted budget or an unresolved
authority boundary is a reason to stop the affected work. A diagram or skill does
not provide unattended scheduling or automatic session resumption.

## What makes the method useful

- **A recoverable objective:** a fresh worker can find the scope, current revision,
  unresolved obligations, active ownership and next action without the old chat.
- **Minimum sufficient context:** short navigation leads to the governing contracts,
  relevant code and evidence. Existing mandatory project reading still applies.
- **Observable acceptance:** claims are tied to actual behavior on an identified
  revision and environment. Independent expected results help catch shared errors.
- **Adaptation with a reason:** recurring special cases, incompatible components or
  saturated review capacity trigger an investigation with a decision to make.
- **Complexity with a cost:** an extra agent, document, abstraction or service has
  an explicit consumer and a benefit worth its continuing burden.

The [core](methodology/README.md) owns the adopted requirements. Companion guides,
patterns and templates provide implementations. AASE fits existing issue trackers,
CI and review processes; adopters choose an explicit scope and map their existing
records to the method.

## Adapt AASE to your project

Open the target repository in your usual coding agent. Give the agent this
prompt and access to a reviewed AASE revision. No installation is required.

```text
Study Adaptive Agentic Software Engineering (AASE):
https://github.com/grove/adaptive-agentic-software-engineering

Use a reviewed revision as a read-only reference, not a dependency.
Read methodology/README.md, adoption/README.md and
skills/aase-adopt/SKILL.md. Record the AASE revision consulted.

Assess this project's current engineering environment using one representative
real change (or its first intended user journey if it is new). Read its
governing instructions, contracts, work records and relevant checks.
Identify observed constraints and unknowns. Preserve what already works.

Decide what to preserve, adapt, introduce or omit. Prefer project-owned
instructions, skills, workflows, tests, tools and documentation, adapted to
the project's domain and risks. Do not copy the AASE repository or impose a
new process. Preserve existing authority and required assurance.

Recommend one bounded improvement or explain why no change is justified.
State its expected benefit, cost, verification, owner, budget and criteria
for retaining, refining or removing it. Keep this assessment read-only.
```

Review the recommendation. Authorize the smallest useful improvement if one
is justified; the [adoption guide](adoption/README.md) includes a follow-up
prompt and concrete examples. Keep the current approach if it already works.

The agent may recommend selected practices or explicit adoption of the core
for a named scope. Full-core adoption maps its obligations to existing
mechanisms; deliberate variations are recorded instead of claiming
conformance. Neither path requires an AASE-named file or layout.

If the agent cannot read the remote repository, give it a separate read-only
checkout of a reviewed AASE commit outside the target repository. Do not add
AASE as a submodule or runtime dependency just to make the reference available.

## Try AASE on your next real change

No installation or repository restructuring is required. Open your project in
your usual coding agent. Choose a real issue, feature or fix that you can
authorize, and paste the following prompt (fill in the brackets):

```text
Use Adaptive Agentic Software Engineering (AASE) for this objective.
Reference: https://github.com/grove/adaptive-agentic-software-engineering
Read skills/aase-deliver/SKILL.md and consult other relevant reference
procedures as needed. Read methodology/README.md when adopting the full core.
Record the reviewed source revision. Prefer the target project's own
instructions and capabilities over introducing new ones.

Objective: [existing issue or desired observable outcome]
Acceptance: [required behavior and checks, or link to existing criteria]
Scope and budget: [authorized changes, limits, and where to stop]

Read this project's own instructions and current work. Keep its existing
conventions, contracts and review requirements. Identify the most important
obstacle to delivering the objective. Improve the way you work only where
there is an observed problem and the change is within scope. If the current
approach is adequate, keep it.

Own the authorized outcome: deliver working increments, adapt when evidence
challenges the approach, run the applicable checks, and obtain the required
independent review. Preserve enough state to resume without the old chat.
Use the existing issue, branch and PR; do not create a parallel process.

Finish at the authorized endpoint (patch, PR, or integration), or record a
precise blocker. Report actual results, remaining limitations, and whether
any new practice helped enough to retain. Do not invent verification.
```

If the agent cannot access the reference, provide a separate read-only checkout.
The reference skills are usable individually; reading them does not adopt the
full core. For a read-only diagnosis instead of implementation, use
[aase-assess](skills/aase-assess/SKILL.md) and ask for the smallest useful
improvement, without authorizing edits.

The useful result is functioning, verified software or a resolved engineering
decision—not an AASE installation. Try one objective first. Keep changes to
working practices only when they help; do not add artifacts just to conform
to an example. Make improvements discoverable in existing project instructions
or tools when they need to persist beyond this task. See the
[adoption guide](adoption/README.md) for details.

| Your next step | Start here | What you will have |
| --- | --- | --- |
| Understand the method | [Core methodology](methodology/README.md) | A compact operating agreement and vocabulary |
| Improve an existing repository | [Project assessment](assessment/README.md) | Evidence-backed priorities and a bounded first improvement |
| Adopt AASE in new or existing work | [Adoption guide](adoption/README.md), [aase-adopt](skills/aase-adopt/SKILL.md) | A project-specific adoption decision and one useful pilot |
| Give an agent an operational procedure | [Reference skills](skills/README.md) | Six portable procedures to read or adapt |
| Delegate an independent investigation or review | [Specialist responsibilities](agents/README.md) | Four optional reference briefs |
| See a complete worked example | [Examples](examples/README.md) | An objective, runnable checks, review and adaptation decisions |
| Reuse a short record | [Templates](templates/README.md) | Optional objective, evidence, decision and recovery formats |
| Select a practice for a known problem | [Patterns](patterns/README.md) | Conditions, trade-offs and failure modes |
| Learn from actual engineering | [Case studies](case-studies/README.md) | Project-native engineering mechanisms and reported adaptive decisions |
| Test whether a practice helps | [Research protocol](research/README.md) | A comparison that includes failures, cost and uncertainty |
| Trace the intellectual sources | [Source register](references/README.md) | Primary sources, pinned revisions and extraction decisions |

## Reference procedures and specialist responsibilities

The [skills](skills/README.md) and [specialist briefs](agents/README.md) can be
read directly, used for a single assignment or adapted into project-native
instructions. They are not a prescribed roster or an installation bundle.
Keep useful existing capabilities, and add a durable one only when real work
justifies it. For older package-manager users, see
[distribution transition](adoption/README.md#distribution-transition).

## Try the runnable example

With Python 3.11+ and Git, from this repository root:

```sh
python3 examples/delivery/receipt.py
python3 -m unittest discover -s examples/delivery -p 'test_*.py' -v
python3 tools/check.py
```

The [delivery example](examples/delivery/README.md) implements a bounded in-memory
receipt ledger. Its contract-derived cases catch cross-tenant collisions,
conflicting retries and rejection that accidentally changes state. Deliberately
broken variants demonstrate that the checks detect those particular defects.
It is a teaching artifact for bounded, in-memory inventory adjustments.

The final command also checks local documentation links, heading fragments and
skill metadata. [Tool coverage](tools/README.md) states its limits. It cannot judge
engineering quality, enforce permissions or certify adoption.

## Where this comes from

AASE draws on ICM's context organization; Rockstream2's outcome ownership,
verification and reassessment; OpenAI and Anthropic's harness work; Spec Kit and
OpenSpec's explicit intent; Superpowers and BMad's reusable development practices;
and Symphony's operational coordination. It also draws on established engineering
ideas including continuous delivery, design by contract and evolutionary design.

The [extraction and synthesis](references/synthesis.md) explains the tensions and
the choices. These projects have distinct purposes and evolve independently.
Their authors do not thereby endorse AASE. A documented practice or a reported
success is not a controlled demonstration of AASE's effectiveness.

## Contribute evidence and improvements

Start with a concrete failure, use case or confusing instruction. Propose the
smallest change and show what observation would support or reject it. Useful
contributions include a failed adoption, a simpler alternative and a well-scoped
case report. See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[research roadmap](research/roadmap.md).

AASE is distributed under the existing [Apache License 2.0](LICENSE).
