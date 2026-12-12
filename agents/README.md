# Optional AASE specialist agents

AASE's [core](../methodology/README.md) is platform-independent. The
[six skills](../skills/README.md) describe procedures. These four optional
reference briefs assign bounded responsibilities and make those procedures
convenient to invoke in a separate reasoning context.

| Role | When to use it | Procedure |
| --- | --- | --- |
| [aase-architect](aase-architect.agent.md) | A material structural problem, repeated special cases, failed composition or a costly strategy needs independent challenge | [aase-reassess](../skills/aase-reassess/SKILL.md) |
| [aase-verifier](aase-verifier.agent.md) | A change, correctness claim or acceptance decision needs independent evidence and review | [aase-review](../skills/aase-review/SKILL.md) |
| [aase-performance](aase-performance.agent.md) | A performance or resource claim needs a reproducible measurement, baseline or bounded comparison | [aase-reassess](../skills/aase-reassess/SKILL.md), [aase-review](../skills/aase-review/SKILL.md) |
| [aase-reproducer](aase-reproducer.agent.md) | A reported or intermittent failure needs a minimal real-path reproduction or regression | [aase-review](../skills/aase-review/SKILL.md) |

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
or other qualified agents can fill these responsibilities directly. There is
no required roster of roles. Let the outcome owner choose the work division
and context needed for each assignment; a general-purpose delegate or direct
execution may be a better fit than a predefined specialty. Where independent
assurance is required, retain the actual independence and permission boundaries
regardless of how capable the primary model becomes.

## Use the briefs directly

The four role briefs are plain Markdown with name and description metadata.
Give a qualified human or agent the relevant reviewed brief, procedure,
project contract and assignment. Native custom-agent configuration is optional.
If the project already has an equivalent reviewer or investigator, reuse it.

For recurring assignments, adapt the brief into a project-owned role using the
client's documented configuration. Check its actual discovery, invocation,
context separation and permissions. The reference itself supplies no
isolation or authority. Preserve applicable license and attribution notices
and the source revision. See the
[distribution transition](../adoption/README.md#distribution-transition) for
users of the earlier package-manager integrations.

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

Check that the client actually invokes the assigned reviewer or role, that
the relevant procedure is accessible, and that it returns attributable findings.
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

Use the existing project roles first, or consult a reference brief for a
bounded assignment. Add project-specific expertise only when it helps actual decisions. For example, a database verifier may need
transaction, recovery and differential-query expertise; a frontend verifier
may need accessibility, rendering and browser behavior. Point the specialist
at the project's governing contracts and checks rather than duplicating
them in the role.

If you need a customized role, use the brief as a starting point for a
project-owned definition. Refer to the project's own procedures and governing
contracts rather than requiring access to AASE during normal work. Preserve
applicable attribution/license notices and record the source revision.
Preserve authority boundaries and independent evidence. Do not add permanent
roles or require all specialists for every change.

## Validation and limits

These are reference briefs, not native agent configurations or guarantees of
client isolation. Try one real authorized investigation or review, inspect the
actual separate-context findings and their effect on delivery, and retain
the role only if useful. An independent human or other qualified reviewer is
a valid alternative. There is no automatic scheduling, review approval or
merge authority. See the [validation record](../research/validation.md).
