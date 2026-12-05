# Optional AASE specialist agents

AASE's [core](../methodology/README.md) is platform-independent. The
[six skills](../skills/README.md) describe procedures. These four optional
agent definitions assign bounded responsibilities and make those procedures
convenient to invoke in a separate reasoning context.

| Role | When to use it | Procedure |
| --- | --- | --- |
| [aase-architect](.apm/agents/aase-architect.agent.md) | A material structural problem, repeated special cases, failed composition or a costly strategy needs independent challenge | [aase-reassess](../skills/aase-reassess/SKILL.md) |
| [aase-verifier](.apm/agents/aase-verifier.agent.md) | A change, correctness claim or acceptance decision needs independent evidence and review | [aase-review](../skills/aase-review/SKILL.md) |
| [aase-performance](.apm/agents/aase-performance.agent.md) | A performance or resource claim needs a reproducible measurement, baseline or bounded comparison | [aase-reassess](../skills/aase-reassess/SKILL.md), [aase-review](../skills/aase-review/SKILL.md) |
| [aase-reproducer](.apm/agents/aase-reproducer.agent.md) | A reported or intermittent failure needs a minimal real-path reproduction or regression | [aase-review](../skills/aase-review/SKILL.md) |

The primary coding agent remains the outcome owner. It implements directly or
delegates ready work, evaluates the returned findings and continues within its
authority. The architect investigates alternatives; the verifier challenges
actual behavior and evidence. The performance specialist measures costs and
resource behavior; the reproducer establishes a failure and a useful regression
case. None owns the outcome or approves its own work. Invoke a specialist only
when the assignment benefits from its focus or independence. A routine known
fix with an adequate regression needs neither a new reproducer nor an architect;
a non-performance change with no material resource risk needs no benchmark
campaign. An ordinary qualified reviewer can cover overlapping concerns. Humans
or other qualified agents can fill these responsibilities without installing
anything. Installing all four roles does not require invoking all four.

## Install

### APM: skills and optional agents

Install [Agent Package Manager](https://github.com/microsoft/apm#get-started).
From the target project's root, use one reviewed source revision for both
packages. Replace `REVIEWED_COMMIT` with the full SHA of that revision.

**If you want APM to manage both skills and roles**, install the skills first
(for Codex):

```sh
apm install 'grove/adaptive-agentic-software-engineering#REVIEWED_COMMIT' --target codex
```

Then add the following entry to the existing `dependencies.apm` list in your
project's `apm.yml`, without replacing its existing dependencies or settings:

```yaml
    - git: https://github.com/grove/adaptive-agentic-software-engineering.git
      path: agents
      ref: REVIEWED_COMMIT
      alias: aase-agents
```

Run `apm install --no-frozen --target codex` to resolve the new dependency
and update the lockfile. For Claude Code, choose `--target claude`
instead on both installs. If APM already manages the skills, add the aliased
entry to the existing manifest and run the second install only. Use the same
reviewed revision for both packages.

The alias is required when using the repository-root skill package and its
agent subpackage together: APM 0.39.4 rejects nested package installation
directories. The [manifest schema](https://github.com/microsoft/apm/blob/v0.39.4/docs/src/content/docs/reference/manifest-schema.md)
describes the object form and `alias` field. Do not add the role dependency a
second time without the alias.

**If you installed the skills with npx or manually**, install the roles alone:

```sh
apm install 'grove/adaptive-agentic-software-engineering/agents#REVIEWED_COMMIT' --target codex
```

Use `--target claude` for Claude Code. The role package is a separate
[APM package](apm.yml) with no dependency on the skill collection; it does not
request new skills or change their selection. Install at least
`aase-reassess` and `aase-review` for the corresponding roles; installing the other skills is optional and depends on the outcome owner's needs.

The single source for each role is its Markdown agent definition under
`.apm/agents/`. APM translates these definitions into the client's format.
For the two targets exercised by this repository's installation checks:

| Client | Skill location | Agent definitions |
| --- | --- | --- |
| Codex | `.agents/skills/` | `.codex/agents/<role>.toml` |
| Claude Code | `.claude/skills/` | `.claude/agents/<role>.md` |

The package deploys all four definitions, using the role names in the table
above. With manual installation, select only the role files you need.

See APM's [target matrix](https://github.com/microsoft/apm/blob/v0.39.4/docs/src/content/docs/reference/targets-matrix.md)
for other targets. A supported skill target does not necessarily support
agent definitions. Only the two outputs above are checked here; actual
client loading and invocation must be checked in your environment.

Review generated files and the manifest/lockfile diff. Preserve existing
local agents and configuration; do not overwrite a customized role with the
same name. Commit the reviewed manifest and lockfile in a shared APM-managed
project and use the existing frozen install procedure for teammates. Pin the
APM version when reproducibility matters (the smoke checks use 0.39.4).
To update, change the package ref in the manifest and review the resulting
lockfile and deployed changes; keep role and skill revisions compatible.
Remove just the optional role dependency through APM when no longer useful.
Do not let two managers control the same files.

### If you use npx skills or no package manager

The [skills CLI installation](../skills/README.md#install-with-the-skills-cli)
installs skills, not native custom agents. Continue to use it for selected
skills if preferred. Use APM only for the optional role package, or read the
relevant linked agent definitions directly in separate sessions. This combination
does not give the two managers ownership of the same files.

No APM or separate role package is required to apply the methodology. If
you prefer manual native configuration, obtain the relevant Markdown definitions
from a reviewed checkout. For [Codex custom agents](https://developers.openai.com/codex/subagents),
create one project-local TOML file per role in `.codex/agents/` using its
frontmatter name and description as string fields and its Markdown body as
the multiline `developer_instructions` string. For
[Claude Code subagents](https://code.claude.com/docs/en/sub-agents), copy the
Markdown definitions to the respective `.claude/agents/<name>.md` files.
Review the effective client settings. Preserve the [Apache 2.0 license](LICENSE)
and applicable notices when redistributing these definitions; record the
source revision. Do not install over existing agents of the same name.

## Use the specialists on real work

Use the project's existing objective and acceptance record. A primary agent
using [aase-deliver](../skills/aase-deliver/SKILL.md) can delegate a scoped
architectural investigation, review, performance measurement or failure
reproduction when it is useful. Give a
delegate the target repository, exact revision, owning contract, task,
permitted tools and budget; avoid supplying the desired conclusion.
For example:

> Deliver the authorized objective in issue #42. Read this project's
> instructions. If a material problem challenges the strategy, obtain an
> independent assessment from aase-architect before selecting an alternative.
> Obtain the required independent review from aase-verifier (or another
> qualified reviewer) before integration. Give each specialist the actual
> contract, revision, evidence, scope and budget. Use their findings to
> continue within the original authority.

For a review alone:

> Ask aase-verifier in a fresh independent context to review this PR against
> its actual base and acceptance conditions. Do not change shared files or
> approve or merge it. Return findings, executed checks and evidence gaps.

For structural uncertainty alone, ask aase-architect to examine the
observation and contract, compare retaining the current approach with a
narrow alternative and return a bounded investigation. The owner chooses
the next action. Read [adaptation](../methodology/adaptation.md) and
[verification](../methodology/verification.md) for the governing methods.

For a suspected performance regression (illustrative assignment):

> Ask aase-performance to compare the current and previous reviewed revisions
> on the existing representative workload. Keep outputs and guarantees equal;
> define the metric, workload, environment, budget and decision criteria before
> running. Return the observed measurements, variability, commands, limits and
> the next useful action. Do not implement an optimization.

For a reported bug (illustrative assignment):

> Ask aase-reproducer to reproduce the failure described in the existing issue.
> Derive the expected result from the contract, preserve the original failure,
> minimize the case in authorized scratch, and return a regression candidate
> that fails for the intended reason, or a precise non-reproduction report.
> Do not change shared files or implement a fix.

Give any resulting patch, test or benchmark evidence to the owner for normal
verification and integration. Authorship of a reproduction or measurement
harness does not make its author an independent reviewer of that artifact.
The verifier can assess the resulting claims when required; do not automatically
launch every other specialist.

### Independence and permissions

Use a separate reasoning context and do not pass the author's private
implementation reasoning when it would bias the investigation. Give the
reviewer sufficient governing context, raw evidence and actual code. A
separate context reduces inherited assumptions; it is not by itself an
independent oracle or proof of review quality.

Check that the client actually discovers and invokes the named role, that
its underlying skill is accessible, and that it returns attributable findings.
Use enforced read-only access to shared work where possible, with authorized
isolated scratch for reproductions. In Codex, custom agents inherit parent
permissions; role prose does not enforce a separate sandbox. None of the
definitions sets model, credentials, tools, approval policy or sandbox
configuration. Do not broaden permissions or claim independence merely
because a role file exists. If native delegation is unavailable, use a
separate authorized review session or human reviewer. Missing required
independent review blocks affected integration, not unrelated work.

Before relying on a newly configured specialist for required independent
assurance, perform a small operational check in the actual client. Use an
existing bounded review or an isolated known counterexample, with the contract,
exact revision and raw evidence but not the expected finding. Inspect actual
role discovery, separate-context invocation, skill access, effective permissions
and attributable findings tied to the examined revision. Check shared-work
integrity and the effective read-only boundary using safe disposable controls
where authorized; an unchanged checkout alone does not prove enforcement.
Record the client/version, material configuration, executed actions, observed
result and limits in the existing PR or issue. Recheck material changes to
that setup; do not repeat a separate ceremony for every PR. If independence or
required isolation is not established, use an independently qualified reviewer
instead. This is a scoped operational check, not a productivity experiment.

## Adapt to your project

Use the generic roles as they are first. Add project-specific expertise only
when it helps actual decisions. For example, a database verifier may need
transaction, recovery and differential-query expertise; a frontend verifier
may need accessibility, rendering and browser behavior. Point the specialist
at the project's governing contracts and checks rather than duplicating
them in the role.

If you need a customized role, create a separately named project-owned
definition using the generic brief as a starting point. Keep the installed
base package managed by its owner or remove it if redundant. Preserve
applicable attribution/license notices and record the source revision.
Use the same underlying AASE skill rather than copying its procedure into
the role. Preserve authority boundaries and independent evidence. Do not
add permanent roles or require all specialists for every change.

## Validation and limits

The [installation workflow](../.github/workflows/skills-install.yml) exercises
the optional agent package alongside the existing skill distribution paths.
It checks deployed role identities and instructions, and that installing
the roles does not replace the existing skills or project instructions.
Consult the exact revision's CI results for observed outcomes. Installation
and parsing are not evidence of independent agent behavior. Try one real
authorized investigation or review, inspect the actual separate-context
findings and their effect on delivery, and retain the roles only if useful.
There is no automatic scheduling, review approval or merge authority.
