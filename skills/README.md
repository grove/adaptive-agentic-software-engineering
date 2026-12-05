# Reusable AASE skills

These five skills turn the method into short operational procedures. Each
`SKILL.md` is self-contained so it can be used alone or copied into an agent
client's configured skill discovery directory. Use the target project's actual
instructions and authority. Reading or installing a skill grants no permissions.

| Skill | Use it for | Expected result |
| --- | --- | --- |
| [aase-assess](aase-assess/SKILL.md) | Find constraints on reliable delivery | Evidence-backed priorities and one bounded improvement |
| [aase-deliver](aase-deliver/SKILL.md) | Carry an authorized objective through runnable increments | Verified result or precise blocked state |
| [aase-review](aase-review/SKILL.md) | Review a change independently | Findings, checked revision, executed checks and limits |
| [aase-reassess](aase-reassess/SKILL.md) | Investigate a structural delivery problem | Retain, revise or reject an approach on bounded evidence |
| [aase-resume](aase-resume/SKILL.md) | Recover work after interruption or replacement | Reconciled ownership, evidence and next action |

The [core](../methodology/README.md) defines the method. These skills are optional
adapters, not an agent runtime or a substitute for project policies. They do not
promise background execution, review independence or a separate sandbox. Verify
those properties in the client actually being used.

## Use directly

Check out a reviewed AASE revision. Supply the agent with the relevant skill and
the target repository, objective and existing constraints. For example:

> Read `skills/aase-assess/SKILL.md` in this AASE checkout. Assess the target
> repository for completing its next authorized feature. Inspect actual code,
> instructions and checks; return the highest-priority constraints and the
> smallest useful improvement, with evidence and unknowns.

For an implementation, give `aase-deliver` an already authorized objective. Name
the desired end state, acceptance conditions, time or compute budget, and whether
the delegated action ends in a patch, a PR or an authorized integration. Reuse
the [objective template](../templates/objective.md) only if there is no adequate
existing record.

## Optional installation in a project

Use the skill location supported by your client. The following is an example for
a client configured to discover project skills in `.agents/skills`; the format
does not require every client to use that path.

From the AASE checkout, replace the destination with the actual project path:

```sh
skills_dest=/path/to/project/.agents/skills
mkdir -p "$skills_dest"
test ! -e "$skills_dest/aase-assess" &&
  cp -R skills/aase-assess "$skills_dest/aase-assess" &&
  cp LICENSE "$skills_dest/aase-assess/LICENSE"
```

Inspect an existing skill before updating it; compare the reviewed versions and
preserve project-specific instructions. Keep the directory name equal to the
frontmatter `name`. When redistributing copied skills, include LICENSE and
preserve applicable notices. Record the source commit so later updates are
reviewable. Do not replace a project's entry file or install every skill by
default.

## Compatibility and validation

The files use the [Agent Skills format](https://agentskills.io/specification):
YAML `name` and `description`, followed by Markdown. No tool allowlist, provider
configuration, additional package or orchestration service is required. Clients
that do not support skill discovery can read the file directly.

`python3 tools/check.py` checks this repository's metadata conventions and links.
It is a bounded validator, not a full client compatibility test. The
[validation record](../research/validation.md) describes the behavioral exercises
performed and remaining gaps. Adopters should try a skill on one real objective
before broad rollout.
