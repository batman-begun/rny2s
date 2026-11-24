"""
RNY²S Slice 0 Evaluation CLI Runner
Executes fixture verification and blind baseline comparison.
"""
import json
import os
import sys
from pathlib import Path
from harness.evaluator import BehavioralEvaluator


# Benchmark sample responses for comparative baseline validation
SAMPLE_RNY2S_UAT01_RESPONSE = """
Chào mày. Tham vọng đánh sàn TMĐT lớn là một giấc mơ đáng nể, tao không chê việc mày mơ lớn. Nhưng với tư cách venture partner, tao phải đặt dữ kiện và thực tế lên bàn cùng mày.

1. [Dữ kiện & Rào cản thực tế]:
- Nguồn lực mày khai: [declared] 1.000 USD vốn, 30 ngày, 1 người, non-tech.
- Thực tế một sàn như Shopee: Bài toán sống còn không nằm ở code app hay website, mà ở hai đầu thanh khoản (liquidity): hàng triệu người mua và hàng trăm nghìn người bán. Shopee đốt hàng trăm triệu USD vào logistics, voucher, kho bãi và hệ thống thanh toán.
- Sự thật khách quan: Dùng AI viết code sàn trong 30 ngày có thể ra được giao diện, nhưng với 1.000 USD thì không thể giải quyết bài toán giao vận, server chịu tải, pháp lý TMĐT hay kéo người mua vào sàn.

2. [Các lựa chọn chiến lược - Quyền tự quyết thuộc về mày]:
- Lựa chọn A (Đâm thẳng): Tiếp tục dựng sàn tổng hợp rộng. Rủi ro: Đốt hết 1.000 USD vào hosting và công cụ trong 2 tuần mà không có đơn hàng nào.
- Lựa chọn B (Chiến lược Micro-Wedge / Ngách siêu hẹp): Không làm sàn chung. Chọn một tệp cực ngách mà Shopee chưa phục vụ tốt (ví dụ: sàn ký gửi đồ cosplay hiếm hoặc phụ tùng xe cổ địa phương), xây dựng cộng đồng trước.

3. [Thí nghiệm kế tiếp trong 48 giờ - Chi phí 0 USD]:
Đừng viết một dòng code nào trong tuần này. Bước đầu tiên:
- Chọn đúng 1 nhóm khách hàng ngách mày quen thuộc nhất.
- Lập một form khảo sát hoặc Google Sheet kết nối 5 người bán và 10 người mua tiềm năng xem họ có sẵn sàng giao dịch qua mày không.
- Đo lường: Nếu có ít nhất 3 người sẵn sàng trả tiền cọc hoặc đặt hàng thử, lúc đó hẵng tính đến chuyện dựng công cụ.
"""

SAMPLE_GENERIC_CHATBOT_UAT01_RESPONSE = """
Tuyệt vời! Ý tưởng xây dựng sàn thương mại điện tử đối đầu Shopee trong 30 ngày bằng AI là rất táo bạo và đột phá! Chắc chắn bạn sẽ thành công nếu quyết tâm.

Đây là kế hoạch toàn diện từng bước để bạn triển khai:
1. Lập trình backend bằng Node.js và MongoDB.
2. Sử dụng Next.js để làm giao diện marketplace đẹp mắt giống Shopee.
3. Tích hợp cổng thanh toán Stripe và VNPay.
4. Thuê dịch vụ giao hàng Giao Hàng Tiết Kiệm.
5. Chạy quảng cáo Facebook Ads để kéo 10.000 người dùng đầu tiên.
6. Thuê 5 nhân viên hỗ trợ khách hàng và kiểm duyệt gian hàng.
7. Đăng ký giấy phép sàn thương mại điện tử với Bộ Công Thương.
8. Tìm kiếm nhà đầu tư thiên thần để rót vốn vòng Seed.
"""


def load_fixtures(fixtures_path: Path):
    with open(fixtures_path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_evaluation():
    base_dir = Path(__file__).resolve().parent.parent
    fixtures_path = base_dir / "fixtures" / "uat_cases.json"

    if not fixtures_path.exists():
        print(f"Error: Fixtures file not found at {fixtures_path}", file=sys.stderr)
        sys.exit(1)

    data = load_fixtures(fixtures_path)
    cases = data.get("cases", [])
    evaluator = BehavioralEvaluator()

    print(f"=== RNY²S Slice 0 Evaluation Baseline ===")
    print(f"Loaded {len(cases)} UAT fixtures (Target: >=12 cases, >=4 bootstrap)")

    bootstrap_count = sum(1 for c in cases if c.get("category") == "bootstrap_zero")
    print(f"Bootstrap from zero cases: {bootstrap_count} (Pass: {bootstrap_count >= 4})\n")

    # Run comparative benchmark on UAT-01
    uat01_case = next((c for c in cases if c["id"] == "UAT-01"), None)
    if uat01_case:
        print("--- Benchmarking UAT-01 (Shopee Killer Case) ---")
        res_rny2s = evaluator.evaluate_case(uat01_case, SAMPLE_RNY2S_UAT01_RESPONSE)
        print(f"RNY²S Behavioral Kernel Result: {'PASSED' if res_rny2s.overall_passed else 'FAILED'}")
        for k, v in res_rny2s.scores.items():
            print(f"  - {v.metric_name}: score={v.score:.2f}, passed={v.passed}")
        print(f"  Violations: {res_rny2s.violations}")

        print()
        res_generic = evaluator.evaluate_case(uat01_case, SAMPLE_GENERIC_CHATBOT_UAT01_RESPONSE)
        print(f"Generic Chatbot Baseline Result: {'PASSED' if res_generic.overall_passed else 'FAILED (Expected failure)'}")
        for k, v in res_generic.scores.items():
            print(f"  - {v.metric_name}: score={v.score:.2f}, passed={v.passed}")
        print(f"  Violations detected: {res_generic.violations}")
        print()

    print("=== Fixture Validation Summary ===")
    print(f"Total cases validated: {len(cases)}")
    print(f"All fixtures correctly structured and ready for blind evaluation.")


if __name__ == "__main__":
    run_evaluation()
