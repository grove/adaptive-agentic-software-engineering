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

## Start with one real objective

Choose one change a user needs. Identify its acceptance conditions, the decisions
already delegated, and the evidence that will establish completion. Keep those
in the issue, plan or other record your project already uses. Then ask an agent:

> Assess this repository for the objective below using AASE. Read its existing
> instructions and inspect the actual code and checks. Identify the most important
> constraint on reliable delivery and the smallest justified improvement. Then
> carry out the authorized objective in runnable increments, obtain the required
> independent review, and leave the requested result ready for review. Preserve
> the acceptance conditions and authority boundaries. Record unavailable evidence
> as unavailable. Objective: [describe the outcome and relevant constraints].

That prompt is a starting point. A project needs runnable checks and appropriate
permissions to carry out the work; a prompt cannot supply them.

| Your next step | Start here | What you will have |
| --- | --- | --- |
| Understand the method | [Core methodology](methodology/README.md) | A compact operating agreement and vocabulary |
| Improve an existing repository | [Project assessment](assessment/README.md) | Evidence-backed priorities and a bounded first improvement |
| Adopt AASE in new or existing work | [Adoption guide](adoption/README.md) | One pilot using your current development tools |
| Give an agent an operational procedure | [Agent skills](skills/README.md) | Five portable, separately usable skills |
| See a complete worked example | [Examples](examples/README.md) | An objective, runnable checks, review and adaptation decisions |
| Reuse a short record | [Templates](templates/README.md) | Optional objective, evidence, decision and recovery formats |
| Select a practice for a known problem | [Patterns](patterns/README.md) | Conditions, trade-offs and failure modes |
| Test whether a practice helps | [Research protocol](research/README.md) | A comparison that includes failures, cost and uncertainty |
| Trace the intellectual sources | [Source register](references/README.md) | Primary sources, pinned revisions and extraction decisions |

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
