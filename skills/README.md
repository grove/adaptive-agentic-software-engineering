# Reusable AASE skills

These six reference skills turn the method into short operational procedures.
Each `SKILL.md` can be read independently or used as a starting point for a
project-native procedure. Use the target project's actual instructions and
authority. Reading or adapting a skill grants no permissions.

| Skill | Use it for | Expected result |
| --- | --- | --- |
| [aase-adopt](aase-adopt/SKILL.md) | Adapt AASE to a project | Project-specific adoption decision, authorized discoverable improvement, or no change |
| [aase-assess](aase-assess/SKILL.md) | Find constraints on reliable delivery | Evidence-backed priorities and one bounded improvement |
| [aase-deliver](aase-deliver/SKILL.md) | Carry an authorized objective through runnable increments | Verified result or precise blocked state |
| [aase-review](aase-review/SKILL.md) | Review a change independently | Findings, checked revision, executed checks and limits |
| [aase-reassess](aase-reassess/SKILL.md) | Investigate a structural delivery problem | Retain, revise or reject an approach on bounded evidence |
| [aase-resume](aase-resume/SKILL.md) | Recover work after interruption or replacement | Reconciled ownership, evidence and next action |

The [core](../methodology/README.md) defines the method. These skills are optional
adapters, not an agent runtime or a substitute for project policies. They do not
promise background execution, review independence or a separate sandbox. Verify
those properties in the client actually being used.

For named independent investigators and reviewers, see the optional
[specialist agent definitions](../agents/README.md). They use
these skills rather than duplicate their procedures. The skill collection and specialist briefs are independent references;
neither requires native agent configuration or package installation.

## Read or adapt a procedure

Choose the reference relevant to the present task. Provide your coding agent
the reviewed source revision or the path to a separate read-only checkout.
For example:

> Read `skills/aase-adopt/SKILL.md` in the reviewed AASE reference. Assess
> the target project's current delivery path and recommend the smallest
> useful project-native improvement, or no change. Keep it read-only.

For persistent adoption, use the [default adoption prompt](../adoption/README.md#start-with-a-coding-agent). After adaptation, future agents should discover the local practices through their normal project instructions without being told to use AASE.

For a delivery assignment, provide `skills/aase-deliver/SKILL.md`, the
authorized objective, acceptance, budget and endpoint. A reference skill can
also be read directly in a delegated context. The agent does not need to
discover it through a skill loader.

If a procedure is useful repeatedly, consider adapting it to the target
project's native skill format or instructions. Use local terminology, concrete
commands, acceptance and work records; avoid parallel trackers and duplicate
rules. Retain attribution, the Apache 2.0 license and applicable notices when
copying or adapting material, and record the reviewed source revision.
A project's existing procedures may already meet the need.

No AASE package manager integration is maintained. Projects using previous
distribution mechanisms can consult the
[transition guide](../adoption/README.md#distribution-transition). Retaining the
[Agent Skills format](https://agentskills.io/specification) does not guarantee
client discovery or compatibility.

## Validation and limits

`python3 tools/check.py` checks this repository's metadata conventions, local
links and runnable example. It does not test client discovery, permissions,
execution or independent review. See [tool coverage](../tools/README.md) and
the [validation record](../research/validation.md). Evaluate a reference
procedure or its local adaptation on a real objective before making it routine.
