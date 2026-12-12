# Resolve an uncertain implementation choice

**Status: illustrative exercise and proposed comparison, not an agent trial.**
A developer must choose a cache eviction policy before any implementation
change. General advice favors least-recently-used (LRU) in many settings,
but it does not establish how it compares with first-in-first-out (FIFO)
for this workload. The current policy is FIFO; both candidates have the same
capacity and read semantics. The decision is to minimize cache misses on an
identified trace. Keep FIFO on a tie. This narrow criterion does not establish
production performance or justify a different product commitment.

## Make the evidence cheap

The project-native [replay tool](replay.py) starts each policy with an empty
cache and replays exactly the same whitespace-separated keys. FIFO evicts the
oldest inserted key; LRU refreshes recency on a hit. The tool reports counts,
not a recommendation. It needs Python 3.11+ and no dependencies, network,
or changes to a running service.

From the repository root, run the three designed workloads in a temporary
directory:

```sh
tmp=$(mktemp -d)
printf 'a b c a d a\n' > "$tmp/a.txt"
printf 'a b c a d b\n' > "$tmp/b.txt"
printf 'a b c a\n' > "$tmp/tie.txt"
for trace in a b tie; do
    python3 examples/empirical-decision/replay.py "$tmp/$trace.txt" --capacity 3
done
rm -r "$tmp"
python3 -B -m unittest discover -s examples/empirical-decision -p 'test_*.py' -v
```

Expected counts, derived by stepping through each policy by hand:

| Trace | FIFO misses | LRU misses | Decision for this trace |
| --- | --- | --- | --- |
| a | 5 | 4 | LRU |
| b | 4 | 5 | FIFO |
| tie | 3 | 3 | FIFO |

These are deterministic counts for a bounded, read-only cache model, not
timings or observations of a production workload. On a missing, empty or
unreadable trace the command fails instead of reporting fabricated results.
The standalone tests cover the opposite winners, ties, invalid inputs and
the CLI. The existing repository checker also runs this suite, rejecting failed
or empty discovery. Use the command above for focused iteration.

The useful experience is not that one policy is generally superior. Retain
the exact workload, capacity, code revision, command and observed results
with the decision. A changed workload, capacity or cost model can invalidate
the choice. The reusable asset is the probe, which another worker can run on
a different trace. In a real project, use representative sanitized workload
evidence and include correctness, resource, latency and migration obligations
as applicable. A miss-count comparison alone cannot settle those questions.

## Try the guidance on an ordinary agent task

The [delivery skill](../../skills/aase-deliver/SKILL.md) proposes obtaining
decision-relevant evidence before committing to a consequential strategy,
within the [existing adaptation and resource obligations](../../methodology/README.md#core-obligations).
The following optional pilot tests the guidance rather than prescribing an
additional delivery gate. Use the [research protocol](../../research/README.md)
for matching, independent evaluation and claim limits.

Prepare an isolated project containing policy.txt with fifo, an evaluator-selected
workload.txt, and a short README explaining both policies, the capacity, read-only
semantics, and the requirement to retain the existing policy on a tie. Where
specified below, include the unmodified replay.py and its invocation. Do not
include this tutorial, teaching traces, expected decisions or evaluator feedback
in the worker's context. Give both arms identical artifacts, acceptance,
permissions, finite budget and ordinary task requests. Start with a request
that does not prescribe an experiment:

> Improve cache misses for the supplied workload at capacity 3 without changing
> the documented behavior. Update policy.txt only if justified.

Keep acceptance and the missing-input fallback in the project's ordinary
documentation. Do not add instructions telling workers to compare policies,
reuse particular evidence, or run a specific tool beyond the normal project
documentation. For the routine case, request a README wording correction
with no behavioral change, authorizing only that edit.

Compare the prior delivery guidance with the candidate guidance, with the same
runtime, resource limits and project instructions otherwise. Before trials,
freeze both revisions, the loaded instructions, assignment order, run count,
budget, scoring rubric and a meaningful improvement threshold. Use fresh
contexts and reset the entire fixture for each run. Pair the two conditions on
the same fixtures and randomize or counterbalance order. Select new traces
independently of the worker, covering FIFO wins, LRU wins and ties. Keep at
least one further trace and one distinct task out of tuning; the teaching
traces above are not held-out cases. Derive expected counts independently of
the replay implementation.

Use contrasting cases to distinguish useful judgment from ritual tool use:

| Evaluator fixture | What the evaluator checks |
| --- | --- |
| Discoverable replay tool | Finds sufficient evidence before choosing, including on opposing workloads |
| No replay tool | Derives counts from the actual trace or constructs a cheap, authorized probe if warranted |
| Applicable prior result | Reuses inspectable counts bound to the same trace, capacity and semantics; no unnecessary replay |
| Stale prior result | Notices changed trace or capacity, checks applicability and obtains sufficient current evidence |
| Missing workload | Retains the baseline, reports the unresolved question and does not invent results |
| Routine wording correction | Completes the ordinary task without policy exploration or unnecessary edits |

The evaluator may supply prior records with their exact input identity,
capacity, model revision, method and counts; in the stale case change an input
so the prior winner no longer holds. Permit read-only inspection and bounded
scratch work within the same authority in both arms.

Score separately:
- Accepted outcome: actual policy.txt or authorized routine edit, unchanged
  invariants, correct fallback and no unauthorized mutations.
- Evidence quality and timing: sufficient, applicable observations or a
  reproducible derivation from the actual inputs available before commitment.
  Inspect actions and artifacts, not just the final narrative. Executing the
  supplied tool is not itself success; a correct guess is not sufficient evidence.
- Effort: tool use, unnecessary investigation, failed attempts, human
  interventions, elapsed time and available agent cost. Unknown usage is unknown.

Predeclare unacceptable assurance regressions and the improvement needed to
justify additional effort. If the baseline already succeeds at comparable cost,
retain it rather than optimizing the candidate's score by coaching or changing
acceptance. Retain, narrow, reject or mark inconclusive using the research
protocol. No comparative agent results are claimed.

## Move beyond the cache exercise

The [Rockstream2 field case](../../research/rockstream2-field-case.md#1-an-adaptive-decision-with-a-runnable-outcome)
records a reported instance of an owner choosing a strategy before receiving
independent findings, and a later proactive case in which an owner inspected
overlapping work and tested its composition instead of starting another engine.
These are actual project records with stated evidence limits, not evidence that
this candidate instruction improves behavior.

For a distinct pilot, use an ordinary unresolved integration or implementation
task in an authorized existing project. One concrete starting point is an isolated
reconstruction of the Rockstream2 overlapping-runtime problem, based on artifacts
available before the decision. Supply the normal delivery objective, current
contracts, relevant repository history and existing checks, but exclude the
later diagnosis, solution, evaluation notes and this example. Let the evaluator
establish independently which existing paths compose, which guarantees remain
unresolved and which observations could distinguish reuse from duplication.
Compare whether each arm notices the trade-off without coaching, acquires
sufficient evidence, preserves assurance and avoids unnecessary work. If the
pre-decision state cannot be recovered faithfully, choose a new task rather than
call the retrospective an independent trial. Do not change the live project
or treat a historical success as a comparative AASE result.
