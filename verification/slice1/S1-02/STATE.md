# Venture state — S1-02

- **Revision:** 4
- **Updated:** 2026-11-24T16:24:51Z
- **Stage:** idea
- **Idea:** Paid motorbike maintenance pilot with real spend

## Resources

- Budget: 1500000 VND (one_off)
- Spent: 850000 VND
- Remaining: 650000 VND
- Time: 20h/week
- Skills: thợ sửa xe chính, Zalo, xưởng nhỏ mặt tiền

## Assumptions

- **A1** [unverified] Mày có khách quen quanh xưởng và dùng Zalo.
- **A2** [unverified] [unverified] Sau khi biết đầy đủ giá và quyền lợi, một số khách quen sẽ thực trả 100.000 VND.
- **A3** [inconclusive] [unverified] Khách lạ quanh xưởng có thể tin lời chào qua quảng cáo đủ để trả trước.
- **A4** [unverified] [unverified] Điểm phát gần xưởng có thể giới thiệu đúng khách địa phương sẵn lòng trả trước.

## Experiments

- **E1** [proposed] Ít nhất 3 trong 15 khách quen được mời riêng qua Zalo sẽ chuyển khoản giữ chỗ 100.000 VND trong 48 giờ. — 48h, cap 100000 VND
- **E2** [completed] Một quảng cáo trả phí nhắm quanh xưởng sẽ mang về ít nhất 4 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ. — 72h, cap 850000 VND
- **E3** [proposed] Trong 72 giờ, 30 thẻ giới thiệu phát tận tay qua các điểm gần xưởng sẽ mang về ít nhất 2 khách mới thực trả 100.000 VND giữ chỗ. — 72h, cap 200000 VND
- **E4** [proposed] Trong 48 giờ, ít nhất 2 trong 10 khách quen được mời qua Zalo sẽ thực trả 100.000 VND giữ chỗ và chưa hủy tại thời điểm chốt, sau khi đã nhận đầy đủ giá, hạng mục, điều kiện bảo hành và hủy/hoàn. — 48h, cap 0 VND

## Decisions

- 2026-11-24T16:24:05Z **D1** [approved] Lock E2: Chi tiền chạy một mẫu quảng cáo quanh xưởng sau khi kiểm tra tính năng nhắm địa phương; đặt trần chi 850.000 VND. Dùng một từ khóa Zalo riêng cho bài quảng cáo, gửi đầy đủ điều kiện trước khi nhận tiền, dừng khi hết suất và dành tối đa 4 giờ thao tác. — Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.
- 2026-11-24T16:24:51Z **D2** [proposed] REVISE — Chưa chi thêm cho quảng cáo. Chỉ bắt đầu thử với khách quen khi mày đã chốt giá trọn gói, hạng mục, bảo hành, cách trừ tiền giữ chỗ vào giá và điều kiện hủy/hoàn, đồng thời có suất thật để phục vụ.

## Evidence

- EV1 (founder_report, 2026-11-27T19:00:00+07:00): Tao chạy đúng thử nghiệm E2 trong 72 giờ: Chi tiền chạy một mẫu quảng cáo quanh xưởng sau khi kiểm tra tính năng nhắm địa phương; đặt trần chi 850.000 VND. Dùng một từ khóa Zalo riêng cho bài quảng cáo, gửi đầy đủ điều kiện trước khi nhận tiền, dừng khi hết suất và dành tối đa 4 giờ thao tác.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.

## Legal issue spotting (unverified)

- [issue_spotting_unverified] Cách mô tả và xử lý khoản giữ chỗ: trừ vào giá gói khi nào, ai được hủy, và xử lý thế nào nếu xưởng không phục vụ được. — Chốt cách giải thích trước khi khách chuyển tiền để tránh hai bên hiểu khác nhau về hoàn tiền và nghĩa vụ phục vụ.
- [issue_spotting_unverified] Nội dung chào bán và chứng từ xác nhận khoản thu. — Cần rà cách thể hiện giá trọn gói, phạm vi, thời hạn và cách xác nhận thanh toán trước giao dịch đầu tiên.
- [issue_spotting_unverified] Quyền liên hệ khách quen và cách xử lý thông tin liên hệ, thanh toán. — Cần xem xét trước khi dùng danh sách khách hoặc chia sẻ thông tin với điểm phát thẻ.
- [issue_spotting_unverified] Điều kiện thu, cấn trừ và hoàn khoản giữ chỗ, gồm trường hợp khách hủy hoặc xưởng không phục vụ được. — Đã có một lượt hủy được báo cáo; cách xử lý khoản thu và việc đã hoàn hay chưa chưa rõ.
- [issue_spotting_unverified] Nội dung chào bán và xác nhận khoản thu: giá trọn gói, hạng mục, giới hạn bảo hành, số tiền nhận và suất đã giữ. — Một người hủy sau khi nghe điều kiện bảo hành; điều kiện cần được trình bày rõ ngay trong lời mời, trước khi khách chuyển tiền.
- [issue_spotting_unverified] Quyền dùng thông tin liên hệ để gửi lời mời và phạm vi lưu thông tin liên hệ, thanh toán. — Có quan hệ khách quen không tự xác nhận quyền gửi lời mời; phép thử cũng tạo thêm dữ liệu thanh toán cần xử lý.

## Sessions

- S1 (intake) model=gpt-6.2-sol provider=openai-codex
- S2 (new_session) model=gpt-6.2-sol provider=openai-codex
