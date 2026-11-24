# Slice 1 loop — S1-01 (zero_cost)

**Idea:** Zero-cost CV clinic for students
**Budget:** 0 VND | **Spent:** 0 VND | **Remaining:** 0 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3, A4
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 6 (unverified)

## Founder lock

- Locked: **E1** — Trong 48 giờ, ít nhất 2 sinh viên sẽ chọn khung giờ ở giá thử 100.000 VND qua một bài đăng group.
- Window: 48h | Cost cap: 0 VND
- Rationale: Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `0 VND`, assumptions `['A1', 'A2', 'A3', 'A4']`, locked `E1`
- Founder message: Mày đã thấy có người nhận góp ý miễn phí, nhưng chưa ai chọn giờ ở giá 100.000 VND. Miễn phí có người gật đầu; mức giá thì chưa có. Tao đề xuất giữ nguyên giá và đo cho rõ có bao nhiêu sinh viên đang ứng tuyển thực sự thấy lời mời, trước khi quyết định sửa gói hay đổi giá.
- Verdict: **REVISE**
- Next step: Trong 48 giờ, với tối đa 2 giờ công, xin quản trị viên duyệt đúng một bài trong một group. Giữ nguyên gói, giá 100.000 VND và 3 khung giờ dự kiến; không kèm ưu đãi miễn phí hay bản sửa mẫu. Mời sinh viên đang ứng tuyển nhắn riêng xác nhận đã thấy giá dù không muốn chọn giờ; nếu muốn chọn, họ gửi thêm mã khung giờ và xác nhận chấp nhận giá. Ghi riêng hai số đếm theo người, không đếm trùng. Nêu rõ đây chỉ là ghi nhận ý định, chưa đặt lịch; không nhận tiền, CV hay hồ sơ. (cap 0 VND)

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
  "created_at": "2026-11-24T16:30:11Z",
  "updated_at": "2026-11-24T16:30:59Z",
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
      "statement": "Mày có 12 giờ/tuần, 0 VND vốn và quen hai group sinh viên.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "Chưa kiểm chứng: sinh viên đang ứng tuyển sẽ chọn một suất góp ý 30 phút ở giá thử 100.000 VND.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "[declared] Mày ghi nhận 0 lượt chọn giờ sau khi thấy giá, trái với tín hiệu kỳ vọng của E1. Nhưng số người đúng đối tượng đã xác nhận thấy giá là unknown, và lượt nhận bản sửa miễn phí không kiểm chứng ý định chọn suất ở giá 100.000 VND.",
          "at": "2026-11-24T16:30:59Z"
        }
      ]
    },
    {
      "id": "A3",
      "statement": "Chưa kiểm chứng: bài đăng được duyệt có thể tiếp cận đủ sinh viên đang chuẩn bị ứng tuyển.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "[declared] Mày báo tiếp cận 12 người trong 2 group; số sinh viên đang ứng tuyển đã thấy giá từ đúng một bài được duyệt là unknown.",
          "at": "2026-11-24T16:30:59Z"
        }
      ]
    },
    {
      "id": "A4",
      "statement": "Chưa kiểm chứng: xem một đoạn sửa mẫu giúp sinh viên hiểu giá trị của suất trả phí.",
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
      "report_text": "Tao chạy đúng thử nghiệm E1 trong 48 giờ: Xin phép quản trị viên một group rồi đăng một bài nêu rõ suất góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút, giá 100.000 VND và 3 khung giờ dự kiến. Ai chấp nhận giá thì nhắn riêng mã khung giờ. Nói rõ đây là đăng ký ý định, chưa xác nhận lịch; không nhận tiền hay hồ sơ. Tối đa 2 giờ công.. Kết quả: tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ. Một bạn nói 'để mai gửi' rồi im luôn.",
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
      "date": "2026-11-24T16:30:11Z",
      "owner": "founder",
      "experiment_id": "E1",
      "decision": "Lock E1: Xin phép quản trị viên một group rồi đăng một bài nêu rõ suất góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút, giá 100.000 VND và 3 khung giờ dự kiến. Ai chấp nhận giá thì nhắn riêng mã khung giờ. Nói rõ đây là đăng ký ý định, chưa xác nhận lịch; không nhận tiền hay hồ sơ. Tối đa 2 giờ công.",
      "rationale": "Tao chọn thử nghiệm rẻ nhất và nhanh nhất để biết sinh viên có thật sự cần và có chịu trả tiền không, trước khi bỏ thời gian làm thương hiệu.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T16:30:59Z",
      "owner": "rny2s+founder",
      "experiment_id": "E1",
      "decision": "REVISE",
      "rationale": "Sửa cách đo trước, chưa đổi giá và chưa mở nhận tiền hay mở lịch thật. Nếu một group không duyệt bài hoặc nếu chưa đạt ngưỡng tiếp cận và cũng chưa có tín hiệu thành công, ghi nhận là chưa đủ dữ liệu.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Trong 48 giờ, ít nhất 2 sinh viên sẽ chọn khung giờ ở giá thử 100.000 VND qua một bài đăng group.",
      "action": "Xin phép quản trị viên một group rồi đăng một bài nêu rõ suất góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút, giá 100.000 VND và 3 khung giờ dự kiến. Ai chấp nhận giá thì nhắn riêng mã khung giờ. Nói rõ đây là đăng ký ý định, chưa xác nhận lịch; không nhận tiền hay hồ sơ. Tối đa 2 giờ công.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 sinh viên khác nhau nhắn mã khung giờ và xác nhận chấp nhận giá.",
      "failure_signal": "Dưới 2 người chọn sau khi ít nhất 8 sinh viên đang ứng tuyển xác nhận đã thấy giá; nếu không đạt mức tiếp cận đó hoặc bài không được duyệt, kết quả chưa đủ dữ liệu.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A3"
      ],
      "tradeoffs": "Gần với bán công khai nhất, nhưng ít phản hồi có thể do ít người thấy bài.",
      "status": "completed",
      "locked_at": "2026-11-24T16:30:11Z",
      "completed_at": "2026-11-24T16:30:59Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] “tao tiếp cận 12 người trong 2 group, 5 người đồng ý nhận bản sửa CV miễn phí, 3 người gửi đủ thông tin và CV, 1 người hỏi giá, 0 người chọn khung giờ sau khi thấy giá. Tao bỏ ra 0 đồng và khoảng 6 giờ.” Báo cáo chỉ số ghi “paid: 0” và “reported spend: 0 VND”; không có khoản tiền nào được thu. Mày báo đã chạy trong “48 giờ” và một bạn nói “để mai gửi” rồi không phản hồi."
      }
    },
    {
      "id": "E2",
      "hypothesis": "Ít nhất 2 trong 8 sinh viên đang ứng tuyển đã xem lời mời riêng sẽ chọn khung giờ ở giá thử 100.000 VND.",
      "action": "Hỏi tối đa 10 sinh viên quen đang chuẩn bị ứng tuyển xem họ có muốn nhận lời mời không. Với người đồng ý, gửi cùng một lời mời: góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút, giá 100.000 VND, 3 khung giờ dự kiến. Mời họ trả lời bằng mã khung giờ kèm xác nhận giá hoặc từ chối. Không xác nhận lịch, nhận tiền hay hồ sơ. Tối đa 3 giờ công.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 trong 8 người đầu tiên xác nhận đã xem giá chọn khung giờ và chấp nhận giá.",
      "failure_signal": "Dưới 2 trong 8 người đầu tiên đã xem giá chọn khung giờ; nếu chưa có 8 người xác nhận đã xem, kết quả chưa đủ dữ liệu.",
      "linked_assumptions": [
        "A1",
        "A2"
      ],
      "tradeoffs": "Tiếp cận đúng đối tượng hơn, nhưng phải nói rõ từ chối cũng được để giảm áp lực nể nang.",
      "status": "proposed"
    },
    {
      "id": "E3",
      "hypothesis": "Sau khi xem một đoạn sửa mẫu, ít nhất 2 người tham gia sẽ chọn khung giờ ở giá thử 100.000 VND.",
      "action": "Mời sinh viên đang ứng tuyển vào một buổi demo online miễn phí 15 phút. Dùng CV và phần giới thiệu LinkedIn hư cấu để minh họa trước và sau khi sửa. Cuối buổi, đưa giá 100.000 VND cho suất góp ý riêng 30 phút và 3 khung giờ dự kiến; ai chấp nhận giá thì nhắn riêng mã khung giờ. Không xác nhận lịch, nhận tiền hay hồ sơ. Tối đa 4 giờ công.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 người xem demo nhắn mã khung giờ và xác nhận chấp nhận giá.",
      "failure_signal": "Dưới 2 người chọn sau khi ít nhất 6 sinh viên đang ứng tuyển xem demo và thấy giá; nếu ít hơn 6 người, kết quả chưa đủ dữ liệu.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A4"
      ],
      "tradeoffs": "Cho người xem thấy chất lượng góp ý, nhưng người chịu dự demo có thể sẵn quan tâm hơn khách bình thường.",
      "status": "proposed"
    },
    {
      "hypothesis": "Trong 48 giờ, ít nhất 2 sinh viên đang ứng tuyển sẽ chọn một trong 3 khung giờ và xác nhận chấp nhận mức giá thử 100.000 VND cho suất góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút.",
      "action": "Trong 48 giờ, với tối đa 2 giờ công, xin quản trị viên duyệt đúng một bài trong một group. Giữ nguyên gói, giá 100.000 VND và 3 khung giờ dự kiến; không kèm ưu đãi miễn phí hay bản sửa mẫu. Mời sinh viên đang ứng tuyển nhắn riêng xác nhận đã thấy giá dù không muốn chọn giờ; nếu muốn chọn, họ gửi thêm mã khung giờ và xác nhận chấp nhận giá. Ghi riêng hai số đếm theo người, không đếm trùng. Nêu rõ đây chỉ là ghi nhận ý định, chưa đặt lịch; không nhận tiền, CV hay hồ sơ.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Trong 48 giờ, ít nhất 2 sinh viên khác nhau xác nhận đang ứng tuyển, nhắn mã khung giờ và xác nhận chấp nhận giá 100.000 VND. Đây là tín hiệu ý định, không phải giao dịch.",
      "failure_signal": "Hết 48 giờ, dưới 2 người chọn giờ và xác nhận chấp nhận giá, dù ít nhất 8 sinh viên khác nhau đang ứng tuyển đã xác nhận thấy giá. Nếu bài không được duyệt hoặc không có đủ 8 xác nhận và cũng chưa đạt tín hiệu thành công, kết quả chưa đủ dữ liệu.",
      "linked_assumptions": [
        "A1",
        "A2",
        "A3"
      ],
      "why_this_now": "Mày báo tiếp cận 12 người, có 5 người nhận lời sửa miễn phí, 1 người hỏi giá và 0 người chọn giờ, nhưng không có số xác nhận thấy giá từ đúng đối tượng. Giữ nguyên gói và giá giúp đọc tín hiệu chọn giờ mà không lẫn với lời mời miễn phí; giới hạn 2 giờ công xử lý trực tiếp việc lần trước mất khoảng 6 giờ. Ngân sách còn lại là 0 VND.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T16:30:59Z",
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
      "issue": "Nội quy group và cách thể hiện quan hệ với nhà trường.",
      "linked_action": "Xin phép rồi đăng lời mời có giá trong group ở E1.",
      "why_now": "Group có thể hạn chế bài thương mại; tránh dùng tên hoặc logo theo cách khiến người đọc tưởng trường bảo trợ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Quyền riêng tư khi nhắn riêng, ghi nhận lựa chọn và trình chiếu mẫu.",
      "linked_action": "Nhận tin nhắn chọn suất ở E1–E3 và trình chiếu mẫu ở E3.",
      "why_now": "CV và LinkedIn có thể lộ thông tin cá nhân. Bài thử chỉ cần mã khung giờ và xác nhận giá; demo dùng mẫu hư cấu.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Người tham gia có thể hiểu việc chọn khung giờ là đã đặt lịch.",
      "linked_action": "Nêu giá và mời chọn khung giờ trong E1–E3.",
      "why_now": "Nói rõ đây là ghi nhận ý định mua ở mức giá nêu, chưa xác nhận lịch và không thu tiền.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Nội quy group đối với bài có ghi giá và nguy cơ khiến người đọc hiểu nhầm nhà trường bảo trợ.",
      "linked_action": "Xin duyệt và đăng đúng một bài ghi giá thử 100.000 VND.",
      "why_now": "Bài có thể bị xem là quảng bá; tránh dùng tên hoặc dấu hiệu của trường theo cách gợi ý có bảo trợ khi chưa xác minh.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Quyền riêng tư khi nhận tin nhắn và đếm phản hồi theo người.",
      "linked_action": "Nhận xác nhận đã thấy giá và mã khung giờ qua tin nhắn riêng.",
      "why_now": "Chỉ cần thông tin đủ để tránh đếm trùng; không yêu cầu CV hay hồ sơ. Các CV đã gửi theo báo cáo không cần dùng hoặc chia sẻ trong lần thử này.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Người tham gia có thể hiểu chọn khung giờ là đã đặt lịch hoặc phát sinh nghĩa vụ thanh toán.",
      "linked_action": "Đăng 3 khung giờ và mời nhắn mã giờ kèm xác nhận chấp nhận giá.",
      "why_now": "Nêu rõ ngay trong lời mời rằng đây là ghi nhận ý định, chưa xác nhận lịch và không thu tiền.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Nếu mày chọn chạy thử, dùng một bài đã được quản trị viên duyệt và ghi riêng hai số: sinh viên đang ứng tuyển xác nhận thấy giá, và sinh viên trong số đó chọn giờ kèm xác nhận chấp nhận giá.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Chốt số khi cửa sổ 48 giờ kết thúc; giữ trần 2 giờ công và không mở thêm group để bù số.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Một trong hai group có cho mày đăng lời mời ghi giá trong 48 giờ tới không?",
    "Mày tiếp cận dễ nhất nhóm nào đang có hạn nộp hồ sơ gần: thực tập hay việc làm đầu tiên?"
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T16:30:11Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537811.790685,
        "api_call_count": 2,
        "call_started_epoch": 1795537753.688471,
        "call_finished_epoch": 1795537811.939714,
        "latency_seconds": 58.25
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
      "started_at": "2026-11-24T16:30:59Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537858.8756568,
        "api_call_count": 1,
        "call_started_epoch": 1795537811.959969,
        "call_finished_epoch": 1795537859.079919,
        "latency_seconds": 47.12
      },
      "prompt_sha256": "fbbe29b6179d8449798d19bae4c3ab2533dd67ea724f08d52d60a31d32ba9160",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A2",
          "A3"
        ],
        "next_experiment_hypothesis": "Trong 48 giờ, ít nhất 2 sinh viên đang ứng tuyển sẽ chọn một trong 3 khung giờ và xác nhận chấp nhận mức giá thử 100.000 VND cho suất góp ý CV tiếng Việt và phần giới thiệu LinkedIn trong 30 phút.",
        "legal_issues": 3
      }
    }
  ]
}
```
