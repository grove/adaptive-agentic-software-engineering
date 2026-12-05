# Adopt AASE through one useful change

AASE is useful when it helps a project deliver a valuable outcome with trustworthy evidence and less avoidable coordination. Start with a bounded piece of real work. Use that work to discover which practices the project needs.

This guide applies the [core methodology](../methodology/README.md). Its steps are recommendations, not additional approval gates. Existing project policies, permissions and the user's authorization govern what an agent may do. The initial methodology is a proposed synthesis; adopting it does not establish a productivity improvement.

## Start with a coding agent

Use a reviewed AASE revision as external reference material. If remote access
is unavailable, keep a separate checkout outside the target repository. One
possible way to prepare that reference is to clone it into a sibling directory
and check out an already reviewed full commit SHA:

```sh
git clone https://github.com/grove/adaptive-agentic-software-engineering.git ../aase-reference
git -C ../aase-reference checkout --detach REVIEWED_COMMIT
```

Replace `REVIEWED_COMMIT` with the actual reviewed SHA. The agent should read,
not modify, that checkout. Use the project's normal workspace and permissions;
the reference checkout is not a submodule, project dependency or grant of
authority. If the agent can read the reviewed source remotely, skip the clone.

### Prompt 1 - assess and adapt

Paste the following into the coding agent opened in your target project.
If using a local reference, supply its path as well.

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

Read the assessment before delegating changes outside existing authority.
Where a pilot is already authorized, it may proceed without another approval.

### Prompt 2 - implement the agreed pilot

```text
Implement the agreed improvement from the AASE assessment within the
authorized scope and budget. Reuse the project's existing instructions,
issue, branch, tests and review process. Keep the resulting capabilities
project-owned and usable without access to AASE. Preserve acceptance,
authority and required assurance.

Exercise the change on the agreed real task, using comparable evidence
where possible. Report actual results, costs, failed attempts and limits.
Recommend whether to retain, refine or remove the practice. Leave a
reviewable change; do not commit, publish, merge or deploy unless authorized.
```

The expected output is a project-native improvement and evidence, not a copy
of the reference. The project's issue or PR should identify the consulted AASE
revision, what changed, why it helps, what was checked and what remains unknown.

## Decide what to adopt

Start with a decision about the project, not a package installation. Read the
core to understand the principles and its adoption boundary. The
[aase-adopt reference procedure](../skills/aase-adopt/SKILL.md) guides this
decision directly; no skill discovery is needed.

Choose whether to use individual practices, explicitly adopt the core for a
named scope, or leave the current workflow unchanged. Individual practices can
be useful without a full-core commitment. When adopting the core, map its
obligations to existing mechanisms and risk policy; record deliberate variations
and resolve conflicts with the responsible authority. Do not equate installing
skills with adopting the core.

For the sampled delivery path, decide what to:

| Decision | Meaning |
| --- | --- |
| Preserve | Keep existing mechanisms that meet the relevant need. |
| Adapt | Improve a local mechanism in place, using project conventions. |
| Introduce | Add the smallest missing practice or optional capability that addresses a demonstrated problem or necessary first-project condition. |
| Omit or defer | Avoid additions with no demonstrated need, defer uncertain benefits to a later case, and identify any remaining required assurance or blockers. |

These decisions are not a checklist of artifacts to create. Existing issue
trackers, CI, review rules, instructions and team conventions may already meet
the need. For an explicit core adoption, omitting a required practice is not the
same as satisfying its obligation through an alternative mechanism.

Record the decision in the current issue, plan or PR if it needs to survive the
session. Choose at most one first improvement or a reason to leave the baseline
unchanged. For a pilot, state the expected benefit, unchanged acceptance and
assurance, comparison conditions, owner, budget and retain/refine/remove
criterion. Consult the reference skills, specialist briefs or templates only
if they help that pilot. Adopt no new layout, dependency or approval gate by
default.

A request for an adoption recommendation does not itself authorize installation
or edits. Implement the bounded change when authorized; use the existing
decision authority for changes outside that scope.

## Make the improvements project-owned

The concrete result depends on the observed constraint. These examples are
candidate interventions, not required artifacts:

| Observed difficulty | Native change to consider | Evidence of usefulness |
| --- | --- | --- |
| Fresh workers miss a domain contract | Add a precise route from the existing agent instructions to its canonical source | A fresh worker locates and correctly applies it |
| A green test suite misses a behavior | Add a real-path regression and an independent expectation to the existing suite | A known defective candidate fails for the intended reason |
| A milestone is repeatedly left half-finished | Improve the existing roadmap procedure and owning work record | A fresh session can reconcile remaining work without duplication |
| Architecture investigations converge too early | Adapt an existing review procedure or use a bounded specialist assignment | A discriminating comparison addresses the actual uncertainty |
| An expensive check delays routine feedback | Improve a local test recipe while preserving required qualification | Comparable acceptance with lower total feedback cost |

Keep durable instructions, tests and tools versioned with the product. A local
skill is useful when a recurring procedure needs more detail than the entry
instructions; it may be informed by a reference skill, but should use the
project's actual contracts, commands, records and permissions. Preserve the
license and applicable notices when copying or adapting reference material.
Avoid a separate AASE directory or an upstream-managed file when the existing
mechanism is sufficient.

For a concrete mature-project example, see the
[pg-trickle case study](../case-studies/pg-trickle.md). Its existing mechanisms
illustrate how the principles can be realized without an AASE dependency.

## Evolve without a recurring AASE dependency

Once the pilot is complete, normal work should be able to continue from the
project's own instructions, tools and issue records. AASE is a reference to
consult again when a real constraint calls for reassessment, not a required
startup read. Retain or remove practices using observed outcomes.

When repeated friction suggests an engineering-environment change, investigate
it through the same bounded delivery and learning loops as product changes.
Use the project's existing review and authority rules. Do not let an agent
unilaterally weaken the checks that judge its own work.

An optional follow-up prompt, when the project has a concrete recurring problem:

> Inspect the recurring delivery difficulty using actual work records. Identify
> whether it arises from context, architecture, tools, checks or coordination.
> Compare keeping the current mechanism with one small local improvement.
> Preserve the acceptance and assurance contract, and evaluate the improvement
> on the next applicable real task within the authorized budget.

## Choose an entry path

| Situation | Start here | First useful result |
| --- | --- | --- |
| Unsure how much AASE to adopt | [Decide what to adopt](#decide-what-to-adopt) | Preserve/adapt/introduce/omit decisions and one useful pilot, or no change |
| An existing project has delivery friction | [Assess the current path](#assess-the-current-path) | One observed constraint and a small improvement tied to real work |
| A new project needs a working foundation | [Start a new project](#start-a-new-project) | A runnable user journey with a clear acceptance check |
| Work repeatedly stops or loses context | [Make continuation recoverable](#make-continuation-recoverable) | A new session can find current work, evidence and its next action |
| A current approach is failing structurally | [Adapt when evidence warrants it](#adapt-when-evidence-warrants-it) | A bounded comparison and a decision about the implementation strategy |

Read the core once to understand the operating model. Load detailed guidance only for the current question. Target repositories may require additional reading; a context budget does not waive those requirements.

## Assess the current path

For an existing project, follow one recently completed or currently blocked change from request through implementation, review, integration and use. Inspect its governing instructions, relevant code, actual commands and retained results. A large repository inventory is rarely the best first step.

Use the [assessment guide](../assessment/README.md) to distinguish observed problems from missing information. Check where time, ambiguity or defects accumulated. Examples include an undocumented test prerequisite, conflicting ownership, a check that did not exercise the public path, or uncertainty about whether a previous run is still active.

Keep useful existing conventions. Identify which document owns each contract and which issue or PR owns current work. Preserve repository layout and entry files unless a demonstrated navigation problem justifies changing them. Linking to a canonical rule often solves more than adding another instruction file.

A suitable first request to an agent is:

> Assess this repository for reliable autonomous delivery using AASE. Inspect one representative change and the current development path. Report observed constraints, missing evidence, and at most three prioritized improvements. Propose the smallest useful improvement, with its cost, verification and rollback. Keep this assessment read-only.

An assessment is a diagnosis. It does not authorize every improvement it identifies. Implement changes already within the user's scope; ask only where a material decision falls outside it.

## Authorize one outcome

Choose a result a user or maintainer can recognize. “A user can export the filtered report as CSV, including an empty report” is easier to verify than “build the export subsystem.” Include relevant constraints such as permissions, supported encodings and maximum data size.

Record the following in the existing issue or plan, or use the [objective template](../templates/objective.md):

- The useful outcome, its boundaries and acceptance examples.
- The contracts that remain binding and the evidence needed for acceptance.
- The accountable delivery owner and how independent evaluation will be obtained.
- Authorized actions, budget and genuine stop or escalation conditions.
- The next runnable increment and current dependencies.

Separate implementation authority from decisions about public guarantees, production operations and release. If routine implementation or integration is already authorized, preserve that delegation. AASE does not require repeated human permission for each task or PR.

## Start a new project

Establish the smallest development environment that can demonstrate one user journey. Give an agent a reliable way to locate the goal, run the project, exercise the relevant behavior and interpret failure. Document actual prerequisites and commands after checking them.

Begin with a short entry guide that routes to existing contracts, work and validation. Add a design decision only when a consequential choice needs to survive the session. Create folders when there is content or a real consumer for them; copying the whole AASE repository into a product is unnecessary.

Deliver through the normal entry point early. For an API, exercise the request and externally observable response. For a CLI, run the command with a representative input. For a UI, inspect the user interaction. Keep an independent expected result where correctness requires it. Internal unit tests support this evidence but do not establish that the ordinary user path works.

For uncertain architecture, first build a bounded experiment that can reject a risky assumption. Record what will cause the team to keep, narrow or abandon the approach. Stop the experiment when its budget expires, and retain the simplest adequate baseline.

## Run the first delivery loop

For a new operating model, start with one small real issue with clear acceptance,
a known verification path, uncontested ownership and a modest delivery budget.
Before relying on a new specialist for required independent assurance, use the
[operational check](../agents/README.md#independence-and-permissions), including
local and remote write permissions where applicable, or a qualified independent
fallback. Exercise actual delivery and recovery on the small issue before
expanding to a multi-component capability. Do not turn adoption into a separate
synthetic test campaign or require every role on the first task.

Use the owner to select the next coherent increment, implement it, obtain the applicable independent evaluation, and integrate within existing authority. Responsibilities can be shared across people and agents; the reviewer must not claim independence from work they authored.

Choose parallel work only when dependencies and ownership are clear. Separate workspaces reduce file collisions, but they do not resolve semantic conflicts. If review or CI is saturated, finish pending work and remove the bottleneck before increasing concurrent implementation.

Scale verification to the changed contract. A text correction may need a focused review and link check. A small application's account-recovery flow may require careful abuse cases, expiry and permission checks. Project size is not a proxy for risk. See [verification](../methodology/verification.md) for evidence selection and limits.

Record commands, actual outcomes and gaps in the PR or existing evidence record. Revalidate affected evidence when the integration revision changes. Keep implementation, verification, qualification and release claims distinct; a merged change is not automatically ready for every deployment.

## Make continuation recoverable

At a material handoff, preserve the objective, current revision, active assignments, completed evidence, unresolved findings and next action. Link to the authoritative issue and PR rather than copying their full contents into a new status report. Use the [handoff template](../templates/handoff.md) only if the existing record lacks this information.

Try a fresh-session walkthrough: can an agent determine what is authorized, what is actually complete, who is still working, and what it should do next? The walkthrough may be read-only. It should not silently claim abandoned work or rerun an expensive campaign.

On resumption, follow [ownership recovery](../methodology/context-and-memory.md#make-recovery-an-engineering-operation). Confirm one authoritative owner before overlapping work or integration. Record unresolved conflicts as blockers and continue unaffected authorized work.

## Adapt when evidence warrants it

Use the [adaptation guide](../methodology/adaptation.md) when repeated specialization, integration failures, resource limits or delivery bottlenecks challenge the strategy. Resolve ordinary known defects directly; they need not become architecture investigations.

For a structural question, obtain an independent explanation before presenting a preferred redesign. Compare keeping the existing approach, consolidating it and a narrow alternative. Choose a small discriminating experiment, preserve the acceptance criteria, and record the decision in the owning work item. A successful local prototype does not establish a general mechanism or justify expanding the authorized scope.

When separate-context investigation or review would help, the optional
[specialist agents](../agents/README.md) can supply reusable role definitions.
Use an architect for structural uncertainty, verifier for independent review,
performance specialist for a material resource question, or reproducer for an
unresolved reported failure. Keep the primary agent's ownership, existing
contracts and checks. Verify actual client isolation and review independence;
invoke only the roles that benefit the task.

## Evaluate the adoption

Before the pilot, use a comparable recent task or current workflow as a baseline where available. Record the comparison limits, acceptance, intended benefit and a reason to retain, narrow or reject the new practice in the existing issue. If no credible comparison exists, record that gap; do not invent a baseline or delay useful delivery just to create one.

For the pilot, record accepted runnable outcomes, independent review findings, rework, active human technical steering (separate from legitimate authorization and mechanical resumption), elapsed delivery time including review and CI waiting, and total available agent and infrastructure effort including unsuccessful attempts. Include incomplete and abandoned work. Missing costs remain unknown. Use the [experiment template](../templates/experiment.md) for a material comparison; one successful pilot establishes feasibility in that setting, not a general productivity gain. Preserve acceptance and assurance; simplify or reject extra delegation that adds cost without a useful observed benefit.

Keep the practice if it solves an observed problem at an acceptable cost. Narrow or remove it if it mainly creates extra documents, ceremony or tooling. Expand to another representative change before adopting a larger operating model.

The [skills](../skills/README.md) and [templates](../templates/README.md) are optional helpers for this process. Use them where they improve an actual decision, then measure whether that improvement survives ordinary work.

## Distribution transition

AASE no longer maintains package-manager integration or installer compatibility
tests for the skills CLI (npx skills) or Agent Package Manager (APM). The
reference procedures remain in the Agent Skills format; discovery by a
third-party tool may still be possible, but is not a supported distribution
contract. Specialist briefs now live directly under `agents/`.

Existing users can continue to consult their reviewed pinned revision; the
[previous distribution documentation](https://github.com/grove/adaptive-agentic-software-engineering/tree/7d92e2e479cce09c30128ad98999dcb876ea2403)
remains in Git history. Before migrating, inspect managed files, manifests,
lockfiles and local changes. Identify what is useful and either retain it as
project-owned instructions or replace it with a simpler native mechanism.
Preserve applicable license notices and record source revisions.

Use the existing manager's documented removal procedure for just the AASE
dependency or selected installed files, after protecting local adaptations.
Keep unrelated dependencies, configuration and skills. Review the resulting
diff, verify that normal project work still functions, and remove stale
references only where they are no longer needed. No automatic migration or
forced uninstall is supplied.
