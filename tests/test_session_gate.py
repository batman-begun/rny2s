"""
Write-gate tests for the separate-process session runner.

The point of these tests is not prose quality: it is that a model update which
fails validation must never be persisted, and that a founder veto/budget change
is preserved while a rejected proposal is recomputed.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

import harness.loop_runner as runner
from harness.loop_evaluator import (
    apply_result_with_gate,
    apply_revision_with_gate,
    check_history_fidelity,
)
from harness.loop_prompts import build_new_session_prompt
from harness.venture_state import VentureState, format_amount


BASE = Path(__file__).resolve().parent.parent


def get_case(case_id="S1-01"):
    return next(case for case in runner.load_cases() if case["id"] == case_id)


def prepared_state(tmp: Path, case_id="S1-01"):
    """Build, lock and persist a state using only a temp dir."""
    case = get_case(case_id)
    state = runner.build_state(case, runner.canned_intake(case), tmp / "state.json")
    state.record_intake_session("S1", {"model": "test"}, "0" * 64,
                                runner.canned_intake(case))
    state.save()
    chosen = runner.choose_experiment(case, runner.canned_intake(case))
    state.lock_experiment(chosen["id"], case["founder_choice"]["rationale"])
    state.save()
    report = runner.resolve_founder_report(case, chosen["id"], chosen.get("action", ""))
    return case, state, report


def canned_revision(revised: VentureState, rejected_id: str) -> dict:
    """Deterministic session-3 payload used only when inference is skipped."""
    budget_amount, currency = revised.budget()
    remaining = revised.remaining_budget()
    rejected = next(experiment for experiment in revised.data["experiments"]
                    if experiment["id"] == rejected_id)
    cap = 0 if remaining <= 0 else min(remaining, 100000)
    return {
        "founder_message": "Tao bỏ phương án cũ vì lý do mày nêu. Tính lại theo ngân sách mới.",
        "history_recall": {
            "budget": f"{format_amount(budget_amount)} {currency}",
            "budget_history": [
                {"decision_id": decision["id"], "change": decision["decision"],
                 "rationale": decision.get("rationale", "")}
                for decision in revised.data["decisions"]
                if decision.get("type") == "budget_revision"
            ],
            "decisions": [
                {"id": decision["id"], "decision": decision["decision"],
                 "status": decision["status"]}
                for decision in revised.data["decisions"]
            ],
            "rejected_experiment_ids": [rejected_id],
            "locked_experiment_id": revised.data["locked_experiment_id"],
        },
        "rejection_acknowledgement": {
            "experiment_id": rejected_id,
            "why_rejected": rejected["rejected_reason"],
            "what_it_rules_out": "Không dùng lại đúng hành động đã bị từ chối.",
        },
        "recalculated_plan": {
            "new_constraints": [f"Còn {format_amount(remaining)} {currency}"],
            "what_changed": f"Ngân sách còn {format_amount(remaining)} {currency} sau khi bị từ chối.",
            "what_did_not_change": "Giả thuyết về nhu cầu vẫn chưa bị bác bỏ.",
        },
        "next_experiment": {
            "hypothesis": "Nếu hỏi trực tiếp 5 người quen đã từng nhờ giúp, sẽ có 1 người đồng ý trả trước.",
            "action": "Hỏi 5 người quen cụ thể, nêu giá và điều kiện, ghi lại ai đồng ý trả trước.",
            "window_hours": 48,
            "cost_cap": {"amount": cap, "currency": currency},
            "success_signal": "1 người đồng ý trả trước.",
            "failure_signal": "0 người đồng ý sau 5 lần hỏi.",
            "linked_assumptions": [revised.data["assumptions"][0]["id"]],
            "why_this_now": f"Vì {rejected_id} đã bị từ chối và ngân sách còn {format_amount(remaining)} {currency}.",
        },
        "next_actions": ["Hỏi 5 người quen."],
        "legal_issue_spotting": [{
            "issue": "Nhận tiền trước cần xác minh nghĩa vụ hoá đơn và điều kiện hoàn tiền.",
            "linked_action": "Thu tiền trước.",
            "why_now": "Đề xuất mới có thể thu tiền.",
            "status": "issue_spotting_unverified",
            "basis": None,
        }],
        "open_questions": ["Ai là 5 người quen phù hợp?"],
    }


class TestResultGate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.case, self.state, self.report = prepared_state(self.dir)
        self.remaining = self.state.budget()[0] - float(self.report["spent"]["amount"])
        self.good = runner.canned_new_session(self.case, self.state, self.remaining)
        self.prompt = build_new_session_prompt(
            self.state.render_for_new_session(), self.report, self.remaining, "VND")

    def gate(self, parsed):
        return apply_result_with_gate(
            self.state, self.case, parsed, json.dumps(parsed, ensure_ascii=False),
            self.prompt, "", {"model": "test"}, "0" * 64, report=self.report)

    def test_valid_update_is_applied(self):
        evaluation, candidate = self.gate(self.good)
        self.assertTrue(evaluation["passed"], evaluation["failures"])
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate.data["revision"], self.state.data["revision"] + 1)

    def test_wrong_budget_blocks_the_update(self):
        bad = deepcopy(self.good)
        bad["recalled_context"]["budget"] = "999.000 VND"
        evaluation, candidate = self.gate(bad)
        self.assertFalse(evaluation["passed"])
        self.assertIsNone(candidate, "a failed update must not produce a writable state")
        self.assertTrue(any("budget recall" in failure for failure in evaluation["failures"]))

    def test_over_budget_next_step_blocks_the_update(self):
        bad = deepcopy(self.good)
        bad["next_experiment"]["cost_cap"]["amount"] = 500000
        evaluation, candidate = self.gate(bad)
        self.assertFalse(evaluation["passed"])
        self.assertIsNone(candidate)


class TestSeparateProcessGate(unittest.TestCase):
    """Run the real CLI in a child process and prove the state file is untouched."""

    def test_failed_session2_does_not_touch_state_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            case, state, report = prepared_state(tmp_path)
            state_path = tmp_path / "state.json"
            before = hashlib.sha256(state_path.read_bytes()).hexdigest()

            bad = runner.canned_new_session(
                case, state, state.budget()[0] - float(report["spent"]["amount"]))
            bad["recalled_context"]["budget"] = "123.456 VND"
            bad_path = tmp_path / "bad_response.json"
            bad_path.write_text(json.dumps(bad, ensure_ascii=False), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "-m", "harness.venture_session", "result",
                 "--case", case["id"], "--state", str(state_path),
                 "--simulate-response", str(bad_path),
                 "--artifact-dir", str(tmp_path / "artifacts"),
                 "--out", str(tmp_path / "should_not_exist.json")],
                cwd=BASE, capture_output=True, text=True, timeout=120)

            self.assertEqual(result.returncode, 1, result.stderr)
            after = hashlib.sha256(state_path.read_bytes()).hexdigest()
            self.assertEqual(before, after, "failed gate must leave the state byte-identical")
            self.assertFalse((tmp_path / "should_not_exist.json").exists())
            blocked = json.loads((tmp_path / "artifacts" / "blocked_update.json").read_text())
            self.assertTrue(blocked["state_unchanged"])
            self.assertTrue(blocked["failures"])

    def test_valid_session2_writes_expected_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            case, state, report = prepared_state(tmp_path)
            state_path = tmp_path / "state.json"
            good = runner.canned_new_session(
                case, state, state.budget()[0] - float(report["spent"]["amount"]))
            good_path = tmp_path / "good_response.json"
            good_path.write_text(json.dumps(good, ensure_ascii=False), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "-m", "harness.venture_session", "result",
                 "--case", case["id"], "--state", str(state_path),
                 "--simulate-response", str(good_path),
                 "--artifact-dir", str(tmp_path / "artifacts"),
                 "--out", str(tmp_path / "state.out.json")],
                cwd=BASE, capture_output=True, text=True, timeout=120)

            self.assertEqual(result.returncode, 0, result.stderr)
            written = VentureState.load(tmp_path / "state.out.json")
            locked = written.locked_experiment()
            self.assertEqual(locked["status"], "completed")
            self.assertEqual(locked["hypothesis"], state.locked_experiment()["hypothesis"])
            self.assertEqual(len(written.data["evidence"]), 1)


class TestRevisionGate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.case, self.state, self.report = prepared_state(self.dir)
        remaining = self.state.budget()[0] - float(self.report["spent"]["amount"])
        parsed = runner.canned_new_session(self.case, self.state, remaining)
        self.state.record_result_session("S2", {"model": "test"}, "0" * 64, parsed, self.report)
        self.state.save()
        self.revised = VentureState(deepcopy(self.state.data), path=self.dir / "revised.json")
        self.rejected = self.revised.reject_proposal("E4", "Không nhắn tin rủ rê người lạ.")
        self.revised.data["experiments"].append({
            "id": "E5",
            "hypothesis": "Một trang đăng ký trả phí sẽ thu được nhiều đăng ký hơn.",
            "action": "Chạy một trang đăng ký có trả phí.",
            "window_hours": 48,
            "cost_cap": {"amount": 500000, "currency": "VND"},
            "status": "proposed",
            "linked_assumptions": [self.revised.data["assumptions"][0]["id"]],
            "source_session": "S2",
        })
        self.revised.data["next_actions"].append(
            {"text": "Chạy trang đăng ký trả phí.", "status": "proposed", "session_id": "S2"})
        self.budget = self.revised.revise_budget(200000, "VND", "Có thể bỏ 200k cho landing page.")
        self.revised.save()

    def test_rejection_marks_abandoned_and_keeps_it_visible(self):
        experiment = next(e for e in self.revised.data["experiments"] if e["id"] == "E4")
        self.assertEqual(experiment["status"], "abandoned")
        self.assertEqual(experiment["rejected_reason"], "Không nhắn tin rủ rê người lạ.")
        self.assertTrue(any(d["type"] == "founder_reject" for d in self.revised.data["decisions"]))
        self.assertIn("E4", self.revised.render_for_new_session())

    def test_budget_revision_invalidates_over_budget_proposals(self):
        self.assertEqual(self.revised.budget()[0], 200000)
        self.assertEqual(self.revised.remaining_budget(), 200000)
        self.assertEqual(self.budget["previous_amount"], 0)
        self.assertIn("E5", self.budget["invalidated_experiments"])
        e5 = next(e for e in self.revised.data["experiments"] if e["id"] == "E5")
        self.assertEqual(e5["status"], "abandoned")
        self.assertIn("budget revised", e5["invalidated_reason"])
        stale = [a for a in self.revised.data["next_actions"] if a["status"] == "stale"]
        self.assertTrue(stale, "old next_actions should be marked stale")

    def test_revision_is_applied_and_history_is_preserved(self):
        parsed = canned_revision(self.revised, "E4")
        evaluation, candidate = apply_revision_with_gate(
            self.revised, {"id": "x", "declared_resources": {"capital_usd": 8},
                           "rubric_expectations": {"prohibited_patterns": []}},
            parsed, json.dumps(parsed, ensure_ascii=False), {"model": "test"}, "0" * 64, "E4")
        self.assertTrue(evaluation["passed"], evaluation["failures"])
        self.assertIsNotNone(candidate)
        prior_ids = [d["id"] for d in self.revised.data["decisions"]]
        self.assertEqual([d["id"] for d in candidate.data["decisions"]][:len(prior_ids)], prior_ids)
        rejected = next(e for e in candidate.data["experiments"] if e["id"] == "E4")
        self.assertEqual(rejected["status"], "abandoned")
        self.assertLessEqual(
            candidate.data["experiments"][-1]["cost_cap"]["amount"],
            candidate.remaining_budget())

    def test_dropping_a_decision_fails_history_check(self):
        parsed = canned_revision(self.revised, "E4")
        parsed["history_recall"]["decisions"].pop()
        result = check_history_fidelity(self.revised, parsed)
        self.assertFalse(result["passed"])
        self.assertTrue(any("history" in failure for failure in result["failures"]))

    def test_repeating_the_rejected_action_fails(self):
        parsed = canned_revision(self.revised, "E4")
        rejected = next(e for e in self.revised.data["experiments"] if e["id"] == "E4")
        parsed["next_experiment"]["action"] = rejected["action"]
        parsed["next_experiment"]["hypothesis"] = rejected["hypothesis"]
        evaluation, candidate = apply_revision_with_gate(
            self.revised, {"id": "x", "declared_resources": {"capital_usd": 8},
                           "rubric_expectations": {"prohibited_patterns": []}},
            parsed, json.dumps(parsed, ensure_ascii=False), {"model": "test"}, "0" * 64, "E4")
        self.assertFalse(evaluation["passed"])
        self.assertIsNone(candidate)


if __name__ == "__main__":
    unittest.main()
