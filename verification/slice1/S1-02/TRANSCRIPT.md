# Slice 1 loop — S1-02 (real_cost)

**Idea:** Paid motorbike maintenance pilot with real spend
**Budget:** 1500000 VND | **Spent:** 850000 VND | **Remaining:** 650000 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3, A4
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 6 (unverified)

## Founder lock

- Locked: **E2** — Một bài quảng cáo trả phí quanh xưởng sẽ tạo ít nhất 3 khoản giữ chỗ 100.000 VND từ khách mới trong 72 giờ.
- Window: 72h | Cost cap: 850000 VND
- Rationale: Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `1500000 VND`, assumptions `['A1', 'A2', 'A3', 'A4']`, locked `E2`
- Founder message: Có người chịu xuống tiền thật, nhưng quảng cáo chưa qua cửa: 2 khoản giữ chỗ, mục tiêu là ít nhất 3. Mày báo đã chi 850.000đ và dùng khoảng 10 giờ, nên tao nghiêng về thử Zalo với khách quen trước khi đốt thêm tiền quảng cáo. Đây là phép thử xem khách quen có trả trước không, chứ không phải cách cứu điểm cho E2.
- Verdict: **REVISE**
- Next step: Dùng E1 đã có trong ledger: mời riêng 12 khách quen qua Zalo với cùng một lời chào gói. Nêu giá trọn gói, số lượt, phạm vi bảo hành và điều kiện trừ tiền, đổi lịch, hủy, hoàn tiền trước khi nhận khoản giữ chỗ. Chừa 3 chỗ thật, dừng nhận tiền khi đủ chỗ và ghi riêng phản hồi hỏi giá, khoản đã nhận và khoản đã hủy hoặc hoàn. Không chạy quảng cáo. (cap 50000 VND)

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
  "created_at": "2026-11-24T17:23:10Z",
  "updated_at": "2026-11-24T17:23:55Z",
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
      "statement": "[declared] Mày có khách quen quanh xưởng và dùng Zalo.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "[inferred, unverified] Khách quen có thể trả trước nếu hiểu rõ giá và quyền lợi.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A3",
      "statement": "[inferred, unverified] Quảng cáo quanh xưởng có thể đưa khách mới đến bước trả trước.",
      "provenance": "inferred",
      "status": "supported",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "supported",
          "evidence_id": "EV1",
          "why": "[declared] Báo cáo E2 ghi nhận 2 khoản trả trước, ủng hộ nhận định hẹp rằng kênh quảng cáo có thể dẫn khách mới đến bước trả tiền. Điều đó không làm E2 đạt ngưỡng đã khóa và chưa cho thấy kết quả sẽ lặp lại.",
          "at": "2026-11-24T17:23:55Z"
        }
      ]
    },
    {
      "id": "A4",
      "statement": "[inferred, unverified] Khách vãng lai sau khi sửa xe có thể quyết định giữ chỗ ngay tại quầy.",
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
      "report_text": "Tao chạy đúng thử nghiệm E2 trong 72 giờ: Chạy một bài quảng cáo trả phí nhắm quanh xưởng, dẫn khách mới về Zalo bằng một từ khóa riêng. Dành tối đa 4 giờ soạn bài và trả lời; nêu rõ điều khoản trước khi thu và tắt quảng cáo khi hết chỗ.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.",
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
      "date": "2026-11-24T17:23:10Z",
      "owner": "founder",
      "experiment_id": "E2",
      "decision": "Lock E2: Chạy một bài quảng cáo trả phí nhắm quanh xưởng, dẫn khách mới về Zalo bằng một từ khóa riêng. Dành tối đa 4 giờ soạn bài và trả lời; nêu rõ điều khoản trước khi thu và tắt quảng cáo khi hết chỗ.",
      "rationale": "Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T17:23:55Z",
      "owner": "rny2s+founder",
      "experiment_id": "E2",
      "decision": "REVISE",
      "rationale": "Chưa tăng chi quảng cáo. Nếu mày chọn thử E1, chỉ bắt đầu khi đã chốt giá, quyền lợi, cách xử lý khoản giữ chỗ và có đủ 3 chỗ phục vụ thật; không thu tiền khi các điều khoản còn bỏ ngỏ.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Ít nhất 3 trong 12 khách quen được mời qua Zalo sẽ thực trả 100.000 VND để giữ chỗ trong 48 giờ.",
      "action": "Chi tiền in một lô nhỏ phiếu xác nhận giữ chỗ. Dành tối đa 3 giờ nhắn riêng 12 khách quen từng giao dịch và đồng ý nhận tin; gửi cùng một đề nghị, ghi nhận khoản thực nhận và dừng thu khi hết chỗ.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 50000,
        "currency": "VND"
      },
      "success_signal": "Nhận ít nhất 3 khoản giữ chỗ, mỗi khoản 100.000 VND, từ 3 khách khác nhau.",
      "failure_signal": "Đã gửi đủ 12 lời mời nhưng nhận dưới 3 khoản; nếu chưa gửi đủ và chưa đạt ngưỡng thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2"
      ],
      "tradeoffs": "Rẻ nhất để thử việc trả trước; niềm tin sẵn có có thể làm kết quả cao hơn ở khách mới.",
      "status": "proposed"
    },
    {
      "id": "E2",
      "hypothesis": "Một bài quảng cáo trả phí quanh xưởng sẽ tạo ít nhất 3 khoản giữ chỗ 100.000 VND từ khách mới trong 72 giờ.",
      "action": "Chạy một bài quảng cáo trả phí nhắm quanh xưởng, dẫn khách mới về Zalo bằng một từ khóa riêng. Dành tối đa 4 giờ soạn bài và trả lời; nêu rõ điều khoản trước khi thu và tắt quảng cáo khi hết chỗ.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 850000,
        "currency": "VND"
      },
      "success_signal": "Nhận ít nhất 3 khoản giữ chỗ, mỗi khoản 100.000 VND, từ 3 khách mới đến qua bài quảng cáo.",
      "failure_signal": "Quảng cáo đã phân phối và có phát sinh chi phí nhưng nhận dưới 3 khoản; nếu quảng cáo không chạy thì chưa kết luận.",
      "linked_assumptions": [
        "A3"
      ],
      "tradeoffs": "Đo được khách mới có xuống tiền qua kênh này không; đạt ngưỡng chưa có nghĩa chi phí kiếm khách có lãi.",
      "status": "completed",
      "locked_at": "2026-11-24T17:23:10Z",
      "completed_at": "2026-11-24T17:23:55Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] \"Tao chạy đúng thử nghiệm E2 trong 72 giờ\"; \"14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.\""
      }
    },
    {
      "id": "E3",
      "hypothesis": "Ít nhất 2 trong 8 khách vãng lai được mời sau khi sửa xe sẽ thực trả 100.000 VND tại quầy trong 72 giờ.",
      "action": "Chi tiền in một bảng nhỏ ghi giá và quyền lợi cùng phiếu xác nhận. Mời 8 khách vãng lai sau khi họ thanh toán tiền sửa, dành tối đa 2 giờ cộng dồn ngoài giờ sửa xe và dừng thu khi hết chỗ.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 100000,
        "currency": "VND"
      },
      "success_signal": "Nhận ít nhất 2 khoản giữ chỗ, mỗi khoản 100.000 VND, từ 2 khách vãng lai khác nhau.",
      "failure_signal": "Đã mời đủ 8 khách nhưng nhận dưới 2 khoản; nếu chưa mời đủ và chưa đạt ngưỡng thì chưa kết luận.",
      "linked_assumptions": [
        "A4"
      ],
      "tradeoffs": "Dễ nghe lý do từ chối ngay tại quầy; lượng khách ghé trong 72 giờ có thể không đủ.",
      "status": "proposed"
    },
    {
      "hypothesis": "[assumed/unverified] Ít nhất 3 trong 12 khách quen được mời qua Zalo sẽ thực trả 100.000 VND để giữ chỗ trong 48 giờ.",
      "action": "Dùng E1 đã có trong ledger: mời riêng 12 khách quen qua Zalo với cùng một lời chào gói. Nêu giá trọn gói, số lượt, phạm vi bảo hành và điều kiện trừ tiền, đổi lịch, hủy, hoàn tiền trước khi nhận khoản giữ chỗ. Chừa 3 chỗ thật, dừng nhận tiền khi đủ chỗ và ghi riêng phản hồi hỏi giá, khoản đã nhận và khoản đã hủy hoặc hoàn. Không chạy quảng cáo.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 50000,
        "currency": "VND"
      },
      "success_signal": "Trong 48 giờ, ít nhất 3 khách khác nhau trong nhóm 12 người thực trả 100.000 VND mỗi người và khoản giữ chỗ của họ chưa bị hủy hoặc hoàn tại thời điểm chốt.",
      "failure_signal": "Đã gửi đủ 12 lời mời theo cùng điều khoản và mở đủ 48 giờ, nhưng cuối kỳ có dưới 3 khoản giữ chỗ hợp lệ. Nếu chưa gửi đủ lời mời hoặc chưa thể thu tiền theo điều khoản đã chốt, ghi nhận chưa kết luận thay vì tính là thất bại.",
      "linked_assumptions": [
        "A2"
      ],
      "why_this_now": "[declared] E2 có 14 người nhắn Zalo và 2 người trả trước sau khi chi 850.000đ. E1 dùng kênh và tệp khách mày đã khai có để kiểm tra khả năng trả trước với trần 50000 VND trong ngân sách còn 650000 VND. Kết quả chỉ nói về khách quen; không dùng để suy ra quảng cáo sẽ hiệu quả hơn hay kém hơn.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T17:23:55Z",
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
      "issue": "Điều kiện thu trước, đổi lịch và hoàn tiền.",
      "linked_action": "E1–E3: nhận khoản giữ chỗ 100.000 VND.",
      "why_now": "Cần làm rõ trước khi nhận tiền: khoản này được trừ vào giá ra sao, ai hủy thì xử lý thế nào, và khách nhận xác nhận gì.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Cách ghi nhận khoản thu trước và chứng từ liên quan.",
      "linked_action": "E1–E3: ghi nhận giao dịch và xác nhận cho khách.",
      "why_now": "Phiếu xác nhận giúp đối chiếu tiền đã nhận nhưng không tự trả lời yêu cầu về hóa đơn, chứng từ hay thuế.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Thông tin chào bán và việc dùng thông tin liên hệ của khách.",
      "linked_action": "E1–E3: nhắn Zalo, chạy quảng cáo hoặc in bảng chào gói.",
      "why_now": "Cần rà việc dùng số liên hệ để chào bán và tránh để giá 100.000 VND bị hiểu nhầm là giá trọn gói.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Điều kiện thu trước, đổi lịch, hủy và hoàn tiền.",
      "linked_action": "E1: nhận khoản giữ chỗ 100.000 VND qua lời mời Zalo.",
      "why_now": "Cần làm rõ khoản này được trừ vào giá hay hoàn trong trường hợp nào, kể cả khi xưởng không bố trí được lịch.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Cách ghi nhận khoản thu trước và chứng từ liên quan.",
      "linked_action": "E1: ghi nhận giao dịch và gửi xác nhận cho khách.",
      "why_now": "Cần xác định cách ghi nhận khoản giữ chỗ, khoản hoàn và chứng từ tương ứng trước khi phát sinh giao dịch mới.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Thông tin chào bán, phạm vi bảo hành và việc dùng thông tin liên hệ.",
      "linked_action": "E1: dùng thông tin liên hệ của khách quen để gửi lời mời qua Zalo.",
      "why_now": "Cần rà lại việc dùng thông tin liên hệ để chào gói và mô tả rõ giới hạn bảo hành trước khi khách trả tiền; E2 đã có một lượt hủy sau khi nghe điều kiện bảo hành.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Đối chiếu người hủy với sổ giao dịch để biết có khoản nào đã hoàn hoặc còn phải xử lý.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Nếu chọn chạy E1, chốt lời chào gói và xác nhận đủ 3 chỗ trước khi mở cửa sổ 48 giờ.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Cuối cửa sổ, đối chiếu lời mời, khoản thực nhận và khoản hủy hoặc hoàn rồi so với ngưỡng đã định.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Giá trọn gói là bao nhiêu, gồm mấy lượt và khoản 100.000 VND được trừ hay hoàn trong trường hợp nào?",
    "Trong 6 tháng tới, mày có thể giữ chắc bao nhiêu chỗ mà không chen lịch sửa xe hiện tại?"
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T17:23:10Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795540990.363775,
        "api_call_count": 1,
        "call_started_epoch": 1795540943.412009,
        "call_finished_epoch": 1795540990.52001,
        "latency_seconds": 47.11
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
      "started_at": "2026-11-24T17:23:55Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795541035.1111639,
        "api_call_count": 1,
        "call_started_epoch": 1795540990.532216,
        "call_finished_epoch": 1795541035.3628259,
        "latency_seconds": 44.83
      },
      "prompt_sha256": "9c4d382c8be74adecda5df607549f499220292409f57e3df1ce09c68dcc2e420",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A3"
        ],
        "next_experiment_hypothesis": "[assumed/unverified] Ít nhất 3 trong 12 khách quen được mời qua Zalo sẽ thực trả 100.000 VND để giữ chỗ trong 48 giờ.",
        "legal_issues": 3
      }
    }
  ]
}
```
