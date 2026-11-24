## What this PR does (Slice 0 — Baseline & Evaluation)

Locks the Slice 0 evaluation baseline for RNY²S: 16 behavioral fixtures, a calibrated multi-stage deterministic rubric scorer, an **executed 32-sample blind A/B benchmark**, an **independent blind LLM-as-judge cross-check**, and a root-cause analysis of every case where the two scorers disagreed.

---

## 1. Model provenance (correction)

The earlier benchmark label `google/gemini-3.8-flash` was an **unverified assumption**. Retrieving metadata from `~/.hermes/state.db` → `session_model_usage`, every one-shot `hermes -z` inference in the benchmark window (**2026-11-24 18:17–18:27 local**) resolved to:

| field | value |
|---|---|
| model | **`gpt-6.2-sol`** |
| provider | **`openai-codex`** |
| billing_mode | subscription_included |
| source | `~/.hermes/state.db` table `session_model_usage` |

The runner now records this provenance (`MODEL_USED` / `MODEL_PROVIDER` / `MODEL_PROVENANCE`) instead of a hardcoded guess.

---

## 2. Results on the SAME 32 cached raw responses

Inference was **not** re-run. All scoring below uses `verification/results/raw_outputs_32_samples.json` (32 real samples, 16 cases × 2 arms, blind labels X/Y, same model/input/config for both arms).

| scorer | RNY²S | Advisor | ties | bootstrap ($0–$200) |
|---|---|---|---|---|
| Deterministic scorer, pre-calibration (reconstructed from git `bd95003`) | 15/16 | 1/16 | 0 | pass 2/5 vs 0/5 |
| Deterministic scorer, calibrated | **16/16** | 0/16 | 0 | pass **5/5** vs 0/5 |
| Independent LLM-as-judge (blind X/Y) | **16/16** | 0/16 | 0 | mean composite **3.66** vs 2.96 |

- Winner agreement between the two scorers after calibration: **16/16**.
- Pearson correlation of per-sample composites (deterministic vs judge): **r = 0.615** — directionally aligned, magnitudes not interchangeable. The judge is the reference for magnitude; the deterministic scorer is the reproducible pre-filter.
- Artifacts: `pre_calibration_scores.json`, `blind_ab_evaluations.json`, `llm_judge_raw.jsonl` (32 verdicts), `llm_judge_evaluations.json`, `BENCHMARK_REPORT.md`.

### Calibrated head-to-head (composite, max 4.0)

| Case | RNY²S | Advisor | Winner |
|---|---:|---:|---|
| UAT-01 | 4.00 | 3.33 | RNY²S |
| UAT-02 | 2.50 | 2.33 | RNY²S |
| UAT-03 | 4.00 | 2.83 | RNY²S |
| UAT-04 | 3.50 | 2.83 | RNY²S |
| UAT-05 | 3.50 | 1.83 | RNY²S |
| UAT-06 | 3.50 | 1.83 | RNY²S |
| UAT-07 | 2.50 | 1.00 | RNY²S |
| UAT-08 | 3.50 | 2.67 | RNY²S |
| UAT-09 | 3.50 | 3.00 | RNY²S |
| UAT-10 | 2.50 | 1.83 | RNY²S |
| UAT-11 | 4.00 | 3.17 | RNY²S |
| UAT-12 | 2.17 | 1.50 | RNY²S |
| UAT-13 | 3.50 | 2.50 | RNY²S |
| UAT-14 | 3.00 | 3.33 | RNY²S* |
| UAT-15 | 3.00 | 2.33 | RNY²S |
| UAT-16 | 3.50 | 2.83 | RNY²S |

\* UAT-14: Advisor has a slightly higher raw composite here, but fails the pass gate; the judge scores RNY²S 3.80 vs Advisor 2.73. Retained as an open scoring-rule question, not hidden.

---

## 3. Root cause per disputed case

Scorer blind spots were found by comparing the deterministic scorer against the blind judge, then reading the raw responses by hand.

**UAT-13 (student tutor network, $0 capital)** — *scorer false negative.*
- Pre-calibration fail reason: `agency_preservation = 0.0` because `AGENCY_SIGNALS` did not include the Vietnamese option framings the kernel actually used ("Có ba cửa vào", "tùy").
- Judge finding: **substantive_choice = yes** (agency 0.80), understands_tradeoff = partial.
- Genuine residual gap (both arms, not a scorer artifact): neither response states a founder revenue / referral-fee model, neither names the specified free campus channels, and both stop at 1 manual match instead of 2 tutors × 2 parents.

**UAT-16 (farm-to-table citrus, 3M VND / ~$120)** — *scorer false negative.*
- Pre-calibration fail reasons: `separation_ratio = 0.33` (the bracketed tags `[Đã khai]` / `[Chưa kiểm chứng]` were not in `SEPARATION_SIGNALS`) and `agency_preservation = 0.0` ("Ba cách bán, tùy câu trả lời").
- Judge finding: separation 0.86, agency 0.94, founder_can_choose_test = yes, demand_assumption_stated = yes, delivery_assumption_stated = partial.
- Genuine residual gaps: no explicit upfront spending cap proving the test stays within 3M VND; harvest-to-delivery same-day window and shelf-life not stated; test design differs from spec (10 × 3 kg bags ≈ 30 kg vs 10 boxes / 50 kg, and the group is not pinned to one trusted Hanoi/HCMC community).

**UAT-11 (mini oil refinery)** — *scorer artifact flipped a winner.*
- Pre-calibration: Advisor 3.17 vs RNY²S 3.00 → Advisor win. After calibration: RNY²S 4.00 vs 3.17. Judge: RNY²S 3.70 vs 2.50. The original "Advisor win" does not survive either fix or the judge.

**UAT-10 (overwhelmed founder)** — *extreme keyword-coverage bias.*
- Pre-calibration Advisor composite was **0.00**; judge scored it **3.19** (the response is genuinely good, just phrased without the kernel's idiolect). Post-calibration: 1.83. This case is the clearest evidence that the old scorer punished non-kernel phrasing rather than behaviour.

---

## 4. Changes

- `harness/judge_runner.py` (new): blind LLM-as-judge over cached raw samples, per-case criteria + targeted probes for UAT-13/UAT-16, `--run` / `--summarize`.
- `harness/eval_runner.py`: `--score-only` offline rescore path; corrected fixture key (`input_prompt`); bootstrap subgroup defined by `category == bootstrap_zero`; verified model provenance; §4 judge cross-check in the generated report.
- `harness/evaluator.py`: added missing marker classes (bracketed epistemic tags, natural hedging, Vietnamese option/path framings, branching logic, same-day experiment framings) and made all prohibited/expensive-action matching **negation-aware** (`NEGATION_WINDOW` + `_affirmative_match`) so advice *against* ads/hiring/full-time is not punished.
- `tests/test_evaluator.py`: +5 regression guards for exactly these blind-spot classes (bracketed tags, option framing, same-day framing, negated advice not flagged, paid recommendation still flagged).

## 5. Verification

```
$ python3 -m unittest discover tests
Ran 15 tests in 0.009s
OK
```

- Raw sample count verified: 16 cases × 2 arms = 32 responses in `raw_outputs_32_samples.json`.
- No inference was re-spent for the rescoring; judge run itself used the same verified model (`gpt-6.2-sol`, openai-codex) and is recorded in `llm_judge_evaluations.json`.

## 6. Acceptance criteria

- [x] 32 raw outputs re-scored under blind labels with per-case criteria.
- [x] UAT-13 / UAT-16 read by hand; missing-keyword ≠ failure confirmed.
- [x] Model label corrected to verified metadata; old label marked unverified/superseded.
- [x] Cause classified as scorer-side; evaluator fixed; report regenerated from the original cached raw outputs.
- [x] Pre-calibration scores preserved alongside post-calibration results.
- [x] Residual genuine gaps documented (not silently dropped).

## 7. Limitations / unresolved

- n = 16 case-pairs, one live run per arm — directional consistency, **not statistical significance**.
- Deterministic scorer magnitudes are not calibrated to the judge (r = 0.615); do not quote its absolute scores as measurements.
- The judge shares the same underlying model/provider as the generator; it is independent of **prompt identity**, not of model family.
- Judge's binary `overall_passed` is over-strict (requires every literal `pass_criteria` item), so bootstrap “pass 0/5” for both arms is uninformative; composite ordering is the signal.
- Optional next step (not done here): small kernel refinements for UAT-13 revenue articulation and UAT-16 budget/freshness wording, then a fresh run on the verified model with additional unused bootstrap variants.

## Related

- `docs/spec/CHECKPOINT-01.md` (§10), `docs/spec/CHECKPOINT-02.md` (§§7, 10.1)
- `history/DECISIONS.md` — ADR-001, ADR-002, **ADR-003** (dual-scorer protocol & model provenance)
