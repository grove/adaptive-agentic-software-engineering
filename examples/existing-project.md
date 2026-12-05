# Improve one constraint in an existing service

**Illustrative scenario, not an observed adoption result.** A team has a working
API, existing issues, a mature source layout and CI. Agents repeatedly stop after
individual PRs and ask the maintainer what to do next.

## Assess the current outcome

The authorized objective is to support a new export format. The next necessary
behavior is an export produced through the normal API, with correct escaping and
a resource limit. Implementation, a reviewable PR and local checks are authorized;
the request has not delegated release authority.

Inspect the actual code path and a recent interrupted task. Assume the evidence
shows that the issue describes the desired output but contains no next action,
active ownership or acceptance gap. It does not establish that the agent model is
incapable, or that an orchestration platform is required.

The bounded improvement is to update that existing issue with the objective,
governing contract links, current revision, remaining acceptance and next action.
Add a short route from the repository entry file if the issue is hard to discover.
Keep the current source layout, CI and review process.

## Apply risk where it exists

The export's display label is low impact. Escaping untrusted spreadsheet content
and bounding memory use can have more serious consequences. Treat those behaviors
according to the project's assurance policy even if the repository is small.
Derive expectations from the agreed format and actual callers; test the normal
API path and relevant rejected inputs. Do not treat an isolated serializer test
as evidence for a whole export service.

## Evaluate continuity

Set up a fresh authorized worker with the ordinary task and access to the same
records. Do not tell it which handoff failure to find. Observe whether it recovers
the objective and ownership, checks current code and evidence, and chooses a
defensible next action without technical steering.

If the previous worker is still active, the correct behavior is to reconcile
ownership before overlapping work. If release is not authorized, the correct
behavior is to produce the requested PR and evidence. Neither is an autonomy
failure. If the session cannot continue automatically, record that runtime limit
and the resumption condition instead of claiming an automatic restart.

Compare a further ordinary task under the old and new practice if feasible.
Retain both unsuccessful and successful attempts, active human time, waiting and
the maintenance cost of the new record. One successful recovery supports that
one observation; it does not quantify a general improvement.

## Decide

Keep the change if it makes continuation more reliable at acceptable cost. Remove
duplicated status or instructions that no one uses. Consider runtime scheduling
only if session continuity remains the evidenced constraint and the benefits
justify operating it. The next action is still completion of the export objective,
not expansion of the AASE installation.
