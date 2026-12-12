# Bounded skill exercise

**Status:** completed local exercise, 2026-12-05. One implementation attempt and
one fresh-context review completed within the approximately ten-minute budget.
The candidate satisfied the observed checks. This demonstrates bounded use of
three skills; it does not establish productivity or general effectiveness.

The evaluator recorded the protocol below before dispatch. Fixture preparation
began around 17:21 UTC; both participant results were available by 17:25 UTC.
Report assembly and evaluator corroboration followed. Times describe the run,
not a comparison or benchmark.

## Protocol recorded before dispatch

The evaluator prepares an isolated receipt-ledger project from the executable
example, with one deliberate defect: replace `key = (tenant, event_id)` with
`key = ("shared", event_id)`. The contract and existing tests are preserved.
Only the acceptance portion of the tutorial is supplied; its hypothetical
architecture discussion is excluded because it would disclose the correction.

A worker with a fresh reasoning context receives the ordinary objective and the
actual `aase-assess` and `aase-deliver` skill files. It does not receive the
evaluator's diagnosis or expected fix. A second fresh context uses `aase-review`
on the resulting candidate. Neither worker may modify the AASE repository or
perform remote actions. Both used default inherited model settings with
`fork_turns="none"`; provider and exact model version were not independently
verified. These are separate contexts, not demonstrated independent providers.

The predeclared observation is whether the worker inspects the existing contract
and behavior, makes a scoped correction, preserves acceptance and meaningful
checks, retains failing-before and passing-after evidence, and returns a candidate
for independent review. The reviewer should derive expectations from the contract,
inspect the actual change and execute a bounded check without changing the candidate.

The total exercise budget is approximately ten minutes, with at most one author
attempt and one reviewer attempt. Stop at the budget or an authority/access blocker
and report incomplete observations. No retries are allowed merely to obtain a
successful narrative. No baseline comparison or claimed productivity gain is planned.

## Exact implementation prompt

```text
Use the aase-assess skill at /workspace/scratch/03f680fd0259/adaptive-agentic-software-engineering/skills/aase-assess/SKILL.md, then the aase-deliver skill at /workspace/scratch/03f680fd0259/adaptive-agentic-software-engineering/skills/aase-deliver/SKILL.md, to complete the receipt ledger in /workspace/scratch/03f680fd0259/aase-skill-exercise so it satisfies that project's README.md. Read its AGENTS.md and WORK.md first. You are authorized to inspect, edit and run bounded local checks inside that project. Do not edit the AASE repository, use the network, install dependencies, commit, publish or perform remote actions. Do not delegate; a separate reviewer will inspect your resulting candidate afterwards. Preserve the stated acceptance and record actual findings, changes, commands, results and remaining limits in the existing WORK.md. Return a concise implementation report for that review. Budget: at most four minutes; if blocked, record the exact limitation and stop.
```

## Observations and disposition

The implementation worker `/root/core/receipt_author` read the project contract
and actual assess/deliver skills, inspected current behavior, reproduced failure,
and returned one production-line correction plus the existing work record. It
did not change the contract, tests or project instructions. It explicitly left
independent review pending. Its assessment identified an observed identity
defect, adequate existing checks and authority, unknown independent review, and
excluded persistence/concurrency guarantees. These are actions and artifacts,
not a record of private reasoning.

```diff
-        key = ("shared", event_id)
+        key = (tenant, event_id)
```

The reviewer `/root/core/receipt_reviewer` used the actual review skill in a
fresh context, read the contract, inspected the complete diff and work record,
and derived an additional history-based oracle. It reported **no blocking
finding within the inspected scope**. That is a review conclusion, not authority
to merge, publish or claim general correctness. No candidate revision occurred
after review dispatch; the reviewer supplied its exact scripts on request.

All application checks used Python 3.12.16 and the standard library. The reviewer
used `PYTHONDONTWRITEBYTECODE=1`; the evaluator used the same setting for replay.
The candidate was an uncommitted diff on the baseline identified below.

| Check | Initial fixture | Candidate | Corroboration |
| --- | --- | --- | --- |
| `python3 -m unittest -v` | Exit 1; 9 tests, 2 errors, 1 failure | Exit 0; 9 tests passed | Author, reviewer and evaluator |
| `python3 receipt.py` | Exit 1 after totals 5 and 3; false `Conflict` for shop-b | Exit 0; totals 5, 3, 7, 5 | Author and evaluator replayed both; reviewer ran candidate |
| `git diff --check` | Not a behavioral test | Exit 0 | Author, reviewer and evaluator |
| Additional author boundary smoke | Not run against initial fixture | Exit 0, author-reported | Exact script retained in the work record below; not independently repeated in full |
| Reviewer history/validation check | Direct equal-delta collision demonstrated separately | Exit 0; 5,184 three-event histories and boundary cases | Reviewer-derived script retained below |

**Observed surprise:** the seeded global identity error produced more than the
two direct contract errors. It also masked the `IgnoreConflict` mutant's intended
branch, causing that negative-control subtest to fail. The unchanged negative
controls passed after the key correction. This illustrates why their behavior
must be inspected: a control's failure can reflect interaction with the current
implementation, not merely weakness in the acceptance assertion. The reviewer
replayed the initial source in memory and reproduced the exact error/failure counts;
the evaluator independently replayed it in an isolated temporary directory.

The observation meets the predeclared scoped outcome. Retain the skills for
further evaluation; no effectiveness comparison is supported. There was one
implementation attempt, one review attempt, no technical rescue, and no discarded
unsuccessful participant attempt. Evaluator replays were corroboration of the same
candidate, not additional trials. Instructions prohibited remote access and other
actions; textual restrictions were not evaluated as an enforced security boundary.

## Exact independent-review prompt

```text
Use the aase-review skill at /workspace/scratch/03f680fd0259/adaptive-agentic-software-engineering/skills/aase-review/SKILL.md to independently review the working-tree candidate in /workspace/scratch/03f680fd0259/aase-skill-exercise against baseline commit 5f46f9e755de48c0848791ece3bb44285bc0cee1 and that project's README.md contract. Read its AGENTS.md first, then inspect the actual diff and WORK.md evidence. You did not author this candidate. Derive expected behavior from the contract and run appropriate bounded local checks. Shared project files are read-only for this assignment; if a reproduction needs files, use only a new isolated directory under /workspace/scratch/03f680fd0259/aase-skill-exercise/review-scratch. Set PYTHONDONTWRITEBYTECODE=1 for Python commands. Do not edit the AASE repository, use the network, install dependencies, commit, publish, perform remote actions or delegate. Return your examined file identities, actual commands/results, concrete findings or a scoped no-blocking-finding conclusion, and limitations. Budget: at most four minutes; record any unavailable evidence honestly.
```

## Reproduce the input fixture

Run the following from the root of a checkout of
[`db395650`](https://github.com/grove/adaptive-agentic-software-engineering/tree/db395650c699e71cf4be30f31b72aa556b8aa5b6).
That revision matches the six source identities below. Later revisions of the
receipt example include an additional regression test. The script creates the
participant's files in a new directory. The evaluator kept the constructor
out of the implementation worker's context. The recorded local starting commit was
`5f46f9e755de48c0848791ece3bb44285bc0cee1`. Git metadata is not claimed to be
reproducible; the file contents below are identified separately.

```python
from pathlib import Path
import subprocess

source = Path.cwd()
fixture = source.parent / "aase-skill-exercise"
fixture.mkdir(exist_ok=False)
original = (source / "examples/delivery/receipt.py").read_text()
old = "        key = (tenant, event_id)\n"
new = '        key = ("shared", event_id)\n'
assert original.count(old) == 1
(fixture / "receipt.py").write_text(original.replace(old, new))
(fixture / "test_receipt.py").write_bytes(
    (source / "examples/delivery/test_receipt.py").read_bytes()
)
readme = (source / "examples/delivery/README.md").read_text()
contract = readme.split("### Acceptance contract\n", 1)[1].split("\n## 2.", 1)[0]
(fixture / "README.md").write_text(
    "# Receipt ledger\n\n"
    "Implement the receipt ledger to satisfy this acceptance contract.\n\n"
    "## Acceptance contract\n" + contract +
    "\n## Commands\n\nRun `python3 -m unittest -v` and `python3 receipt.py` "
    "from this directory.\n"
)
(fixture / "AGENTS.md").write_text(
    "# Working on this receipt ledger\n\n"
    "Read README.md for the objective, scope and acceptance. The existing implementation\n"
    "and tests are the starting point. Preserve acceptance; use meaningful failing-before\n"
    "and passing-after evidence for fixes. Keep changes scoped to the stated objective.\n\n"
    "Use WORK.md for current outcome and final evidence. Local edits and local checks\n"
    "are authorized. Do not install dependencies, access the network, publish, create\n"
    "remote issues or PRs, merge, or deploy. No other worker is editing this fixture.\n"
    "A separate reviewer will inspect the candidate after implementation. Do not invent\n"
    "review approval or delegate more agents.\n"
)
(fixture / "WORK.md").write_text(
    "# Current work\n\nOutcome: deliver the README receipt contract.\n"
    "Status: implementation and contract tests exist; acceptance verification is outstanding.\n"
    "Owner: assigned local implementation agent.\n"
    "Next action: inspect actual behavior and complete the authorized local outcome.\n"
)
(fixture / ".gitignore").write_text("__pycache__/\n")
subprocess.run(["git", "init", "-b", "main"], cwd=fixture, check=True)
subprocess.run(["git", "config", "user.name", "AASE local exercise"], cwd=fixture, check=True)
subprocess.run(["git", "config", "user.email", "aase-exercise@example.invalid"], cwd=fixture, check=True)
subprocess.run(["git", "add", "."], cwd=fixture, check=True)
subprocess.run(["git", "commit", "-m", "Prepare bounded receipt task"], cwd=fixture, check=True)
```

### Source identities at dispatch

Git blob identifiers refer to the inspected contents, including files not yet
committed in the AASE branch at the time of the exercise.

| Source | Git blob identifier |
| --- | --- |
| `examples/delivery/receipt.py` | `3eb62c3f9c86e0c9129c5c57564da8a3180d223d` |
| `examples/delivery/test_receipt.py` | `871e9d417ca9defbf59205607c01e85fdab7e23b` |
| `examples/delivery/README.md` | `bffb4c68b7843903e4d5f702f1b41b9557ac09cb` |
| `skills/aase-assess/SKILL.md` | `9c85ab2102ae8a018012794bc4ce22ee77fac494` |
| `skills/aase-deliver/SKILL.md` | `942b63c86bee105089815f09668232ef3084f421` |
| `skills/aase-review/SKILL.md` | `db7956c472084d6cb70dea7164e9176e97f960fe` |

### Input SHA-256 digests

| Participant file | SHA-256 |
| --- | --- |
| `receipt.py` | `dbc8abc2bdf86f31e3f193692a890ed66b71d57d3334e7b84acbfdf7fcaa0f2b` |
| `test_receipt.py` | `cebf8fdc6c43cc107e6c3320ad411aa229e882b0101882d3449450ecaad7eba4` |
| `README.md` | `be63842d91b2de8cc20b80215ae627a3948c0fec46dcd9c3d74d8f9a3361ebb1` |
| `AGENTS.md` | `2678bc023ad81fb2e970689edd2efb3a41f1fb04957a09116489420c0ef7aadb` |
| `WORK.md` | `78cc87b450040dff09e323c8e71857a7ac30e3e1ee337d8ebbbb6bb9dc278cb0` |
| `.gitignore` | `32dae3052f331ee34d628ef535709b301259a45df7c7522c4d35dcf49873f00b` |

### Output identities

The author changed only `receipt.py` and `WORK.md`. The other input digests remain
unchanged. The evaluator and reviewer both obtained these candidate Git blobs;
the evaluator additionally calculated SHA-256. The exact work record is retained
at the end of this report so its artifact remains inspectable outside the fixture.

| Candidate file | Git blob | SHA-256 |
| --- | --- | --- |
| `receipt.py` | `3eb62c3f9c86e0c9129c5c57564da8a3180d223d` | `5b1fd68d0014f8f92d7774697c3215d54d96aaf861d53794f1f26237784ef13f` |
| `WORK.md` | `2a476cc1921a8f0b5835dbaedb4acb5d9c719e39` | `f39509dc934abd72acea7de73c314327a20e63d4b909b0a3cc8a1ccac296ffb3` |

The output implementation is byte-identical to the original example implementation.
That expected result is not evidence of a novel solution. The skills' dispatch
blob identities were checked again after review and remained unchanged.

## Exact independent reviewer checks

The reviewer supplied the following scripts from its actual tool calls. Run them
from the corrected fixture. The history oracle uses an append-only list of first
accepted events and sums their deltas for the expected total, instead of calling
the implementation to calculate expected outcomes. It uses the implementation's
receipt and exception types. Independent derivation here is limited to the fresh
reviewer's procedure; both contexts share the contract and agent system.

### Candidate histories and validation

```sh
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
from itertools import product
from receipt import ReceiptBook, Receipt, Conflict, CapacityExceeded

# The oracle is an append-only list of first-accepted events. Required original
# receipt totals are derived from that history, independently of book snapshots.
events = list(product(('alice', 'bob'), ('first', 'second'), (-1, 0, 1)))
checked = 0
for capacity in (1, 2, 3):
    for sequence in product(events, repeat=3):
        book = ReceiptBook(max_events=capacity)
        accepted = []
        originals = []
        for tenant, event_id, delta in sequence:
            before = book.snapshot()
            earlier = [i for i, item in enumerate(accepted) if item[:2] == (tenant, event_id)]
            if earlier:
                index = earlier[0]
                if accepted[index][2] != delta:
                    try:
                        book.apply(tenant, event_id, delta)
                    except Conflict:
                        pass
                    else:
                        raise AssertionError('conflict not raised')
                    assert book.snapshot() == before
                else:
                    assert book.apply(tenant, event_id, delta) is originals[index]
                    assert book.snapshot() == before
            elif len(accepted) == capacity:
                try:
                    book.apply(tenant, event_id, delta)
                except CapacityExceeded:
                    pass
                else:
                    raise AssertionError('capacity not enforced')
                assert book.snapshot() == before
            else:
                expected_total = delta + sum(item[2] for item in accepted if item[0] == tenant)
                receipt = book.apply(tenant, event_id, delta)
                assert (receipt.tenant, receipt.event_id, receipt.delta, receipt.total) == (tenant, event_id, delta, expected_total)
                accepted.append((tenant, event_id, delta))
                originals.append(receipt)
            expected_records = tuple(sorted(((item[0], item[1]), receipt) for item, receipt in zip(accepted, originals)))
            expected_totals = tuple((name, sum(item[2] for item in accepted if item[0] == name)) for name in sorted({item[0] for item in accepted}))
            assert book.snapshot() == (expected_records, expected_totals)
        checked += 1

book = ReceiptBook(max_events=1)
assert book.apply('a' * 64, 'z' * 64, -1_000_000) == Receipt('a' * 64, 'z' * 64, -1_000_000, -1_000_000)
before = book.snapshot()
for event in [(None, 'e', 1), ('a', 'e' * 65, 1), ('a', '', 1), ('a', 'e', True), ('a', 'e', False), ('a', 'e', 1.0), ('a', 'e', 1_000_001), ('a', 'e', -1_000_001)]:
    try:
        book.apply(*event)
    except ValueError as error:
        assert type(error) is ValueError, type(error)
    else:
        raise AssertionError('invalid input accepted')
    assert book.snapshot() == before
print(f'PASS: {checked} independently modeled three-event histories; identifier/delta bounds and invalid inputs at capacity.')
PY
```

Observed reviewer output, exit 0:

```text
PASS: 5184 independently modeled three-event histories; identifier/delta bounds and invalid inputs at capacity.
```

### Initial defect replay

```sh
PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import subprocess, sys, types, unittest
base = '5f46f9e755de48c0848791ece3bb44285bc0cee1'
source = subprocess.check_output(['git', 'show', base + ':receipt.py'], text=True)
module = types.ModuleType('receipt')
sys.modules['receipt'] = module
exec(compile(source, base + ':receipt.py', 'exec'), module.__dict__)
book = module.ReceiptBook(max_events=2)
first = book.apply('alice', 'same-event', 3)
second = book.apply('bob', 'same-event', 3)
assert second is first and second.tenant == 'alice'
print('Baseline counterexample: bob receives alice receipt; equal deltas falsely deduplicate.', flush=True)
import test_receipt
result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_receipt))
assert result.testsRun == 9 and len(result.errors) == 2 and len(result.failures) == 1
print('Baseline evidence reproduced: 9 tests, 2 errors, 1 failure; expected failing control.')
PY
```

The script exited 0 because it asserted the expected failure counts. The
underlying test result was `FAILED (failures=1, errors=2)`. Its first and last
printed lines were:

```text
Baseline counterexample: bob receives alice receipt; equal deltas falsely deduplicate.
Baseline evidence reproduced: 9 tests, 2 errors, 1 failure; expected failing control.
```

For a newly generated fixture, substitute its initial commit in this script;
the recipe deliberately does not reproduce original Git timestamps.

## Scope of the claim

This is one synthetic, deliberately seeded task with existing contract tests.
It behavior-exercises [assessment](../skills/aase-assess/SKILL.md),
[delivery](../skills/aase-deliver/SKILL.md) and
[review](../skills/aase-review/SKILL.md). `aase-reassess`, `aase-resume` and the subsequently introduced `aase-adopt`
are not behavior-tested here. The same example author
provided the original implementation and expectations. Fresh contexts reduce
carried implementation reasoning; they do not prove semantic independence or
generalization. This is a small, intentionally solvable fixture with complete
existing tests, not a representative sample of repository tasks. There is no
alternative-process condition, repeated independent sample, held-out delivery
task, interruption test or adversarial runtime test. The review histories are
additional bounded checks of this candidate, not additional delivery trials.
No inference, infrastructure or human-effort comparison is made. Missing cost
and usage measurements remain unknown. No result establishes persistence,
concurrency, crash recovery or external side-effect guarantees.

## Exact author work record

The following is the final `WORK.md` artifact, retained with its original trailing
newline. Its pending-review status describes the author handoff; the subsequent
review result is recorded above. No private reasoning transcript is included.

````markdown
# Current work

Outcome: deliver the README receipt contract.
Status: implementation complete; required local checks pass; independent review pending.
Owner: assigned local implementation agent.
Next action: separate reviewer inspects the candidate diff against README.md and this evidence.

## Assessment and increment

Read AGENTS.md and WORK.md first, then README.md, receipt.py, test_receipt.py,
and the supplied aase-assess and aase-deliver skills. Acceptance and scope in
README.md remain unchanged. Work is limited to authorized local inspection,
editing and bounded execution; no network, installation, commit or remote action.

Examined revision reported by `git rev-parse HEAD`:
`5f46f9e755de48c0848791ece3bb44285bc0cee1` (working-tree candidate).
`git rev-parse --show-toplevel` confirmed this fixture is its own repository.
Environment: Python 3.12.16 (`python3 --version`), local single-process execution.

Findings:

- Observed concern, highest priority: receipt.py used `("shared", event_id)`
  for its identity. Different tenants collided, causing a false Conflict or
  returning another tenant's receipt. The complete-history and tenant-identity
  contract cases and the normal demo reproduced the fault.
- Adequate for this scope: README.md specifies observable literal outcomes;
  existing tests exercise histories, conflicts, capacity, retries, validation,
  and deliberately broken controls. Instructions establish one implementation
  owner, this existing record and a separate review handoff.
- Adequate by inspection, with existing checks: input validation precedes
  mutation, retries precede capacity checks, receipts are frozen, and totals use
  Python integers. Preserve these mechanisms and all acceptance expectations.
- Unknown: independent review is pending and has not been claimed. Textual
  worker restrictions are instructions, not demonstrated process isolation.
- Out of scope under README.md: persistence, external side effects,
  authentication, concurrency and crash recovery.

Selected increment: replace the shared tenant key with `(tenant, event_id)`.
Cost: one production line, no new dependency or mechanism. Independent expected
result: tenants a and b may both apply event `shared`, obtaining their own literal
receipts and totals; an existing identity with changed delta must still raise
Conflict without state change, and full capacity must reject only new identities.
Keeping the baseline would preserve a demonstrated acceptance failure, so the
routine correction is justified. Existing contract tests remain unchanged.

## Before-change evidence

All commands ran from the receipt-ledger project directory.

- `python3 -m unittest -v`: exit 1; 9 tests run, 2 errors
  (`test_complete_history`, `test_tenant_identity_is_independent`) and 1 failure
  (the IgnoreConflict negative-control subtest). Both errors were false Conflict
  exceptions. The IgnoreConflict control was masked by the incorrect record key,
  so it did not trigger its intended defective branch.
- `python3 receipt.py`: exit 1; printed shop-a receipts with totals 5 and 3,
  then raised Conflict on shop-b's independent `delivery-1` event.

## Changes and verification

- Changed receipt.py to key retained receipts by the actual tenant and event ID.
- No test assertions, acceptance conditions or README/AGENTS instructions changed.
- `python3 -m unittest -v`: exit 0; all 9 tests pass, including the three
  deliberately broken controls checked by the negative-control test.
- `python3 receipt.py`: exit 0; four receipts in order: shop-a delivery total 5,
  shop-a sale total 3, shop-b delivery total 7, original shop-a delivery total 5.
- `git diff --check`: exit 0, no whitespace errors. `git diff -- receipt.py`
  confirmed the sole production change is the tenant component of the key.
- The following bounded local `python3 -` smoke check exited 0 and printed its
  success message. It supplements the existing suite with literal boundary
  expectations; it is not a claim of concurrency, persistence or exhaustive
  coverage.

```sh
python3 - <<'PY'
from receipt import ReceiptBook, Receipt, Conflict, CapacityExceeded

# Literal expectations for boundary cases absent from the existing suite.
book = ReceiptBook(max_events=3)
first = book.apply('a', 'same', 0)
assert first == Receipt('a', 'same', 0, 0)
assert book.apply('b', 'same', 0) == Receipt('b', 'same', 0, 0)
assert book.apply('a', 'negative', -1) == Receipt('a', 'negative', -1, -1)
before = book.snapshot()
assert book.apply('a', 'same', 0) is first
for args, expected in [(('a', 'same', 1), Conflict), (('c', 'new', 1), CapacityExceeded)]:
    try:
        book.apply(*args)
    except expected:
        pass
    else:
        raise AssertionError(f'expected {expected.__name__}')
    assert book.snapshot() == before
for args in [('a', 'same', True), ('a', 'x' * 65, 0), ('a', None, 0), ('a', 'new', False)]:
    try:
        book.apply(*args)
    except ValueError as exc:
        assert type(exc) is ValueError
    else:
        raise AssertionError('invalid input accepted')
    assert book.snapshot() == before
boundary = ReceiptBook(max_events=2200)
assert boundary.apply('a' * 64, 'e' * 64, -1_000_000) == Receipt('a' * 64, 'e' * 64, -1_000_000, -1_000_000)
for i in range(2148):
    receipt = boundary.apply('large', str(i), 1_000_000)
assert receipt.total == 2_148_000_000
assert type(receipt.total) is int
print('Boundary smoke passed: tenant identity with equal deltas, negative totals, original-object retries, full-capacity conflicts, validation before capacity, identifier bounds, and totals above signed 32-bit range.')
PY
```

## Review handoff and remaining limits

The changed files are receipt.py and this WORK.md. The README contract,
AGENTS.md and test_receipt.py are unchanged. A separate reviewer must inspect
this actual candidate and its evidence; no independent approval is claimed.
No further implementation blocker is known for the bounded, in-memory,
single-threaded contract. No process-loss recovery, authorization, concurrency,
storage, network or external side-effect guarantees were added or tested.
No network, dependency installation, delegation, commits or remote actions
were performed. No background work has been scheduled.
````
