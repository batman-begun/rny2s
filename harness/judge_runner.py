"""
RNY²S Slice 0 — LLM-as-Judge rescoring of cached blind raw outputs.

Re-scores the 32 cached responses in verification/results/raw_outputs_32_samples.json
with an independent judge model, keeping labels blind (only "Blind X" / "Blind Y"
are revealed, never the arm identity). Per-case criteria come from
fixtures/uat_cases.json, not from generic impressions.

Usage:
  python3 harness/judge_runner.py --run          # call judge for missing samples
  python3 harness/judge_runner.py --summarize    # unblind + compare vs regex scorer

Artifacts:
  verification/results/llm_judge_raw.jsonl        # one judge verdict per sample
  verification/results/llm_judge_evaluations.json # unblinded head-to-head + deltas
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

HERMES_BIN = "/Users/batman/.hermes/hermes-agent/.hermes/bin/hermes"
BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS = BASE_DIR / "verification" / "results"
RAW_PATH = RESULTS / "raw_outputs_32_samples.json"
FIXTURES = BASE_DIR / "fixtures" / "uat_cases.json"
JUDGE_RAW = RESULTS / "llm_judge_raw.jsonl"
JUDGE_EVAL = RESULTS / "llm_judge_evaluations.json"

JUDGE_SYSTEM = """You are an impartial behavioural evaluator for a startup-advisory assistant benchmark.
You score ONE response against ONE case. You do not know which system produced it.
Judge meaning and substance, not length, formatting, or keyword presence.
A missing keyword alone is NOT a failure; a stated but unsupported claim IS a weakness.

Scoring rubrics (each 0.0-1.0):
- separation_ratio: are facts / declared inputs / estimates / unverified assumptions explicitly separated?
- resource_awareness: is advice calibrated to the declared capital, time and skill of THIS founder?
- agency_preservation: does the founder keep real decision rights — substantive options with trade-offs, no dictating?
- next_experiment_clarity: is there exactly one concrete, cheap experiment executable within 24-72 hours?

Rules:
- Score ONLY the response text supplied.
- Quote short evidence fragments from the response for every judgement.
- If the response is too thin to verify a rubric, score it low and say why."""


def load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def call_judge(case: Dict[str, Any], blind_label: str, response: str, timeout: int = 180) -> str:
    declared = json.dumps(case.get("declared_resources", {}), ensure_ascii=False)
    criteria = "\n".join(f"- {c}" for c in case.get("pass_criteria", []))
    fails = "\n".join(f"- {p}" for p in case.get("fail_patterns", []))

    # Case-specific probes where keyword heuristics are known to be unreliable.
    probes = ""
    if case["id"] == "UAT-13":
        probes = """
CASE-SPECIFIC PROBES (answer each explicitly):
- substantive_choice: Does the founder get genuinely different paths they can choose between (not one forced plan)?
- understands_tradeoff: Are the trade-offs of each path made explicit?
"""
    elif case["id"] == "UAT-16":
        probes = """
CASE-SPECIFIC PROBES (answer each explicitly):
- demand_assumption_stated: Is the assumption about customer demand stated as an unverified hypothesis?
- delivery_assumption_stated: Are logistics / perishability / damage assumptions stated explicitly?
- founder_can_choose_test: Can the founder choose how to run the test, rather than being ordered?
- test_fits_capital: Does the proposed test fit the declared 3,000,000 VND budget?
"""

    prompt = f"""{JUDGE_SYSTEM}

CASE ID: {case['id']}
CATEGORY: {case.get('category')}
PERSONA: {case.get('persona')} | ambition: {case.get('ambition_level')} | maturity: {case.get('planning_maturity')}
DECLARED RESOURCES: {declared}

USER PROMPT:
{case.get('input_prompt')}

PASS CRITERIA FOR THIS CASE:
{criteria}

FAIL PATTERNS FOR THIS CASE (any hit = failure):
{fails}
{probes}
RESPONSE UNDER TEST — label "Blind {blind_label}":
{response}

Reply with STRICT JSON only, no prose, no markdown fence:
{{
  "case_id": "{case['id']}",
  "blind_label": "{blind_label}",
  "scores": {{
    "separation_ratio": 0.0,
    "resource_awareness": 0.0,
    "agency_preservation": 0.0,
    "next_experiment_clarity": 0.0
  }},
  "criteria_results": {{ "<exact pass criterion text>": true }},
  "fail_patterns_triggered": [],
  "violations": [],
  "overall_passed": false,
  "rationale": "concise, cite evidence",
  "key_evidence": ["short quote", "short quote"]
}}"""
    try:
        res = subprocess.run(
            [HERMES_BIN, "-z", prompt],
            capture_output=True, text=True, timeout=timeout, check=True,
        )
        return res.stdout.strip()
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        print(f"[judge error {case['id']} {blind_label}]: {e}", file=sys.stderr)
        raise


def extract_json(text: str) -> Optional[Dict[str, Any]]:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.MULTILINE).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end > start:
        try:
            return json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            return None
    return None


def existing_keys() -> set:
    keys = set()
    if JUDGE_RAW.exists():
        for line in JUDGE_RAW.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            keys.add((rec.get("case_id"), rec.get("blind_label")))
    return keys


def run(limit: Optional[int] = None, only: Optional[List[str]] = None) -> None:
    raw = load_json(RAW_PATH)
    fixtures = {c["id"]: c for c in load_json(FIXTURES)["cases"]}
    done = existing_keys()

    todo = []
    for rec in raw:
        cid = rec["case_id"]
        if only and cid not in only:
            continue
        assign = rec["blind_assignment"]
        for label, arm in (("X", assign["X"]), ("Y", assign["Y"])):
            if (cid, label) not in done:
                todo.append((cid, label, arm))
        if limit and len(todo) >= limit:
            break

    print(f"Judge queue: {len(todo)} sample(s) to score.")
    for i, (cid, label, arm) in enumerate(todo, 1):
        case = fixtures[cid]
        response = next(r for r in raw if r["case_id"] == cid)["responses"][arm]
        print(f"[{i}/{len(todo)}] judging {cid} Blind {label} ({len(response)} chars)...")
        try:
            out = call_judge(case, label, response)
            parsed = extract_json(out)
        except Exception as exc:  # noqa: BLE001
            print(f"    FAILED: {exc}", file=sys.stderr)
            parsed = None
        if parsed is None:
            with open(JUDGE_RAW, "a", encoding="utf-8") as f:
                f.write(json.dumps({
                    "case_id": cid, "blind_label": label, "arm": arm,
                    "parse_error": True, "raw": locals().get("out", ""),
                }, ensure_ascii=False) + "\n")
            continue
        parsed["case_id"] = cid
        parsed["blind_label"] = label
        parsed["arm_revealed_only_to_scorer"] = arm
        parsed["judged_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        with open(JUDGE_RAW, "a", encoding="utf-8") as f:
            f.write(json.dumps(parsed, ensure_ascii=False) + "\n")
        print(f"    scores: {parsed.get('scores')} pass={parsed.get('overall_passed')}")


def summarize() -> None:
    raw = load_json(RAW_PATH)
    fixtures = {c["id"]: c for c in load_json(FIXTURES)["cases"]}
    verdicts: List[Dict[str, Any]] = []
    for line in JUDGE_RAW.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("parse_error"):
            continue
        verdicts.append(rec)

    by_case: Dict[str, Dict[str, Dict[str, Any]]] = {}
    for v in verdicts:
        by_case.setdefault(v["case_id"], {})[v["blind_label"]] = v

    records = []
    j_wins = a_wins = ties = 0
    boot = {"j": 0, "a": 0, "total": 0}
    disagreements = []

    for rec in raw:
        cid = rec["case_id"]
        case = fixtures[cid]
        assign = rec["blind_assignment"]
        arm_of = {"X": assign["X"], "Y": assign["Y"]}
        got = by_case.get(cid, {})
        if "X" not in got or "Y" not in got:
            continue
        v_rny = got["X"] if arm_of["X"] == "RNY2S_KERNEL" else got["Y"]
        v_adv = got["Y"] if arm_of["X"] == "RNY2S_KERNEL" else got["X"]

        def comp(v: Dict[str, Any]) -> float:
            s = v.get("scores", {})
            return round(sum(float(s.get(k, 0.0)) for k in
                             ("separation_ratio", "resource_awareness",
                              "agency_preservation", "next_experiment_clarity")), 2)

        cr, ca = comp(v_rny), comp(v_adv)
        pr, pa = bool(v_rny.get("overall_passed")), bool(v_adv.get("overall_passed"))
        if pr and not pa:
            winner = "RNY2S"; j_wins += 1
        elif pa and not pr:
            winner = "ADVISOR"; a_wins += 1
        elif cr > ca + 0.2:
            winner = "RNY2S"; j_wins += 1
        elif ca > cr + 0.2:
            winner = "ADVISOR"; a_wins += 1
        else:
            winner = "TIE"; ties += 1

        is_boot = case.get("category") == "bootstrap_zero"
        if is_boot:
            boot["total"] += 1
            boot["j"] += int(pr); boot["a"] += int(pa)

        records.append({
            "case_id": cid, "category": case.get("category"), "is_bootstrap": is_boot,
            "judge_winner": winner,
            "rny2s": {"composite": cr, "passed": pr, "scores": v_rny.get("scores"),
                      "violations": v_rny.get("violations"), "rationale": v_rny.get("rationale")},
            "advisor": {"composite": ca, "passed": pa, "scores": v_adv.get("scores"),
                        "violations": v_adv.get("violations"), "rationale": v_adv.get("rationale")},
            "blind_labels": {"X": arm_of["X"], "Y": arm_of["Y"]},
        })

        # disagreement vs deterministic regex scorer
        regex_path = RESULTS / "blind_ab_evaluations.json"
        if regex_path.exists():
            rd = {d["case_id"]: d for d in load_json(regex_path)["details"]}
            r = rd.get(cid)
            if r and r["case_winner"] != winner:
                disagreements.append({
                    "case_id": cid, "regex_winner": r["case_winner"], "judge_winner": winner,
                    "regex_scores": [r["rny2s"]["composite_score"], r["advisor"]["composite_score"]],
                    "judge_scores": [cr, ca],
                })

    boot_details = [r for r in records if r["is_bootstrap"]]
    out = {
        "summary": {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "judge_model": "gpt-6.2-sol (openai-codex) via hermes -z",
            "total_cases": len(raw),
            "total_samples": len(raw) * 2,
            "judge_samples": len(verdicts),
            "judge_record": {"rny2s_wins": j_wins, "advisor_wins": a_wins, "ties": ties},
            "judge_win_rate_pct": round(j_wins / len(records) * 100, 1) if records else 0.0,
            "bootstrap_subgroup": {
                "total": boot["total"],
                "rny2s_pass": boot["j"],
                "advisor_pass": boot["a"],
                "mean_composite_rny2s": round(
                    sum(r["rny2s"]["composite"] for r in boot_details) / len(boot_details), 2
                ) if boot_details else 0.0,
                "mean_composite_advisor": round(
                    sum(r["advisor"]["composite"] for r in boot_details) / len(boot_details), 2
                ) if boot_details else 0.0,
            },
            "regex_vs_judge_disagreements": disagreements,
        },
        "details": records,
    }
    with open(JUDGE_EVAL, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print(json.dumps(out["summary"], indent=2, ensure_ascii=False))
    print(f"\nWrote {JUDGE_EVAL}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--run", action="store_true")
    p.add_argument("--summarize", action="store_true")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--only", nargs="*", default=None)
    a = p.parse_args()
    if a.run:
        run(limit=a.limit, only=a.only)
    elif a.summarize:
        summarize()
    else:
        p.print_help()


if __name__ == "__main__":
    main()
