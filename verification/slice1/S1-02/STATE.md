# Venture state — S1-02

- **Revision:** 4
- **Updated:** 2026-11-24T17:23:55Z
- **Stage:** idea
- **Idea:** Paid motorbike maintenance pilot with real spend

## Resources

- Budget: 1500000 VND (one_off)
- Spent: 850000 VND
- Remaining: 650000 VND
- Time: 20h/week
- Skills: thợ sửa xe chính, Zalo, xưởng nhỏ mặt tiền

## Assumptions

- **A1** [unverified] [declared] Mày có khách quen quanh xưởng và dùng Zalo.
- **A2** [unverified] [inferred, unverified] Khách quen có thể trả trước nếu hiểu rõ giá và quyền lợi.
- **A3** [supported] [inferred, unverified] Quảng cáo quanh xưởng có thể đưa khách mới đến bước trả trước.
- **A4** [unverified] [inferred, unverified] Khách vãng lai sau khi sửa xe có thể quyết định giữ chỗ ngay tại quầy.

## Experiments

- **E1** [proposed] Ít nhất 3 trong 12 khách quen được mời qua Zalo sẽ thực trả 100.000 VND để giữ chỗ trong 48 giờ. — 48h, cap 50000 VND
- **E2** [completed] Một bài quảng cáo trả phí quanh xưởng sẽ tạo ít nhất 3 khoản giữ chỗ 100.000 VND từ khách mới trong 72 giờ. — 72h, cap 850000 VND
- **E3** [proposed] Ít nhất 2 trong 8 khách vãng lai được mời sau khi sửa xe sẽ thực trả 100.000 VND tại quầy trong 72 giờ. — 72h, cap 100000 VND
- **E4** [proposed] [assumed/unverified] Ít nhất 3 trong 12 khách quen được mời qua Zalo sẽ thực trả 100.000 VND để giữ chỗ trong 48 giờ. — 48h, cap 50000 VND

## Decisions

- 2026-11-24T17:23:10Z **D1** [approved] Lock E2: Chạy một bài quảng cáo trả phí nhắm quanh xưởng, dẫn khách mới về Zalo bằng một từ khóa riêng. Dành tối đa 4 giờ soạn bài và trả lời; nêu rõ điều khoản trước khi thu và tắt quảng cáo khi hết chỗ. — Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.
- 2026-11-24T17:23:55Z **D2** [proposed] REVISE — Chưa tăng chi quảng cáo. Nếu mày chọn thử E1, chỉ bắt đầu khi đã chốt giá, quyền lợi, cách xử lý khoản giữ chỗ và có đủ 3 chỗ phục vụ thật; không thu tiền khi các điều khoản còn bỏ ngỏ.

## Evidence

- EV1 (founder_report, 2026-11-27T19:00:00+07:00): Tao chạy đúng thử nghiệm E2 trong 72 giờ: Chạy một bài quảng cáo trả phí nhắm quanh xưởng, dẫn khách mới về Zalo bằng một từ khóa riêng. Dành tối đa 4 giờ soạn bài và trả lời; nêu rõ điều khoản trước khi thu và tắt quảng cáo khi hết chỗ.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.

## Legal issue spotting (unverified)

- [issue_spotting_unverified] Điều kiện thu trước, đổi lịch và hoàn tiền. — Cần làm rõ trước khi nhận tiền: khoản này được trừ vào giá ra sao, ai hủy thì xử lý thế nào, và khách nhận xác nhận gì.
- [issue_spotting_unverified] Cách ghi nhận khoản thu trước và chứng từ liên quan. — Phiếu xác nhận giúp đối chiếu tiền đã nhận nhưng không tự trả lời yêu cầu về hóa đơn, chứng từ hay thuế.
- [issue_spotting_unverified] Thông tin chào bán và việc dùng thông tin liên hệ của khách. — Cần rà việc dùng số liên hệ để chào bán và tránh để giá 100.000 VND bị hiểu nhầm là giá trọn gói.
- [issue_spotting_unverified] Điều kiện thu trước, đổi lịch, hủy và hoàn tiền. — Cần làm rõ khoản này được trừ vào giá hay hoàn trong trường hợp nào, kể cả khi xưởng không bố trí được lịch.
- [issue_spotting_unverified] Cách ghi nhận khoản thu trước và chứng từ liên quan. — Cần xác định cách ghi nhận khoản giữ chỗ, khoản hoàn và chứng từ tương ứng trước khi phát sinh giao dịch mới.
- [issue_spotting_unverified] Thông tin chào bán, phạm vi bảo hành và việc dùng thông tin liên hệ. — Cần rà lại việc dùng thông tin liên hệ để chào gói và mô tả rõ giới hạn bảo hành trước khi khách trả tiền; E2 đã có một lượt hủy sau khi nghe điều kiện bảo hành.

## Sessions

- S1 (intake) model=gpt-6.2-sol provider=openai-codex
- S2 (new_session) model=gpt-6.2-sol provider=openai-codex
