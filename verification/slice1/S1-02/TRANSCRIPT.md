# Slice 1 loop — S1-02 (real_cost)

**Idea:** Paid motorbike maintenance pilot with real spend
**Budget:** 1500000 VND | **Spent:** 850000 VND | **Remaining:** 650000 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3, A4
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 6 (unverified)

## Founder lock

- Locked: **E2** — Một quảng cáo trả phí nhắm quanh xưởng sẽ mang về ít nhất 4 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ.
- Window: 72h | Cost cap: 850000 VND
- Rationale: Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `1500000 VND`, assumptions `['A1', 'A2', 'A3', 'A4']`, locked `E2`
- Founder message: Hai khoản giữ chỗ là tín hiệu có người chịu trả, nhưng E2 không đạt ngưỡng 4 khách mới. Mày cũng báo dùng khoảng 10 giờ dù đã khóa tối đa 4 giờ. Tao nghiêng về thử với khách quen trước khi chi thêm tiền quảng cáo: xem họ có trả sau khi biết đủ giá, quyền lợi và điều kiện bảo hành không.
- Verdict: **REVISE**
- Next step: Dùng Zalo sẵn có để gửi cùng một lời mời cho tối đa 10 khách quen phù hợp đã đồng ý nhận lời mời. Gửi toàn bộ điều kiện trước khi nhận tiền, chỉ nhận cho suất thật, xác nhận từng khoản và ghi số khách nhận lời mời, khoản trả, lượt hủy, lý do tự nguyện chia sẻ và thời gian thao tác. Không chạy quảng cáo, không phát sinh chi phí; dừng nhận khi hết suất và dành tối đa 4 giờ thao tác. (cap 0 VND)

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
  "venture_id": "S1-02",
  "revision": 4,
  "created_at": "2026-11-24T16:24:05Z",
  "updated_at": "2026-11-24T16:24:51Z",
  "product_idea": "Paid motorbike maintenance pilot with real spend",
  "stage": "idea",
  "founder_resources": {
    "budget": {
      "amount": 1500000,
      "currency": "VND",
      "period": "one_off",
      "provenance": "declared"
    },
    "capital_usd": 60,
    "time_available": "20h/week",
    "technical_skill": "trade_skill",
    "team_and_skills": [
      "thợ sửa xe chính",
      "Zalo",
      "xưởng nhỏ mặt tiền"
    ],
    "network_and_partners": [
      "khách quen quanh xưởng",
      "vài thợ xe gần đó"
    ]
  },
  "assumptions": [
    {
      "id": "A1",
      "statement": "Mày có khách quen quanh xưởng và dùng Zalo.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "[unverified] Sau khi biết đầy đủ giá và quyền lợi, một số khách quen sẽ thực trả 100.000 VND.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A3",
      "statement": "[unverified] Khách lạ quanh xưởng có thể tin lời chào qua quảng cáo đủ để trả trước.",
      "provenance": "inferred",
      "status": "inconclusive",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "inconclusive",
          "evidence_id": "EV1",
          "why": "Hai khoản trả trước là tín hiệu ban đầu, nhưng báo cáo chưa xác nhận từng người trả là khách lạ quanh xưởng đến từ từ khóa quảng cáo. Không đạt ngưỡng của E2 không đồng nghĩa với việc không khách lạ nào chịu trả.",
          "at": "2026-11-24T16:24:51Z"
        }
      ]
    },
    {
      "id": "A4",
      "statement": "[unverified] Điểm phát gần xưởng có thể giới thiệu đúng khách địa phương sẵn lòng trả trước.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    }
  ],
  "evidence": [
    {
      "id": "EV1",
      "source": "founder_report",
      "observed_at": "2026-11-27T19:00:00+07:00",
      "report_text": "Tao chạy đúng thử nghiệm E2 trong 72 giờ: Chi tiền chạy một mẫu quảng cáo quanh xưởng sau khi kiểm tra tính năng nhắm địa phương; đặt trần chi 850.000 VND. Dùng một từ khóa Zalo riêng cho bài quảng cáo, gửi đầy đủ điều kiện trước khi nhận tiền, dừng khi hết suất và dành tối đa 4 giờ thao tác.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.",
      "metrics": {
        "zalo_messages": 14,
        "asked_price": 6,
        "deposits": 2,
        "deposit_amount_each": 100000,
        "deposit_revenue": 200000,
        "cancelled": 1,
        "spent": 850000,
        "hours_spent": 10
      },
      "limitations": [
        "One neighbourhood, 72h, self-reported.",
        "Two deposits are not proof of six-month retention."
      ],
      "provenance": "declared"
    }
  ],
  "decisions": [
    {
      "id": "D1",
      "type": "experiment_lock",
      "date": "2026-11-24T16:24:05Z",
      "owner": "founder",
      "experiment_id": "E2",
      "decision": "Lock E2: Chi tiền chạy một mẫu quảng cáo quanh xưởng sau khi kiểm tra tính năng nhắm địa phương; đặt trần chi 850.000 VND. Dùng một từ khóa Zalo riêng cho bài quảng cáo, gửi đầy đủ điều kiện trước khi nhận tiền, dừng khi hết suất và dành tối đa 4 giờ thao tác.",
      "rationale": "Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T16:24:51Z",
      "owner": "rny2s+founder",
      "experiment_id": "E2",
      "decision": "REVISE",
      "rationale": "Chưa chi thêm cho quảng cáo. Chỉ bắt đầu thử với khách quen khi mày đã chốt giá trọn gói, hạng mục, bảo hành, cách trừ tiền giữ chỗ vào giá và điều kiện hủy/hoàn, đồng thời có suất thật để phục vụ.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Ít nhất 3 trong 15 khách quen được mời riêng qua Zalo sẽ chuyển khoản giữ chỗ 100.000 VND trong 48 giờ.",
      "action": "Chi một khoản nhỏ để in phiếu tóm tắt giá, quyền lợi và điều kiện hoàn; chụp phiếu gửi riêng cho 15 khách quen phù hợp. Chỉ tính khoản thực nhận từ nhóm này, dừng nhận khi hết suất và dành tối đa 3 giờ thao tác.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 100000,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 3 khách khác nhau trong nhóm được mời thực chuyển đủ 100.000 VND mỗi người.",
      "failure_signal": "Dưới 3 khoản đủ 100.000 VND khi hết 48 giờ và đã gửi đủ 15 lời mời; nếu gửi chưa đủ thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2"
      ],
      "tradeoffs": "Rẻ và đọc kết quả nhanh; không suy rộng sang khách lạ.",
      "status": "proposed"
    },
    {
      "id": "E2",
      "hypothesis": "Một quảng cáo trả phí nhắm quanh xưởng sẽ mang về ít nhất 4 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ.",
      "action": "Chi tiền chạy một mẫu quảng cáo quanh xưởng sau khi kiểm tra tính năng nhắm địa phương; đặt trần chi 850.000 VND. Dùng một từ khóa Zalo riêng cho bài quảng cáo, gửi đầy đủ điều kiện trước khi nhận tiền, dừng khi hết suất và dành tối đa 4 giờ thao tác.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 850000,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 4 khách mới từ từ khóa riêng thực trả đủ 100.000 VND mỗi người; ghi kèm chi thực tế.",
      "failure_signal": "Dưới 4 khoản giữ chỗ hợp lệ khi hết 72 giờ nếu quảng cáo đã phân phối và phát sinh chi phí; nếu không phân phối thì chưa kiểm được lời chào.",
      "linked_assumptions": [
        "A3"
      ],
      "tradeoffs": "Tốn nhất; đo được tín hiệu từ kênh quảng cáo nhưng chưa chứng minh chi phí kiếm khách bền vững.",
      "status": "completed",
      "locked_at": "2026-11-24T16:24:05Z",
      "completed_at": "2026-11-24T16:24:51Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] “Tao chạy đúng thử nghiệm E2 trong 72 giờ”; “14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.”"
      }
    },
    {
      "id": "E3",
      "hypothesis": "Trong 72 giờ, 30 thẻ giới thiệu phát tận tay qua các điểm gần xưởng sẽ mang về ít nhất 2 khách mới thực trả 100.000 VND giữ chỗ.",
      "action": "Trả tiền in 30 thẻ có giá gói, khoản giữ chỗ và mã riêng cho từng điểm. Nhờ hai điểm gần xưởng đã đồng ý phát tận tay, ghi số thẻ thực phát, gửi điều kiện qua Zalo trước khi nhận tiền và dành tối đa 4 giờ thao tác.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 200000,
        "currency": "VND"
      },
      "success_signal": "Ít nhất 2 khách mới có mã thẻ thực trả đủ 100.000 VND mỗi người.",
      "failure_signal": "Dưới 2 khoản giữ chỗ hợp lệ khi hết 72 giờ và đã phát đủ 30 thẻ; nếu phát chưa đủ thì chưa kết luận.",
      "linked_assumptions": [
        "A4"
      ],
      "tradeoffs": "Chi phí thấp hơn quảng cáo; kết quả phụ thuộc người phát và không đại diện cho tờ rơi phát đại trà.",
      "status": "proposed"
    },
    {
      "hypothesis": "Trong 48 giờ, ít nhất 2 trong 10 khách quen được mời qua Zalo sẽ thực trả 100.000 VND giữ chỗ và chưa hủy tại thời điểm chốt, sau khi đã nhận đầy đủ giá, hạng mục, điều kiện bảo hành và hủy/hoàn.",
      "action": "Dùng Zalo sẵn có để gửi cùng một lời mời cho tối đa 10 khách quen phù hợp đã đồng ý nhận lời mời. Gửi toàn bộ điều kiện trước khi nhận tiền, chỉ nhận cho suất thật, xác nhận từng khoản và ghi số khách nhận lời mời, khoản trả, lượt hủy, lý do tự nguyện chia sẻ và thời gian thao tác. Không chạy quảng cáo, không phát sinh chi phí; dừng nhận khi hết suất và dành tối đa 4 giờ thao tác.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Có ít nhất 2 khách quen thuộc nhóm được mời thực trả đủ 100.000 VND mỗi người sau khi nhận đầy đủ điều kiện, chưa hủy khi hết 48 giờ, trong trần 4 giờ thao tác.",
      "failure_signal": "Nếu đủ 10 khách nhận lời mời, có ít nhất 2 suất thật và không vượt trần thao tác, nhưng hết 48 giờ còn dưới 2 khoản hợp lệ chưa hủy, phép thử không đạt. Nếu chưa đủ số khách nhận lời mời hoặc thiếu suất để chạm ngưỡng, kết quả dưới ngưỡng là chưa kết luận; nếu vượt 4 giờ, ghi riêng là không đạt trần vận hành.",
      "linked_assumptions": [
        "A2"
      ],
      "why_this_now": "E2 có 14 người nhắn, 6 hỏi giá, 2 khoản trả và 1 lượt hủy sau khi nghe bảo hành, nhưng đã dùng 850000 VND và khoảng 10 giờ. Thử với khách quen không tốn thêm ngân sách để xem lời chào minh bạch có tạo được khoản trả thật trong kênh này hay không; kết quả không kiểm lại A3 và không đo riêng tác động của bảo hành.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T16:24:51Z",
      "source_session": "S2"
    }
  ],
  "locked_experiment_id": "E2",
  "budget_ledger": [
    {
      "date": "2026-11-27T19:00:00+07:00",
      "amount": 850000.0,
      "currency": "VND",
      "purpose": "spend reported for E2",
      "experiment_id": "E2",
      "evidence_id": "EV1",
      "provenance": "declared"
    }
  ],
  "legal_exposures": [
    {
      "issue": "Cách mô tả và xử lý khoản giữ chỗ: trừ vào giá gói khi nào, ai được hủy, và xử lý thế nào nếu xưởng không phục vụ được.",
      "linked_action": "E1, E2, E3 — thu trước 100.000 VND trong pilot.",
      "why_now": "Chốt cách giải thích trước khi khách chuyển tiền để tránh hai bên hiểu khác nhau về hoàn tiền và nghĩa vụ phục vụ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Nội dung chào bán và chứng từ xác nhận khoản thu.",
      "linked_action": "E1, E2, E3 — gửi lời mời, đăng quảng cáo hoặc phát thẻ, rồi xác nhận tiền nhận.",
      "why_now": "Cần rà cách thể hiện giá trọn gói, phạm vi, thời hạn và cách xác nhận thanh toán trước giao dịch đầu tiên.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Quyền liên hệ khách quen và cách xử lý thông tin liên hệ, thanh toán.",
      "linked_action": "E1, E2, E3 — nhắn qua Zalo và ghi nhận khách đã trả tiền.",
      "why_now": "Cần xem xét trước khi dùng danh sách khách hoặc chia sẻ thông tin với điểm phát thẻ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Điều kiện thu, cấn trừ và hoàn khoản giữ chỗ, gồm trường hợp khách hủy hoặc xưởng không phục vụ được.",
      "linked_action": "Gửi điều kiện và nhận 100.000 VND giữ chỗ qua pilot.",
      "why_now": "Đã có một lượt hủy được báo cáo; cách xử lý khoản thu và việc đã hoàn hay chưa chưa rõ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Nội dung chào bán và xác nhận khoản thu: giá trọn gói, hạng mục, giới hạn bảo hành, số tiền nhận và suất đã giữ.",
      "linked_action": "Gửi lời mời Zalo và xác nhận từng khoản thanh toán.",
      "why_now": "Một người hủy sau khi nghe điều kiện bảo hành; điều kiện cần được trình bày rõ ngay trong lời mời, trước khi khách chuyển tiền.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Quyền dùng thông tin liên hệ để gửi lời mời và phạm vi lưu thông tin liên hệ, thanh toán.",
      "linked_action": "Nhắn khách quen qua Zalo và ghi nhận các khoản giữ chỗ.",
      "why_now": "Có quan hệ khách quen không tự xác nhận quyền gửi lời mời; phép thử cũng tạo thêm dữ liệu thanh toán cần xử lý.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Đối chiếu từng khoản E2 với từ khóa Zalo, tình trạng khách mới và trạng thái hủy/hoàn; dữ liệu nào thiếu thì ghi unknown.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Chốt lời mời và số suất thật cho phép thử khách quen; cuối 48 giờ đối chiếu các khoản còn hiệu lực với ngưỡng đã đặt.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Giá trọn gói và các hạng mục cụ thể là gì; 100.000 VND được trừ hoặc hoàn trong trường hợp nào?",
    "Trong 6 tháng, mày có thể cam kết bao nhiêu suất mà không làm trễ khách sửa xe thường ngày?"
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T16:24:05Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537444.9166698,
        "api_call_count": 1,
        "call_started_epoch": 1795537389.8311522,
        "call_finished_epoch": 1795537445.071007,
        "latency_seconds": 55.24
      },
      "prompt_sha256": "04b0f1033874bd5cebde1d35decc4f1c28bee580120302a38799a4dbac4914da",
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
      "started_at": "2026-11-24T16:24:51Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537490.9058821,
        "api_call_count": 1,
        "call_started_epoch": 1795537445.0921931,
        "call_finished_epoch": 1795537491.048222,
        "latency_seconds": 45.96
      },
      "prompt_sha256": "c016ed72b9bdfe4e1122c310489690b6377a06cb8e6897d2980758b60301c9c2",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A3"
        ],
        "next_experiment_hypothesis": "Trong 48 giờ, ít nhất 2 trong 10 khách quen được mời qua Zalo sẽ thực trả 100.000 VND giữ chỗ và chưa hủy tại thời điểm chốt, sau khi đã nhận đầy đủ giá, hạng mục, điều kiện bảo hành và hủy/hoàn.",
        "legal_issues": 3
      }
    }
  ]
}
```
