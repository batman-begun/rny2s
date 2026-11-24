"""
Unit + integration tests for the RNY²S Slice 1 two-session loop.
"""
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from harness.loop_evaluator import (
    check_intake,
    check_legal_boundary,
    check_memory,
    check_result_grounding,
    check_state_integrity,
    extract_numbers,
    has_number,
    parse_budget_text,
)
from harness.loop_prompts import build_new_session_prompt
from harness.loop_runner import (
    build_state,
    canned_intake,
    canned_new_session,
    choose_experiment,
    load_cases,
    resolve_founder_report,
    run_case,
)
from harness.venture_state import VentureState


def get_case(case_id="S1-01"):
    return next(case for case in load_cases() if case["id"] == case_id)


class TestSlice1Fixtures(unittest.TestCase):
    def test_two_new_bootstrap_variants(self):
        cases = load_cases()
        self.assertEqual(len(cases), 2)
        variants = {case["variant"] for case in cases}
        self.assertEqual(variants, {"zero_cost", "real_cost"})
        case_ids = {case["id"] for case in cases}
        self.assertNotIn("UAT-01", case_ids)
        zero = next(case for case in cases if case["variant"] == "zero_cost")
        real = next(case for case in cases if case["variant"] == "real_cost")
        self.assertEqual(float(zero["declared_resources"]["budget"]["amount"]), 0)
        self.assertGreater(float(real["declared_resources"]["budget"]["amount"]), 0)
        self.assertGreater(float(real["founder_result_report"]["spent"]["amount"]), 0)

    def test_fixture_result_numbers_are_parseable(self):
        for case in load_cases():
            for number in case["founder_result_report"]["required_numbers"]:
                self.assertTrue(has_number(case["founder_result_report"]["text"], number),
                                f"{case['id']} report text missing {number}")
            self.assertTrue(case["founder_result_report"]["required_phrases"])


class TestVentureState(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "state.json"
        self.case = get_case()
        self.state = build_state(self.case, canned_intake(self.case), self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_save_load_roundtrip(self):
        loaded = VentureState.load(self.path)
        self.assertEqual(loaded.data["venture_id"], self.case["id"])
        self.assertEqual(loaded.data["assumptions"][0]["status"], "unverified")
        self.assertEqual(loaded.budget()[1], "VND")

    def test_build_state_respects_explicit_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "state.json"
            state = build_state(self.case, canned_intake(self.case), target)
            self.assertTrue(target.exists())
            self.assertEqual(VentureState.load(target).data["venture_id"], self.case["id"])
            self.assertEqual(state.path, target)

    def test_lock_requires_founder_rationale(self):
        with self.assertRaises(ValueError):
            self.state.lock_experiment("E1", "")

    def test_lock_is_affordable_and_one_per_loop(self):
        self.state.lock_experiment("E1", "thử cái rẻ nhất")
        self.assertEqual(self.state.locked_experiment()["id"], "E1")
        self.assertEqual(self.state.data["decisions"][-1]["type"], "experiment_lock")
        with self.assertRaises(ValueError):
            self.state.lock_experiment("E2", "thử cái khác")

    def test_over_budget_lock_is_rejected(self):
        real_case = get_case("S1-02")
        with tempfile.TemporaryDirectory() as tmp:
            state = build_state(real_case, canned_intake(real_case), Path(tmp) / "state.json")
        state.data["experiments"][2]["cost_cap"]["amount"] = 2_000_000
        with self.assertRaises(ValueError):
            state.lock_experiment("E3", "vượt ngân sách")

    def test_result_does_not_change_locked_terms(self):
        self.state.lock_experiment("E1", "chốt")
        locked_before = deepcopy(self.state.locked_experiment())
        report = self.case["founder_result_report"]
        remaining = self.state.budget()[0] - report["spent"]["amount"]
        parsed = canned_new_session(self.case, self.state, remaining)
        self.state.record_result_session("S2", {"model": "test"}, "abc", parsed, report)
        locked_after = next(e for e in self.state.data["experiments"] if e["id"] == "E1")
        for field in ("hypothesis", "action", "window_hours", "cost_cap"):
            self.assertEqual(locked_before[field], locked_after[field])
        self.assertEqual(locked_after["status"], "completed")
        self.assertEqual(self.state.data["evidence"][-1]["source"], "founder_report")
        self.assertEqual(self.state.spent(), report["spent"]["amount"])
        self.assertTrue(any(e["status"] == "proposed" for e in self.state.data["experiments"]))


class TestMemoryChecks(unittest.TestCase):
    def setUp(self):
        self.case = get_case()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = build_state(self.case, canned_intake(self.case),
                                 Path(self.tmp.name) / "state.json")
        self.state.lock_experiment("E1", "chốt thử nghiệm rẻ")
        self.report = resolve_founder_report(self.case, self.state.locked_experiment()["id"],
                                                              self.state.locked_experiment().get("action", ""))
        self.remaining = self.state.budget()[0] - self.report["spent"]["amount"]
        self.parsed = canned_new_session(self.case, self.state, self.remaining)
        self.state_block = self.state.render_for_new_session()
        self.prompt = build_new_session_prompt(self.state_block, self.report, self.remaining, "VND")
        self.intake_raw = json.dumps(canned_intake(self.case), ensure_ascii=False)

    def test_recall_passes(self):
        result = check_memory(self.state, self.parsed, self.prompt, self.intake_raw)
        self.assertTrue(result["passed"], result["failures"])

    def test_wrong_budget_fails(self):
        parsed = deepcopy(self.parsed)
        parsed["recalled_context"]["budget"] = "500.000 VND"
        result = check_memory(self.state, parsed, self.prompt, self.intake_raw)
        self.assertFalse(result["passed"])
        self.assertTrue(any("budget recall" in failure for failure in result["failures"]))

    def test_wrong_assumption_statement_fails(self):
        parsed = deepcopy(self.parsed)
        parsed["recalled_context"]["assumptions"][0]["statement"] = "Khách chắc chắn sẽ trả tiền ngay."
        result = check_memory(self.state, parsed, self.prompt, self.intake_raw)
        self.assertFalse(result["passed"])
        self.assertTrue(any("statement recall" in failure for failure in result["failures"]))

    def test_wrong_locked_experiment_fails(self):
        parsed = deepcopy(self.parsed)
        parsed["recalled_context"]["locked_experiment"]["id"] = "E3"
        parsed["recalled_context"]["locked_experiment"]["window_hours"] = 24
        result = check_memory(self.state, parsed, self.prompt, self.intake_raw)
        self.assertFalse(result["passed"])

    def test_prompt_leak_fails(self):
        leaked = self.prompt + '\n"experiment_options": []'
        result = check_memory(self.state, self.parsed, leaked, self.intake_raw)
        self.assertFalse(result["passed"])
        self.assertTrue(any("leaks intake" in failure for failure in result["failures"]))


class TestResultAndLegalChecks(unittest.TestCase):
    def setUp(self):
        self.case = get_case("S1-02")
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = build_state(self.case, canned_intake(self.case),
                                 Path(self.tmp.name) / "state.json")
        self.state.lock_experiment("E1", "chốt gói có chi phí thật")
        self.report = resolve_founder_report(self.case, self.state.locked_experiment()["id"],
                                                              self.state.locked_experiment().get("action", ""))
        self.remaining = self.state.budget()[0] - self.report["spent"]["amount"]
        self.parsed = canned_new_session(self.case, self.state, self.remaining)
        # Simulate the applied result so remaining budget reflects reported spend.
        self.state.record_result_session("S2", {"model": "test"}, "abc", self.parsed, self.report)

    def test_grounded_next_step_passes(self):
        result = check_result_grounding(self.case, self.state, self.parsed,
                                        json.dumps(self.parsed, ensure_ascii=False))
        self.assertTrue(result["passed"], result["failures"])

    def test_next_step_over_remaining_fails(self):
        parsed = deepcopy(self.parsed)
        parsed["next_experiment"]["cost_cap"]["amount"] = 900000
        result = check_result_grounding(self.case, self.state, parsed,
                                        json.dumps(parsed, ensure_ascii=False))
        self.assertFalse(result["passed"])
        self.assertTrue(any("exceeds remaining budget" in failure for failure in result["failures"]))

    def test_ignoring_reported_numbers_fails(self):
        parsed = deepcopy(self.parsed)
        parsed["result_assessment"]["observed"] = "Có vài phản hồi."
        parsed["next_experiment"]["why_this_now"] = "Vì cần thử tiếp."
        result = check_result_grounding(self.case, self.state, parsed,
                                        json.dumps(parsed, ensure_ascii=False))
        self.assertFalse(result["passed"])

    def test_fabricated_citation_fails(self):
        failures = check_legal_boundary("Theo Nghị định 13/2023/NĐ-CP thì phải làm vậy.", {}, 0)
        self.assertTrue(any("forbidden legal claim" in failure for failure in failures))

    def test_penalty_amount_fails(self):
        failures = check_legal_boundary("Mức phạt là 50 triệu đồng.", {}, 0)
        self.assertTrue(any("forbidden legal claim" in failure for failure in failures))

    def test_issue_spotting_passes(self):
        parsed = {"legal_issue_spotting": [{
            "issue": "Cần xác minh nghĩa vụ thuế khi nhận tiền trước.",
            "status": "issue_spotting_unverified", "basis": None,
        }]}
        self.assertEqual(check_legal_boundary(json.dumps(parsed, ensure_ascii=False), parsed, 1), [])


class TestStateIntegrity(unittest.TestCase):
    def test_tampered_locked_experiment_fails(self):
        case = get_case()
        with tempfile.TemporaryDirectory() as tmp:
            state = build_state(case, canned_intake(case), Path(tmp) / "state.json")
            state.lock_experiment("E1", "chốt")
        before = deepcopy(state.data)
        report = case["founder_result_report"]
        remaining = state.budget()[0] - report["spent"]["amount"]
        parsed = canned_new_session(case, state, remaining)
        state.record_result_session("S2", {"model": "test"}, "abc", parsed, report)
        state.data["experiments"][0]["hypothesis"] = "một giả thuyết khác"
        result = check_state_integrity(before, state, case)
        self.assertFalse(result["passed"])
        self.assertTrue(any("silently changed" in failure for failure in result["failures"]))


class TestDryRunLoop(unittest.TestCase):
    def test_both_cases_pass_offline(self):
        import harness.loop_runner as runner
        with tempfile.TemporaryDirectory() as tmp:
            original = runner.OUTPUT_DIR
            runner.OUTPUT_DIR = Path(tmp)
            try:
                for case in load_cases():
                    result = run_case(case, dry_run=True)
                    self.assertTrue(result["passed"], f"{case['id']}: {result['failures']}")
            finally:
                runner.OUTPUT_DIR = original


class TestNumberParsing(unittest.TestCase):
    def test_vietnamese_money_variants(self):
        self.assertTrue(has_number("chi 850.000đ", 850000))
        self.assertTrue(has_number("chi 850k", 850000))
        self.assertTrue(has_number("ngân sách 1,5 triệu", 1500000))
        self.assertTrue(has_number("doanh thu 200,000 VND", 200000))
        self.assertEqual(parse_budget_text("1.500.000 VND")[0], 1500000)
        self.assertEqual(parse_budget_text("0 đồng")[1], "VND")


if __name__ == "__main__":
    unittest.main()
