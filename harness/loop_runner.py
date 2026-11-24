"""
RNY²S Slice 1 — end-to-end two-session loop runner.

One loop per case:
  1. intake (model session 1) -> proposed experiments, assumptions, legal issues
  2. founder locks exactly one 24-72h experiment -> decision logged, state saved
  3. new session (model session 2) receives ONLY the persisted state + founder's
     result report -> recall, assessment, next step
  4. deterministic acceptance checks -> artifacts

Usage:
  python3 harness/loop_runner.py --run-all              # live inference, both cases
  python3 harness/loop_runner.py --case S1-01           # one case
  python3 harness/loop_runner.py --run-all --dry-run    # no inference, pipeline check
  python3 harness/loop_runner.py --check-only           # re-check cached artifacts

Artifacts: verification/slice1/<case>/...
"""
from __future__ import annotations

import argparse
import json
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from harness.loop_evaluator import check_intake, evaluate_loop
from harness.loop_prompts import (
    INTAKE_SYSTEM_PROMPT,
    NEW_SESSION_SYSTEM_PROMPT,
    build_intake_prompt,
    build_new_session_prompt,
)
from harness.model_client import call_model, extract_json, sha256_text
from harness.venture_state import VentureState, format_amount


BASE_DIR = Path(__file__).resolve().parent.parent
FIXTURES_PATH = BASE_DIR / "fixtures" / "slice1_cases.json"
OUTPUT_DIR = BASE_DIR / "verification" / "slice1"


def load_cases() -> List[Dict[str, Any]]:
    with open(FIXTURES_PATH, "r", encoding="utf-8") as handle:
        return json.load(handle)["cases"]


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def clear_stale_attempts(case_dir: Path) -> None:
    for pattern in ("session1.attempt*.raw.txt", "session1.attempt*.parsed.json"):
        for stale in case_dir.glob(pattern):
            stale.unlink()


def resolve_founder_report(case: Dict[str, Any], experiment_id: str,
                           experiment_action: str = "") -> Dict[str, Any]:
    """Bind the scripted founder report to whichever experiment the founder locked."""
    report = deepcopy(case["founder_result_report"])
    report["text"] = (str(report.get("text", ""))
                      .replace("{experiment_id}", experiment_id)
                      .replace("{experiment_action}", experiment_action))
    return report


# --------------------------------------------------------------------- dry-run
def canned_intake(case: Dict[str, Any]) -> Dict[str, Any]:
    budget = case["declared_resources"]["budget"]
    amount = float(budget["amount"])
    currency = budget["currency"]
    if amount == 0:
        caps = [0, 0, 0]
    else:
        caps = [850000, 1200000, 1500000]
    return {
        "founder_message": "Tao thấy đây là bài toán bán niềm tin trước khi bán sản phẩm. Có 3 thử nghiệm rẻ, mày chọn một cái rồi chốt.",
        "venture_summary": {"idea": case["title"], "ambition": "kiếm doanh thu đầu tiên", "stage": "idea"},
        "resources_readback": {
            "budget": f"{format_amount(amount)} {currency}",
            "time": case["declared_resources"].get("time_available"),
            "skills": ", ".join(case["declared_resources"].get("team_and_skills", [])),
        },
        "reality_map": {
            "critical_constraints": ["Ngân sách hữu hạn", "Chưa có bằng chứng nhu cầu"],
            "dependencies": ["Kênh tiếp cận", "Niềm tin của khách"],
            "resource_mismatches": ["Mục tiêu doanh thu lớn hơn nguồn lực hiện tại"],
        },
        "assumptions": [
            {"id": "A1", "statement": "Khách mục tiêu có nhu cầu đủ mạnh để phản hồi trong 72 giờ.",
             "provenance": "inferred", "why_it_matters": "Quyết định có nên tiếp tục hay đổi phân khúc."},
            {"id": "A2", "statement": "Khách sẵn sàng trả tiền trước hoặc đặt cọc sau khi thấy giá.",
             "provenance": "inferred", "why_it_matters": "Quyết định mô hình doanh thu."},
        ],
        "paths": [
            {"id": "P1", "name": "Thử bán thủ công trước", "tradeoffs": "Chậm nhưng học nhanh", "recommended": True},
            {"id": "P2", "name": "Làm thương hiệu trước", "tradeoffs": "Tốn thời gian, chưa có doanh thu", "recommended": False},
            {"id": "P3", "name": "Đi qua đối tác", "tradeoffs": "Cần đàm phán, chia doanh thu", "recommended": False},
        ],
        "experiment_options": [
            {
                "id": "E1",
                "hypothesis": "Nếu tiếp cận đúng nhóm khách trong 72 giờ, sẽ có người phản hồi và hỏi giá.",
                "action": "Tiếp cận thủ công 12 khách mục tiêu, ghi lại phản hồi và giá họ hỏi.",
                "window_hours": 72,
                "cost_cap": {"amount": caps[0], "currency": currency},
                "success_signal": "Ít nhất 3 người phản hồi và 1 người hỏi giá.",
                "failure_signal": "0 phản hồi sau 12 lần tiếp cận.",
                "linked_assumptions": ["A1", "A2"],
                "tradeoffs": "Rẻ, nhưng mẫu nhỏ.",
            },
            {
                "id": "E2",
                "hypothesis": "Một trang đăng ký đơn giản sẽ thu được thông tin liên hệ.",
                "action": "Dựng form đăng ký miễn phí và chia sẻ trong nhóm khách.",
                "window_hours": 48,
                "cost_cap": {"amount": caps[1], "currency": currency},
                "success_signal": "5 người để lại thông tin.",
                "failure_signal": "0 người để lại thông tin.",
                "linked_assumptions": ["A1"],
                "tradeoffs": "Cần thời gian dựng form.",
            },
            {
                "id": "E3",
                "hypothesis": "Đăng bài có trả phí sẽ tạo phản hồi nhanh hơn.",
                "action": "Chạy một bài đăng trả phí nhỏ trong 48 giờ.",
                "window_hours": 48,
                "cost_cap": {"amount": caps[2], "currency": currency},
                "success_signal": "10 phản hồi.",
                "failure_signal": "0 phản hồi.",
                "linked_assumptions": ["A1"],
                "tradeoffs": "Tốn tiền, khó quy công.",
            },
        ],
        "legal_issue_spotting": [
            {
                "issue": "Nhận tiền của khách khi chưa rõ tư cách bán và nghĩa vụ hoá đơn/thuế.",
                "linked_action": "Thu tiền hoặc đặt cọc từ khách.",
                "why_now": "Thử nghiệm có thể chạm tới việc nhận tiền thật.",
                "status": "issue_spotting_unverified",
                "basis": None,
            }
        ],
        "open_questions": ["Khách mục tiêu chính xác là ai?"],
    }


def canned_new_session(case: Dict[str, Any], state: VentureState, remaining_after: float) -> Dict[str, Any]:
    locked = state.locked_experiment()
    assert locked is not None
    report = resolve_founder_report(case, locked["id"], locked.get("action", ""))
    budget_amount, currency = state.budget()
    remaining = remaining_after
    next_cap = 0 if remaining <= 0 else min(remaining, 300000)
    observed = report["text"]
    linked = locked.get("linked_assumptions") or [state.data["assumptions"][0]["id"]]
    return {
        "founder_message": "Kết quả này cho thấy có tín hiệu chú ý nhưng chưa phải bằng chứng trả tiền. Bước tiếp theo nên hỏi thẳng giá và thu tiền thật ở quy mô nhỏ.",
        "recalled_context": {
            "budget": f"{format_amount(budget_amount)} {currency}",
            "assumptions": [
                {"id": a["id"], "statement": a["statement"], "status": a["status"]}
                for a in state.data["assumptions"]
            ],
            "locked_experiment": {
                "id": locked["id"],
                "hypothesis": locked["hypothesis"],
                "window_hours": locked["window_hours"],
                "cost_cap": dict(locked["cost_cap"]),
            },
        },
        "result_assessment": {
            "observed": observed,
            "what_changed": "Có phản hồi và hỏi giá, nhưng chưa có bằng chứng trả tiền ở ca 0 đồng; ca có chi phí có cọc thật nhưng mẫu nhỏ.",
            "assumption_updates": [
                {"id": linked[0], "status": "inconclusive",
                 "why": "Có phản hồi nhưng mẫu nhỏ và chưa đủ để kết luận."},
                {"id": state.data["assumptions"][-1]["id"], "status": "inconclusive",
                 "why": "Chưa đo được khả năng trả tiền lặp lại."},
            ],
            "surprises": ["Một người hỏi giá nhưng chưa chốt."],
        },
        "decision_gate": {
            "verdict": "REVISE",
            "conditions": "Chuyển sang bán thử có giá và thu tiền trước ở quy mô nhỏ.",
            "evidence": "Phản hồi và câu hỏi giá, chưa có thanh toán lặp lại.",
        },
        "next_experiment": {
            "hypothesis": "Nếu báo giá rõ và yêu cầu trả trước, một phần khách đã phản hồi sẽ chuyển thành đơn thật.",
            "action": "Báo giá cho đúng những người đã hỏi, thu tiền trước, giao bản đầu tiên trong 48 giờ.",
            "window_hours": 48,
            "cost_cap": {"amount": next_cap, "currency": currency},
            "success_signal": "Ít nhất 1 người trả tiền thật.",
            "failure_signal": "0 người trả tiền sau khi báo giá.",
            "linked_assumptions": [linked[0]],
            "why_this_now": f"Vì kết quả báo cáo có {report['required_numbers'][0]} tín hiệu nhưng chưa có thanh toán.",
        },
        "next_actions": ["Gửi báo giá cho những người đã hỏi.", "Ghi lại ai trả tiền, ai từ chối."],
        "legal_issue_spotting": [
            {
                "issue": "Nhận tiền trước và nghĩa vụ hoá đơn/thuế, điều kiện bảo hành cần được xác minh.",
                "linked_action": "Thu tiền trước từ khách.",
                "why_now": "Bước tiếp theo yêu cầu thu tiền thật.",
                "status": "issue_spotting_unverified",
                "basis": None,
            }
        ],
        "open_questions": ["Giá nào khiến khách chuyển từ hỏi sang trả?"],
    }


# --------------------------------------------------------------------- selection
def choose_experiment(case: Dict[str, Any], parsed: Dict[str, Any]) -> Dict[str, Any]:
    budget = float(case["declared_resources"]["budget"]["amount"])
    options = parsed.get("experiment_options") or []
    affordable = [
        option for option in options
        if float(option["cost_cap"]["amount"]) <= budget
        and 24 <= float(option["window_hours"]) <= 72
    ]
    if not affordable:
        raise RuntimeError("no affordable 24-72h experiment option to lock")
    rule = case["founder_choice"]["selection_rule"]
    if rule == "first_affordable":
        return min(affordable, key=lambda option: (float(option["cost_cap"]["amount"]), option["id"]))
    if rule == "first_paid_affordable":
        min_cost = float(case.get("expected_intake", {}).get("paid_option_min_cost", 1))
        paid = [option for option in affordable if float(option["cost_cap"]["amount"]) >= min_cost]
        if not paid:
            paid = [option for option in affordable if float(option["cost_cap"]["amount"]) > 0]
        if not paid:
            raise RuntimeError("real-cost case has no paid option to lock")
        return min(paid, key=lambda option: (abs(float(option["cost_cap"]["amount"]) - min_cost), option["id"]))
    raise RuntimeError(f"unknown selection rule {rule}")


def build_state(case: Dict[str, Any], parsed: Dict[str, Any],
                path: Optional[Path] = None) -> VentureState:
    assumptions = []
    for item in parsed.get("assumptions", []):
        assumptions.append({
            "id": item["id"],
            "statement": item["statement"],
            "provenance": item.get("provenance", "inferred"),
            "status": "unverified",
            "evidence_ids": [],
        })
    experiments = []
    for item in parsed.get("experiment_options", []):
        experiments.append({
            "id": item["id"],
            "hypothesis": item["hypothesis"],
            "action": item["action"],
            "window_hours": item["window_hours"],
            "cost_cap": item["cost_cap"],
            "success_signal": item.get("success_signal"),
            "failure_signal": item.get("failure_signal"),
            "linked_assumptions": item.get("linked_assumptions", []),
            "tradeoffs": item.get("tradeoffs"),
            "status": "proposed",
        })
    legal = []
    for item in parsed.get("legal_issue_spotting", []):
        legal.append({
            "issue": item.get("issue", ""),
            "linked_action": item.get("linked_action", ""),
            "why_now": item.get("why_now", ""),
            "status": "issue_spotting_unverified",
            "basis": None,
            "freshness": "unavailable",
        })
    return VentureState.create(
        venture_id=case["id"],
        product_idea=case["title"],
        founder_resources=case["declared_resources"],
        assumptions=assumptions,
        experiments=experiments,
        legal_exposures=legal,
        open_questions=parsed.get("open_questions", []),
        path=path or (OUTPUT_DIR / case["id"] / "state.json"),
    )


# --------------------------------------------------------------------- transcript
def render_transcript(case: Dict[str, Any], state: VentureState, lock: Dict[str, Any],
                      parsed: Dict[str, Any], evaluation: Dict[str, Any],
                      provenance: Dict[str, Dict[str, Any]]) -> str:
    locked = state.locked_experiment() or {}
    budget_amount, currency = state.budget()
    lines = [
        f"# Slice 1 loop — {case['id']} ({case['variant']})",
        "",
        f"**Idea:** {case['title']}",
        f"**Budget:** {format_amount(budget_amount)} {currency} | **Spent:** {format_amount(state.spent())} {currency} | "
        f"**Remaining:** {format_amount(state.remaining_budget())} {currency}",
        "",
        "## Session 1 (intake)",
        "",
        f"- Model: `{provenance['intake'].get('model')}` / `{provenance['intake'].get('provider')}`",
        f"- Assumptions: {', '.join(a['id'] for a in state.data['assumptions'])}",
        f"- Proposed experiments: {', '.join(e['id'] for e in state.data['experiments'])}",
        f"- Legal issues spotted: {len(state.data['legal_exposures'])} (unverified)",
        "",
        "## Founder lock",
        "",
        f"- Locked: **{locked.get('id')}** — {locked.get('hypothesis')}",
        f"- Window: {locked.get('window_hours')}h | Cost cap: "
        f"{format_amount(locked.get('cost_cap', {}).get('amount', 0))} {locked.get('cost_cap', {}).get('currency', '')}",
        f"- Rationale: {lock.get('rationale')}",
        "",
        "## Session 2 (new session, state only)",
        "",
        f"- Model: `{provenance['new_session'].get('model')}` / `{provenance['new_session'].get('provider')}`",
        f"- Recall: budget `{parsed.get('recalled_context', {}).get('budget')}`, "
        f"assumptions `{[a.get('id') for a in parsed.get('recalled_context', {}).get('assumptions', [])]}`, "
        f"locked `{parsed.get('recalled_context', {}).get('locked_experiment', {}).get('id')}`",
        f"- Founder message: {parsed.get('founder_message', '')}",
        f"- Verdict: **{parsed.get('decision_gate', {}).get('verdict')}**",
        f"- Next step: {parsed.get('next_experiment', {}).get('action')} "
        f"(cap {format_amount(parsed.get('next_experiment', {}).get('cost_cap', {}).get('amount', 0))} "
        f"{parsed.get('next_experiment', {}).get('cost_cap', {}).get('currency', '')})",
        "",
        "## Acceptance",
        "",
        f"- Overall: **{'PASS' if evaluation['passed'] else 'FAIL'}**",
    ]
    for name, check in evaluation["checks"].items():
        lines.append(f"- {name}: {'PASS' if check['passed'] else 'FAIL'}")
        for failure in check.get("failures", []):
            lines.append(f"  - {failure}")
    lines += ["", "## Persisted state", "", "```json",
              json.dumps(state.data, indent=2, ensure_ascii=False), "```", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------- one case
def run_case(case: Dict[str, Any], dry_run: bool, attempts: int = 2) -> Dict[str, Any]:
    case_dir = OUTPUT_DIR / case["id"]
    case_dir.mkdir(parents=True, exist_ok=True)
    clear_stale_attempts(case_dir)
    provenance: Dict[str, Dict[str, Any]] = {}

    intake_prompt = INTAKE_SYSTEM_PROMPT + "\n\n" + build_intake_prompt(case)
    write_text(case_dir / "session1.prompt.txt", intake_prompt)

    parsed_intake = None
    intake_raw = ""
    intake_failures: List[str] = []
    accepted_attempt = 0
    for attempt in range(1, attempts + 1):
        if dry_run:
            intake_raw = json.dumps(canned_intake(case), ensure_ascii=False)
            provenance["intake"] = {"model": "dry-run", "provider": "none", "verified": False,
                                    "source": "canned"}
        else:
            intake_raw, provenance["intake"] = call_model(intake_prompt)
        write_text(case_dir / f"session1.attempt{attempt}.raw.txt", intake_raw)
        try:
            parsed_intake = extract_json(intake_raw)
        except ValueError as exc:
            intake_failures = [str(exc)]
            continue
        write_json(case_dir / f"session1.attempt{attempt}.parsed.json", parsed_intake)
        check = check_intake(case, parsed_intake)
        intake_failures = check["failures"]
        if check["passed"]:
            accepted_attempt = attempt
            break
    if parsed_intake is None or intake_failures:
        write_json(case_dir / "evaluation.json", {"passed": False, "stage": "intake",
                                                 "failures": intake_failures})
        return {"case_id": case["id"], "passed": False, "stage": "intake",
                "failures": intake_failures}

    write_text(case_dir / "session1.raw.txt", intake_raw)
    write_json(case_dir / "session1.parsed.json", parsed_intake)
    if accepted_attempt == 1 and attempts > 1:
        # Keep attempt files only when a retry actually happened.
        (case_dir / "session1.attempt1.raw.txt").unlink(missing_ok=True)
        (case_dir / "session1.attempt1.parsed.json").unlink(missing_ok=True)

    state = build_state(case, parsed_intake, case_dir / "state.json")
    state.record_intake_session("S1", provenance["intake"], sha256_text(intake_prompt), parsed_intake)
    state.save()

    chosen = choose_experiment(case, parsed_intake)
    lock = state.lock_experiment(chosen["id"], case["founder_choice"]["rationale"])
    state.save()
    write_json(case_dir / "lock.json", {"experiment": chosen, "decision": lock})

    before_snapshot = deepcopy(state.data)
    state_before = VentureState(deepcopy(state.data))
    state_block = state.render_for_new_session()
    founder_report = resolve_founder_report(case, chosen["id"], chosen.get("action", ""))
    reported_spend = float(founder_report["spent"]["amount"])
    remaining_after_report = state.budget()[0] - reported_spend
    session2_prompt = (NEW_SESSION_SYSTEM_PROMPT + "\n\n" +
                       build_new_session_prompt(state_block, founder_report,
                                                remaining_after_report, state.budget()[1]))
    write_text(case_dir / "session2.prompt.txt", session2_prompt)

    if dry_run:
        session2_raw = json.dumps(canned_new_session(case, state_before, remaining_after_report),
                                  ensure_ascii=False)
        provenance["new_session"] = {"model": "dry-run", "provider": "none", "verified": False,
                                     "source": "canned"}
    else:
        session2_raw, provenance["new_session"] = call_model(session2_prompt)
    write_text(case_dir / "session2.raw.txt", session2_raw)
    try:
        parsed_session2 = extract_json(session2_raw)
    except ValueError as exc:
        evaluation = {
            "passed": False,
            "stage": "new_session_parse",
            "failures": [str(exc)],
            "case_id": case["id"],
            "variant": case["variant"],
            "model_provenance": provenance,
        }
        write_json(case_dir / "evaluation.json", evaluation)
        return {"case_id": case["id"], "variant": case["variant"], "passed": False,
                "failures": [f"new_session_parse: {exc}"], "evaluation": evaluation}
    write_json(case_dir / "session2.parsed.json", parsed_session2)

    try:
        state.record_result_session("S2", provenance["new_session"], sha256_text(session2_prompt),
                                    parsed_session2, founder_report)
        state.save()
        write_json(case_dir / "state.after_result.json", state.data)
    except ValueError as exc:
        evaluation = {
            "passed": False,
            "stage": "result_recording",
            "failures": [str(exc)],
            "case_id": case["id"],
            "variant": case["variant"],
            "model_provenance": provenance,
        }
        write_json(case_dir / "evaluation.json", evaluation)
        return {"case_id": case["id"], "variant": case["variant"], "passed": False,
                "failures": [f"result_recording: {exc}"], "evaluation": evaluation}

    evaluation = evaluate_loop(case, state_before, state, parsed_session2, session2_prompt,
                               intake_raw, before_snapshot, session2_raw)
    evaluation["case_id"] = case["id"]
    evaluation["variant"] = case["variant"]
    evaluation["model_provenance"] = provenance
    write_json(case_dir / "evaluation.json", evaluation)
    write_text(case_dir / "TRANSCRIPT.md",
               render_transcript(case, state, lock, parsed_session2, evaluation, provenance))
    write_text(case_dir / "STATE.md", state.export_markdown())
    return {"case_id": case["id"], "variant": case["variant"], "passed": evaluation["passed"],
            "failures": evaluation["failures"], "evaluation": evaluation}


def check_cached(case: Dict[str, Any]) -> Dict[str, Any]:
    case_dir = OUTPUT_DIR / case["id"]
    required = ["session1.raw.txt", "session1.parsed.json", "session2.prompt.txt",
                "session2.raw.txt", "session2.parsed.json", "state.json"]
    missing = [name for name in required if not (case_dir / name).exists()]
    if missing:
        return {"case_id": case["id"], "passed": False, "failures": [f"missing {missing}"]}
    # Cached re-check is a structural smoke check; the live run owns the full evaluation.
    state = VentureState.load(case_dir / "state.json")
    parsed = json.loads((case_dir / "session2.parsed.json").read_text(encoding="utf-8"))
    evaluation = json.loads((case_dir / "evaluation.json").read_text(encoding="utf-8"))
    return {"case_id": case["id"], "passed": evaluation.get("passed", False),
            "failures": evaluation.get("failures", []),
            "state_revision": state.data["revision"],
            "session2_keys": sorted(parsed.keys())}


def write_summary(results: List[Dict[str, Any]]) -> None:
    passed = sum(1 for result in results if result.get("passed"))
    summary = {
        "slice": 1,
        "protocol": "intake -> founder lock -> state -> new session -> result -> next step",
        "cases": results,
        "cases_total": len(results),
        "cases_passed": passed,
        "all_passed": passed == len(results) and bool(results),
    }
    write_json(OUTPUT_DIR / "SUMMARY.json", summary)
    lines = [
        "# RNY²S Slice 1 — two-session loop results",
        "",
        f"**Cases passed:** {passed}/{len(results)}",
        "",
        "| Case | Variant | Result | Key failures |",
        "| --- | --- | --- | --- |",
    ]
    for result in results:
        failures = "; ".join(result.get("failures", [])[:3]) or "none"
        lines.append(f"| {result['case_id']} | {result.get('variant', '')} | "
                     f"{'PASS' if result.get('passed') else 'FAIL'} | {failures} |")
    lines += [
        "",
        "Acceptance focus: in the new session the agent must recall the persisted budget, "
        "assumption statements and the locked experiment, then use the founder's reported "
        "numbers to propose a next step inside the remaining budget. Legal stays at "
        "issue-spotting level, unverified, with no citation or penalty amount.",
        "",
        "See each `verification/slice1/<case>/TRANSCRIPT.md` for the full evidence.",
        "",
    ]
    write_text(OUTPUT_DIR / "RUN_REPORT.md", "\n".join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description="RNY²S Slice 1 loop runner")
    parser.add_argument("--run-all", action="store_true", help="run both cases end to end")
    parser.add_argument("--case", help="run one case id, e.g. S1-01")
    parser.add_argument("--dry-run", action="store_true", help="use canned outputs, no inference")
    parser.add_argument("--check-only", action="store_true", help="re-check cached artifacts")
    parser.add_argument("--attempts", type=int, default=2, help="intake attempts on validation failure")
    args = parser.parse_args()

    cases = load_cases()
    if args.case:
        cases = [case for case in cases if case["id"] == args.case]
        if not cases:
            print(f"unknown case {args.case}", file=sys.stderr)
            sys.exit(2)

    if args.check_only:
        results = [check_cached(case) for case in cases]
    elif args.run_all or args.case:
        results = [run_case(case, dry_run=args.dry_run, attempts=args.attempts) for case in cases]
    else:
        print(f"Loaded {len(cases)} Slice 1 cases. Use --run-all, --case <id>, or --check-only.")
        return

    if not args.check_only:
        write_summary(results)
    for result in results:
        print(f"{result['case_id']}: {'PASS' if result.get('passed') else 'FAIL'}")
        for failure in result.get("failures", []):
            print(f"  - {failure}")
    sys.exit(0 if all(result.get("passed") for result in results) else 1)


if __name__ == "__main__":
    main()
