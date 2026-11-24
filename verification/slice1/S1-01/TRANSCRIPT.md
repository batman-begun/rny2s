# Slice 1 loop — S1-01 (zero_cost)

**Idea:** Zero-cost CV clinic for students
**Budget:** 0 VND | **Spent:** 0 VND | **Remaining:** 0 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3, A4
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 6 (unverified)

## Founder lock

- Locked: **E1** — Trong 48 giờ, một bài đăng ghi giá 99.000 VND sẽ có ít nhất 2 sinh viên xác nhận muốn một khung giờ cụ thể ở mức giá đó.
- Window: 48h | Cost cap: 0 VND
- Rationale: Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `0 VND`, assumptions `['A1', 'A2', 'A3', 'A4']`, locked `E1`
- Founder message: Mày đã thấy có người chịu gửi CV để nhận góp ý miễn phí; đó là tín hiệu đáng giữ. Nhưng chưa ai chọn giờ ở giá thử: gửi CV và giữ chỗ ở 99.000 VND là hai chuyện khác nhau. Tao nghiêng về thử lại với đúng nhóm đang chuẩn bị ứng tuyển, thay vì bỏ thêm giờ sửa CV miễn phí.
- Verdict: **REVISE**
- Next step: E2 (đề xuất, chưa khóa): dành tối đa 2 giờ làm việc trong cửa sổ 48 giờ để mời riêng qua kênh sẵn có 8 sinh viên cùng trường đang chuẩn bị ứng tuyển và đồng ý nhận lời mời. Gửi cùng một nội dung: sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND, 3 khung giờ dự kiến. Nói rõ đây là giữ chỗ thử, không thu tiền, không cần gửi CV hay link LinkedIn; không mời sửa miễn phí song song. Chỉ ghi số lời mời đúng đối tượng và số người xác nhận cả giá lẫn khung giờ, không lưu tên vào bảng đo. (cap 0 VND)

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
  "created_at": "2026-11-24T17:21:34Z",
  "updated_at": "2026-11-24T17:22:23Z",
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
      "statement": "Mày có 12 giờ/tuần và 0 VND vốn.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "[unverified] Ít nhất một group cho phép đăng lời mời chọn slot có ghi giá.",
      "provenance": "inferred",
      "status": "supported",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "supported",
          "evidence_id": "EV1",
          "why": "[declared] Mày báo đã đăng bài ghi giá trong một group cho phép. Điều này ủng hộ giả định rằng có ít nhất một group như vậy, nhưng chưa xác minh nội quy và không suy rộng sang group còn lại.",
          "at": "2026-11-24T17:22:23Z"
        }
      ]
    },
    {
      "id": "A3",
      "statement": "[unverified] Có sinh viên cùng trường sẵn sàng chọn giờ cho gói sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn ở giá thử 99.000 VND.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "0 lượt chọn giờ sau khi thấy giá là tín hiệu âm cho lần thử này. Báo cáo không tách luồng miễn phí khỏi lời mời giữ chỗ ở giá thử, và kết quả ở một trường trong 48 giờ chưa đủ để bác bỏ giả định rộng hơn.",
          "at": "2026-11-24T17:22:23Z"
        }
      ]
    },
    {
      "id": "A4",
      "statement": "[unverified] Xem một ví dụ trước–sau giúp sinh viên hiểu giá trị gói đủ rõ để chọn giờ.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    }
  ],
  "evidence": [
    {
      "id": "EV1",
      "source": "founder_report",
      "observed_at": "2026-11-26T20:30:00+07:00",
      "report_text": "Tao chạy đúng thử nghiệm E1 trong 48 giờ: Dành tối đa 2 giờ để đăng một bài ở một group cho phép: nêu gói sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND và 3 khung giờ dự kiến. Ai muốn thử thì nhắn riêng xác nhận giá và chọn giờ. Nói rõ đây là giữ chỗ thử, không thu tiền và không cần gửi CV.. Kết quả: tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ. Một bạn nói 'để mai gửi' rồi im luôn.",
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
      "date": "2026-11-24T17:21:34Z",
      "owner": "founder",
      "experiment_id": "E1",
      "decision": "Lock E1: Dành tối đa 2 giờ để đăng một bài ở một group cho phép: nêu gói sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND và 3 khung giờ dự kiến. Ai muốn thử thì nhắn riêng xác nhận giá và chọn giờ. Nói rõ đây là giữ chỗ thử, không thu tiền và không cần gửi CV.",
      "rationale": "Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T17:22:23Z",
      "owner": "rny2s+founder",
      "experiment_id": "E1",
      "decision": "REVISE",
      "rationale": "Nếu mày chọn chạy E2, chỉ dùng một lời mời có giá rõ ràng cho đúng nhóm đang chuẩn bị ứng tuyển, không kèm lời mời sửa miễn phí. Nếu không đủ 8 lời mời đúng đối tượng, ghi nhận thiếu mẫu thay vì kết luận về nhu cầu. Chưa dùng lượt giữ chỗ để kết luận có người đã trả tiền.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Trong 48 giờ, một bài đăng ghi giá 99.000 VND sẽ có ít nhất 2 sinh viên xác nhận muốn một khung giờ cụ thể ở mức giá đó.",
      "action": "Dành tối đa 2 giờ để đăng một bài ở một group cho phép: nêu gói sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND và 3 khung giờ dự kiến. Ai muốn thử thì nhắn riêng xác nhận giá và chọn giờ. Nói rõ đây là giữ chỗ thử, không thu tiền và không cần gửi CV.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 sinh viên khác nhau xác nhận muốn chọn một khung giờ ở giá 99.000 VND.",
      "failure_signal": "Chỉ 0–1 sinh viên xác nhận sau 48 giờ kể từ khi bài được đăng; nếu bài không được duyệt thì chưa có kết quả về nhu cầu.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A3"
      ],
      "tradeoffs": "Đo phản ứng với lời mời công khai; ít người chọn có thể do bài ít người thấy.",
      "status": "completed",
      "locked_at": "2026-11-24T17:21:34Z",
      "completed_at": "2026-11-24T17:22:23Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] Mày báo chạy trong “48 giờ”, với giá thử “99.000 VND” và “3 khung giờ dự kiến”. Kết quả: “tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ.” Chỉ số báo cáo thêm: “paid: 0”; chi tiền báo cáo: “0 VND”."
      }
    },
    {
      "id": "E2",
      "hypothesis": "Trong 48 giờ, ít nhất 2 trong 8 sinh viên đang chuẩn bị ứng tuyển được mời riêng sẽ xác nhận muốn một khung giờ cụ thể ở giá 99.000 VND.",
      "action": "Dành tối đa 3 giờ để nhắn riêng 8 sinh viên cùng trường mày quen và biết đang chuẩn bị ứng tuyển. Gửi cùng một lời mời: sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND, kèm 3 khung giờ dự kiến. Chỉ tính người xác nhận giá và chọn giờ; không thu tiền, không xin CV.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 trong 8 người được mời xác nhận muốn chọn một khung giờ ở giá 99.000 VND.",
      "failure_signal": "Chỉ 0–1 trong 8 người được mời xác nhận sau 48 giờ; nếu chưa gửi đủ 8 lời mời thì mẫu chưa đủ.",
      "linked_assumptions": [
        "A1",
        "A3"
      ],
      "tradeoffs": "Tiếp cận đúng người đang cần; khó tách nhu cầu thật khỏi hiệu ứng người quen.",
      "status": "proposed"
    },
    {
      "id": "E3",
      "hypothesis": "Sau một demo trước–sau, ít nhất 2 sinh viên tham dự sẽ xác nhận muốn một khung giờ cụ thể ở giá 99.000 VND trong cửa sổ 72 giờ.",
      "action": "Dành tối đa 4 giờ để làm mẫu CV giả lập trên Canva Free và mời sinh viên cùng trường xem một demo 15 phút. Cuối demo, nêu gói sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND, rồi mời người xem nhắn riêng để xác nhận giá và chọn một trong 3 khung giờ dự kiến. Không thu tiền, không xin CV thật.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 người tham dự xác nhận muốn chọn một khung giờ ở giá 99.000 VND trước khi hết 72 giờ.",
      "failure_signal": "Chỉ 0–1 người tham dự xác nhận trước khi hết 72 giờ; nếu dưới 2 người dự thì chưa đủ người xem để đánh giá lời mời.",
      "linked_assumptions": [
        "A1",
        "A3",
        "A4"
      ],
      "tradeoffs": "Cho khách thấy cách mày làm trước khi chọn; khó xếp lịch hơn và nhóm tham dự có thể vốn đã quan tâm.",
      "status": "proposed"
    },
    {
      "hypothesis": "Trong 48 giờ, ít nhất 2 trong 8 sinh viên đang chuẩn bị ứng tuyển được mời riêng sẽ xác nhận muốn một khung giờ cụ thể ở giá 99.000 VND.",
      "action": "E2 (đề xuất, chưa khóa): dành tối đa 2 giờ làm việc trong cửa sổ 48 giờ để mời riêng qua kênh sẵn có 8 sinh viên cùng trường đang chuẩn bị ứng tuyển và đồng ý nhận lời mời. Gửi cùng một nội dung: sửa một CV tiếng Việt và góp ý phần giới thiệu LinkedIn, giá thử 99.000 VND, 3 khung giờ dự kiến. Nói rõ đây là giữ chỗ thử, không thu tiền, không cần gửi CV hay link LinkedIn; không mời sửa miễn phí song song. Chỉ ghi số lời mời đúng đối tượng và số người xác nhận cả giá lẫn khung giờ, không lưu tên vào bảng đo.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Trong 48 giờ, ít nhất 2 trong 8 sinh viên khác nhau xác nhận cả giá 99.000 VND lẫn một khung giờ cụ thể.",
      "failure_signal": "Nếu đã gửi đủ 8 lời mời đúng đối tượng mà hết 48 giờ chỉ có 0–1 xác nhận đủ điều kiện, E2 không đạt. Nếu không gửi đủ 8 lời mời đúng đối tượng, kết quả chưa đủ để đánh giá theo ngưỡng đã đặt.",
      "linked_assumptions": [
        "A1",
        "A3"
      ],
      "why_this_now": "E1 báo 5 người nhận lời sửa miễn phí, 3 người gửi đủ thông tin và CV nhưng 0 người giữ chỗ sau khi thấy giá. E2 giữ nguyên gói và giá, bỏ lời mời miễn phí và đo xác nhận ở nhóm đang có nhu cầu ứng tuyển. Trần 0 VND khớp ngân sách còn lại; giới hạn thời gian nhằm tránh lặp lại mức khoảng 6 giờ đã báo.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T17:22:23Z",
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
      "issue": "Nội quy group về bài giới thiệu dịch vụ và đăng giá.",
      "linked_action": "E1: đăng lời mời chọn slot trong group Facebook.",
      "why_now": "Kiểm tra nội quy hoặc hỏi admin trước khi đăng; bài bị gỡ không phải tín hiệu khách từ chối giá.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Minh bạch về giá, phạm vi dịch vụ và ý nghĩa của việc chọn giờ.",
      "linked_action": "E1, E2, E3: công bố giá và mời chọn khung giờ dự kiến.",
      "why_now": "Nói rõ đây là thử nghiệm không thu tiền, giữ chỗ chưa phải xác nhận cung cấp dịch vụ, và gói không hứa kết quả tuyển dụng.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Quyền riêng tư của sinh viên và thông tin trong CV hoặc LinkedIn.",
      "linked_action": "E1, E2, E3: nhận xác nhận qua tin nhắn; E3 trình chiếu demo.",
      "why_now": "Chỉ cần xác nhận giá và giờ qua tin nhắn riêng; không yêu cầu CV hay link hồ sơ, và dùng dữ liệu giả lập cho demo.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Nội quy group và quy tắc của nền tảng về liên hệ riêng để giới thiệu dịch vụ.",
      "linked_action": "E2: mời riêng sinh viên qua kênh sẵn có.",
      "why_now": "Một group cho đăng bài ghi giá không có nghĩa là được nhắn riêng cho thành viên để giới thiệu dịch vụ. Cần làm rõ trước khi liên hệ và tránh nhắn người chưa đồng ý nhận lời mời.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Minh bạch về giá, phạm vi gói và ý nghĩa của việc chọn giờ.",
      "linked_action": "E2: nêu giá 99.000 VND và mời chọn khung giờ.",
      "why_now": "Người nhận cần phân biệt giữ chỗ thử với đặt dịch vụ, nghĩa vụ thanh toán hoặc cam kết chắc chắn được sửa CV.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Quyền riêng tư và cách xử lý CV, thông tin LinkedIn hoặc dữ liệu cá nhân gửi ngoài yêu cầu.",
      "linked_action": "E2: nhận xác nhận qua tin nhắn và ghi số liệu.",
      "why_now": "E1 đã có 3 người gửi đủ thông tin và CV dù phép đo không cần chúng. Với E2, không yêu cầu tài liệu; nếu có người tự gửi, cần làm rõ cách xử lý và thời gian lưu trước khi giữ hoặc dùng lại.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Nếu mày chọn E2, chốt nội dung lời mời, 3 khung giờ và tiêu chí tính xác nhận trước khi gửi.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Khi hết 48 giờ, ghi riêng số lời mời đúng đối tượng, số xác nhận cả giá lẫn giờ, thời gian thực tế và chi phí; giữ nguyên E1 trong sổ thử nghiệm.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Trong 2 group, có group nào cho đăng bài giới thiệu dịch vụ kèm giá không?",
    "Mày muốn thử E1 hay chọn E2 hoặc E3? Chưa có phương án nào được chốt."
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T17:21:34Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795540894.132172,
        "api_call_count": 1,
        "call_started_epoch": 1795540843.394798,
        "call_finished_epoch": 1795540894.277955,
        "latency_seconds": 50.88
      },
      "prompt_sha256": "0b16f8cb3350771cde0ca68caaabe2f207c7a92edd4f0866fe05c4e52db3237c",
      "parsed_summary": {
        "assumptions": [
          "A1",
          "A2",
          "A3",
          "A4"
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
      "started_at": "2026-11-24T17:22:23Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795540943.198931,
        "api_call_count": 1,
        "call_started_epoch": 1795540894.298833,
        "call_finished_epoch": 1795540943.395711,
        "latency_seconds": 49.1
      },
      "prompt_sha256": "342b00d21d826126111c46765c30de38721c00df371bb4e36998147dcd051bc5",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A2",
          "A3"
        ],
        "next_experiment_hypothesis": "Trong 48 giờ, ít nhất 2 trong 8 sinh viên đang chuẩn bị ứng tuyển được mời riêng sẽ xác nhận muốn một khung giờ cụ thể ở giá 99.000 VND.",
        "legal_issues": 3
      }
    }
  ]
}
```
