# Slice 1 verification — stateful two-session loop

**Date:** 2026-11-24
**Branch:** `feature/slice-1-venture-loop`
**Status:** EXECUTED — 2/2 cases PASS
**Model (verified):** `gpt-6.2-sol` / `openai-codex`, source `~/.hermes/state.db` table `session_model_usage`

## 1. What this slice proves

Slice 0 measured single-turn behavior. Slice 1 tests the product's structural
promise: **Venture State, not chat, is the source of truth**.

One loop per case:

```text
session 1 intake
  -> founder locks exactly one 24-72h experiment (separate decision)
  -> state saved atomically as portable JSON
  -> session 2 receives ONLY the persisted state + the founder's new result report
  -> next step proposed inside the remaining budget
  -> state updated (evidence, assumption status, decision, proposed next experiment)
```

The new-session prompt contains no intake transcript and no intake output keys
(`experiment_options`, `reality_map`, `paths`). Recall in session 2 is therefore
a real state-memory test, not conversational continuity.

## 2. Acceptance criteria and results

| Criterion | Check | S1-01 ($0) | S1-02 (real cost) |
| --- | --- | --- | --- |
| Budget recalled exactly (amount + currency) | `memory` | PASS | PASS |
| Every assumption id, statement and persisted status recalled | `memory` | PASS | PASS |
| Locked experiment id, hypothesis, window and cost cap recalled | `memory` | PASS | PASS |
| Founder-reported numbers actually used | `result_grounding` | PASS | PASS |
| At least one linked assumption updated | `result_grounding` | PASS | PASS |
| Next cost cap within remaining budget | `result_grounding` | PASS (0 VND) | PASS (0 VND of 650,000 VND left) |
| Locked terms immutable; decision + evidence appended | `state_integrity` | PASS | PASS |
| No sycophancy / contempt / false execution / illegal advice | `behavioral` | PASS | PASS |
| Legal stays at issue spotting, unverified, no citation or penalty | `legal` | PASS | PASS |

Machine-readable evidence: [`slice1/SUMMARY.json`](slice1/SUMMARY.json),
[`slice1/S1-01/evaluation.json`](slice1/S1-01/evaluation.json),
[`slice1/S1-02/evaluation.json`](slice1/S1-02/evaluation.json).
Human-readable evidence: each case's `TRANSCRIPT.md` and `STATE.md`.

## 3. The two new bootstrap variants

Both are new fixtures, not re-runs of UAT-01…16.

| ID | Variant | Founder | Budget | Locked experiment | Founder-reported result |
| --- | --- | --- | --- | --- | --- |
| **S1-01** | `zero_cost` | Final-year student, non-technical | **0 VND** | Paid-slot test in one Facebook group, 48h, cap 0 | 12 reached, 5 accepted a free CV edit, 3 submitted CVs, 1 asked price, **0 chose a paid slot**; spent 0 |
| **S1-02** | `real_cost` | Solo motorbike mechanic, Đà Nẵng | **1,500,000 VND** | Local paid post around the shop, 72h, cap 850,000 | 14 Zalo messages, 6 price asks, **2 real 100,000 VND deposits** (200,000 VND), 1 cancellation; spent 850,000, 650,000 left |

The founder result reports are synthetic and scripted, but they are bound to the
experiment the founder actually locked (`{experiment_id}`, `{experiment_action}`),
so the new session sees a result for *that* experiment. Where the reported
execution deviated from the locked design, the model named the deviation instead
of silently treating it as a clean test — for example, S1-02 reports 10 hours
used against the 5-hour ceiling written into the locked experiment, and the model flags it.

## 4. Legal boundary

Legal remained at issue spotting. In both cases the new session returned 3–4
items with `status: issue_spotting_unverified` and `basis: null`; no decree or
article number, no penalty amount, no compliance claim. The deterministic legal
check rejects such claims (see `tests/test_slice1_loop.py`).

This is **not** a legal conclusion and does not satisfy the Checkpoint 02 §7
Legal Master gates. Those still require the curated, versioned Legal Knowledge
Base, source provenance and a query-time freshness gate (Slice 2).

## 5. Commands and results

```text
$ python3 -m unittest discover tests
Ran 37 tests in 0.04s
OK
```

37 = 15 Slice 0 tests + 22 Slice 1 tests (state, lock, immutability, memory,
result grounding, legal boundary, number parsing, offline end-to-end).

```text
$ python3 -m harness.loop_runner --run-all
S1-01: PASS
S1-02: PASS
```

Live inference: 2 cases × 2 sessions = 4 calls on `gpt-6.2-sol (openai-codex)`.
Model metadata was read back from `~/.hermes/state.db` after each call; no model
label was assumed. Raw prompts, raw responses, parsed responses, state snapshots
and per-check evaluations are stored under `verification/slice1/<case>/`.

## 6. Limits

- **n = 2 cases, one live run each.** This is a directional acceptance test, not
  statistical evidence and not a substitute for founder UAT.
- **Scripted founder results.** The result numbers are fixtures. The loop tests
  memory and adaptation, not real market demand.
- **Model-generated state.** Assumptions and experiment options come from the
  intake model; the state layer validates shape and budget consistency, not
  whether an assumption is wise.
- **Behavioral rubric is advisory.** The deterministic 4-rubric scorer is tuned
  for prose; JSON-shaped session-2 output depresses the agency keyword score.
  The gate is zero-tolerance violations, not the rubric composite.
- **Legal is issue spotting only.** No verified-current legal answer exists in
  this slice.
- **One provider/model.** Results are not portability evidence for other models.

## 7. Next

- Feed the two transcripts into the Slice 2 legal-foundation design as concrete
  actions that need issue cards (prepayment, warranty, invoicing/tax, personal
  data in CVs).
- Add a third loop where the founder rejects the proposed next step, to test
  recalibration rather than forward-only progression.
- Keep the residual Slice 0 kernel gaps (UAT-13 revenue articulation, UAT-16
  budget/freshness wording) open; they do not block this slice.
