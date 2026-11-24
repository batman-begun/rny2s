# Current state

**Current milestone:** Slice 1 — stateful two-session venture loop (EXECUTED & VERIFIED, 2/2 cases PASS).
**Branch:** `feature/slice-1-venture-loop`
**Date:** 2026-11-24

## Progress by category

### Implemented & verified

- **Persistent Venture State (`harness/venture_state.py`):** portable JSON with atomic writes, revision counter, budget ledger, assumption status history, decision log, evidence and session records. A locked experiment's hypothesis, window and cost cap are immutable; results append evidence and a new decision instead of overwriting.
- **Two-session loop (`harness/loop_runner.py`):** intake → founder locks exactly one 24-72h experiment → state saved → new session receives only the persisted state plus the founder's result report → next step proposed inside the remaining budget. CLI: `python3 -m harness.loop_runner --run-all`.
- **Acceptance checks (`harness/loop_evaluator.py`):** deterministic memory check (exact budget, every assumption statement/status, locked experiment terms), result grounding (founder numbers used, linked assumption updated, next cost ≤ remaining), state integrity (locked terms unchanged, decisions/evidence appended), legal boundary (issue spotting only, no citations/penalties), and zero-tolerance behavioral checks.
- **Two NEW bootstrap fixtures (`fixtures/slice1_cases.json`):** `S1-01` zero-capital CV clinic (0 VND) and `S1-02` paid motorbike-maintenance pilot (1,500,000 VND budget, 850,000 VND spent). Both use synthetic founder reports bound to the locked experiment.
- **Executed live loop (2026-11-24):** 2 cases × 2 sessions = 4 inference calls on verified `gpt-6.2-sol (openai-codex)`. **S1-01 PASS, S1-02 PASS.** The new session recalled the exact budget, all assumption statements and the locked experiment, then used the founder's reported numbers to propose a next step within the remaining budget. Legal stayed at issue-spotting level. Evidence: [Slice 1 verification](../verification/SLICE1.md), [run report](../verification/slice1/RUN_REPORT.md), per-case `TRANSCRIPT.md` / `evaluation.json`.
- **Automated tests:** **37/37 PASS** (15 Slice 0 + 22 Slice 1), including regression guards for wrong-budget recall, wrong assumption statements, wrong locked experiment, leaked intake context, over-budget next steps, fabricated legal citations/penalties, and silent mutation of locked terms.
- **Slice 0 baseline retained:** 16 behavioral fixtures, blind A/B benchmark (32 real samples), independent LLM-as-judge cross-check, dual-scorer protocol and model provenance. See [UAT matrix](../verification/UAT.md) and [benchmark report](../verification/results/BENCHMARK_REPORT.md).

### Next action

- **Slice 2 — Legal foundation pilot:** pick one very narrow launch-stage action from the Slice 1 transcripts (prepayment + warranty + invoicing/tax, or personal data in CVs), define source policy and 10–30 rule-card scenarios, then build snapshot/provenance/freshness-gate failure states. No verified-current legal answer until that exists.
- **Loop hardening (does not block Slice 2):** add a third loop where the founder rejects the proposed next step, to test recalibration; add a re-entry loop that edits the budget and checks that dependent recommendations are flagged stale.

### Planned (future slices)

- **Slice 2:** Legal Knowledge Base v0.1 + query-time freshness gate (Vietnam pilot, narrow coverage).
- **Slice 3:** deterministic financial modelling and runway simulator.
- **Slice 4:** closed alpha with 5–10 solo founders / indie makers.

### Open dependencies & decisions

- Final sandbox vertical and jurisdiction (VN digital products proposed in Checkpoint 02).
- Legal source licensing, coverage and human review.
- Provider economics and distribution/pricing remain unproven.

### Limits of current evidence

- n = 2 cases, one live run each; directional acceptance, not statistical significance.
- Founder result reports are scripted synthetic fixtures.
- Legal is issue spotting only, not verified legal guidance.
- One model/provider; not portability evidence.

See [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md), §§9–10, [Slice 1 verification](../verification/SLICE1.md), [UAT matrix](../verification/UAT.md) and [software verification](../verification/SOFTWARE.md).

## Slice 1 persistence gate follow-up

- `harness.venture_session result` starts in a separate process, reads locked JSON and a founder report, and validates a candidate before replacing the state. Both stored live model responses replayed successfully through the CLI: S1-01 retained 0 VND remaining and S1-02 retained 650,000 VND. A corrupted budget recall exited 1 and preserved every byte of the locked file. See [acceptance evidence](../verification/slice1/PROCESS_GATE.md).
- Next acceptance gate is a real venture UAT with a founder veto or budget revision, before opening the Legal KB. Keep the private venture inputs outside Git.
