# Artifact index

| Artifact | Status | Source |
| --- | --- | --- |
| Concept and behavioral contract | Checkpoint 01, 2026-11-23 | [Versioned snapshot](../docs/checkpoints/Really-Ng-You-Serious_v0.1_Checkpoint.md) |
| Architecture and Legal Intelligence blueprint | Checkpoint 02, 2026-11-23 | [Versioned snapshot](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md) |
| Behavioral fixtures (16 UAT cases) | Slice 0, 2026-11-24 | [`fixtures/uat_cases.json`](../fixtures/uat_cases.json) |
| Deterministic rubric evaluator | Slice 0, 2026-11-24 | [`harness/evaluator.py`](../harness/evaluator.py) |
| Blind A/B benchmark evidence | Slice 0, 2026-11-24 | [`verification/results/BENCHMARK_REPORT.md`](../verification/results/BENCHMARK_REPORT.md) |
| Persistent Venture State engine | Slice 1, 2026-11-24 | [`harness/venture_state.py`](../harness/venture_state.py) |
| Two-session loop runner + acceptance checks | Slice 1, 2026-11-24 | [`harness/loop_runner.py`](../harness/loop_runner.py), [`harness/loop_evaluator.py`](../harness/loop_evaluator.py) |
| Slice 1 bootstrap fixtures (2 new variants) | Slice 1, 2026-11-24 | [`fixtures/slice1_cases.json`](../fixtures/slice1_cases.json) |
| Slice 1 loop evidence | Slice 1, 2026-11-24 | [`verification/SLICE1.md`](../verification/SLICE1.md), [`verification/slice1/`](../verification/slice1/) |

The two checkpoints were imported from the named files accompanying the RNY²S design conversation. Slice 0 froze the behavioral contract into 16 fixtures and a blind A/B benchmark; Slice 1 added the persisted venture state and the executed two-session loop (intake → founder lock → new session → result → next step). Legal remains issue spotting only; verified legal answers still depend on the Legal Knowledge Base planned for Slice 2.
