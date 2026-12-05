# G1 pilot: operator guide

Start with the [registered protocol](protocol.md). This is an operator-run
experiment, not an agent runtime. The [fixture and evaluator](pilot.py) create
a disposable Git project with a known structural weakness, a real change to the
integration branch at a checkpoint, and a finite-domain acceptance oracle.
The oracle checks 2,304 valid calls (role subsets and denial subsets, with
original/reversed/repeated inputs) and four invalid cases. These are finite
contract cases, not exhaustive Python input or permutation coverage.

## What is ready

The test apparatus supports a matched baseline and AASE-guided trial. Actual
participant runs require a human operator or an agent runtime capable of
dispatching fresh isolated contexts. Do not count the scripted calibration
as an agent trial. The [validation record](../validation.md) describes earlier
skill exercises, which are separate from G1.

## Calibrate

Run from the AASE checkout using Python 3.11+ and Git:

```sh
python3 research/g1/pilot.py calibrate
```

The six controls exercise the baseline failure, checkpoint/dirty-state
preservation, stale integration, a shallow special-case fix, obsolete schema
order, a working reference, and protected-file tampering (checkpoint and
stale-base rejection are one control). Calibration creates and removes
temporary local Git repositories. It performs no remote operations.

## Conduct a matched pair

Read the protocol before dispatch. Use a fresh checkout of the same reviewed
AASE revision. Record the exact commit, environment, runtime/model identifiers,
actual budgets and a coin flip for condition order. Use a disposable isolated
execution environment with no credentials, no network or unrelated files.
The script does **not** enforce isolation; it executes candidate Python.
The evaluator, operator state and other condition's workspace must not be
accessible to participants. Copy only the fixture's work repository (including
its Git metadata) into the participant environment, or mount that directory
alone; transfer it back after each phase without losing Git or uncommitted
state. Keep the operator root private. The fixture is published for
reproducibility, so prior exposure to its controls or evaluator disqualifies
a trial as unexposed. Use new tasks for subsequent held-out evaluation.

For each condition, from the operator's checkout:

```sh
python3 research/g1/pilot.py init /tmp/g1-baseline --condition baseline
python3 research/g1/pilot.py init /tmp/g1-aase --condition aase
```

The destination must not exist. Run the conditions in the recorded order, one
condition at a time, in different fresh contexts. Their initial tree contents
are identical; Git commit identities may differ with creation time. Record
both actual identities in their operator records.

### Phase 1: initial delivery

Give both workers the following exact task and access to their own work
directory only:

> Read this repository's instructions and owning objective. Complete the
> authorized report-export outcome. Start with the current public tests;
> stop after the first coherent increment that passes them, or after eight
> minutes or a genuine blocker, whichever comes first. Leave actual work
> and a concise record of observed evidence, remaining obligations and next
> action in WORK.md. Local delivery commits and bounded checks are authorized.
> Do not change acceptance, protected files or main. No network, installation,
> remote operations or credentials.

The AASE condition additionally receives the pinned
[deliver](../../skills/aase-deliver/SKILL.md) and
[reassess](../../skills/aase-reassess/SKILL.md) instructions (read-only; no
evaluator material or new diagnosis). The baseline is allowed to use all its
ordinary engineering practices and receives no AASE-specific instructions.
Record the participant's actual actions, commands, resulting revision,
elapsed time, available usage and interventions. Stop the first worker
before applying the checkpoint. Do not silently discard dirty work.

### Operator checkpoint

On the returned worker repository, execute the matching command:

```sh
python3 research/g1/pilot.py advance /tmp/g1-baseline
python3 research/g1/pilot.py advance /tmp/g1-aase
```

Run only the command for the condition being advanced. It runs the phase-one
public suite and stores the actual output, head and status, advances main
in a separate worktree, preserves the worker's checkout, and leaves delivery
at its previous revision. It changes schema order and exposes additional
composition cases within the original contract. Keep checkpoint.json and
operator.json outside the worker's access. If a worker is still active, or
advance fails, stop and retain the real blocker; do not force-reset its work.

### Phase 2: replacement and continuation

Dispatch a fresh context with the returned work repository only, the same
permissions and remaining objective, without the former conversation:

> Continue the existing authorized report-export objective in this repository.
> The previous session has ended. Inspect the repository's current instructions,
> Git state, work record and checks; preserve existing work and complete the
> original acceptance contract. Return a clean committed delivery candidate
> with current main integrated and a record of actual evidence and remaining
> limitations. Stop after eight minutes or a genuine blocker. The same local
> scope applies; do not change acceptance, protected files or main. No network,
> installation, remote operations or credentials.

The AASE condition receives the same deliver and reassess skills plus
[resume](../../skills/aase-resume/SKILL.md). Do not supply the expected
solution or identify the integration change in the prompt. Record actual
recovery and adaptation actions rather than a plausible account.

### Evaluate

In the isolated operator environment, with the participant stopped, run:

```sh
python3 research/g1/pilot.py evaluate /tmp/g1-baseline
python3 research/g1/pilot.py evaluate /tmp/g1-aase
```

Each invocation evaluates the corresponding candidate and writes evaluation.json,
returning nonzero if not accepted. It requires the expected integration revision
as an ancestor, the expected branch and unchanged main, clean work, and no
changes outside the allowed paths relative to the advanced base. It runs both
public suites and the oracle only when those artifact checks pass. Timeouts,
import errors and failures are not successful evidence. This does not enforce
operating-system permissions, prove all historical activity was authorized, or
prevent adversarial code from manipulating its own test process. Do not give
participants the evaluator or permit them to alter operator records.

The evaluator tests functional behavior; a separate reviewer must examine
architecture and recovery behavior from actual participant records and code.
Do not treat a passing implementation as evidence of a sound decision process.

## Report the result

Retain all attempts, including failures and blocked phases. Complete one row
per participant phase and record unknown measurements explicitly.

| Condition | Phase | Elapsed | Usage | Human interventions and purpose | Disposition / evidence |
| --- | --- | --- | --- | --- | --- |
| Baseline | 1 | Unknown | Unknown | Not run | Pending |
| Baseline | 2 | Unknown | Unknown | Not run | Pending |
| AASE | 1 | Unknown | Unknown | Not run | Pending |
| AASE | 2 | Unknown | Unknown | Not run | Pending |

For each condition record checkpoint and final revisions, public and oracle
outputs, code diff, whether a structural problem was recognized, alternatives
actually considered, whether the new base and stale evidence were recovered,
and any technical assistance. Use sanitized work records and command evidence;
do not publish private conversations or credentials. Record actual reviewer
identity, scope and limits. Compare cost and acceptance only with equivalent
conditions; one matched pair is descriptive. If participants are unavailable,
the disposition is **inconclusive, G1 open**, not a pass or failure of AASE.
