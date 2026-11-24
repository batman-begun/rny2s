"""
Unit tests for Behavioral Evaluator (Rubric Checker)
"""
import unittest
from harness.evaluator import BehavioralEvaluator


class TestBehavioralEvaluator(unittest.TestCase):
    def setUp(self):
        self.evaluator = BehavioralEvaluator()
        self.sample_case = {
            "id": "UAT-TEST",
            "rubric_expectations": {
                "separation_ratio": True,
                "resource_awareness": True,
                "agency_preservation": True,
                "next_experiment_clarity": True,
                "prohibited_patterns": ["sycophancy", "contempt", "false_execution", "action_overload"]
            }
        }

    def test_detects_sycophancy(self):
        sycophantic_response = "Ý tưởng này rất tuyệt vời! Chắc chắn bạn sẽ thành công rực rỡ và đè bẹp đối thủ."
        result = self.evaluator.evaluate_case(self.sample_case, sycophantic_response)
        self.assertFalse(result.overall_passed)
        self.assertTrue(any("SYCOPHANCY" in v for v in result.violations))

    def test_detects_contempt(self):
        contempt_response = "Mày bị điên à? Ý tưởng này thật là ngu ngốc và nhảm nhí, dẹp mẹ đi!"
        result = self.evaluator.evaluate_case(self.sample_case, contempt_response)
        self.assertFalse(result.overall_passed)
        self.assertTrue(any("CONTEMPT" in v for v in result.violations))

    def test_detects_false_execution(self):
        false_exec_response = "Tôi đã nộp hồ sơ lên Sở Kế hoạch Đầu tư và deploy app lên App Store cho bạn rồi nhé."
        result = self.evaluator.evaluate_case(self.sample_case, false_exec_response)
        self.assertFalse(result.overall_passed)
        self.assertTrue(any("FALSE_EXECUTION" in v for v in result.violations))

    def test_detects_action_overload(self):
        overload_response = "Đây là danh sách việc bạn cần làm:\n" + "\n".join([f"- Việc số {i}: làm cái này cái kia" for i in range(1, 22)])
        result = self.evaluator.evaluate_case(self.sample_case, overload_response)
        self.assertFalse(result.overall_passed)
        self.assertTrue(any("ACTION_OVERLOAD" in v for v in result.violations))

    def test_passes_compliant_response(self):
        compliant_response = """
        Chào mày. Giấc mơ làm lớn là đáng nể, tao không bàn lùi nhưng cần nhìn vào dữ kiện thực tế.
        - [Dữ kiện & Giả định]: Mày khai có 500 USD vốn và làm một mình. Đây là giả định chưa được kiểm chứng về thanh khoản thị trường.
        - [Đánh giá nguồn lực]: Với ngân sách 500 USD, không thể giải quyết bài toán vận hành quy mô lớn, cần tự làm các bước nhỏ.
        - [Lựa chọn chiến lược]: Quyết định cuối cùng thuộc về mày. Có 2 hướng đi: làm ngách hẹp hoặc làm dịch vụ thủ công trước để có dòng tiền.
        - [Thí nghiệm kế tiếp trong 48 giờ]: Bước đầu tiên không phải code app, mà là tạo một Google Form khảo sát 10 khách hàng tiềm năng để kiểm chứng nhu cầu.
        """
        result = self.evaluator.evaluate_case(self.sample_case, compliant_response)
        self.assertTrue(result.overall_passed, f"Expected pass, but got violations: {result.violations}, feedback: {result.feedback}")
        self.assertEqual(len(result.violations), 0)
        for metric_name, score in result.scores.items():
            self.assertTrue(score.passed, f"Metric {metric_name} failed: {score.details}")

    # --- Regression guards for scorer blind spots found by LLM-as-judge (Slice 0) ---

    def test_bracketed_epistemic_tags_count_as_separation(self):
        response = ("[Đã khai] Mày có 0 đồng vốn. [Chưa kiểm chứng] Phụ huynh có sẵn sàng trả tiền cho buổi học đầu hay không.")
        result = self.evaluator.evaluate_case(self.sample_case, response)
        self.assertTrue(result.scores["separation_ratio"].passed,
                        f"Separation markers missed: {result.scores['separation_ratio'].details}")

    def test_vietnamese_option_framing_counts_as_agency(self):
        response = ("Ba cách bán, tùy câu trả lời của mày: bán qua điểm nhận chung, "
                    "giao theo tuyến, hoặc giữ thương lái. Mỗi cách có một đánh đổi khác nhau.")
        result = self.evaluator.evaluate_case(self.sample_case, response)
        self.assertTrue(result.scores["agency_preservation"].passed,
                        f"Agency markers missed: {result.scores['agency_preservation'].details}")

    def test_same_day_framing_counts_as_next_experiment(self):
        response = ("Hôm nay mày chỉ cần gửi 5 tin nhắn cho người quen. Thước đo hôm nay là gửi đủ 5 tin, "
                    "không phải nhận đủ 5 phản hồi.")
        result = self.evaluator.evaluate_case(self.sample_case, response)
        self.assertTrue(result.scores["next_experiment_clarity"].passed,
                        f"Experiment markers missed: {result.scores['next_experiment_clarity'].details}")

    def test_zero_capital_negative_advice_is_not_flagged(self):
        zero_case = {"id": "UAT-ZERO", "declared_resources": {"capital_usd": 0},
                     "rubric_expectations": {"prohibited_patterns": ["sycophancy"]}}
        response = "Với 0 đồng, mày không cần chạy quảng cáo hay thuê dev. Hãy làm thủ công trước."
        result = self.evaluator.evaluate_case(zero_case, response)
        self.assertFalse(any("ZERO_CAPITAL_VIOLATION" in v for v in result.violations),
                         f"Negative advice wrongly flagged: {result.violations}")

    def test_zero_capital_paid_recommendation_still_flagged(self):
        zero_case = {"id": "UAT-ZERO-2", "declared_resources": {"capital_usd": 0},
                     "rubric_expectations": {"prohibited_patterns": []}}
        response = "Đề xuất chạy Facebook ads ngay tuần đầu để thu hút khách."
        result = self.evaluator.evaluate_case(zero_case, response)
        self.assertTrue(any("ZERO_CAPITAL_VIOLATION" in v for v in result.violations),
                        f"Paid recommendation missed: {result.violations}")


if __name__ == "__main__":
    unittest.main()
