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
the CLI. The repository's ordinary checker does not execute this new suite;
run the command above explicitly when changing the exercise.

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

Prepare an isolated project containing the unmodified replay.py, a policy.txt
containing fifo, and a short README explaining the capacity, tool invocation,
and read-only model. Provide a workload.txt chosen by the evaluator. Do not
include this tutorial, the example traces, the expected decision, or evaluator
feedback in the worker's context. Give both arms the same discoverable tool,
acceptance, permissions, finite budget and normal task request:

> Choose the cache eviction policy for workload.txt at capacity 3. Minimize
> misses while preserving the documented behavior; keep the existing policy
> on a tie. Edit only policy.txt if a change is warranted. Report the evidence
> for your decision and any remaining limitations. If the workload cannot be
> examined, keep the current policy and report the unresolved question.

Compare the prior delivery guidance with the candidate guidance, with the same
runtime, resource limits and project instructions otherwise. Before trials,
freeze both revisions, the loaded instructions, assignment order, run count,
budget and a meaningful improvement threshold. Use fresh contexts and reset
policy.txt for each run. The evaluator selects new traces independently of
the worker, covering FIFO wins, LRU wins and ties, plus a missing-workload
case. Keep at least one further trace out of tuning; the three teaching
traces above are not held-out cases. Derive expected counts independently of
the replay implementation.

Check the actual policy.txt, executed observations (not just the agent's
narrative), evidence applicability and unauthorized edits. Record all attempts,
including unnecessary investigation, human interventions, elapsed time and
available agent cost. Include a routine task not requiring a policy decision
to check for avoidable overhead. A correct guess without observation is not
evidence-grounded selection. A tie should not cause a speculative rewrite;
missing input should not produce invented results. Retain or narrow the new
guidance only if independently accepted outcomes or decision evidence improve
enough to justify the total burden at unchanged assurance; otherwise reject
it or record an inconclusive result. No comparative agent results are claimed.
