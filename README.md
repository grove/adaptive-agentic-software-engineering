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

## Adapt AASE to your project

**No installation, configuration wizard or recurring AASE prompt is required.**

1. Open the project you want to adapt in your usual coding agent.
2. Copy the prompt below into that agent. It authorizes one small improvement
   to the engineering environment, not changes to product behavior.
3. Review the resulting change and its verification. Accept it through your
   normal project workflow, or keep the baseline if no improvement is justified.

```text
Adapt this project to Adaptive Agentic Software Engineering (AASE):
https://github.com/grove/adaptive-agentic-software-engineering

Read methodology/README.md, adoption/README.md and
skills/aase-adopt/SKILL.md from a reviewed AASE revision. Record the revision.
Use AASE as a reference, not a dependency.

Assess one representative change, or the first intended user journey in a
new project. Preserve what works. Identify which practices would help and
make the smallest justified local improvement, or explain why none is needed.

Make the adopted practices discoverable through AGENTS.md (or this coding
agent's actual project entry instructions) and existing project-native skills,
tests and workflows. Keep instructions concise and specific to this project.
Future agents should use them without being told to use AASE.

You may make bounded local engineering-environment edits and run safe local
checks. Preserve existing policies, acceptance, assurance and unrelated work.
Do not install AASE, change product behavior or weaken checks.

Finish at the authorized endpoint: a local reviewable change by default, or a
pull request when requested or already authorized by existing delegation.
Authorization to create a PR includes the necessary scoped commits and branch
push, subject to existing project policies, permissions and explicit
restrictions. Do not merge or deploy without the applicable authority.
Stop the affected work if additional authority is needed.

Verify the improvement and its discoverability in a fresh agent session
with an ordinary task, without mentioning AASE, if supported. Otherwise
report the limitation and give me a prompt to run in a fresh session.
Leave a reviewable change and report what changed, why, actual evidence,
remaining limitations and how to continue normal development.
```

The agent should consult AASE, inspect the project, decide what to preserve,
adapt, introduce or omit, and make the relevant practices discoverable to
future agents. You do not need to decide in advance which skills or patterns
to use. The result might be a small change to existing instructions, a local
test or procedure, or no change at all.

If you only want recommendations before allowing edits, append
"Keep this assessment read-only; propose the change instead." To request a PR
rather than a local change, append "Open a draft PR for the resulting change.
Do not merge it." Use the project's normal workflow and permissions. For more
detail, including unavailable source access and examples, see the
[adoption guide](adoption/README.md).

## Use your coding agent normally

After the adaptation is reviewed and incorporated into your project, use your
coding agent as usual: ask it to fix a bug, implement a feature or investigate
a problem. You do not need to say "use AASE" or provide the reference again.

The project's `AGENTS.md` (or its actual client-specific entry instructions)
routes the agent to the relevant local contracts, procedures and checks.
Existing instructions may already suffice; do not add a redundant file.
AASE is provenance and a reference for future reassessment, not required
reading for every task. A fresh session given an ordinary task should discover
and apply the relevant adapted practices without an AASE-specific prompt.
This depends on the client's actual instruction loading and must be checked,
not assumed from a file's presence.

A read-only assessment alone is not persistent adoption. If the agent could
not make the agreed changes or verify their discovery, resolve the recorded
blocker and review the result before relying on it.

## The operating idea

An authorized objective has stable acceptance conditions and an adaptable plan.
One accountable owner keeps the next useful outcome moving. That responsibility
may be held by a person or agent; it does not require a permanent hierarchy of
agent personas.

The owner runs three connected loops:

1. **Delivery:** understand the current state, choose a ready increment,
   [allocate effort](methodology/README.md#c9-allocate-resources-to-the-work),
   implement, verify and integrate within the delegated authority.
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

## Explore the reference

| Your next step | Start here | What you will have |
| --- | --- | --- |
| Understand the method | [Core methodology](methodology/README.md) | A compact operating agreement and vocabulary |
| Improve an existing repository | [Project assessment](assessment/README.md) | Evidence-backed priorities and a bounded first improvement |
| Adapt AASE in new or existing work | [Adoption guide](adoption/README.md), [aase-adopt](skills/aase-adopt/SKILL.md) | A project-native, discoverable improvement or a justified no-change decision |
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
justifies it. If you want only a task-specific experiment before adapting the
project, see [try AASE on one change](adoption/README.md#try-aase-on-one-change).
For older package-manager users, see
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

### Related engineering research

[Self-Steering Software Engineering](https://github.com/grove/self-steering-software-engineering)
examines when autonomous technical judgment earns its cost, including structural
drift during green builds and the burden of accumulating rules.
[Compounding Engineering](https://grove.github.io/compounding-engineering/)
asks how investments in engineering capabilities change the range of worthwhile
work a team can undertake. [Adaptive Value Creation](https://github.com/grove/adaptive-value-creation) examines how independently
adaptive disciplines exchange changing intent, evidence and decisions when
their capabilities and feedback times change unevenly.
AASE supplies a project-native operating and adoption method; none of
these companions is required to use it. See the
[related research and its limits](references/README.md#related-engineering-research)
and [evaluate capability inheritance](research/README.md#evaluate-capability-inheritance).

## Contribute evidence and improvements

Start with a concrete failure, use case or confusing instruction. Propose the
smallest change and show what observation would support or reject it. Useful
contributions include a failed adoption, a simpler alternative and a well-scoped
case report. See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[research roadmap](research/roadmap.md).

AASE is distributed under the existing [Apache License 2.0](LICENSE).
