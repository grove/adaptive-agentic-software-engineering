# Adopt AASE through one useful change

AASE is useful when it helps a project deliver a valuable outcome with trustworthy evidence and less avoidable coordination. Start with a bounded piece of real work. Use that work to discover which practices the project needs.

This guide applies the [core methodology](../methodology/README.md). Its steps are recommendations, not additional approval gates. Existing project policies, permissions and the user's authorization govern what an agent may do. The initial methodology is a proposed synthesis; adopting it does not establish a productivity improvement.

## Start with a coding agent

### 1. Open your project and paste this prompt

Open the target repository in your usual coding agent (not the AASE
repository). Start with the project's normal workspace and permissions.
The same prompt works for an existing project or a new one.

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

The prompt delegates the assessment, selection of one useful improvement,
bounded local edits and safe checks. The agent should do these within the
stated limits without asking you to choose a template, skill or directory
structure. It should not invent work to make the project look like AASE.
If you want advice only, append:

> Keep this assessment read-only; propose the change instead.

If you want a PR instead of a local change, append:

> Open a draft PR for the resulting change. Do not merge it.

A request to create a PR delegates the necessary scoped commits and branch
push when consistent with existing policies and permissions. Existing delegation
may already cover this endpoint; tool access alone does not. Respect explicit
restrictions, required pre-push checks and publication boundaries. If any of
these prevent a PR, leave the local change and report the precise blocker.

If you later approve a specific recommendation, tell the agent:

> Implement the recommended improvement within the original limits, verify
> that future agents can discover it from the project's normal instructions,
> and leave the change reviewable.

### 2. Review and incorporate the result

Expect a concise report of the inspected work, the consulted AASE revision,
what to preserve, adapt, introduce or omit, the actual change and checks,
and anything that remains blocked or unverified. The agent should identify
the local entry instructions and the mechanisms they lead to. If no useful
change is justified, a no-change decision is a valid result.

Review the diff and applicable independent review and checks. Incorporate
the change through your normal workflow. Without PR authorization, the default
endpoint is a local change. PR creation is not authorization to merge or deploy.
No AASE-specific artifact is mandatory, and adapting selected practices does
not imply conformance to the full core.

### 3. Start using your coding agent normally

For your next real engineering task, open a fresh session in the project and
ask for the work as you usually would. Do not mention AASE, paste its prompt
again or require the agent to read the upstream reference. The project carries
the adopted knowledge through its own instructions, skills, tools and checks.

If the adoption agent could not test a fresh session, use the ordinary task
it recommended to exercise the changed practice. See
[verify discovery](#verify-discovery-in-a-fresh-session) for a lightweight
procedure and what to look for.

### If the agent cannot access AASE

If the coding agent has no remote repository access, provide a separate
reference checkout outside the target project. For example, from the project
root, if the sibling directory does not already exist:

```sh
git clone https://github.com/grove/adaptive-agentic-software-engineering.git ../aase-reference
```

Review the reference you intend to use; if pinning a previously reviewed
commit, run `git -C ../aase-reference checkout --detach REVIEWED_COMMIT`
with its actual SHA. Supply the reference path in the adoption prompt.
The agent reads the reference and records the exact revision; it does not
modify it. This is not a submodule or target-project dependency. If the
agent can read the reviewed reference remotely, no clone is needed.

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
| Retire or simplify | Compare removing an existing discretionary practice or replacing it with an adequate native capability; preserve governing commitments and required assurance. |

These decisions are not a checklist of artifacts to create. Existing issue
trackers, CI, review rules, instructions and team conventions may already meet
the need. For an explicit core adoption, omitting a required practice is not the
same as satisfying its obligation through an alternative mechanism.

Record the decision in the current issue, plan or PR if it needs to survive the
session. Choose at most one first improvement or a reason to leave the baseline
unchanged. An improvement can be subtractive; see the
[adaptation guide](../methodology/adaptation.md#direct-learning-at-a-constraint). For a pilot, state the expected benefit, unchanged acceptance and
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

### Use the project's entry instructions

For a durable adoption, inspect the instructions the target coding client
actually reads. Usually this is the root `AGENTS.md`, possibly with scoped
instructions in subdirectories; other clients may use an equivalent entry
file or configuration. Use the existing mechanism. If it is already adequate,
leave it unchanged; if none exists and discoverability is a real need, create
the smallest entry guide supported by that client.

Keep it concise. Establish the relevant default working behavior and route
agents to the canonical local contracts, current work, skills, checks and
review rules. In particular, make the trigger for the changed practice
discoverable in the context where it applies. A link to AASE by itself does
not establish a working procedure.

For example, if a project already has a regression-testing guide but agents
miss it when fixing bugs, a short project-native instruction might be:

> For a bug fix, reproduce the failure through the affected public interface
> and use the existing regression-testing guide to choose the applicable
> checks. Record observed results in the owning issue or PR.

Use the actual local guide and commands; this example is not a mandatory
AASE section or a substitute for existing policies. An optional provenance
link and reviewed source revision can be recorded in the existing decision
or change record, without instructing every agent to consult AASE.

Keep durable instructions, tests and tools versioned with the product. A local
skill is useful when a recurring procedure needs more detail than the entry
instructions; it may be informed by a reference skill, but should use the
project's actual contracts, commands, records and permissions. Preserve the
license and applicable notices when copying or adapting reference material.
Avoid a separate AASE directory or an upstream-managed file when the existing
mechanism is sufficient.

### Verify discovery in a fresh session

Verify the specific improvement through the ordinary client entry point.
Choose a small, representative task that should trigger the changed practice,
using only the authorization needed for that task. Open a fresh agent session
without the adoption conversation, upstream reference or hints about the
expected procedure. For example, for the regression guide:

> Investigate the bug in this issue and identify the smallest fix and the
> checks needed to demonstrate it. Do not edit files yet.

Distinguish what the observation establishes:

| Claim | Evidence |
| --- | --- |
| Discovery | The fresh worker actually finds the relevant local instructions. |
| Applicability | It selects and interprets the relevant contracts, practices and checks correctly. |
| Execution | It applies them in authorized work; actual actions and results are inspected. |
| Effectiveness | Comparable observations show useful improvement at equivalent acceptance and assurance. |

A read-only walkthrough can establish discovery and applicability for that
task, not execution of a changed delivery procedure or improved outcomes.
For execution, use a bounded authorized real task and inspect the actual result.
A separate context does not by itself establish independent review. These are
distinct claims, not mandatory maturity levels or an adoption certification.

Record the client, task, actual instruction discovery, behavior and limits
in the existing work record. If the agent misses the practice, fix the local
navigation or client setup only within scope, then check again. If the client
cannot open a fresh session, report that discovery is unverified and give the
user the ordinary prompt to try next. Do not claim implicit adoption solely
because a file was written.

For a concrete mature-project example, see the
[pg-trickle case study](../case-studies/pg-trickle.md). Its existing mechanisms
illustrate how the principles can be realized without an AASE dependency, and
how an actual local adaptation can reveal gaps in the reference guidance.

### Choose a practice already suited to the problem

The [Patterns of Compounding Engineering field guide](https://grove.github.io/patterns-of-compounding-engineering/)
contains optional implementations of several AASE concerns. For a missed
decision or constraint, see
[verified retrieval](https://grove.github.io/patterns-of-compounding-engineering/patterns/verified-retrieval.html).
For repeated intervention, see
[earned delegation](https://grove.github.io/patterns-of-compounding-engineering/patterns/earned-delegation.html).
For weak independent checks or a proposed replacement, consider
[executable invariants](https://grove.github.io/patterns-of-compounding-engineering/patterns/executable-invariants.html)
or [differential verification](https://grove.github.io/patterns-of-compounding-engineering/patterns/differential-verification.html).
For process learning, try
[investigation to skill](https://grove.github.io/patterns-of-compounding-engineering/patterns/investigation-to-skill.html)
or [retire the workaround](https://grove.github.io/patterns-of-compounding-engineering/patterns/retire-the-workaround.html).

Select by observed need; do not install a library or copy another procedure
when the project's existing mechanism works. AASE's core owns its obligations;
the field guide provides choices and examples, not additional requirements.

## Evolve without a recurring AASE dependency

Once the reviewed adaptation is incorporated and discoverable, normal work
should continue from the project's own instructions, tools and issue records.
Explicit AASE invocation is unnecessary. AASE is a reference to consult again
when a real constraint calls for reassessment, not a required startup read.
Retain or remove practices using observed outcomes.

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

Begin with a short entry guide (usually AGENTS.md, or the client's equivalent) that routes to existing contracts, work and validation. Add a design decision only when a consequential choice needs to survive the session. Create folders when there is content or a real consumer for them; copying the whole AASE repository into a product is unnecessary.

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

Map [the owner's allocation decision](../methodology/README.md#c9-allocate-resources-to-the-work) to the controls the client actually exposes. For example, a fixed-model team can still automate routine checks and reserve specialist time for unresolved questions.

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

For persistent adaptations, include the [fresh-session discovery check](#verify-discovery-in-a-fresh-session) in the relevant evidence. A local change may be ready for review while this check remains outstanding; do not claim verified adoption until the relevant evidence exists.

Keep the practice if it solves an observed problem at an acceptable cost. Narrow or remove it if it mainly creates extra documents, ceremony or tooling. Expand to another representative change before adopting a larger operating model.

The [skills](../skills/README.md) and [templates](../templates/README.md) are optional helpers for this process. Use them where they improve an actual decision, then measure whether that improvement survives ordinary work.

## Try AASE on one change

This is an optional experiment for someone who has not yet adapted a project.
It is not a prompt to use for routine development after adoption. If you want
to see how the delivery procedure behaves on a single authorized task without
committing to a persistent workflow change, use the following prompt.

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

Review the actual result and consider whether any local practice warrants
persistent adaptation. The default [adoption prompt](#start-with-a-coding-agent)
is the route for making a lasting project-native improvement.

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
