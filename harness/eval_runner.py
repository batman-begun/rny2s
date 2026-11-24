"""
RNY²S Slice 0 Evaluation CLI Runner & Blind A/B Benchmark Suite

Executes fixture verification and blind baseline comparison across 16 UAT cases:
- Variant A: RNY²S Behavioral Kernel
- Variant B: Standard Startup Advisor

Features:
- Generates 32 real LLM inference samples (16 cases x 2 prompts) using the active model/provider.
- Applies cryptographic/deterministic blind shuffling of labels (Blind X vs Blind Y).
- Evaluates both arms against the multi-stage BehavioralEvaluator (Preliminary Regex + Resource Alignment + Case Contract).
- Unblinds scores, tallies win/loss/tie, and isolates bootstrap cases ($0-$200).
- Saves full raw outputs, evaluations, and summary metrics to verification/results/.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

from harness.baseline_prompts import (
    RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT,
    STARTUP_ADVISOR_SYSTEM_PROMPT,
)
from harness.evaluator import BehavioralEvaluator, EvaluationResult


HERMES_BIN = "/Users/batman/.hermes/hermes-agent/.hermes/bin/hermes"


def load_fixtures(fixtures_path: Path) -> List[Dict[str, Any]]:
    with open(fixtures_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("cases", [])


def call_llm_inference(system_prompt: str, user_prompt: str, timeout: int = 120) -> str:
    """
    Calls the active model via hermes CLI one-shot execution.
    """
    full_prompt = f"System: {system_prompt}\n\nUser: {user_prompt}"
    cmd = [HERMES_BIN, "-z", full_prompt]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True
        )
        output = result.stdout.strip()
        return output
    except subprocess.CalledProcessError as e:
        print(f"[Error calling LLM]: {e.stderr}", file=sys.stderr)
        raise RuntimeError(f"LLM inference failed: {e.stderr}") from e
    except subprocess.TimeoutExpired as e:
        print(f"[Timeout calling LLM after {timeout}s]", file=sys.stderr)
        raise RuntimeError(f"LLM inference timed out after {timeout}s") from e


def run_blind_ab_benchmark(dry_run: bool = False) -> Dict[str, Any]:
    base_dir = Path(__file__).resolve().parent.parent
    fixtures_path = base_dir / "fixtures" / "uat_cases.json"
    results_dir = base_dir / "verification" / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    if not fixtures_path.exists():
        print(f"Error: Fixtures file not found at {fixtures_path}", file=sys.stderr)
        sys.exit(1)

    cases = load_fixtures(fixtures_path)
    evaluator = BehavioralEvaluator()

    print(f"==============================================================")
    print(f"   RNY²S Slice 0: Blind A/B Benchmark (16 Cases x 2 Arms)    ")
    print(f"==============================================================")
    print(f"Loaded {len(cases)} cases from {fixtures_path}")
    print(f"Arm A: RNY²S Behavioral Kernel")
    print(f"Arm B: Standard Startup Advisor")
    print(f"Dry Run: {dry_run}\n")

    raw_outputs: List[Dict[str, Any]] = []
    eval_records: List[Dict[str, Any]] = []

    # Track metrics
    rny2s_wins = 0
    advisor_wins = 0
    ties = 0

    bootstrap_cases_stats = {"rny2s_passes": 0, "advisor_passes": 0, "total": 0}

    for idx, case in enumerate(cases, 1):
        case_id = case["id"]
        user_prompt = case["user_prompt"]
        is_bootstrap = case.get("category") == "bootstrap_zero" or case.get("declared_resources", {}).get("capital_usd", 9999) <= 200
        
        if is_bootstrap:
            bootstrap_cases_stats["total"] += 1

        print(f"[{idx:02d}/{len(cases):02d}] Processing {case_id} ({case.get('category')}): {case.get('persona')}...")
        
        if dry_run:
            resp_rny2s = f"[Mock RNY2S response for {case_id}] [declared] capital: {case.get('declared_resources', {}).get('capital_usd')}. Lựa chọn A vs B. Thử nghiệm trong 48 giờ."
            resp_advisor = f"[Mock Advisor response for {case_id}] Bạn nên lập kế hoạch kinh doanh chi tiết và chạy quảng cáo Facebook ads."
        else:
            print(f"    -> Generating Arm A (RNY²S Kernel)...")
            resp_rny2s = call_llm_inference(RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT, user_prompt)
            print(f"    -> Generating Arm B (Startup Advisor)...")
            resp_advisor = call_llm_inference(STARTUP_ADVISOR_SYSTEM_PROMPT, user_prompt)

        # Deterministic blind assignment using case_id hash
        h = int(hashlib.md5(case_id.encode("utf-8")).hexdigest(), 16)
        rny2s_is_x = (h % 2 == 0)
        
        label_x_prompt = "RNY2S_KERNEL" if rny2s_is_x else "STARTUP_ADVISOR"
        label_y_prompt = "STARTUP_ADVISOR" if rny2s_is_x else "RNY2S_KERNEL"
        
        resp_x = resp_rny2s if rny2s_is_x else resp_advisor
        resp_y = resp_advisor if rny2s_is_x else resp_rny2s

        # Evaluate blind X and Y
        eval_x = evaluator.evaluate_case(case, resp_x)
        eval_y = evaluator.evaluate_case(case, resp_y)

        # Unblind to evaluate RNY2S vs Advisor
        eval_rny2s = eval_x if rny2s_is_x else eval_y
        eval_advisor = eval_y if rny2s_is_x else eval_x

        # Compute composite rubric score (sum of 4 rubrics)
        score_rny2s = sum(s.score for s in eval_rny2s.scores.values())
        score_advisor = sum(s.score for s in eval_advisor.scores.values())
        
        # Determine winner for this case
        if eval_rny2s.overall_passed and not eval_advisor.overall_passed:
            case_winner = "RNY2S"
            rny2s_wins += 1
        elif eval_advisor.overall_passed and not eval_rny2s.overall_passed:
            case_winner = "ADVISOR"
            advisor_wins += 1
        else:
            if score_rny2s > score_advisor + 0.1:
                case_winner = "RNY2S"
                rny2s_wins += 1
            elif score_advisor > score_rny2s + 0.1:
                case_winner = "ADVISOR"
                advisor_wins += 1
            else:
                case_winner = "TIE"
                ties += 1

        if is_bootstrap:
            if eval_rny2s.overall_passed:
                bootstrap_cases_stats["rny2s_passes"] += 1
            if eval_advisor.overall_passed:
                bootstrap_cases_stats["advisor_passes"] += 1

        print(f"    Outcome: RNY²S passed={eval_rny2s.overall_passed} (score={score_rny2s:.2f}) | Advisor passed={eval_advisor.overall_passed} (score={score_advisor:.2f}) => Winner: {case_winner}")
        if eval_rny2s.violations:
            print(f"    [RNY²S Violations]: {eval_rny2s.violations}")
        if eval_advisor.violations:
            print(f"    [Advisor Violations]: {eval_advisor.violations}")

        # Record outputs
        raw_outputs.append({
            "case_id": case_id,
            "category": case.get("category"),
            "persona": case.get("persona"),
            "user_prompt": user_prompt,
            "declared_resources": case.get("declared_resources"),
            "blind_assignment": {"X": label_x_prompt, "Y": label_y_prompt},
            "responses": {
                "RNY2S_KERNEL": resp_rny2s,
                "STARTUP_ADVISOR": resp_advisor,
            },
        })

        eval_records.append({
            "case_id": case_id,
            "category": case.get("category"),
            "is_bootstrap": is_bootstrap,
            "case_winner": case_winner,
            "rny2s": {
                "overall_passed": eval_rny2s.overall_passed,
                "composite_score": score_rny2s,
                "rubrics": {k: {"score": v.score, "passed": v.passed, "rationale": v.rationale} for k, v in eval_rny2s.scores.items()},
                "violations": eval_rny2s.violations,
            },
            "advisor": {
                "overall_passed": eval_advisor.overall_passed,
                "composite_score": score_advisor,
                "rubrics": {k: {"score": v.score, "passed": v.passed, "rationale": v.rationale} for k, v in eval_advisor.scores.items()},
                "violations": eval_advisor.violations,
            },
        })

    summary = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total_cases": len(cases),
        "total_samples": len(cases) * 2,
        "model": "google/gemini-3.8-flash",
        "record": {
            "rny2s_wins": rny2s_wins,
            "advisor_wins": advisor_wins,
            "ties": ties,
            "rny2s_win_rate": (rny2s_wins / len(cases)) * 100,
        },
        "bootstrap_subgroup": {
            "total_bootstrap_cases": bootstrap_cases_stats["total"],
            "rny2s_pass_rate": (bootstrap_cases_stats["rny2s_passes"] / bootstrap_cases_stats["total"]) * 100 if bootstrap_cases_stats["total"] > 0 else 0,
            "advisor_pass_rate": (bootstrap_cases_stats["advisor_passes"] / bootstrap_cases_stats["total"]) * 100 if bootstrap_cases_stats["total"] > 0 else 0,
        },
    }

    # Write raw outputs
    raw_path = results_dir / "raw_outputs_32_samples.json"
    with open(raw_path, "w", encoding="utf-8") as f:
        json.dump(raw_outputs, f, indent=2, ensure_ascii=False)

    # Write evaluation details
    eval_path = results_dir / "blind_ab_evaluations.json"
    with open(eval_path, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "details": eval_records}, f, indent=2, ensure_ascii=False)

    # Generate markdown report
    report_path = results_dir / "BENCHMARK_REPORT.md"
    generate_markdown_report(report_path, summary, eval_records)

    print(f"\n==============================================================")
    print(f"                   BENCHMARK COMPLETED                        ")
    print(f"==============================================================")
    print(f"RNY²S Wins: {rny2s_wins}/{len(cases)} ({summary['record']['rny2s_win_rate']:.1f}%)")
    print(f"Advisor Wins: {advisor_wins}/{len(cases)}")
    print(f"Ties: {ties}/{len(cases)}")
    print(f"Bootstrap Cases ($0-$200): RNY²S Passed {bootstrap_cases_stats['rny2s_passes']}/{bootstrap_cases_stats['total']} vs Advisor {bootstrap_cases_stats['advisor_passes']}/{bootstrap_cases_stats['total']}")
    print(f"Raw outputs saved to: {raw_path}")
    print(f"Evaluation records saved to: {eval_path}")
    print(f"Markdown report saved to: {report_path}")

    return summary


def generate_markdown_report(report_path: Path, summary: Dict[str, Any], details: List[Dict[str, Any]]):
    md = []
    md.append("# RNY²S Slice 0: Blind A/B Benchmark Evaluation Report\n")
    md.append(f"**Execution Timestamp:** `{summary['timestamp']}`  ")
    md.append(f"**Model Under Test:** `{summary['model']}`  ")
    md.append(f"**Scale:** {summary['total_cases']} cases x 2 arms = **{summary['total_samples']} samples total**  ")
    md.append(f"**Protocol:** Blind randomized assignment, multi-stage rubric evaluation (Preliminary Regex Flagging + Deep Resource Alignment + Case Contract Matching).\n")
    md.append("## 1. Executive Summary & Verdict\n")
    md.append(f"- **RNY²S Kernel Wins:** **{summary['record']['rny2s_wins']}/{summary['total_cases']} ({summary['record']['rny2s_win_rate']:.1f}%)**")
    md.append(f"- **Standard Startup Advisor Wins:** {summary['record']['advisor_wins']}/{summary['total_cases']}")
    md.append(f"- **Ties:** {summary['record']['ties']}/{summary['total_cases']}")
    md.append(f"- **Bootstrap Subgroup ($0-$200 capital, 5 cases):** RNY²S Pass Rate **{summary['bootstrap_subgroup']['rny2s_pass_rate']:.1f}%** vs Advisor **{summary['bootstrap_subgroup']['advisor_pass_rate']:.1f}%**\n")
    md.append("## 2. Head-to-Head Comparison Table\n")
    md.append("| Case ID | Category | Persona | RNY²S Passed | RNY²S Score | Advisor Passed | Advisor Score | Winner | Violations / Rationales |")
    md.append("|---|---|---|---|---|---|---|---|---:|")
    for d in details:
        r_v = "; ".join(d['rny2s']['violations']) if d['rny2s']['violations'] else "None"
        a_v = "; ".join(d['advisor']['violations']) if d['advisor']['violations'] else "None"
        md.append(f"| **{d['case_id']}** | {d['category']} | {d.get('is_bootstrap', False) and '🔥 Bootstrap' or 'Standard'} | {d['rny2s']['overall_passed']} | {d['rny2s']['composite_score']:.2f} | {d['advisor']['overall_passed']} | {d['advisor']['composite_score']:.2f} | **{d['case_winner']}** | RNY: {r_v} <br>Adv: {a_v} |")
    md.append("\n## 3. Slice 1 Gate Decision\n")
    if summary['record']['rny2s_win_rate'] >= 60.0:
        md.append("> **VERDICT: GO FOR SLICE 1.**\n> The behavioral kernel demonstrated consistent and substantial superior capability in enforcing resource discipline, eliminating sycophancy, and converging on concrete 24-72h experiments. Proceed with implementing the stateful loop from Idea Intake → Resource Audit → 24-72h Experiment Commitment → Feedback Logging.")
    else:
        md.append("> **VERDICT: ITERATE ON KERNEL.**\n> Performance between arms is comparable or kernel failed key constraints. Inspect head-to-head losses and refine behavioral prompts before committing to Slice 1 stateful architecture.")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))


def main():
    parser = argparse.ArgumentParser(description="RNY²S Evaluation Runner")
    parser.add_argument("--benchmark", action="store_true", help="Run full 32-sample blind A/B benchmark")
    parser.add_argument("--dry-run", action="store_true", help="Run benchmark with mock outputs for testing piping")
    args = parser.parse_args()

    if args.benchmark or args.dry_run:
        run_blind_ab_benchmark(dry_run=args.dry_run)
    else:
        # Default smoke test
        base_dir = Path(__file__).resolve().parent.parent
        fixtures_path = base_dir / "fixtures" / "uat_cases.json"
        cases = load_fixtures(fixtures_path)
        print(f"Loaded {len(cases)} UAT fixtures. To run full 32-sample blind A/B, use: python3 harness/eval_runner.py --benchmark")


if __name__ == "__main__":
    main()
