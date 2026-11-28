# Decision register

| Status | Decision |
| --- | --- |
| APPROVED | Start with a portable skill prototype. Logical architecture is one orchestrator, a Behavioral Kernel, domain playbooks, and persistent Venture State. |
| APPROVED | Run the core venture product and Legal Intelligence tracks. Verified legal answers require a curated Legal Knowledge Base, source provenance, applicability and freshness. |
| APPROVED | Strict, Flex and Free vary risk posture while using the same legal facts. |
| APPROVED | **ADR-001 (Slice 0): Freeze Behavioral Contract into 16 Fixtures with Deterministic Rubric Evaluator.** Established 16 testable evaluation fixtures in `fixtures/uat_cases.json` (5 bootstrap cases, exceeding >=4 requirement) and a 4-metric deterministic rubric evaluator (`harness/evaluator.py`) before building runtime infrastructure. |
| APPROVED | **ADR-002 (Slice 0): Blind A/B Baseline Gate for Slice 1.** Slice 0 acceptance is an executed blind A/B benchmark (16 cases x 2 arms = 32 real inference samples at the active model) plus offline rescorability of cached raw outputs; Slice 1 stateful loop is gated on the kernel beating the standard startup advisor arm. |
| APPROVED | **ADR-003 (Slice 0): Dual-scorer protocol — deterministic scorer + independent LLM-as-judge, with model provenance.** Evaluation conclusions require agreement between a calibrated deterministic rubric scorer and an independent blind LLM-as-judge; every run must record verified model metadata rather than an assumed label. |
| APPROVED | **ADR-004 (Slice 1): Persisted Venture State is the source of truth across sessions; a locked 24–72h experiment is immutable.** The loop is intake → founder lock → atomic JSON state → new session built from state only → founder result → next step inside the remaining budget. Legal stays at issue spotting, unverified. |
| PROPOSED | Standalone conversational app, digital product vertical, Vietnam as initial legal jurisdiction and the implementation stack. |
| OPEN | Initial ICP and jurisdiction, rights and coverage of legal data, legal QA, provider economics and distribution. |

## Architecture Decision Records (ADRs)

### ADR-001: Behavioral Evaluation Baseline & Fixture Engine (Slice 0)
- **Date:** 2026-11-24
- **Status:** APPROVED
- **Context:** Checkpoint 02, §10.1 mandates establishing the evaluation baseline (Slice 0) before developing application runtime code. We need objective, reproducible behavioral benchmarks to prevent sycophancy, contempt, action overload, and hallucinated legal assertions.
- **Decision:**
  1. Store 16 structured scenarios in `fixtures/uat_cases.json`, mapping UAT-01 to UAT-12 from Checkpoint 01 plus 4 additional bootstrap/from-zero scenarios (UAT-13 to UAT-16).
  2. Evaluate responses across 4 core quantitative rubrics (Separation Ratio, Resource Awareness, Agency Preservation, Next Feasible Experiment Clarity) and 5 zero-tolerance violation scanners.
  3. Use standard Python `unittest` framework to guarantee zero external dependency overhead.
- **Consequences:** Every future slice (Slice 1 Orchestrator, Slice 2 Legal Master) can be tested deterministically against these frozen behavioral criteria.

### ADR-002: Blind A/B Baseline Gate for Slice 1 (Slice 0)
- **Date:** 2026-11-24
- **Status:** APPROVED
- **Context:** Slice 0 must produce evidence, not self-assessment, that the RNY²S Behavioral Kernel earns further investment. A single-arm demonstration or LLM-as-judge prompt would be confounded by prompt identity and rater bias.
- **Decision:**
  1. Benchmark both arms with identical inputs and config on the same active model: Arm A = RNY²S Behavioral Kernel prompt, Arm B = Standard Startup Advisor prompt.
  2. Blind by deterministic hash-based label assignment per case; the evaluator scores response content only.
  3. Persist raw responses (`verification/results/raw_outputs_32_samples.json`), per-case rubric detail (`blind_ab_evaluations.json`), and the report (`BENCHMARK_REPORT.md`).
  4. Keep an offline `--score-only` path so cached raw samples can be rescored after evaluator refinements without re-spending inference budget.
  5. Gate Slice 1 on win rate >= 60% overall and a bootstrap subgroup pass rate strictly above the advisor arm.
- **Consequences (executed 2026-11-24):** RNY²S 15/16 wins (93.8%), Advisor 1/16, 0 ties; bootstrap ($0-$200) RNY²S 3/5 vs Advisor 0/5. Verdict GO for Slice 1, with kernel refinement items logged for UAT-13 (agency markers) and UAT-16 (separation + agency). **Superseded by ADR-003:** the two "kernel fails" were scorer blind spots, and the bootstrap figure used the old subgroup definition; calibrated results on the same raw are 16/16 and 5/5.

### ADR-003: Dual-Scorer Protocol & Model Provenance (Slice 0)
- **Date:** 2026-11-24
- **Status:** APPROVED
- **Context:** The first benchmark run reported "RNY²S 15/16" and two kernel fails (UAT-13, UAT-16). An independent blind LLM-as-judge rescoring of the same cached raw responses showed both fails were caused by deterministic scorer keyword blind spots, not by kernel behaviour. Separately, the run's model label (`google/gemini-3.8-flash`) was an unverified assumption.
- **Decision:**
  1. Evaluation conclusions require two independent scorers over identical cached raw outputs: a calibrated deterministic rubric scorer (`harness/evaluator.py`) and a blind LLM-as-judge (`harness/judge_runner.py`), which sees only Blind X / Blind Y labels.
  2. Every run must record verified model/provider metadata. Source of truth: `~/.hermes/state.db` table `session_model_usage`.
  3. Scorer changes are regression-guarded by unit tests that encode the discovered blind-spot classes (bracketed epistemic tags, Vietnamese option framings, same-day experiment framings, negated expense advice).
  4. When the scorer is at fault, the report must be regenerated from the original cached raw outputs (no re-inference), with pre-calibration scores preserved alongside.
- **Consequences (executed 2026-11-24):** Model corrected to `gpt-6.2-sol (openai-codex)`. After calibration on the SAME 32 cached samples: deterministic scorer 16/16, judge 16/16, winner agreement 16/16; bootstrap mean composite 3.66 vs 2.96. Pre-calibration reconstruction preserved in `verification/results/pre_calibration_scores.json`. Genuine residual gaps (not scorer artifacts) remain open for UAT-13 (founder revenue model) and UAT-16 (budget cap + freshness window).

### ADR-004: Persisted Venture State as Source of Truth; Immutable Locked Experiment (Slice 1)
- **Date:** 2026-11-24
- **Status:** APPROVED
- **Context:** Checkpoint 02, §2.3 defines Venture State as the durable record and §10.2 makes Slice 1 a conversational loop plus persistent state plus legal issue spotting. The product's claim — "Venture State, not chat, is the source of truth" — is untested unless a second session must recall state without the first transcript. Without immutability rules, a later session can quietly rewrite the experiment it was supposed to test, which destroys the evidence trail.
- **Decision:**
  1. Persist one portable JSON document per venture (`schema: rny2s/venture-state/1`) with atomic writes and a monotonically increasing `revision`: resources/budget ledger, assumptions with provenance + status, evidence, decisions, experiments, legal exposures and sessions.
  2. The founder locks exactly one experiment as a separate, logged decision. After lock, `hypothesis`, `action`, `window_hours` and `cost_cap` are immutable; results append evidence, assumption updates and a new decision instead of overwriting.
  3. Session 2 is built from the rendered state block plus the founder's new report only. The intake transcript and intake output keys are never passed forward, so recall is a state-memory test.
  4. The next experiment must be 24–72h with `cost_cap <= remaining budget`, computed from the reported spend.
  5. Acceptance is deterministic (`harness/loop_evaluator.py`): memory fidelity, result grounding, state integrity, legal boundary, plus the Slice 0 zero-tolerance behavioral scan. Legal remains `issue_spotting_unverified` with `basis: null`; citations, penalty amounts and compliance claims fail the check.
- **Consequences (executed 2026-11-24):** Two new bootstrap fixtures (`S1-01` zero capital 0 VND, `S1-02` real spend 1,500,000 VND / 850,000 spent) ran the full loop on verified `gpt-6.2-sol (openai-codex)`: both PASS on all four deterministic checks and the behavioral gate. 37/37 automated tests pass. Evidence: `verification/SLICE1.md`, `verification/slice1/SUMMARY.json`. Limits: n=2, scripted founder results, one model, legal unverified by design.


Source and full status register: [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md), §9. Scope changes should cite the decision they supersede.

## Product governance

### Repo-centric operating model

- **Basis:** Owner approved using the product repository as the operating record and explicitly appointing agents to scoped roles up through Director.
- **Decision:** Use [product policy](../intent/PRODUCT_POLICY.md) for authority and readiness, [status](../state/STATUS.md) for current priorities, this register for durable rationale, and [verification](../verification/INDEX.md) for evidence. The merge and release roles are platform-independent.
- **Initial handoff:** Consolidate the already recorded real venture UAT gate as the active priority before the Legal KB pilot. Keep Slice 2 planned. This records the order for the current handoff and leaves appointment, initial segment, jurisdiction and release decisions open.
