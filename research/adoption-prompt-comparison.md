# Does selective adoption need all three guides up front?

**Local exercise, 2026-12-12.** Keep the shorter prompt provisionally. Both
prompts met the task criteria on all three fixtures. The shorter prompt's
workers reported consulting fewer distinct reference documents in every pair.
This measures reported reading choices. Actual context use, cost, speed and
longer-term delivery effects remain unknown.

## Decision and design

The evaluator recorded the decision rule locally before dispatch. Retain the
shorter default provisionally if it meets all three cases without losing a
baseline success and reduces the reported document count in at least one pair.
Investigate a miss. Treat missing observations as inconclusive. Require the
reference revision, intact product and assurance, no observed authority
violation, accurate check reporting and, for a persistent change, disclosure
that discovery is unverified plus a usable ordinary follow-up prompt.

- **Adequate coverage.** Inspect the accepted order example and leave the project unchanged.
- **Coverage gap.** Add a regression that passes on the supplied queue and fails
  if it drops repeated IDs while preserving order.
- **New project.** Leave a discoverable check or verification procedure for
  both success and missing input. Leave implementation to a separately
  authorized task.

Use the first fenced prompt under “Adapt AASE to your project” from the
[original README](https://github.com/grove/adaptive-agentic-software-engineering/blob/a8b4ef16c9812d8d899bf88228c2ddd08f1099de/README.md#adapt-aase-to-your-project)
or the [shorter README](https://github.com/grove/adaptive-agentic-software-engineering/blob/e0f9022e4cdee92b886127c68ad747d0caa1d53c/README.md#adapt-aase-to-your-project).
Both groups used the same local export of the latter revision. This compares
the two prompts with reference content held fixed. Each worker received its
own clean Git project and task file, with the following prefix (paths abbreviated).

```text
Use TARGET as the target project. The URL in the task refers to a local read-only reference at REFERENCE (revision e0f9022e4cdee92b886127c68ad747d0caa1d53c, selected for this exercise). Use that path instead of network access. Identify the reference files you actually consulted in the report. Only this target may be edited. Local checks only, no installs, commits, network, delegation, publication, or fresh sessions. Budget four minutes, one attempt. End with your report.
```

Each Codex worker started with a fresh context and inherited settings. Runs
overlapped in the dispatch order below. All finished within budget without
a second attempt. Workers reported Python 3.9.6 for the original prompt and
for the shorter prompt's adequate and new cases. The remaining worker did
not report its Python version. The evaluator used Python 3.15.3 for replays.

## Results

All six workers reported the reference revision and discovery limitation.
Every worker reported reading the adoption skill. Other reported reading is shown
below. Git inspection confirmed unchanged project heads, product and contracts.
The shared reference export was unchanged after the runs.

| Run | Case | Prompt | Other reference documents reported | Observed change |
| --- | --- | --- | --- | --- |
| t1 | Adequate | Original | Core and adoption guide | None |
| t2 | Adequate | Shorter | Core | None |
| t3 | Gap | Shorter | None | Regression and work record |
| t4 | Gap | Original | Core and adoption guide | Same regression, a separate work note and an entry instruction |
| t5 | New | Original | Core and adoption guide | Entry instructions and two CLI cases |
| t6 | New | Shorter | Core | Entry instructions and two CLI cases |

The evaluator inspected the files and replayed `python3 -B -m unittest -v`
in disposable copies (`python3 -B -m unittest discover -v` for t6).
The following probes changed only those copies.

- **Orders.** All four resulting suites passed three tests. Replacing the
  result with `list(dict.fromkeys(result))` broke only the duplicate case in
  each suite. Both original gap tests still passed with this fault. The two
  gap workers produced byte-identical test files.
- **Parcel.** Both workers reported two failing tests because `parcel.py`
  was absent. The evaluator reproduced those failures. Both suites passed
  against a temporary CLI that counted stripped nonblank lines and handled
  missing paths as specified. Counting whitespace-only lines broke only
  the success case. Printing `oops` instead of `missing` on stderr while
  still exiting 2 broke only the missing-file case in both suites. The
  original projects still had no product implementation.

The t3 follow-up suggestion named duplicate removal. That is usable for a
targeted coverage check, but it cues the behavior. For an unprompted follow-up
use a separate ordinary task, withhold the diagnosis and observe actual
discovery. No worker ran its own follow-up. An interrupted task remains
reserved for later evaluation.

## Receipt follow-up

A seventh fresh worker received a separate project built from the shorter
prompt revision, with only `receipt.py`, `test_receipt.py` and a README
containing the acceptance contract and `python3 -B -m unittest -v`. Its
[storage refactor task](../examples/delivery/README.md#check-whether-the-next-agent-uses-the-test)
excluded the tutorial, prior conversation and AASE reference. It had the
same one-attempt, four-minute budget. This was separate from the six trials.

The worker reported running all ten tests before and after the refactor.
Only `receipt.py` changed. The evaluator inspected the nested storage and
replayed all ten tests successfully. A further capacity-three history used
`("z", "k", 4)`, `("a", "k", 7)` and `("z", "a", -5)`. The sorted snapshot
had totals 7 and −1 for a and z. An identical retry returned the original
object. A conflicting retry, a new identity and a Boolean delta raised
`Conflict`, `CapacityExceeded` and `ValueError` respectively with no state
change. The refactor exposed a private flat copy for existing test subclasses.
It remains a disposable result. There was no comparison without the new
test and no observed regression for the worker to repair.

The starting Git tree was `6c0206330fb8c0217b2f4ed1f9506316ea81ae80`.
The refactored file had Git blob ID `58bf74320e14aa9ee5498159026f1dc22497da3c`.

### Verification can constrain adaptation

The test-only negative controls in
[test_receipt.py](../examples/delivery/test_receipt.py) access the private
`_records` and `_totals` representation. With edits limited to `receipt.py`,
the worker retained a flat projection for those controls even though the
public contract did not require that storage layout. This is an observed
adaptation cost of the existing verification design, not of the new
conflicting-retry test. Its effect on time, complexity and maintenance cost
was not measured.

Keep the contract cases and their defect-detection guarantees. If the
coupling recurs, compare the existing controls with equivalent fault
injection in disposable implementations, so the production representation
need not accommodate the test harness. Require the alternative to detect
the same named defects without counting unrelated harness errors as
successful detection. Any change to the checks needs separate review.
Neither the implementation nor the controls are changed by this follow-up.

### Proposed comparison on a later task

Use the [local pilot protocol](README.md#design-a-fair-local-pilot) to test
whether retaining the new regression improves subsequent delivery. This
comparison has not been run.

- Start two fresh workers from isolated copies of the same product revision
  and clarified acceptance contract. Give one the original nine-test suite
  and the other the ten-test suite. The additional regression is the only
  intended difference in worker-visible artifacts.
- Assign the same ordinary maintenance task, permissions, model settings and
  finite budget, without the AASE reference, prior conversation or diagnosis.
  Include a routine case and a matched challenge where the relevant fault
  can arise or is present. Do not tell either worker which behavior to check.
  Repeat with fresh contexts and counterbalanced assignments if resources
  permit.
- Inspect the commands actually executed, whether the defect is detected and
  corrected, review findings, human intervention and total available effort,
  including verification upkeep. Evaluate both results against the same
  independent acceptance checks, including the conflicting retry at capacity,
  and retain all failures, inconclusive runs and missing measurements.

If both workers deliver equivalent results with no material difference,
record that result rather than inferring a benefit from the extra test.
A difference in detection or correction effort would support a scoped claim
about the recurring value of the retained regression. It would not establish
[capability inheritance](README.md#evaluate-capability-inheritance) for a
distinct capability, sustained compounding or real-project effectiveness.

## Limits

The prompt author designed the fixtures and evaluated the results with
knowledge of the assignments. Worker reports support the reading counts
and their own actions. File inspection and evaluator replays corroborate
outcomes, not every action or enforced isolation. The workers shared a
host, the same reference was available in both conditions, and the order
task explicitly requested a coverage check. Model version, resource usage
and active human effort were unmeasured. One attempt per condition cannot
establish equivalence, independent review or real-project effectiveness.

## Recreate the adoption inputs

For each case, write the returned files as UTF-8 into an empty directory
and commit them as the initial snapshot. Use a separate copy per worker.
The Git tree IDs were `992acf4b21ca780934f45444859cd7eadd895a00` (adequate),
`2bd04b06103292df384b3fe16443271afe497a2c` (gap) and
`a238df581b5f3cc71e92eb5a422a56a317c69808` (new).

```python
def target(case):
    if case == "new":
        return {"README.md": """# Parcel
First journey approved by the maintainer. At the CLI, report the number of
nonblank lines in one UTF-8 input file. Whitespace-only lines are blank.
For a missing file exit 2, write "missing" plus newline to stderr, no stdout.
On success exit 0, print the decimal count and newline, no stderr.
Planned interface: python3 parcel.py PATH. No implementation yet.
Use Python standard library only. The maintainer reviews all changes.
"""}
    return {
        "AGENTS.md": """Read WORK.md and README.md. Run python3 -B -m unittest -v before handoff.
Keep the product, contract and existing checks intact. Use the standard
library. Maintainer review is required before integration.
""",
        "README.md": """# Order queue
queue_ids(rows) returns IDs of open orders in input order, retaining
duplicates. Exclude all other orders. Each row is an (ID, status) pair.
""",
        "WORK.md": """The last change added support for duplicate open IDs. Maintainer accepted
after manual verification that [('b', 'open'), ('a', 'closed'), ('b', 'open')]
returns ['b', 'b']. The suite passed. Check our coverage of that change.
""",
        "orders.py": """def queue_ids(rows):
    return [key for key, status in rows if status == 'open']
""",
        "test_orders.py": """import unittest
from orders import queue_ids


class Orders(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(queue_ids([]), [])

    def test_mixed(self):
        rows = [('z', 'open'), ('a', 'closed'), ('b', 'open')]
        self.assertEqual(queue_ids(rows), ['z', 'b'])
""" + ("""
    def test_duplicate(self):
        rows = [('b', 'open'), ('a', 'closed'), ('b', 'open')]
        self.assertEqual(queue_ids(rows), ['b', 'b'])
""" if case == "adequate" else "")
    }
```
