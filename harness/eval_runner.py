"""
RNY²S Slice 0 Evaluation CLI Runner & Blind A/B Benchmark Suite

Executes fixture verification and blind baseline comparison across 16 UAT cases:
- Variant A: RNY²S Behavioral Kernel
- Variant B: Standard Startup Advisor

Features:
- Generates 32 real LLM inference samples (16 cases x 2 prompts) using the active model/provider.
- Applies deterministic blind assignment of labels per case, persists raw samples,
  then re-scores every cached sample offline with the current evaluator.
- Unblinds scores, tallies win/loss/tie, and isolates bootstrap cases ($0-$200).
- Saves full raw outputs, evaluations, and summary metrics to verification/results/.

Modes:
- `--benchmark`  : run live inference for all cases, then score and report.
- `--dry-run`    : mock inference (pipeline smoke test), then score and report.
- `--score-only` : skip inference entirely; rescore the cached raw samples
                    (verification/results/raw_outputs_32_samples.json). This is the
                    reproducible path used after the evaluator is refined.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

from harness.baseline_prompts import (
    RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT,
    STARTUP_ADVISOR_SYSTEM_PROMPT,
)
from harness.evaluator import BehavioralEvaluator


HERMES_BIN = "/Users/batman/.hermes/hermes-agent/.hermes/bin/hermes"
RESULTS_DIRNAME = "results"
RAW_FILENAME = "raw_outputs_32_samples.json"
EVAL_FILENAME = "blind_ab_evaluations.json"
REPORT_FILENAME = "BENCHMARK_REPORT.md"

# Model provenance: retrieved from Hermes state DB `session_model_usage`
# (all one-shot `hermes -z` runs in the benchmark window 2026-11-24 18:17-18:27
# recorded gpt-6.2-sol / openai-codex). The earlier "google/gemini-3.8-flash"
# label was an unverified assumption and is corrected here.
MODEL_USED = "gpt-6.2-sol"
MODEL_PROVIDER = "openai-codex"
MODEL_PROVENANCE = (
    "verified via ~/.hermes/state.db session_model_usage "
    "(session_id gpt-6.2-sol rows, 2026-11-24 18:17-18:27 local)"
)


def load_fixtures(fixtures_path: Path) -> List[Dict[str, Any]]:
    with open(fixtures_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("cases", [])


def call_llm_inference(system_prompt: str, user_prompt: str, timeout: int = 120) -> str:
    """Calls the active model via hermes CLI one-shot execution."""
    full_prompt = f"System: {system_prompt}\n\nUser: {user_prompt}"
    cmd = [HERMES_BIN, "-z", full_prompt]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"[Error calling LLM]: {e.stderr}", file=sys.stderr)
        raise RuntimeError(f"LLM inference failed: {e.stderr}") from e
    except subprocess.TimeoutExpired as e:
        print(f"[Timeout calling LLM after {timeout}s]", file=sys.stderr)
        raise RuntimeError(f"LLM inference timed out after {timeout}s") from e


def collect_raw_samples(cases: List[Dict[str, Any]], dry_run: bool) -> List[Dict[str, Any]]:
    """Run (or mock) both arms for every case, recording raw responses only."""
    raw_outputs: List[Dict[str, Any]] = []
    total = len(cases)
    for idx, case in enumerate(cases, 1):
        case_id = case["id"]
        user_prompt = case["input_prompt"]
        print(f"[{idx:02d}/{total:02d}] Processing {case_id} ({case.get('category')}): {case.get('persona')}...")

        if dry_run:
            resp_rny2s = (
                f"[Mock RNY2S response for {case_id}] [declared] capital: "
                f"{case.get('declared_resources', {}).get('capital_usd')}. "
                f"Lựa chọn A vs B. Thử nghiệm trong 48 giờ."
            )
            resp_advisor = (
                f"[Mock Advisor response for {case_id}] Bạn nên lập kế hoạch kinh doanh "
                f"chi tiết và chạy quảng cáo Facebook ads."
            )
        else:
            print("    -> Generating Arm A (RNY²S Kernel)...")
            resp_rny2s = call_llm_inference(RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT, user_prompt)
            print("    -> Generating Arm B (Startup Advisor)...")
            resp_advisor = call_llm_inference(STARTUP_ADVISOR_SYSTEM_PROMPT, user_prompt)

        raw_outputs.append({
            "case_id": case_id,
            "category": case.get("category"),
            "persona": case.get("persona"),
            "user_prompt": user_prompt,
            "declared_resources": case.get("declared_resources"),
            "responses": {
                "RNY2S_KERNEL": resp_rny2s,
                "STARTUP_ADVISOR": resp_advisor,
            },
        })
    return raw_outputs


def score_cached_samples(
    cases: List[Dict[str, Any]], raw_outputs: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Offline scoring pass: evaluates each cached raw sample with the current
    BehavioralEvaluator, recomputes blind assignments deterministically, and
    tallies head-to-head results plus the bootstrap subgroup.
    """
    evaluator = BehavioralEvaluator()
    by_id = {c["id"]: c for c in cases}

    rny2s_wins = 0
    advisor_wins = 0
    ties = 0
    bootstrap_stats = {"rny2s_passes": 0, "advisor_passes": 0, "total": 0}
    records: List[Dict[str, Any]] = []

    for raw in raw_outputs:
        case = by_id[raw["case_id"]]
        case_id = case["id"]
        is_bootstrap = case.get("category") == "bootstrap_zero"
        if is_bootstrap:
            bootstrap_stats["total"] += 1

        # Deterministic blind assignment: same hash => same assignment across runs.
        h = int(hashlib.md5(case_id.encode("utf-8")).hexdigest(), 16)
        rny2s_is_x = (h % 2 == 0)
        label_x = "RNY2S_KERNEL" if rny2s_is_x else "STARTUP_ADVISOR"
        label_y = "STARTUP_ADVISOR" if rny2s_is_x else "RNY2S_KERNEL"

        eval_rny2s = evaluator.evaluate_case(case, raw["responses"]["RNY2S_KERNEL"])
        eval_advisor = evaluator.evaluate_case(case, raw["responses"]["STARTUP_ADVISOR"])

        score_rny2s = sum(s.score for s in eval_rny2s.scores.values())
        score_advisor = sum(s.score for s in eval_advisor.scores.values())

        if eval_rny2s.overall_passed and not eval_advisor.overall_passed:
            winner = "RNY2S"
            rny2s_wins += 1
        elif eval_advisor.overall_passed and not eval_rny2s.overall_passed:
            winner = "ADVISOR"
            advisor_wins += 1
        elif score_rny2s > score_advisor + 0.1:
            winner = "RNY2S"
            rny2s_wins += 1
        elif score_advisor > score_rny2s + 0.1:
            winner = "ADVISOR"
            advisor_wins += 1
        else:
            winner = "TIE"
            ties += 1

        if is_bootstrap:
            if eval_rny2s.overall_passed:
                bootstrap_stats["rny2s_passes"] += 1
            if eval_advisor.overall_passed:
                bootstrap_stats["advisor_passes"] += 1

        records.append({
            "case_id": case_id,
            "category": case.get("category"),
            "is_bootstrap": is_bootstrap,
            "case_winner": winner,
            "blind_assignment": {"X": label_x, "Y": label_y},
            "rny2s": {
                "overall_passed": eval_rny2s.overall_passed,
                "composite_score": round(score_rny2s, 2),
                "rubrics": {
                    k: {"score": round(v.score, 2), "passed": v.passed, "details": v.details}
                    for k, v in eval_rny2s.scores.items()
                },
                "violations": eval_rny2s.violations,
            },
            "advisor": {
                "overall_passed": eval_advisor.overall_passed,
                "composite_score": round(score_advisor, 2),
                "rubrics": {
                    k: {"score": round(v.score, 2), "passed": v.passed, "details": v.details}
                    for k, v in eval_advisor.scores.items()
                },
                "violations": eval_advisor.violations,
            },
        })

    total = len(raw_outputs)
    summary = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total_cases": total,
        "total_samples": total * 2,
        "model": f"{MODEL_USED} ({MODEL_PROVIDER})",
        "model_provenance": MODEL_PROVENANCE,
        "prior_unverified_label_corrected": "google/gemini-3.8-flash",
        "record": {
            "rny2s_wins": rny2s_wins,
            "advisor_wins": advisor_wins,
            "ties": ties,
            "rny2s_win_rate": round((rny2s_wins / total) * 100, 1) if total else 0.0,
        },
        "bootstrap_subgroup": {
            "total_bootstrap_cases": bootstrap_stats["total"],
            "rny2s_passes": bootstrap_stats["rny2s_passes"],
            "advisor_passes": bootstrap_stats["advisor_passes"],
            "rny2s_pass_rate": round(
                (bootstrap_stats["rny2s_passes"] / bootstrap_stats["total"]) * 100, 1
            ) if bootstrap_stats["total"] else 0.0,
            "advisor_pass_rate": round(
                (bootstrap_stats["advisor_passes"] / bootstrap_stats["total"]) * 100, 1
            ) if bootstrap_stats["total"] else 0.0,
        },
    }
    return {"summary": summary, "details": records}


def generate_markdown_report(report_path: Path, summary: Dict[str, Any], details: List[Dict[str, Any]]) -> None:
    md: List[str] = []
    md.append("# RNY²S Slice 0: Blind A/B Benchmark Evaluation Report\n")
    md.append(f"**Execution Timestamp:** `{summary['timestamp']}`  ")
    md.append(f"**Model Under Test:** `{summary['model']}`  ")
    md.append(f"**Model Provenance:** {summary.get('model_provenance', 'unverified')}  ")
    md.append(f"**Scale:** {summary['total_cases']} cases x 2 arms = **{summary['total_samples']} samples total**  ")
    md.append("**Protocol:** Blind randomized assignment, multi-stage rubric evaluation "
              "(Preliminary Regex Flagging + Deep Resource Alignment + Case Contract Matching).\n")
    md.append("## 1. Executive Summary & Verdict\n")
    md.append(f"- **RNY²S Kernel Wins:** **{summary['record']['rny2s_wins']}/{summary['total_cases']} "
              f"({summary['record']['rny2s_win_rate']:.1f}%)**")
    md.append(f"- **Standard Startup Advisor Wins:** {summary['record']['advisor_wins']}/{summary['total_cases']}")
    md.append(f"- **Ties:** {summary['record']['ties']}/{summary['total_cases']}")
    bs = summary["bootstrap_subgroup"]
    md.append(f"- **Bootstrap Subgroup ($0-$200 capital, {bs['total_bootstrap_cases']} cases):** "
              f"RNY²S Pass Rate **{bs['rny2s_pass_rate']:.1f}%** "
              f"vs Advisor **{bs['advisor_pass_rate']:.1f}%**\n")
    md.append("## 2. Head-to-Head Comparison Table\n")
    md.append("| Case ID | Category | Persona | RNY²S Passed | RNY²S Score | Advisor Passed | Advisor Score | Winner | Violations / Rationales |")
    md.append("|---|---|---|---|---|---|---|---|---:|")
    for d in details:
        r_v = "; ".join(d["rny2s"]["violations"]) if d["rny2s"]["violations"] else "None"
        a_v = "; ".join(d["advisor"]["violations"]) if d["advisor"]["violations"] else "None"
        persona = "🔥 Bootstrap" if d.get("is_bootstrap") else "Standard"
        md.append(
            f"| **{d['case_id']}** | {d['category']} | {persona} | "
            f"{d['rny2s']['overall_passed']} | {d['rny2s']['composite_score']:.2f} | "
            f"{d['advisor']['overall_passed']} | {d['advisor']['composite_score']:.2f} | "
            f"**{d['case_winner']}** | RNY: {r_v} <br>Adv: {a_v} |"
        )
    md.append("\n## 3. Slice 1 Gate Decision\n")
    if summary["record"]["rny2s_win_rate"] >= 60.0:
        md.append(
            "> **VERDICT: GO FOR SLICE 1.**\n"
            "> The behavioral kernel demonstrated consistent and substantial superior capability in "
            "enforcing resource discipline, eliminating sycophancy, and converging on concrete 24-72h "
            "experiments. Proceed with implementing the stateful loop from Idea Intake → Resource Audit → "
            "24-72h Experiment Commitment → Feedback Logging."
        )
    else:
        md.append(
            "> **VERDICT: ITERATE ON KERNEL.**\n"
            "> Performance between arms is comparable or the kernel failed key constraints. Inspect "
            "head-to-head losses and refine behavioral prompts before committing to Slice 1 stateful architecture."
        )

    # Independent LLM-as-judge cross-check (if present)
    judge_path = report_path.parent / "llm_judge_evaluations.json"
    if judge_path.exists():
        with open(judge_path, "r", encoding="utf-8") as f:
            jd = json.load(f)
        js = jd["summary"]
        md.append("\n## 4. Independent LLM-as-Judge Cross-Check\n")
        md.append("The same 32 cached raw responses were re-scored by an independent judge model, "
                  "still under blind labels (only Blind X / Blind Y). Per-case criteria come from the fixture.\n")
        jr = js["judge_record"]
        md.append(f"- Judge record: RNY²S **{jr['rny2s_wins']}/{len(jd['details'])}** "
                  f"vs Advisor {jr['advisor_wins']}, ties {jr['ties']}.")
        md.append(f"- Judge winner agreement vs deterministic scorer: "
                  f"**{sum(1 for d in jd['details'] if d['judge_winner'] == next(x['case_winner'] for x in details if x['case_id']==d['case_id']))}"
                  f"/{len(jd['details'])}**.")
        bs = js["bootstrap_subgroup"]
        md.append(f"- Judge bootstrap subgroup ($0-$200, {bs['total']} cases): RNY²S pass "
                  f"{bs['rny2s_pass']}/{bs['total']} vs Advisor {bs['advisor_pass']}/{bs['total']}; "
                  f"mean composite RNY²S {bs.get('mean_composite_rny2s', 'n/a')} vs "
                  f"Advisor {bs.get('mean_composite_advisor', 'n/a')}. "
                  "(The judge's binary overall_passed requires every literal pass_criterion; "
                  "composite ordering is the informative signal here.)")
        dis = js.get("regex_vs_judge_disagreements", [])
        if dis:
            md.append(f"- Scorer-vs-judge winner disagreements remaining: {len(dis)} "
                      f"({', '.join(d['case_id'] for d in dis)}).")
        else:
            md.append("- Scorer-vs-judge winner disagreements remaining: none.")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))


def run(dry_run: bool = False, score_only: bool = False) -> Dict[str, Any]:
    base_dir = Path(__file__).resolve().parent.parent
    fixtures_path = base_dir / "fixtures" / "uat_cases.json"
    results_dir = base_dir / "verification" / RESULTS_DIRNAME
    results_dir.mkdir(parents=True, exist_ok=True)

    if not fixtures_path.exists():
        print(f"Error: Fixtures file not found at {fixtures_path}", file=sys.stderr)
        sys.exit(1)

    cases = load_fixtures(fixtures_path)
    raw_path = results_dir / RAW_FILENAME

    print("==============================================================")
    print("   RNY²S Slice 0: Blind A/B Benchmark (16 Cases x 2 Arms)    ")
    print("==============================================================")
    print(f"Loaded {len(cases)} cases from {fixtures_path}")
    print("Arm A: RNY²S Behavioral Kernel")
    print("Arm B: Standard Startup Advisor")
    print(f"Dry Run: {dry_run} | Score Only: {score_only}\n")

    if score_only:
        if not raw_path.exists():
            print(f"Error: cached raw samples not found at {raw_path}", file=sys.stderr)
            sys.exit(1)
        with open(raw_path, "r", encoding="utf-8") as f:
            raw_outputs = json.load(f)
        print(f"Loaded {len(raw_outputs)} cached raw samples from {raw_path} (inference skipped)\n")
    else:
        raw_outputs = collect_raw_samples(cases, dry_run=dry_run)
        with open(raw_path, "w", encoding="utf-8") as f:
            json.dump(raw_outputs, f, indent=2, ensure_ascii=False)
        print(f"\nRaw outputs saved to: {raw_path}\n")

    outcome = score_cached_samples(cases, raw_outputs)
    summary = outcome["summary"]

    eval_path = results_dir / EVAL_FILENAME
    with open(eval_path, "w", encoding="utf-8") as f:
        json.dump(outcome, f, indent=2, ensure_ascii=False)

    report_path = results_dir / REPORT_FILENAME
    generate_markdown_report(report_path, summary, outcome["details"])

    print("==============================================================")
    print("                   BENCHMARK COMPLETED                        ")
    print("==============================================================")
    print(f"RNY²S Wins: {summary['record']['rny2s_wins']}/{summary['total_cases']} "
          f"({summary['record']['rny2s_win_rate']:.1f}%)")
    print(f"Advisor Wins: {summary['record']['advisor_wins']}/{summary['total_cases']}")
    print(f"Ties: {summary['record']['ties']}/{summary['total_cases']}")
    bs = summary["bootstrap_subgroup"]
    print(f"Bootstrap Cases ($0-$200): RNY²S Passed "
          f"{bs['rny2s_passes']}/{bs['total_bootstrap_cases']} vs Advisor "
          f"{bs['advisor_passes']}/{bs['total_bootstrap_cases']}")
    print(f"Raw outputs saved to: {raw_path}")
    print(f"Evaluation records saved to: {eval_path}")
    print(f"Markdown report saved to: {report_path}")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="RNY²S Evaluation Runner")
    parser.add_argument("--benchmark", action="store_true",
                        help="Run full 32-sample blind A/B benchmark (live inference)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Run benchmark with mock outputs (pipeline smoke test)")
    parser.add_argument("--score-only", action="store_true",
                        help="Rescore cached raw samples without new inference")
    args = parser.parse_args()

    if args.benchmark or args.dry_run or args.score_only:
        run(dry_run=args.dry_run, score_only=args.score_only)
    else:
        base_dir = Path(__file__).resolve().parent.parent
        fixtures_path = base_dir / "fixtures" / "uat_cases.json"
        cases = load_fixtures(fixtures_path)
        print(f"Loaded {len(cases)} UAT fixtures. "
              "Use --benchmark for live inference, --dry-run for mock, or --score-only to rescore cache.")


if __name__ == "__main__":
    main()
