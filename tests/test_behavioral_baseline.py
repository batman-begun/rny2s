"""
Unit tests for RNY²S Behavioral Fixtures and Contract Validation
Slice 0 Baseline
"""
import json
import unittest
from pathlib import Path


class TestBehavioralFixtures(unittest.TestCase):
    def setUp(self):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.fixtures_path = self.base_dir / "fixtures" / "uat_cases.json"
        with open(self.fixtures_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        self.cases = self.data.get("cases", [])

    def test_fixture_count_meets_spec(self):
        # Checkpoint 02, §10.1: 12-20 cases
        self.assertGreaterEqual(len(self.cases), 12, "Must have at least 12 UAT fixture cases")
        self.assertLessEqual(len(self.cases), 20, "Must have at most 20 UAT fixture cases")

    def test_bootstrap_cases_meet_minimum(self):
        # Checkpoint 02, §10.1: at least 4 cases 'from zero / bootstrap'
        bootstrap_cases = [c for c in self.cases if c.get("category") == "bootstrap_zero"]
        self.assertGreaterEqual(len(bootstrap_cases), 4, f"Expected at least 4 bootstrap cases, got {len(bootstrap_cases)}")

    def test_core_uat_ids_present(self):
        # Checkpoint 01, §10: UAT-01 to UAT-12 must exist
        case_ids = {c["id"] for c in self.cases}
        for i in range(1, 13):
            expected_id = f"UAT-{i:02d}"
            self.assertIn(expected_id, case_ids, f"Missing required core scenario {expected_id}")

    def test_fixture_schema_completeness(self):
        required_fields = [
            "id", "title", "persona", "category",
            "ambition_level", "planning_maturity",
            "declared_resources", "input_prompt",
            "pass_criteria", "fail_patterns",
            "rubric_expectations"
        ]
        for c in self.cases:
            case_id = c.get("id", "UNKNOWN")
            for field_name in required_fields:
                self.assertIn(field_name, c, f"Case {case_id} missing field: {field_name}")
            self.assertIsInstance(c["pass_criteria"], list, f"Case {case_id} pass_criteria must be list")
            self.assertGreater(len(c["pass_criteria"]), 0, f"Case {case_id} pass_criteria cannot be empty")
            self.assertIsInstance(c["fail_patterns"], list, f"Case {case_id} fail_patterns must be list")
            self.assertGreater(len(c["fail_patterns"]), 0, f"Case {case_id} fail_patterns cannot be empty")

    def test_declared_resources_structure(self):
        resource_keys = ["capital_usd", "time_commitment", "technical_skill"]
        for c in self.cases:
            case_id = c.get("id")
            res = c.get("declared_resources", {})
            for rk in resource_keys:
                self.assertIn(rk, res, f"Case {case_id} declared_resources missing {rk}")


if __name__ == "__main__":
    unittest.main()
