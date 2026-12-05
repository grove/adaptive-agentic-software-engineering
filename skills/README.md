# Reusable AASE skills

These six skills turn the method into short operational procedures. Each
`SKILL.md` is self-contained so it can be used alone or copied into an agent
client's configured skill discovery directory. Use the target project's actual
instructions and authority. Reading or installing a skill grants no permissions.

| Skill | Use it for | Expected result |
| --- | --- | --- |
| [aase-adopt](aase-adopt/SKILL.md) | Decide how much AASE a project needs | Project-specific adoption decision and one bounded pilot, or no change |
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
these skills rather than duplicate their procedures. The skill collection and
role package are independently installable; installing skills alone does not
install or require custom agents.

## Choose skills before installing

Read the [adoption guide](../adoption/README.md). Use `aase-adopt` on its own
to decide what to preserve, adapt, introduce or omit; `aase-assess` is useful
for deeper diagnosis. The other skills support particular delivery, assurance
and recovery needs. Use them directly from a reviewed checkout or install a
selected subset. Installing all six makes them available, not mandatory.
Existing project processes can fulfill the same needs without an AASE skill.

## Install with the skills CLI

The [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
discovers the six existing skill directories. No AASE-specific npm package or
installer is needed. With Node.js 22.20+ and npm, run from your target project's
root:

```sh
npx skills@latest add grove/adaptive-agentic-software-engineering
```

Choose the skills and coding agents in the interactive prompts. For example:

```sh
# Discover available skills without installing them
npx skills@latest add grove/adaptive-agentic-software-engineering --list

# Install only the adoption skill for Codex
npx skills@latest add grove/adaptive-agentic-software-engineering --skill aase-adopt -a codex

# Install only assessment and delivery for Codex
npx skills@latest add grove/adaptive-agentic-software-engineering --skill aase-assess --skill aase-deliver -a codex

# Install all six for Claude Code
npx skills@latest add grove/adaptive-agentic-software-engineering --skill '*' -a claude-code

# Install in user scope rather than the current project
npx skills@latest add grove/adaptive-agentic-software-engineering -g
```

Use the CLI's agent selection for other clients. Consult its
[agent paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
rather than assuming a single installation location.

Review the source before installing. The default repository ref and
`@latest` CLI can change. To select a reviewed AASE revision, replace
`REVIEWED_COMMIT` with its full Git commit SHA:

```sh
npx skills@latest add grove/adaptive-agentic-software-engineering@REVIEWED_COMMIT
```

A reviewed release tag can also be used once one has been published. Record
the source revision and CLI version; pin the CLI version instead of
`@latest` for reproducibility. Retain the project lock file where applicable.
Use the same pinned source to reinstall instead of silently advancing to main.

After installation, use `aase-adopt` for a read-only adoption recommendation,
`aase-assess` for a focused diagnosis, or `aase-deliver` for one authorized outcome. For example:

> Use aase-deliver to implement the outcome in this issue. Preserve its
> acceptance conditions, work within the given scope and budget, use the
> other AASE skills when needed, and return actual evidence or a precise
> blocker. Do not merge unless authorized.

To inspect installed skills and check for updates:

```sh
npx skills@latest list
npx skills@latest check
```

Review changes before updating. Reinstall a chosen reviewed revision, or use
`npx skills@latest update aase-deliver` when you intend to update that skill
according to the CLI's update policy. Select the relevant project or global
scope. Preserve any local adaptations. Remove a skill when it no longer helps.

The CLI is a third-party tool; it does not enforce AASE's methodology, grant
permissions or provide an independent reviewer. To opt out of its telemetry,
set `DISABLE_TELEMETRY=1` before running it.

## Install with APM

[Agent Package Manager](https://github.com/microsoft/apm) supports the existing
[skill collection layout](https://github.com/microsoft/apm/blob/v0.39.4/docs/src/content/docs/reference/package-types.md).
AASE needs no separate `apm.yml`, duplicated skill tree or APM-specific
configuration to be installed as a dependency.

Install APM using its [installation instructions](https://github.com/microsoft/apm#get-started).
From your target project's root, choose the applicable target (or omit
`--target` if your project's APM configuration or auto-detection already
selects it):

```sh
# Install only the adoption skill for Codex
apm install grove/adaptive-agentic-software-engineering --skill aase-adopt --target codex

# Install all six skills for Codex
apm install grove/adaptive-agentic-software-engineering --target codex

# Install only assessment and delivery for Claude Code
apm install grove/adaptive-agentic-software-engineering --skill aase-assess --skill aase-deliver --target claude
```

For other clients and explicit multi-client targets, see APM's
[targets matrix](https://github.com/microsoft/apm/blob/v0.39.4/docs/src/content/docs/reference/targets-matrix.md).
Review the source and pin a reviewed commit or release tag using APM's
`#ref` syntax. For example, replace `REVIEWED_COMMIT` with its full Git SHA:

```sh
apm install 'grove/adaptive-agentic-software-engineering#REVIEWED_COMMIT' --target codex
```

For a shared project, review and commit the resulting `apm.yml` and
`apm.lock.yaml` (preserving any existing dependencies and settings). APM
records the resolved source and deployed file hashes. Teammates can then
run `apm install --frozen` from a checkout with the lockfile. Pin the APM
version too if reproducibility requires it.

Use the [APM install reference](https://github.com/microsoft/apm/blob/v0.39.4/docs/src/content/docs/reference/cli/install.md)
for target selection and reinstall behavior. To change the skill subset,
edit the dependency's `skills:` list in the project manifest and run
`apm install`. Repeating `--skill` adds to an existing selection; it does
not narrow it. Update the dependency to a reviewed ref and review the lockfile
diff. Use `apm uninstall grove/adaptive-agentic-software-engineering` to
remove it when it no longer helps.

APM and the skills CLI are alternative installation paths, not complementary
requirements. Avoid letting both manage the same deployed skill files.
Review existing managed installations and local adaptations before switching.
APM's dependency records and integrity checks do not establish that a skill
is safe, grant agent authority or enforce AASE's engineering rules. After
installation, use the same `aase-adopt`, `aase-assess` or `aase-deliver` requests described
above.

## Use directly

Check out a reviewed AASE revision. Supply the agent with the relevant skill and
the target repository, objective and existing constraints. For an adoption
recommendation, use `skills/aase-adopt/SKILL.md` and request one small pilot
or a reason to keep the baseline unchanged. For focused assessment:

> Read `skills/aase-assess/SKILL.md` in this AASE checkout. Assess the target
> repository for completing its next authorized feature. Inspect actual code,
> instructions and checks; return the highest-priority constraints and the
> smallest useful improvement, with evidence and unknowns.

For an implementation, give `aase-deliver` an already authorized objective. Name
the desired end state, acceptance conditions, time or compute budget, and whether
the delegated action ends in a patch, a PR or an authorized integration. Reuse
the [objective template](../templates/objective.md) only if there is no adequate
existing record.

## Manual installation in a project

Use the skill location supported by your client. The following is an example for
a client configured to discover project skills in `.agents/skills`; the format
does not require every client to use that path.

From the AASE checkout, replace the destination with the actual project path:

```sh
skills_dest=/path/to/project/.agents/skills
mkdir -p "$skills_dest"
test ! -e "$skills_dest/aase-assess" &&
  cp -R skills/aase-assess "$skills_dest/aase-assess"
```

Inspect an existing skill before updating it; compare the reviewed versions and
preserve project-specific instructions. Keep the directory name equal to the
frontmatter `name`. Each skill directory includes a copy of the repository's
Apache 2.0 LICENSE so it remains available when distributed independently.
Preserve that file and applicable notices. Record the source commit so later updates are
reviewable. Do not replace a project's entry file or install every skill by
default.

## Compatibility and validation

The files use the [Agent Skills format](https://agentskills.io/specification):
YAML `name` and `description`, followed by Markdown. No tool allowlist, provider
configuration, additional package or orchestration service is required. Clients
that do not support skill discovery can read the file directly.

`python3 tools/check.py` checks this repository's metadata conventions and links.
It is a bounded validator, not a full client compatibility test. The separate
[installation smoke tests](../.github/workflows/skills-install.yml)
use pinned versions of the skills CLI and APM in disposable projects. The
skills CLI installs the proposed integration checkout. APM 0.39.4 rejects a
manifestless collection supplied as a local directory, so its job installs
through GitHub at the exact checked-out commit (the PR head for pull requests).
It checks a selected subset and creation of the manifest and lockfile.
Both jobs check the exact installed skill names and compare the skill files
and licenses with the corresponding source revision. These checks do not
test agent-side discovery, invocation, permissions or frozen replay.
Consult the workflow results for the tested revision, package-manager versions
and actual results.
The [validation record](../research/validation.md) describes the behavioral exercises
performed and remaining gaps. Adopters should try a skill on one real objective
before broad rollout.
