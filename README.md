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

**Status: v0.1 proposal.** This repository contains a usable core, adoption tools,
and a runnable worked example. It does not establish that AASE improves productivity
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

## Choose your adoption path

Adopt the principles, adapt the practices, and install only the capabilities
that help. AASE is an engineering methodology with an optional toolkit, not a
repository layout or a process that every project must reproduce.

- **Use individual practices** when a project already has an effective workflow
  and a particular problem needs attention. No full-core adoption is implied.
- **Adopt the core for an explicit scope** when the team wants a common operating
  agreement. Apply its obligations through existing project policies, issues,
  tests and review mechanisms. Record any deliberate variation rather than
  claiming conformance to a rule that is not adopted.
- **Keep the current approach** when it already serves the objective. Adding
  AASE files or agents is not a result in itself.

For an existing project, start with one representative change and identify
where delivery, assurance or continuity actually breaks down. For a new project,
start with a runnable user journey and the checks it needs. Preserve existing
mechanisms that work. Assess first; introduce a small practice, try it on real
work, then decide whether to retain, refine or remove it.

For a read-only adoption recommendation, give your coding agent a reviewed AASE
revision and the following request:

```text
Use aase-adopt from https://github.com/grove/adaptive-agentic-software-engineering
to assess how this project could benefit from AASE. Inspect a representative
change and the existing engineering workflow. Identify what to preserve, adapt,
introduce or omit, and whether the current approach is already adequate.
Recommend one useful pilot with acceptance, cost, verification and a removal
condition. Do not install anything or change the repository yet.
```

See [aase-adopt](skills/aase-adopt/SKILL.md) and the
[adoption guide](adoption/README.md). No installation is necessary to try them.

## Try AASE on your next real change

No installation or repository restructuring is required. Open your project in
your usual coding agent. Choose a real issue, feature or fix that you can
authorize, and paste the following prompt (fill in the brackets):

```text
Use Adaptive Agentic Software Engineering (AASE) for this objective.
Reference: https://github.com/grove/adaptive-agentic-software-engineering
Use aase-deliver and other relevant AASE skills if available.
Otherwise consult skills/README.md in a reviewed AASE revision.
Read methodology/README.md when adopting the full core. Record the source revision.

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

If your agent needs the methodology or cannot access uninstalled skills at the
URL, provide a separate read-only checkout of a reviewed AASE revision and
point it there. The installed skills are self-contained procedures; installing
them alone does not adopt the full core. For a read-only diagnosis instead of implementation, use
[aase-assess](skills/aase-assess/SKILL.md) and ask for the smallest useful
improvement, without authorizing edits.

The useful result is functioning, verified software or a resolved engineering
decision—not an AASE installation. Try one objective first. Keep changes to
working practices only when they help; do not add artifacts just to conform
to an example. See the [adoption guide](adoption/README.md) for details.

| Your next step | Start here | What you will have |
| --- | --- | --- |
| Understand the method | [Core methodology](methodology/README.md) | A compact operating agreement and vocabulary |
| Improve an existing repository | [Project assessment](assessment/README.md) | Evidence-backed priorities and a bounded first improvement |
| Adopt AASE in new or existing work | [Adoption guide](adoption/README.md), [aase-adopt](skills/aase-adopt/SKILL.md) | A project-specific adoption decision and one useful pilot |
| Give an agent an operational procedure | [Agent skills](skills/README.md) | Six portable, separately usable skills |
| Delegate an independent investigation or review | [Specialist agents](agents/README.md) | Four optional specialist definitions |
| See a complete worked example | [Examples](examples/README.md) | An objective, runnable checks, review and adaptation decisions |
| Reuse a short record | [Templates](templates/README.md) | Optional objective, evidence, decision and recovery formats |
| Select a practice for a known problem | [Patterns](patterns/README.md) | Conditions, trade-offs and failure modes |
| Learn from actual engineering | [Rockstream2 field case](research/rockstream2-field-case.md) | Reported adaptation, recovery and a rejected optimization |
| Test whether a practice helps | [Research protocol](research/README.md) | A comparison that includes failures, cost and uncertainty |
| Trace the intellectual sources | [Source register](references/README.md) | Primary sources, pinned revisions and extraction decisions |

## Install the skills (optional)

Installation is optional and does not adopt the methodology. After selecting
useful skills, choose one installation method from your software project's root.
Use the interactive selection or the explicit subset examples in the
[skills guide](skills/README.md); there is no requirement to install all six.

With Node.js 22.20+ and npm:

```sh
npx skills@latest add grove/adaptive-agentic-software-engineering
```

Or with [Agent Package Manager (APM)](https://github.com/microsoft/apm):

```sh
apm install grove/adaptive-agentic-software-engineering
```

APM records the dependency in the project's manifest and lockfile. Review the
source, select the intended skills and coding agents, and pin a reviewed AASE
commit for reproducibility. Use one manager for the same installed skills.
See the [skills guide](skills/README.md) for selection, explicit client targets,
global installation, updates and direct use without a package manager.

## Optional specialist agents

AASE also provides four optional, domain-neutral specialists: architect,
verifier, performance investigator and reproducer. They reuse the existing
`aase-reassess` and `aase-review` procedures to challenge strategies, verify
claims, measure resource use and establish reported failures. The primary
coding agent retains outcome ownership; invoke only the roles that help.

If you installed skills with the skills CLI or manually, use APM from your
project root to add just the role package, for example for Codex:

```sh
apm install grove/adaptive-agentic-software-engineering/agents --target codex
```

If APM also manages the skills, add the role dependency with a separate
`alias` in `apm.yml` as shown in the [agent guide](agents/README.md#install).
The alias keeps the two packages' installation directories disjoint. Pin a
reviewed revision just as with skills. The skills CLI remains skills-only;
you can use the specialists without APM by reading their definitions in
separate contexts. See the [agent guide](agents/README.md) for exact install
and update instructions, delegation, manual configuration, project
specialization and permission limits.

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
