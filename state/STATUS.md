# Current state

**Current Milestone:** Slice 0 — Evaluation Baseline & Behavioral Contract Fixtures (COMPLETED & VERIFIED).
**Branch:** `feature/slice-0-behavioral-baseline`
**Date:** 2026-11-24

## Progress by Category

### Implemented & Verified
- **Behavioral Evaluation Fixtures (`fixtures/uat_cases.json`):** 16 structured UAT scenarios covering all core personas, including 5 bootstrap / from-zero founders (exceeding the >=4 requirement).
- **Behavioral Evaluator Engine (`harness/evaluator.py`):** Deterministic rubric scoring for the 4 core dimensions (Separation Ratio, Resource Awareness, Agency Preservation, Next Feasible Experiment Clarity) and zero-tolerance detectors for Sycophancy, Contempt, False Execution, Action Overload, and Illegal Advice.
- **Blind Baseline Comparison Runner (`harness/eval_runner.py`):** Executes comparative scoring between RNY²S Behavioral Kernel and generic chatbot prompts, with `--benchmark` (live), `--dry-run` (mock) and `--score-only` (offline rescore of cached raw samples).
- **Blind A/B Benchmark (executed 2026-11-24):** 16 cases x 2 arms = **32 real inference samples** on `gpt-6.2-sol (openai-codex)` — model verified from `~/.hermes/state.db session_model_usage`; the earlier `google/gemini-3.8-flash` label was an unverified assumption and is corrected. Same model/input/config for both arms, deterministic blind labels; raw outputs cached at `verification/results/raw_outputs_32_samples.json`. Calibrated result: **RNY²S 16/16 wins**, Advisor 0, 0 ties; bootstrap ($0-$200) pass 5/5 vs 0/5. Pre-calibration reconstruction over the same raw: 15/16 (see `pre_calibration_scores.json`).
- **Independent LLM-as-Judge (`harness/judge_runner.py`):** Re-scored the same 32 cached responses under blind labels against each case's own criteria. Judge: RNY²S **16/16**, winner agreement with the calibrated scorer **16/16**, bootstrap mean composite 3.66 vs 2.96. Artifacts: `llm_judge_raw.jsonl`, `llm_judge_evaluations.json`.
- **Automated Test Suite (`tests/`):** **15/15 PASS**, including regression guards for the scorer blind spots found during calibration.
- **UAT Tracking Matrix (`verification/UAT.md` & `docs/UAT.md`):** Complete traceability from Checkpoint 01 & 02 to executable fixtures.
- **Documentation & Spec Links:** Created `docs/spec/` references to `CHECKPOINT-01.md` and `CHECKPOINT-02.md`, synchronized `docs/STATUS.md` and `docs/DECISIONS.md`.

### Next Action
- **Slice 1 — Skill Prototype + Persistent Venture State:**
  - Implement `VentureState` data models (declared, sourced, estimated, unverified).
  - Build lightweight Venture Orchestrator and 3 foundational playbooks (Idea Intake, Constraint & Resource Audit, Next Step Experiment).
  - Legal Master integration in Issue Spotting Mode (flagging legal gates without definitive statutory rulings).
- **Open kernel refinements (do NOT block Slice 1):** UAT-13 — state a founder revenue/referral-fee model explicitly; UAT-16 — state the upfront budget cap and the harvest-to-delivery freshness window. Evidence in PR #1.

### Planned (Future Slices)
- **Slice 2:** Legal Knowledge Base v0.1 + Verification Gate (Vietnam jurisdiction focus, Decree 13, E-commerce decree).
- **Slice 3:** Financial Modeling & Runway Simulator (deterministic unit economics engine).
- **Slice 4:** Closed Alpha with 5–10 solo founders / indie makers.

### Open Dependencies & Decisions
- Final selection of sandbox jurisdiction and vertical (VN e-commerce / digital products proposed in Checkpoint 02).
- Legal source text curation and license clearance for Track B.

See [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md), §§9–10, [UAT Tracking Matrix](../verification/UAT.md) and [Software Verification](../verification/SOFTWARE.md).
