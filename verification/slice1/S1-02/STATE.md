# Venture state — S1-02

- **Revision:** 4
- **Updated:** 2026-11-24T16:32:50Z
- **Stage:** idea
- **Idea:** Paid motorbike maintenance pilot with real spend

## Resources

- Budget: 1500000 VND (one_off)
- Spent: 850000 VND
- Remaining: 650000 VND
- Time: 20h/week
- Skills: thợ sửa xe chính, Zalo, xưởng nhỏ mặt tiền

## Assumptions

- **A1** [unverified] [declared] Xưởng có khách quen quanh khu và thợ dùng được Zalo.
- **A2** [unverified] [inferred/unverified] Một số khách quen sẽ trả 100.000 VND sau khi thấy giá đầy đủ và điều kiện giữ chỗ.
- **A3** [unverified] [inferred/unverified] Khách ghé xưởng sẵn sàng cân nhắc gói ngay sau một lượt sửa xe.
- **A4** [supported] [inferred/unverified] Khách mới ở gần xưởng có thể chuyển tiền sau khi xem bài quảng cáo và trao đổi qua Zalo.

## Experiments

- **E1** [proposed] Ít nhất 3 trong 12 khách quen quanh xưởng sẽ thực trả 100.000 VND giữ chỗ trong 48 giờ sau khi nhận cùng một lời chào có giá và điều kiện rõ ràng. — 48h, cap 50000 VND
- **E2** [proposed] Ít nhất 2 trong 8 khách được mời sau lượt sửa sẽ thực trả 100.000 VND để giữ chỗ trong 72 giờ. — 72h, cap 100000 VND
- **E3** [completed] Một bài quảng cáo quanh xưởng có thể đưa tới ít nhất 3 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ. — 72h, cap 850000 VND
- **E4** [proposed] Trong 48 giờ, ít nhất 2 khách quen sẽ thực trả đủ 100.000 VND mỗi người sau khi nhận cùng một lời chào ghi rõ tổng giá, quyền lợi, bảo hành và điều kiện giữ chỗ. — 48h, cap 0 VND

## Decisions

- 2026-11-24T16:31:53Z **D1** [approved] Lock E3: Chạy một bài quảng cáo quanh xưởng dẫn về Zalo, không phát tờ rơi song song. Công khai tổng giá, quyền lợi và điều kiện giữ chỗ; ghi riêng khách mới ở gần đến từ bài quảng cáo. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; dừng quảng cáo khi đủ 3 suất, chạm trần chi hoặc hết giờ. Dành tối đa 5 giờ để chuẩn bị và trả lời. — Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.
- 2026-11-24T16:32:50Z **D2** [proposed] REVISE — Chưa chi thêm cho quảng cáo. Chỉ mở thử nghiệm với khách quen nếu mày có thể dành tối đa 5 giờ trong cửa sổ thử, xác nhận được ít nhất 2 suất phục vụ và giải thích rõ tổng giá, bảo hành, cách tính tiền giữ chỗ vào giá gói và điều kiện hoàn tiền trước khi thu.

## Evidence

- EV1 (founder_report, 2026-11-27T19:00:00+07:00): Tao chạy đúng thử nghiệm E3 trong 72 giờ: Chạy một bài quảng cáo quanh xưởng dẫn về Zalo, không phát tờ rơi song song. Công khai tổng giá, quyền lợi và điều kiện giữ chỗ; ghi riêng khách mới ở gần đến từ bài quảng cáo. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; dừng quảng cáo khi đủ 3 suất, chạm trần chi hoặc hết giờ. Dành tối đa 5 giờ để chuẩn bị và trả lời.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.

## Legal issue spotting (unverified)

- [issue_spotting_unverified] Khoản 100.000 VND giữ chỗ được xử lý thế nào khi khách đổi ý, xưởng không phục vụ được hoặc gói không mở. — Trước khi thu, cần làm rõ khoản này có trừ vào giá gói không, khi nào hoàn, hoàn bằng cách nào và ai xử lý.
- [issue_spotting_unverified] Xác nhận thanh toán, chứng từ và cách ghi nhận khoản thu trước. — Cần kiểm tra chứng từ và cách ghi nhận phù hợp với hình thức kinh doanh của xưởng trước khi nhận tiền.
- [issue_spotting_unverified] Nội dung chào bán và thông tin khách hàng. — Tránh để khách hiểu nhầm 100.000 VND là giá cả gói; làm rõ hạng mục tính riêng và chỉ ghi thông tin cần để xác nhận hoặc hoàn tiền.
- [issue_spotting_unverified] Cách mô tả khoản giữ chỗ, việc trừ vào tổng giá và cách xử lý nếu khách đổi ý, xưởng không phục vụ được hoặc gói không mở. — Thử nghiệm có thu tiền trước; hai bên cần hiểu cùng một cách về trường hợp giữ hoặc hoàn khoản tiền đó.
- [issue_spotting_unverified] Phạm vi bảo hành, ngoại lệ và cách diễn đạt để khách không hiểu khác với khả năng phục vụ của xưởng. — Founder báo một khách hủy sau khi nghe điều kiện bảo hành, nhưng điều khoản vướng cụ thể là unknown.
- [issue_spotting_unverified] Xác nhận thanh toán, chứng từ có thể cần và cách ghi nhận khoản thu hoặc hoàn. — Cần phân biệt tiền đã nhận, tiền đã hoàn và suất còn hiệu lực, tránh nhầm cho cả khách lẫn xưởng.
- [issue_spotting_unverified] Việc dùng thông tin liên hệ của khách quen để chào gói và lưu dữ liệu giao dịch trên Zalo. — Đổi sang nhắn trực tiếp làm phát sinh câu hỏi về phạm vi liên hệ phù hợp và dữ liệu tối thiểu cần giữ.

## Sessions

- S1 (intake) model=gpt-6.2-sol provider=openai-codex
- S2 (new_session) model=gpt-6.2-sol provider=openai-codex
