# Field case: Rockstream2, adaptive decisions in actual engineering

**Disposition (2026-12-05):** retain the AASE core and existing skills. Prioritize
actual project delivery and observe decisions as they occur. Do not make the
synthetic G1 exercise a prerequisite or change a project policy for a token
saving that lacks equivalent assurance.

This is a read-only retrospective assessment of public Rockstream2 project
records, not a new AASE participant trial or a claim that AASE caused these
outcomes. Rockstream2 already used related practices before AASE was published.
We examined the named GitHub issue/PR records and selected CI runs; the native
agent traces, local binaries, usage records and raw experiments were not
available to us. The original reviewers are identified in their source
records. This extraction is author analysis, not a new independent review.

## 1. An adaptive decision with a runnable outcome

The [#321 rollout](https://github.com/trickle-labs/rockstream2/issues/321)
and [#323 correction](https://github.com/trickle-labs/rockstream2/pull/323)
contain a real counterexample: an owner recognized a structural gap and
consulted a reference oracle but chose a strategy before receiving separate
architectural and verification findings. The project corrected one paragraph
of its existing skill instead of adding an orchestrator.

The [corrected run and independent disposition](https://github.com/trickle-labs/rockstream2/pull/323#issuecomment-7340195392)
report two fresh owner contexts, actual specialist responses before the
comparison, a further check without another prompt, and recovery of the
remaining obligation from issues/PRs. A contaminated repeat was excluded.
Missing alternate-review fallback and compaction coverage were stated.
The [earlier hold](https://github.com/trickle-labs/rockstream2/pull/323#issuecomment-7339922757)
also reports a 16,000-token Goal stopping at 45,719 accounted tokens; broad
build-directory enumeration consumed budget. Do not interpret the configured
budget as a hard usage cap.

The [uncoached proactive case](https://github.com/trickle-labs/rockstream2/issues/321#issuecomment-7340790406)
is stronger evidence than a deliberately broken small fixture. The owner saw
overlapping runtime proposals even with green checks. It recovered existing
runtime, binding and verification work from closed or overlapping PRs,
tested the combined SQL path, and [reconciled the handoff](https://github.com/trickle-labs/rockstream2/pull/277#issuecomment-7340680695)
into the existing #277 ownership thread instead of starting a duplicate engine.
The report describes a roughly 3m06s owner run with overlapping specialist
investigations, a bounded scratch composition, five W1-G cuts compared against
literal expectations and PostgreSQL, and fixed-delta work controls. Subsequent
independent review caught an observation defect: scale was checked on reference
rows rather than accumulated emitted rows. A test-only correction addressed it.

We verified via GitHub that #323 merged at
`b1a3d38b4407edb6481b4e50466243466f7fd9ea` and its exact push
[Fast](https://github.com/trickle-labs/rockstream2/actions/runs/46846506183)
and [advisory](https://github.com/trickle-labs/rockstream2/actions/runs/46846505998)
runs succeeded. [#277](https://github.com/trickle-labs/rockstream2/pull/277)
subsequently merged at `50e73659fa6390162e9603839528b0f0eac68fdd`; its exact
push [Fast](https://github.com/trickle-labs/rockstream2/actions/runs/46903890395)
and [advisory](https://github.com/trickle-labs/rockstream2/actions/runs/46903889743)
runs succeeded. Its [review record](https://github.com/trickle-labs/rockstream2/pull/277#issuecomment-7348673989)
scopes the 33 focused release tests and remaining SQL-bound work qualification.
CI corroborates integration, not the timing or decision-process observations.

**Transfer:** require actual independent findings before deciding unresolved
material structural questions (C6/C8); make recovery depend on real revisions
and remaining obligations (C2/C7); reuse owned work before creating another
implementation. The existing AASE reassess/resume skills cover these
responsibilities. No new role or rule is justified by this case. There is no
comparable cost baseline, sustained full-milestone measurement or evidence
that installing the AASE skills would reproduce the reported behavior.

## 2. A useful negative result: context reduction

In [#332](https://github.com/trickle-labs/rockstream2/issues/332), Rockstream2
tested moving a large capability evidence inventory out of mandatory
VERIFICATION.md. The [matched comparison](https://github.com/trickle-labs/rockstream2/issues/332#issuecomment-7417888179)
reports two fresh-context reviews on Codex CLI 0.174.0.

| Case | Baseline input tokens | Candidate input tokens | Change | Result |
| --- | ---: | ---: | ---: | --- |
| #413 broad evidence review | 1,299,732 | 991,770 | -23.7% | Both read full inventory; selective loading not tested |
| #417 narrow AVG review | 934,926 | 793,691 | -15.1% | Selective retrieval; missed material verification finding |

In the narrow case non-cached input fell only 4.6%. The baseline reviewer
noticed that equal weights could leave the average unchanged even if the
implementation ignored their magnitude; the candidate did not. The project
did not attribute the miss causally to retrieval. Neither comparison recorded
elapsed time. The [maintainer disposition](https://github.com/trickle-labs/rockstream2/issues/332#issuecomment-7417945535)
retained full reading and stopped further comparisons. The split was not
published. This is an instance of rejecting a plausible efficiency change
because the required no-loss evidence was absent, not proof that progressive
disclosure is globally ineffective.

**Transfer:** AASE's minimum sufficient context is a correctness constraint,
not a target token count. Preserve mandatory reading; test independent
obligation discovery and decision quality as well as cost. Reject an unproven
optimization rather than continuing experiments until a favorable result.

## 3. A small current field assessment: context-cost issue #452

The actual open [#452](https://github.com/trickle-labs/rockstream2/issues/452)
asks for measurement first, not another documentation split. We inspected
main at `b44e6cc51f1137e60dd0e35c69116b2dbdc6e62e`, including the entry
policy's mandatory-reading list, and counted the five exact UTF-8 file
contents retrieved through the GitHub connector.

| Required file | Whitespace-delimited words | UTF-8 bytes |
| --- | ---: | ---: |
| AGENTS.md | 776 | 6,503 |
| DESIGN.md | 6,144 | 48,008 |
| ROCK_STYLE.md | 2,363 | 18,299 |
| VERIFICATION.md | 16,355 | 144,187 |
| DEVELOPMENT.md | 3,407 | 26,673 |
| **Total** | **29,045** | **243,670** |

Reproduce at the [pinned revision](https://github.com/trickle-labs/rockstream2/tree/b44e6cc51f1137e60dd0e35c69116b2dbdc6e62e):
count maximal non-whitespace substrings and the UTF-8 byte length of each of
these files. This is a static measurement, not runtime input consumption.
VERIFICATION.md contributes 56.3% of words and 59.2% of bytes. Client cache,
compaction, repeated retrieval, output and delegation costs are unknown in
this session; the matched historical cases above do not establish cost per
accepted change.

The smallest evidence-backed action is to preserve full reading, avoid broad
build-directory enumeration and reuse unchanged retained context where the
existing policy permits. Collect available per-run usage in the existing #452
and #95 records during ordinary work; if local telemetry is unavailable, stop
the discretionary cost analysis. Do not change loading requirements or build
a dashboard. This recommendation respects the recorded #332 rejection and
#452 scope. No remote or local changes to Rockstream2 were made.

## Next decision

The real project already supplies evidence for feasibility of underlying
adaptive and recovery practices in a specific client and task, including
failures and a rejected optimization. It does not establish AASE adoption
or comparative advantage. A distinct project and one real authorized
increment are the next useful AASE-specific observation. Give its owner the
normal objective and discoverable guidance, not the expected diagnosis;
reuse its existing acceptance, checks and records. Observe the actual result
and avoidable interventions. Compare with a simpler baseline only when that
comparison answers a material decision. Preserve negative results and
limitations. No further experimental apparatus is needed for this next step.
