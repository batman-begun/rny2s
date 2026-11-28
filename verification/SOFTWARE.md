# Software verification

**Status:** Slice 0 behavioral baseline **VERIFIED**; Slice 1 stateful loop **EXECUTED — 2/2 PASS**. The original checks below were run on 2026-11-24. For the later separate-process and rejection follow-up see [process gate](slice1/PROCESS_GATE.md) (47 automated tests reported) and [revision replay evidence](slice1/S1-01/revision/session3.evaluation.json). Real venture UAT is pending.

## Executed checks

```text
$ python3 -m unittest discover tests
Ran 37 tests in 0.04s
OK
```

37 tests = 15 Slice 0 tests (evaluator + fixtures) + 22 Slice 1 tests (state persistence and lock rules, locked-term immutability, budget ledger, memory fidelity, result grounding, legal boundary, Vietnamese money parsing, offline end-to-end loop).

```text
$ python3 -m harness.loop_runner --run-all
S1-01: PASS
S1-02: PASS
```

Live inference: 2 cases × 2 sessions = 4 calls on verified `gpt-6.2-sol (openai-codex)`; metadata read back from `~/.hermes/state.db` table `session_model_usage` after each call. Raw prompts, raw responses, parsed responses, state snapshots and per-check evaluations are stored under `verification/slice1/<case>/`.

```text
$ python3 -m harness.loop_runner --check-only
S1-01: PASS
S1-02: PASS
```

## What is verified vs. not

- **Verified:** JSON state round-trip and atomic save; one-experiment lock with budget check; locked `hypothesis`/`action`/`window_hours`/`cost_cap` unchanged after a result; evidence appended once; decision log appended; revision increments; exact budget/assumption/locked-experiment recall in a state-only second session; next `cost_cap <= remaining budget`; legal claims stay issue-spotting with `basis: null`; zero-tolerance behavioral scan.
- **Not verified:** multi-venture concurrency, state migration across schema versions, crash recovery mid-write on a real filesystem fault, real market demand (founder reports are scripted fixtures), other models/providers, and any verified-current legal answer.

For later runtime slices, verify state transitions and restart persistence, evidence and source lineage, failure behavior when legal data is unavailable or stale, and relevant access and recovery controls. Record exact commands and results with the tested revision.

[Slice 1 verification](SLICE1.md) · [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md) defines UAT and release gates in §7.
