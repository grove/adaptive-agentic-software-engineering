# Contributing to AASE

AASE v0.1 is an evolving proposal. Improve it through a concrete problem and
observable result. Small corrections can go directly to a pull request; a broad
methodology change benefits from a short discussion of the affected rule and
alternative. No separate proposal form is required.

## Make the contribution useful

State who needs the change, which current behavior or instruction is inadequate,
and the smallest correction. Reuse the issue and PR as the record. Link the
owning core rule, affected examples and evidence instead of copying them.

Keep the [core](methodology/README.md) authoritative. A skill, example or template
must not quietly introduce a new requirement. Distinguish a core requirement
from a recommendation and from a provider-specific implementation. When a change
affects authority, acceptance or the checks themselves, obtain independent review
of that change; author self-review does not fill that role.

Write original material and cite primary sources. Identify descriptions as
prescribed practice, reported result, local observation or hypothesis. An
illustrative scenario must be labeled as such. Do not present a designed example
as a project outcome, or a change in the number of PRs as a productivity finding.

Preserve LICENSE and any applicable notices. Check the source's license before
copying code, templates or prose. A link to a third-party project does not import
its license or imply endorsement. Do not manufacture contributor sign-offs,
reviewer approvals or author identities.

## Verify locally

Run from the repository root using Python 3.11+ and Git:

```sh
python3 tools/check.py
```

This is the same entry point used by CI. It runs the documented local-link and
skill checks, checker negative controls and both runnable example test suites. Read
[tool coverage](tools/README.md) before making claims about the result.

For prose changes, also read the changed document as a new adopter: can they find
the next step, distinguish a requirement from an example, and apply it to an
existing project without unnecessary work? For skills, use a fresh context on a
small realistic task. Give the task and artifacts, not the expected diagnosis.
Record the procedure, actual result and limits; see the
[research protocol](research/README.md).

## Review and integration

Keep a PR focused on a complete change. Explain the problem, resulting behavior,
verification and remaining limits. A reviewer should inspect the actual diff,
source attribution, command results and any changed acceptance conditions.
Recheck affected evidence after a material revision.

The repository maintainer controls merging and version publication unless they
explicitly delegate that authority. Requesting or creating a PR does not itself
delegate merge or release authority. Do not change repository protections or
credentials to complete a contribution.

Report broken examples with the exact command, revision, environment and observed
failure. Report limitations in the methodology with the objective, relevant
constraints, practice applied, actual outcome and missing observations. Remove
private transcripts, credentials and personal data from public evidence.
