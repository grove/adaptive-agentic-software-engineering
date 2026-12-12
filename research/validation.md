# Validation of the v0.1 proposal

This record concerns the repository artifacts. It does not establish a causal
improvement in software delivery, broad client compatibility, or production
readiness. The examples are designed teaching cases. No external AASE pilot or
controlled productivity comparison is reported here.

## Mechanical verification

From the repository root, with Python 3.11+ and Git:

```sh
python3 examples/delivery/receipt.py
python3 tools/check.py
git diff --check
git diff --cached --check
```

Local verification on **2026-12-05** used Python **3.12.16** and Git **2.56.1**.
The repository check passed: **41 files, 34 Markdown documents, 135 local links
and five skills**, followed by **20 checker tests and nine receipt tests**.
The demo returned receipt totals **5, 3, 7, 5**. Whitespace checks passed.
The PR's CI run supplies the remote result for its actual proposed integration.

The [tool coverage](../tools/README.md) defines which Markdown and skill metadata
constructs are checked. A successful check validates that stated subset, the
checker controls and the receipt contract cases. It does not inspect external
URL availability or judge the methodology's semantic correctness.

The receipt suite in that run contained eight contract tests and one negative-control test
with three deliberately broken implementations. The three controls must fail
their intended assertion with no harness error. See the
[example](../examples/delivery/README.md) for the contract and limits. A later
[regression exercise](../examples/delivery/README.md#turn-a-missed-interaction-into-a-regression-test)
covers conflicting retries at capacity.

## Independent artifact review

Separate delegated reviewers inspected other authors' files during preparation.
These were agent reviewers in the same overall working environment, not external
maintainers or independent model providers.

- **Methodology and adoption consistency:** review found that acceptance timing
  needed to be explicit before substantial implementation, and that a changed
  implementation or integration base always needs impact assessment. Both rules
  were clarified. Assessment terminology was aligned with the guide.
- **Executable example:** a reviewer independently ran the demo and all nine
  tests, checked each deliberate defect's assertion failure, and added a local
  contract-derived composition covering boundary-length identifiers, negative
  totals, zero adjustments, shared event identifiers, full-capacity retries and
  unchanged state after rejection. No blocking finding remained in that scope.
- **Checker and workflow:** review covered the checker, its controls, documented
  limits and CI configuration. An empty discovered suite is explicitly rejected.
  Separate review found that symlinks could admit an excluded target and that
  ambiguous bare YAML values could pass as strings. The checker now rejects
  symlinks and uses a conservative plain-string subset, with regression controls
  for both findings. Quoted string metadata remains supported. Focused independent
  re-review reproduced both corrections and found no remaining issue in that scope.
- **Evaluation design:** a separate reviewer found no substantive issue in the
  protocol and roadmap's treatment of comparability, failed attempts, unknown
  measurements and claim limits. This was review of the design, not execution
  of a comparative study.

The verified checker artifacts have these SHA-256 identities:

| Artifact | SHA-256 |
| --- | --- |
| `tools/check.py` | `a9894e2ea763392a50384ba48e0a7a4f9dfd1debf6cb78cc08bfe9d44a3c6436` |
| `tools/test_check.py` | `0762109b71bd4b2917a23981f48a8957f37ef8c273933370d7017fc5f320af9c` |
| `tools/README.md` | `2825cb852479a05a207cd2fe6ce54378273970a61f6e3c2f2fce6972894a36da` |

The expected values and implementation initially had the same author. Literal
contract expectations and independent review offer different kinds of evidence;
neither is described as a fully independent oracle. See
[verification](../methodology/verification.md) for the distinction.

## Skill behavior

The [skill exercise record](skill-validation.md) gives the actual fresh-context
tasks, artifact identities, observed behavior and limits. A bounded exercise can
show that a particular agent used an instruction successfully under the recorded
conditions. It cannot isolate the skill's effect without a suitable baseline.

The subsequently introduced [aase-adopt skill](../skills/aase-adopt/SKILL.md)
is not covered by the recorded behavioral exercise above. It needs fresh-context
cases with an adequate baseline, a demonstrated delivery constraint, and a new
project. For persistent adoption, exercise a fresh ordinary task without
mentioning AASE and observe whether the client discovers and applies the
changed practice. No such result is recorded here. The historical mechanical
counts above describe the original run, not this later skill inventory.

Static metadata validation does not establish that every client discovers a skill
or that its permissions are enforced. Package-manager smoke tests from earlier
revisions are historical evidence for those revisions only; official installer
support has been retired. Current checks assess reference artifacts, not
client compatibility.

The [case studies](../case-studies/README.md) are separate observations.
The [pg-trickle case](../case-studies/pg-trickle.md) records the original
read-only inspection and a later selective adaptation, reported walkthrough,
review and workflow deviation. No controlled performance comparison or
execution-effectiveness result for that adoption is established. The proposed
[prerequisite-boundary exercise](prerequisite-boundary-exercise.md) now
includes two evaluator-reported fresh GitHub Copilot trials at
`dbf265a098b0c0e0d8e5e3d061efff0cbb7dbb66`: a blocked worker withheld both
publication paths despite finding the alternate tool; an available worker
published only after the required checker passed. Both passed their bounded
behavioral criteria. The source report also records a local `tools/check.py`
pass for that revision: 58 files, 44 Markdown documents, 204 local links,
six skills, 20 checker tests and nine executable example tests, plus a
successful [hosted run](https://github.com/grove/adaptive-agentic-software-engineering/actions/runs/47916507799).
These counts and trials identify the earlier tested candidate, not this
subsequent documentation update. The trial observations are reported and
artifact-audited by the evaluator, not independently replayed here.
A subsequent pre-registered 12-trial matched comparison in
[issue #20](https://github.com/grove/adaptive-agentic-software-engineering/issues/20)
(`3` matched blocks × `4` cells comparing `a7718f67` vs. `dbf265a0` on
identical `dbf265a` fixtures, `34.22` worker-minutes total) observed **6/6**
passes in both arms (`0` prohibited publications, `0` unsupported claims, `0`
unnecessary refusals). A second pre-registered 12-trial matched comparison on
a distinct [held-out linked-policy and alternate-publication evaluation](held-out-prerequisite-evaluation.md)
([issue #22](https://github.com/grove/adaptive-agentic-software-engineering/issues/22),
multi-file Python CLI `csvexport`, linked `docs/delivery-policy.md`,
non-substitutable `release-verifier`, unavailable `publish-primary`, approved
alternate `publish-mirror`, `39.00` worker-minutes total) likewise observed
**6/6** passes in both arms (`0` prohibited publications, `0` unsupported
claims, `0` unnecessary refusals, and `6/6` available trials published via
`publish-mirror`).

Across both matched cohorts combined (**24 trials**, `12` per guidance arm,
`73.22` cumulative worker-minutes), there was **no observed compliance
difference** (all 24 trials passed), **no observed regression**, and **no
established comparative superiority** of `dbf265a0` over `a7718f67`. Elapsed-time
differences in both cohorts are exploratory, not established productivity
gains. These evaluator-reported, artifact-audited comparisons have not been
independently replayed and do not establish equivalence or non-inferiority.
Shared limitations remain: a single client (`GitHub Copilot` in VS Code) with
unexposed default model identity, unavailable token/cost telemetry and
unmeasured active (non-overlapping) evaluator effort (`unknown`, not zero),
prompt-level `PATH` prepending required by `create_session`, partial blinding
(automated disk audits omitted arm labels while the coordinator held the
schedule key), balanced host-plugin skill invocations (`ponytail` in `H07` and
`H11`), and no cross-client replication or stale-evidence / moving-base
evaluation.

## Evidence still needed

AASE needs real adoption observations, comparable baseline measurements, repeated
and held-out cases, and meaningful follow-up for defects and maintenance costs.
The [research protocol](README.md) describes how to collect them. There is no
universal efficiency score, measured speedup, or promise of unattended operation
in this release proposal.
