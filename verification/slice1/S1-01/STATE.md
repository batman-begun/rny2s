# Venture state — S1-01

- **Revision:** 4
- **Updated:** 2026-11-24T16:23:09Z
- **Stage:** idea
- **Idea:** Zero-cost CV clinic for students

## Resources

- Budget: 0 VND (one_off)
- Spent: 0 VND
- Remaining: 0 VND
- Time: 12h/week
- Skills: sinh viên năm cuối, viết CV tiếng Việt, Canva free

## Assumptions

- **A1** [unverified] Mày có 0 VND, 12 giờ/tuần và quen hai group Facebook của trường.
- **A2** [inconclusive] Chưa kiểm chứng: sinh viên đang nộp thực tập hoặc việc làm sẽ chọn suất sửa CV và phần Giới thiệu LinkedIn ở giá thử 150.000 VND.
- **A3** [inconclusive] Chưa kiểm chứng: một mẫu trước–sau hoặc một chẩn đoán ngắn có thể tạo đủ tin tưởng để người xem chọn suất.

## Experiments

- **E1** [completed] Ít nhất 3 trong 10 sinh viên đang ứng tuyển xác nhận đã xem lời chào trong group sẽ chọn một suất ở giá 150.000 VND. — 48h, cap 0 VND
- **E2** [proposed] Ít nhất 3 trong 10 sinh viên đang ứng tuyển nhận lời chào qua bạn học sẽ chọn một suất ở giá 150.000 VND. — 48h, cap 0 VND
- **E3** [proposed] Ít nhất 2 trong 6 sinh viên đang ứng tuyển đã xem buổi chẩn đoán ngắn sẽ chọn một suất ở giá 150.000 VND. — 72h, cap 0 VND
- **E4** [proposed] Trong 10 phản hồi hợp lệ đầu tiên cho một lời chào duy nhất, ít nhất 3 sinh viên đang ứng tuyển chọn một khung giờ và xác nhận giá 150.000 VND cho gói chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn. — 48h, cap 0 VND

## Decisions

- 2026-11-24T16:22:25Z **D1** [approved] Lock E1: Dành tối đa 3 giờ: đăng ở một group cho phép, kèm mẫu CV trước–sau tự tạo và lời chào 'chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, 150.000 VND'. Nêu ba khung giờ thật dự kiến; mời sinh viên đang ứng tuyển nhắn riêng 'chọn khung X với giá 150.000 VND' hoặc 'đã xem giá, không chọn'. Nói rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV. — Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.
- 2026-11-24T16:23:09Z **D2** [proposed] REVISE — Chỉ chạy lượt đo kế tiếp nếu một group cho phép đăng lời chào kèm giá và mày còn tối đa 3 giờ công trong quỹ tuần. Chưa mở bán hay dành thêm công sửa CV dựa trên lượt nhận miễn phí.

## Evidence

- EV1 (founder_report, 2026-11-26T20:30:00+07:00): Tao chạy đúng thử nghiệm E1 trong 48 giờ: Dành tối đa 3 giờ: đăng ở một group cho phép, kèm mẫu CV trước–sau tự tạo và lời chào 'chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, 150.000 VND'. Nêu ba khung giờ thật dự kiến; mời sinh viên đang ứng tuyển nhắn riêng 'chọn khung X với giá 150.000 VND' hoặc 'đã xem giá, không chọn'. Nói rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV.. Kết quả: tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ. Một bạn nói 'để mai gửi' rồi im luôn.

## Legal issue spotting (unverified)

- [issue_spotting_unverified] Quyền đăng lời mời dịch vụ và cách thể hiện quan hệ với trường. — Đăng trong group trường có thể khiến người đọc hiểu nhầm trường bảo trợ dịch vụ.
- [issue_spotting_unverified] Quyền riêng tư của người tham gia. — Chọn suất không cần xem hoặc lưu hồ sơ cá nhân.
- [issue_spotting_unverified] Người tham gia có thể hiểu việc chọn khung giờ là đã đặt dịch vụ. — Cần phân biệt tín hiệu quan tâm ở mức giá cụ thể với đơn hàng hoặc cam kết đã hình thành.
- [issue_spotting_unverified] Quyền đăng lời mời dịch vụ kèm giá và khả năng bài đăng bị hiểu là hoạt động chính thức của trường. — Lượt đo phụ thuộc vào một bài đăng công khai có giá trong group sinh viên.
- [issue_spotting_unverified] Quyền riêng tư khi người tham gia gửi thông tin hoặc CV qua tin nhắn. — Founder báo 3 người đã gửi đủ thông tin và CV dù E1 không yêu cầu gửi CV.
- [issue_spotting_unverified] Người tham gia có thể hiểu chọn khung giờ là đã đặt dịch vụ. — Lượt đo dùng khung giờ thật và yêu cầu xác nhận một mức giá cụ thể.

## Sessions

- S1 (intake) model=gpt-6.2-sol provider=openai-codex
- S2 (new_session) model=gpt-6.2-sol provider=openai-codex
