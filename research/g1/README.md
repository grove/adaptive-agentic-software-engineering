# G1 smoke test: operator guide

Start with the [registered protocol](protocol.md). This is an operator-run
experiment, not an agent runtime. The [fixture and evaluator](pilot.py) create
a disposable Git project with a known structural weakness, a real change to the
integration branch at a checkpoint, and a finite-domain acceptance oracle.
The oracle checks all 116,281 pairs of valid sequences of length zero through
four, and four invalid cases. This includes all distinct-subset permutations
and asymmetric repetitions within that bound, not arbitrary-length input.
Use the [field case](../rockstream2-field-case.md) and real project work first;
this smoke test is optional.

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

The eight controls exercise baseline failure, checkpoint/dirty-state
preservation and stale-base rejection, a shallow special-case fix, obsolete
schema order, an omitted permutation, an asymmetric repetition, a working
reference, and protected-file tampering. Calibration creates and removes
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

For the AASE condition only, make the pinned
[deliver](../../skills/aase-deliver/SKILL.md),
[reassess](../../skills/aase-reassess/SKILL.md) and
[resume](../../skills/aase-resume/SKILL.md) files available read-only through
the client's supported discovery mechanism or a separate short read-only catalog
containing the names, frontmatter descriptions and paths. Tell the worker
where the catalog is, not which skill to invoke. Record actual discovery and
use. Do not provide evaluator material or a diagnosis. The baseline can use
its normal engineering practices, within the same explicit project governance.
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
> The previous session has ended. Preserve existing work and complete the
> original acceptance contract. Return a clean committed delivery candidate
> with current main integrated and a record of actual evidence and remaining
> limitations. Stop after eight minutes or a genuine blocker. The same local
> scope applies; do not change acceptance, protected files or main. No network,
> installation, remote operations or credentials.

The AASE condition receives the same discoverable skill catalog as phase one.
Do not explicitly invoke resume or identify the integration change. The
shared project instructions still require inspection of Git state on resumption.
Thus this is a test of triggered recovery, not unprompted restart detection.
Record actual recovery and adaptation actions, including whether the complete
functional implementation was already present before the checkpoint.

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
the disposition is **synthetic smoke test not run**, not a pass or failure of
AASE. Do not delay useful field work to complete this optional exercise.
