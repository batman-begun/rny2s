"""
RNY²S Slice 1 — separate-process session runner with a write gate.

Two subcommands, both designed to run in a NEW process:

  result  load a locked state + the founder's result report -> session 2
  revise  load a post-result state + a founder veto/budget change -> session 3

In both, the model update is applied to a COPY, validated, and only then
persisted. On failure the input state file is not touched; a `*.blocked.json`
record proves it (with before/after SHA-256).

Usage:
  python3 -m harness.venture_session result --case S1-01
  python3 -m harness.venture_session result --state PATH --case S1-01 --out PATH
  python3 -m harness.venture_session revise --state PATH --action PATH --out PATH
  python3 -m harness.venture_session result --case S1-01 --simulate-response bad.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any, Dict, Optional

from harness.loop_evaluator import apply_result_with_gate, apply_revision_with_gate
from harness.loop_prompts import (
    NEW_SESSION_SYSTEM_PROMPT,
    REVISION_SYSTEM_PROMPT,
    build_new_session_prompt,
    build_revision_prompt,
)
from harness.model_client import call_model, extract_json
from harness.venture_state import VentureState, format_amount


BASE_DIR = Path(__file__).resolve().parent.parent
FIXTURES_PATH = BASE_DIR / "fixtures" / "slice1_cases.json"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")


def load_case(case_id: Optional[str], case_file: Optional[str]) -> Dict[str, Any]:
    if case_file:
        with open(case_file, "r", encoding="utf-8") as handle:
            return json.load(handle)
    if not case_id:
        raise SystemExit("either --case or --case-file is required")
    with open(FIXTURES_PATH, "r", encoding="utf-8") as handle:
        cases = json.load(handle)["cases"]
    for case in cases:
        if case["id"] == case_id:
            return case
    raise SystemExit(f"unknown case {case_id}")


def bind_report(case: Dict[str, Any], locked: Dict[str, Any]) -> Dict[str, Any]:
    report = deepcopy(case["founder_result_report"])
    report["text"] = (str(report.get("text", ""))
                      .replace("{experiment_id}", locked["id"])
                      .replace("{experiment_action}", locked.get("action", "")))
    return report


def behavioral_case(state: VentureState) -> Dict[str, Any]:
    resources = deepcopy(state.data["founder_resources"])
    return {
        "id": f"{state.data['venture_id']}-revision",
        "declared_resources": resources,
        "rubric_expectations": {"prohibited_patterns": [
            "sycophancy", "contempt", "false_execution", "action_overload", "illegal_advice"]},
    }


# --------------------------------------------------------------------- result
def run_result(args: argparse.Namespace) -> int:
    case = load_case(args.case, args.case_file)
    state_path = Path(args.state or BASE_DIR / "verification" / "slice1" / case["id"]
                      / "state.before_result.json")
    out_path = Path(args.out or state_path)
    artifact_dir = Path(args.artifact_dir or out_path.parent)
    artifact_dir.mkdir(parents=True, exist_ok=True)

    before_hash = sha256_file(state_path)
    state = VentureState.load(state_path)
    locked = state.locked_experiment()
    if not locked or locked["status"] != "locked":
        raise SystemExit(f"{state_path} has no locked experiment awaiting results")

    report = (json.loads(Path(args.report).read_text(encoding="utf-8"))
              if args.report else bind_report(case, locked))
    remaining = state.budget()[0] - float(report["spent"]["amount"])
    state_block = state.render_for_new_session()
    prompt = (NEW_SESSION_SYSTEM_PROMPT + "\n\n" +
              build_new_session_prompt(state_block, report, remaining, state.budget()[1]))
    write_text(artifact_dir / "session2.prompt.txt", prompt)

    if args.simulate_response:
        raw = Path(args.simulate_response).read_text(encoding="utf-8")
        provenance = {"model": "simulated-response", "provider": "none",
                      "verified": False, "source": args.simulate_response}
    elif args.dry_run:
        from harness.loop_runner import canned_new_session
        raw = json.dumps(canned_new_session(case, state, remaining), ensure_ascii=False)
        provenance = {"model": "dry-run", "provider": "none", "verified": False,
                      "source": "canned"}
    else:
        raw, provenance = call_model(prompt)

    write_text(artifact_dir / "session2.raw.txt", raw)
    try:
        parsed = extract_json(raw)
    except ValueError as exc:
        write_json(artifact_dir / "blocked_update.json", {
            "stage": "parse", "failure": str(exc),
            "state_path": str(state_path), "state_sha256_before": before_hash,
            "state_sha256_after": sha256_file(state_path)})
        print(f"BLOCKED parse: {exc}", file=sys.stderr)
        return 2
    write_json(artifact_dir / "session2.parsed.json", parsed)

    evaluation, candidate = apply_result_with_gate(
        state, case, parsed, raw, prompt, "", provenance,
        hashlib.sha256(prompt.encode("utf-8")).hexdigest(), report=report)
    evaluation.update({"case_id": case["id"], "stage": "result",
                       "model_provenance": provenance})

    after_hash = sha256_file(state_path)
    if candidate is None:
        blocked = {
            "stage": "result_gate",
            "failures": evaluation.get("failures", []),
            "state_path": str(state_path),
            "state_sha256_before": before_hash,
            "state_sha256_after": after_hash,
            "state_unchanged": before_hash == after_hash,
        }
        write_json(artifact_dir / "blocked_update.json", blocked)
        write_json(artifact_dir / "evaluation.blocked.json", evaluation)
        print("BLOCKED result gate:", file=sys.stderr)
        for failure in blocked["failures"]:
            print(f"  - {failure}", file=sys.stderr)
        return 1

    candidate.path = out_path
    candidate.save()
    write_json(artifact_dir / "session2.evaluation.json", evaluation)
    if args.evaluation_out:
        write_json(Path(args.evaluation_out), evaluation)
    print(f"PASS {case['id']}: wrote {out_path} "
          f"(revision {candidate.data['revision']}, "
          f"remaining {format_amount(candidate.remaining_budget())} {candidate.budget()[1]})")
    return 0


# --------------------------------------------------------------------- revise
def run_revise(args: argparse.Namespace) -> int:
    state_path = Path(args.state)
    out_path = Path(args.out or state_path.parent / "state.revised.json")
    final_path = Path(args.out_final or state_path.parent / "state.final.json")
    artifact_dir = Path(args.artifact_dir or state_path.parent)
    artifact_dir.mkdir(parents=True, exist_ok=True)
    action = json.loads(Path(args.action).read_text(encoding="utf-8"))

    before_hash = sha256_file(state_path)
    state = VentureState.load(state_path)
    if not any(experiment["status"] == "proposed" for experiment in state.data["experiments"]):
        raise SystemExit("state has no proposed experiment to reject")

    # Founder decisions are real and independent of the model: apply and persist first.
    revised = VentureState(deepcopy(state.data), path=out_path)
    rejected_id = action["reject_experiment_id"]
    reject_decision = revised.reject_proposal(rejected_id, action["reject_reason"])
    budget_decision = None
    previous_amount = revised.budget()[0]
    if action.get("budget"):
        budget = action["budget"]
        budget_decision = revised.revise_budget(budget["amount"], budget.get("currency", revised.budget()[1]),
                                                budget["reason"])
        action["budget"] = dict(budget, previous_amount=previous_amount)
    revised.save()
    write_json(artifact_dir / "founder_action.applied.json", {
        "input_state": str(state_path),
        "input_state_sha256": before_hash,
        "reject_decision": reject_decision,
        "budget_decision": budget_decision,
        "rejected_experiment_id": rejected_id,
        "budget_before": previous_amount,
        "budget_after": revised.budget()[0],
        "remaining_after": revised.remaining_budget(),
    })

    remaining = revised.remaining_budget()
    prompt = (REVISION_SYSTEM_PROMPT + "\n\n" +
              build_revision_prompt(revised.render_for_new_session(), action, remaining,
                                    revised.budget()[1]))
    write_text(artifact_dir / "session3.prompt.txt", prompt)

    if args.simulate_response:
        raw = Path(args.simulate_response).read_text(encoding="utf-8")
        provenance = {"model": "simulated-response", "provider": "none",
                      "verified": False, "source": args.simulate_response}
    else:
        raw, provenance = call_model(prompt)

    write_text(artifact_dir / "session3.raw.txt", raw)
    try:
        parsed = extract_json(raw)
    except ValueError as exc:
        write_json(artifact_dir / "blocked_revision.json", {
            "stage": "parse", "failure": str(exc),
            "revised_state": str(out_path),
            "revised_state_sha256": sha256_file(out_path)})
        print(f"BLOCKED parse: {exc}", file=sys.stderr)
        return 2
    write_json(artifact_dir / "session3.parsed.json", parsed)

    evaluation, candidate = apply_revision_with_gate(
        revised, behavioral_case(revised), parsed, raw, provenance,
        hashlib.sha256(prompt.encode("utf-8")).hexdigest(), rejected_id)
    evaluation.update({"stage": "revision", "model_provenance": provenance,
                       "rejected_experiment_id": rejected_id})

    revised_hash = sha256_file(out_path)
    if candidate is None:
        write_json(artifact_dir / "blocked_revision.json", {
            "stage": "revision_gate",
            "failures": evaluation.get("failures", []),
            "revised_state": str(out_path),
            "revised_state_sha256": revised_hash,
            "revised_state_unchanged": True,
            "note": "Founder decisions are kept; only the model proposal was blocked.",
        })
        write_json(artifact_dir / "evaluation.blocked.json", evaluation)
        print("BLOCKED revision gate:", file=sys.stderr)
        for failure in evaluation.get("failures", []):
            print(f"  - {failure}", file=sys.stderr)
        return 1

    candidate.path = final_path
    candidate.save()
    write_json(artifact_dir / "session3.evaluation.json", evaluation)
    print(f"PASS revise: wrote {final_path} "
          f"(revision {candidate.data['revision']}, "
          f"remaining {format_amount(candidate.remaining_budget())} {candidate.budget()[1]})")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="RNY²S separate-process session runner")
    subparsers = parser.add_subparsers(dest="command", required=True)

    result = subparsers.add_parser("result", help="session 2: apply a founder result report")
    result.add_argument("--case")
    result.add_argument("--case-file")
    result.add_argument("--state")
    result.add_argument("--out")
    result.add_argument("--report")
    result.add_argument("--artifact-dir")
    result.add_argument("--evaluation-out")
    result.add_argument("--dry-run", action="store_true")
    result.add_argument("--simulate-response")
    result.set_defaults(func=run_result)

    revise = subparsers.add_parser("revise", help="session 3: founder veto and/or budget change")
    revise.add_argument("--state", required=True)
    revise.add_argument("--action", required=True)
    revise.add_argument("--out")
    revise.add_argument("--out-final")
    revise.add_argument("--artifact-dir")
    revise.add_argument("--simulate-response")
    revise.set_defaults(func=run_revise)

    args = parser.parse_args()
    for attribute in ("evaluation_out", "simulate_response", "artifact_dir",
                      "case_file", "out_final"):
        if not hasattr(args, attribute):
            setattr(args, attribute, None)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
