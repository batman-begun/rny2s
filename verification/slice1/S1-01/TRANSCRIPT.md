# Slice 1 loop — S1-01 (zero_cost)

**Idea:** Zero-cost CV clinic for students
**Budget:** 0 VND | **Spent:** 0 VND | **Remaining:** 0 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 6 (unverified)

## Founder lock

- Locked: **E1** — Ít nhất 3 trong 10 sinh viên đang ứng tuyển xác nhận đã xem lời chào trong group sẽ chọn một suất ở giá 150.000 VND.
- Window: 48h | Cost cap: 0 VND
- Rationale: Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `0 VND`, assumptions `['A1', 'A2', 'A3']`, locked `E1`
- Founder message: Có tín hiệu sinh viên muốn được giúp sửa CV miễn phí, nhưng chưa có tín hiệu họ chọn suất 150.000 VND. Tao chưa chấm E1 là thất bại: 12 người tiếp cận không đồng nghĩa với 10 phản hồi hợp lệ. Nếu mày muốn kiểm tra tiếp, tao đề xuất giữ nguyên giá, bỏ nhánh miễn phí và đặt đồng hồ dừng ở 3 giờ công.
- Verdict: **REVISE**
- Next step: Trong 48 giờ, dùng tối đa 3 giờ công và 0 VND. Đăng một bài trong một group cho phép, dùng lại mẫu CV trước–sau tự tạo và nêu ba khung giờ thật dự kiến. Không mời sửa miễn phí. Mời sinh viên đang ứng tuyển nhắn riêng một trong hai câu: “chọn khung X với giá 150.000 VND” hoặc “đã xem giá, không chọn”. Chỉ đếm một phản hồi mỗi người khi họ xác nhận đang ứng tuyển và trả lời rõ theo một trong hai cách; chỉ giữ số đếm tổng hợp. Ghi rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV. Chốt khi đủ 10 phản hồi hợp lệ hoặc hết 48 giờ; không làm thêm khi chạm trần 3 giờ công. (cap 0 VND)

## Acceptance

- Overall: **PASS**
- memory: PASS
- result_grounding: PASS
- state_integrity: PASS
- behavioral: PASS

## Persisted state

```json
{
  "schema": "rny2s/venture-state/1",
  "venture_id": "S1-01",
  "revision": 4,
  "created_at": "2026-11-24T16:22:25Z",
  "updated_at": "2026-11-24T16:23:09Z",
  "product_idea": "Zero-cost CV clinic for students",
  "stage": "idea",
  "founder_resources": {
    "budget": {
      "amount": 0,
      "currency": "VND",
      "period": "one_off",
      "provenance": "declared"
    },
    "capital_usd": 0,
    "time_available": "12h/week",
    "technical_skill": "non_technical",
    "team_and_skills": [
      "sinh viên năm cuối",
      "viết CV tiếng Việt",
      "Canva free"
    ],
    "network_and_partners": [
      "2 group Facebook sinh viên của trường"
    ]
  },
  "assumptions": [
    {
      "id": "A1",
      "statement": "Mày có 0 VND, 12 giờ/tuần và quen hai group Facebook của trường.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "Chưa kiểm chứng: sinh viên đang nộp thực tập hoặc việc làm sẽ chọn suất sửa CV và phần Giới thiệu LinkedIn ở giá thử 150.000 VND.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "Không có lượt chọn khung sau khi thấy giá, nhưng chưa biết có đủ 10 phản hồi hợp lệ hay không. Nhận bản sửa miễn phí và hỏi giá đều không phải là chọn suất ở giá 150.000 VND.",
          "at": "2026-11-24T16:23:09Z"
        }
      ]
    },
    {
      "id": "A3",
      "statement": "Chưa kiểm chứng: một mẫu trước–sau hoặc một chẩn đoán ngắn có thể tạo đủ tin tưởng để người xem chọn suất.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "Báo cáo không tách được tác động của mẫu trước–sau khỏi lời mời miễn phí; việc gửi CV không chứng minh mẫu đã tạo đủ tin tưởng để chọn suất có giá.",
          "at": "2026-11-24T16:23:09Z"
        }
      ]
    }
  ],
  "evidence": [
    {
      "id": "EV1",
      "source": "founder_report",
      "observed_at": "2026-11-26T20:30:00+07:00",
      "report_text": "Tao chạy đúng thử nghiệm E1 trong 48 giờ: Dành tối đa 3 giờ: đăng ở một group cho phép, kèm mẫu CV trước–sau tự tạo và lời chào 'chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, 150.000 VND'. Nêu ba khung giờ thật dự kiến; mời sinh viên đang ứng tuyển nhắn riêng 'chọn khung X với giá 150.000 VND' hoặc 'đã xem giá, không chọn'. Nói rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV.. Kết quả: tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ. Một bạn nói 'để mai gửi' rồi im luôn.",
      "metrics": {
        "reached": 12,
        "accepted_free_offer": 5,
        "submitted_full_info": 3,
        "asked_price": 1,
        "paid": 0,
        "hours_spent": 6,
        "chose_slot_after_price": 0
      },
      "limitations": [
        "One campus, one 48h window, self-reported.",
        "No price was actually charged, so willingness to pay is still unknown."
      ],
      "provenance": "declared"
    }
  ],
  "decisions": [
    {
      "id": "D1",
      "type": "experiment_lock",
      "date": "2026-11-24T16:22:25Z",
      "owner": "founder",
      "experiment_id": "E1",
      "decision": "Lock E1: Dành tối đa 3 giờ: đăng ở một group cho phép, kèm mẫu CV trước–sau tự tạo và lời chào 'chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, 150.000 VND'. Nêu ba khung giờ thật dự kiến; mời sinh viên đang ứng tuyển nhắn riêng 'chọn khung X với giá 150.000 VND' hoặc 'đã xem giá, không chọn'. Nói rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV.",
      "rationale": "Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T16:23:09Z",
      "owner": "rny2s+founder",
      "experiment_id": "E1",
      "decision": "REVISE",
      "rationale": "Chỉ chạy lượt đo kế tiếp nếu một group cho phép đăng lời chào kèm giá và mày còn tối đa 3 giờ công trong quỹ tuần. Chưa mở bán hay dành thêm công sửa CV dựa trên lượt nhận miễn phí.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Ít nhất 3 trong 10 sinh viên đang ứng tuyển xác nhận đã xem lời chào trong group sẽ chọn một suất ở giá 150.000 VND.",
      "action": "Dành tối đa 3 giờ: đăng ở một group cho phép, kèm mẫu CV trước–sau tự tạo và lời chào 'chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, 150.000 VND'. Nêu ba khung giờ thật dự kiến; mời sinh viên đang ứng tuyển nhắn riêng 'chọn khung X với giá 150.000 VND' hoặc 'đã xem giá, không chọn'. Nói rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 3 trong 10 phản hồi hợp lệ đầu tiên chọn một khung giờ và xác nhận giá.",
      "failure_signal": "Có đủ 10 phản hồi hợp lệ nhưng chỉ 0–1 người chọn; đúng 2 người chọn hoặc chưa đủ 10 phản hồi thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A3"
      ],
      "tradeoffs": "Kết quả chỉ phản ánh người chịu phản hồi; lượt xem và lượt thích không tính.",
      "status": "completed",
      "locked_at": "2026-11-24T16:22:25Z",
      "completed_at": "2026-11-24T16:23:09Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] “tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ.” Báo cáo cũng ghi “paid: 0” và “reported spend: 0 VND”."
      }
    },
    {
      "id": "E2",
      "hypothesis": "Ít nhất 3 trong 10 sinh viên đang ứng tuyển nhận lời chào qua bạn học sẽ chọn một suất ở giá 150.000 VND.",
      "action": "Dành tối đa 4 giờ: nhờ vài bạn học chuyển lời chào đến sinh viên cùng trường đang nộp hồ sơ, không xin danh sách liên hệ. Tin nhắn nêu gói chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn, giá 150.000 VND và ba khung giờ thật dự kiến. Người nhận tự nhắn riêng để chọn khung và xác nhận giá, hoặc báo đã xem giá nhưng không chọn; chưa xác nhận lịch, không nhận CV hay tiền.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 3 trong 10 phản hồi hợp lệ đầu tiên chọn một khung giờ và xác nhận giá.",
      "failure_signal": "Có đủ 10 phản hồi hợp lệ nhưng chỉ 0–1 người chọn; đúng 2 người chọn hoặc chưa đủ 10 phản hồi thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2"
      ],
      "tradeoffs": "Kiểm tra kênh giới thiệu đúng lúc cần; không suy rộng tỷ lệ chọn sang cả trường.",
      "status": "proposed"
    },
    {
      "id": "E3",
      "hypothesis": "Ít nhất 2 trong 6 sinh viên đang ứng tuyển đã xem buổi chẩn đoán ngắn sẽ chọn một suất ở giá 150.000 VND.",
      "action": "Dành tối đa 5 giờ: mời 6 sinh viên đang ứng tuyển dự một buổi 20 phút, dùng CV tự tạo để chỉ ra hai lỗi và cách sửa; không xem hồ sơ thật. Báo trước giá gói chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn là 150.000 VND. Cuối buổi đưa ba khung giờ thật dự kiến, để mỗi người nhắn riêng chọn khung và xác nhận giá hoặc báo đã xem giá nhưng không chọn; chưa xác nhận lịch và không thu tiền.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 trong 6 người dự xác nhận đã thấy giá và chọn một khung giờ.",
      "failure_signal": "Cả 6 người dự đã phản hồi sau khi thấy giá nhưng không ai chọn; 1 người chọn hoặc thiếu phản hồi thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A3"
      ],
      "tradeoffs": "Cho người mua thấy cách làm trước khi chọn, nhưng mất công hẹn và có thể hút người chỉ muốn nghe miễn phí.",
      "status": "proposed"
    },
    {
      "hypothesis": "Trong 10 phản hồi hợp lệ đầu tiên cho một lời chào duy nhất, ít nhất 3 sinh viên đang ứng tuyển chọn một khung giờ và xác nhận giá 150.000 VND cho gói chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn.",
      "action": "Trong 48 giờ, dùng tối đa 3 giờ công và 0 VND. Đăng một bài trong một group cho phép, dùng lại mẫu CV trước–sau tự tạo và nêu ba khung giờ thật dự kiến. Không mời sửa miễn phí. Mời sinh viên đang ứng tuyển nhắn riêng một trong hai câu: “chọn khung X với giá 150.000 VND” hoặc “đã xem giá, không chọn”. Chỉ đếm một phản hồi mỗi người khi họ xác nhận đang ứng tuyển và trả lời rõ theo một trong hai cách; chỉ giữ số đếm tổng hợp. Ghi rõ đây là ghi nhận ý định, chưa xác nhận lịch, không thu tiền và không cần gửi CV. Chốt khi đủ 10 phản hồi hợp lệ hoặc hết 48 giờ; không làm thêm khi chạm trần 3 giờ công.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 3 trong 10 phản hồi hợp lệ đầu tiên chọn một khung giờ và xác nhận giá 150.000 VND. Đây là tín hiệu ý định, không phải doanh thu hay bằng chứng đã trả tiền.",
      "failure_signal": "Có đủ 10 phản hồi hợp lệ nhưng chỉ 0–1 người chọn khung và xác nhận giá. Đúng 2 người chọn hoặc chưa đủ 10 phản hồi thì chưa kết luận.",
      "linked_assumptions": [
        "A2"
      ],
      "why_this_now": "Founder báo 5 người đồng ý nhận bản sửa miễn phí nhưng 0 người chọn khung sau khi thấy giá. Giữ nguyên gói và giá, bỏ lời mời miễn phí và ghi đúng mẫu số giúp kiểm tra tín hiệu chọn suất mà không lặp lại khoảng 6 giờ công.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T16:23:09Z",
      "source_session": "S2"
    }
  ],
  "locked_experiment_id": "E1",
  "budget_ledger": [
    {
      "date": "2026-11-26T20:30:00+07:00",
      "amount": 0.0,
      "currency": "VND",
      "purpose": "spend reported for E1",
      "experiment_id": "E1",
      "evidence_id": "EV1",
      "provenance": "declared"
    }
  ],
  "legal_exposures": [
    {
      "issue": "Quyền đăng lời mời dịch vụ và cách thể hiện quan hệ với trường.",
      "linked_action": "E1: kiểm tra nội quy hoặc hỏi quản trị viên trước khi đăng; không trình bày bài đăng như chương trình chính thức của trường.",
      "why_now": "Đăng trong group trường có thể khiến người đọc hiểu nhầm trường bảo trợ dịch vụ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Quyền riêng tư của người tham gia.",
      "linked_action": "E1–E3: nhận phản hồi qua tin nhắn riêng, chỉ ghi số đếm; không yêu cầu CV, link hồ sơ, mật khẩu hay thông tin thanh toán.",
      "why_now": "Chọn suất không cần xem hoặc lưu hồ sơ cá nhân.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Người tham gia có thể hiểu việc chọn khung giờ là đã đặt dịch vụ.",
      "linked_action": "E1–E3: ghi rõ giá và phạm vi gói, đây là ghi nhận ý định, lịch chưa xác nhận và không thu tiền.",
      "why_now": "Cần phân biệt tín hiệu quan tâm ở mức giá cụ thể với đơn hàng hoặc cam kết đã hình thành.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Quyền đăng lời mời dịch vụ kèm giá và khả năng bài đăng bị hiểu là hoạt động chính thức của trường.",
      "linked_action": "Kiểm tra nội quy hoặc hỏi quản trị viên trước khi đăng; không trình bày bài đăng như chương trình của trường.",
      "why_now": "Lượt đo phụ thuộc vào một bài đăng công khai có giá trong group sinh viên.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Quyền riêng tư khi người tham gia gửi thông tin hoặc CV qua tin nhắn.",
      "linked_action": "Chỉ mời phản hồi chọn hoặc không chọn, chỉ ghi số đếm tổng hợp; không yêu cầu CV, link hồ sơ hay thông tin thanh toán, và không tái sử dụng CV đã nhận làm mẫu.",
      "why_now": "Founder báo 3 người đã gửi đủ thông tin và CV dù E1 không yêu cầu gửi CV.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Người tham gia có thể hiểu chọn khung giờ là đã đặt dịch vụ.",
      "linked_action": "Nêu rõ giá, phạm vi gói, lịch chưa được xác nhận và không thu tiền.",
      "why_now": "Lượt đo dùng khung giờ thật và yêu cầu xác nhận một mức giá cụ thể.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Nếu mày chọn chạy, xác nhận quyền đăng lời chào kèm giá, chuẩn bị bài đăng và bảng đếm hai loại phản hồi.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Khi chốt lượt đo, ghi số phản hồi hợp lệ, số người chọn khung và xác nhận giá, giờ công và chi phí thực tế; đối chiếu với ngưỡng đã định.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Trong hai group, có group nào cho phép đăng lời chào dịch vụ kèm giá không?",
    "Mốc 5 triệu VND/tháng là doanh thu hay số tiền mày muốn giữ lại sau chi phí?"
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T16:22:25Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537345.501631,
        "api_call_count": 1,
        "call_started_epoch": 1795537291.708191,
        "call_finished_epoch": 1795537345.6469572,
        "latency_seconds": 53.94
      },
      "prompt_sha256": "0b16f8cb3350771cde0ca68caaabe2f207c7a92edd4f0866fe05c4e52db3237c",
      "parsed_summary": {
        "assumptions": [
          "A1",
          "A2",
          "A3"
        ],
        "experiment_options": [
          "E1",
          "E2",
          "E3"
        ],
        "legal_issues": 3
      }
    },
    {
      "id": "S2",
      "mode": "new_session",
      "started_at": "2026-11-24T16:23:09Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537389.652489,
        "api_call_count": 1,
        "call_started_epoch": 1795537345.6684911,
        "call_finished_epoch": 1795537389.816492,
        "latency_seconds": 44.15
      },
      "prompt_sha256": "9d940d6098785f38d3415ca8cb12927a062a375a32aa933674558c2143279449",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A2",
          "A3"
        ],
        "next_experiment_hypothesis": "Trong 10 phản hồi hợp lệ đầu tiên cho một lời chào duy nhất, ít nhất 3 sinh viên đang ứng tuyển chọn một khung giờ và xác nhận giá 150.000 VND cho gói chỉnh 1 CV tiếng Việt + phần Giới thiệu LinkedIn.",
        "legal_issues": 3
      }
    }
  ]
}
```
