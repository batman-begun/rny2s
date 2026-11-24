# Slice 1 loop — S1-02 (real_cost)

**Idea:** Paid motorbike maintenance pilot with real spend
**Budget:** 1500000 VND | **Spent:** 850000 VND | **Remaining:** 650000 VND

## Session 1 (intake)

- Model: `gpt-6.2-sol` / `openai-codex`
- Assumptions: A1, A2, A3, A4
- Proposed experiments: E1, E2, E3, E4
- Legal issues spotted: 7 (unverified)

## Founder lock

- Locked: **E3** — Một bài quảng cáo quanh xưởng có thể đưa tới ít nhất 3 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ.
- Window: 72h | Cost cap: 850000 VND
- Rationale: Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.

## Session 2 (new session, state only)

- Model: `gpt-6.2-sol` / `openai-codex`
- Recall: budget `1500000 VND`, assumptions `['A1', 'A2', 'A3', 'A4']`, locked `E3`
- Founder message: Hai người đã xuống tiền, nhưng E3 chưa chạm mốc ba và mất khoảng 10 giờ thay vì tối đa 5 giờ. Tao nghiêng về đổi kênh trước khi đốt nốt ngân sách: thử cùng mức giữ chỗ với khách quen, nói rõ bảo hành ngay từ đầu. Mày còn bao nhiêu giờ và bao nhiêu suất chắc chắn phục vụ được?
- Verdict: **REVISE**
- Next step: Dùng Zalo sẵn có để gửi cùng một lời chào cho tối đa 10 khách quen phù hợp mà xưởng có thể liên hệ. Giữ nguyên gói, tổng giá và mức giữ chỗ của E3; đưa điều kiện bảo hành và hoàn tiền ngay vào lời chào trước khi thu. Không chạy quảng cáo, không in ấn, không giảm giá. Ghi riêng số khách xác nhận đã nhận đủ thông tin, số khoản thực thu, khoản hủy hoặc hoàn và lý do nếu khách tự nguyện chia sẻ. Tối đa 5 giờ công và 2 suất đang giữ cùng lúc; không nhận quá năng lực đã xác nhận. (cap 0 VND)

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
  "created_at": "2026-11-24T16:31:53Z",
  "updated_at": "2026-11-24T16:32:50Z",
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
      "statement": "[declared] Xưởng có khách quen quanh khu và thợ dùng được Zalo.",
      "provenance": "declared",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A2",
      "statement": "[inferred/unverified] Một số khách quen sẽ trả 100.000 VND sau khi thấy giá đầy đủ và điều kiện giữ chỗ.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A3",
      "statement": "[inferred/unverified] Khách ghé xưởng sẵn sàng cân nhắc gói ngay sau một lượt sửa xe.",
      "provenance": "inferred",
      "status": "unverified",
      "evidence_ids": []
    },
    {
      "id": "A4",
      "statement": "[inferred/unverified] Khách mới ở gần xưởng có thể chuyển tiền sau khi xem bài quảng cáo và trao đổi qua Zalo.",
      "provenance": "inferred",
      "status": "supported",
      "evidence_ids": [
        "EV1"
      ],
      "status_history": [
        {
          "status": "supported",
          "evidence_id": "EV1",
          "why": "Hai khoản giữ chỗ được báo trong lượt thử quảng cáo dẫn về Zalo là tín hiệu ủng hộ khả năng có người thực trả. Đây là bằng chứng tự báo cáo cho khả năng phát sinh thanh toán, không phải xác nhận mốc 3 khoản hay khả năng lặp lại của kênh.",
          "at": "2026-11-24T16:32:50Z"
        }
      ]
    }
  ],
  "evidence": [
    {
      "id": "EV1",
      "source": "founder_report",
      "observed_at": "2026-11-27T19:00:00+07:00",
      "report_text": "Tao chạy đúng thử nghiệm E3 trong 72 giờ: Chạy một bài quảng cáo quanh xưởng dẫn về Zalo, không phát tờ rơi song song. Công khai tổng giá, quyền lợi và điều kiện giữ chỗ; ghi riêng khách mới ở gần đến từ bài quảng cáo. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; dừng quảng cáo khi đủ 3 suất, chạm trần chi hoặc hết giờ. Dành tối đa 5 giờ để chuẩn bị và trả lời.. Kết quả: 14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.",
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
      "date": "2026-11-24T16:31:53Z",
      "owner": "founder",
      "experiment_id": "E3",
      "decision": "Lock E3: Chạy một bài quảng cáo quanh xưởng dẫn về Zalo, không phát tờ rơi song song. Công khai tổng giá, quyền lợi và điều kiện giữ chỗ; ghi riêng khách mới ở gần đến từ bài quảng cáo. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; dừng quảng cáo khi đủ 3 suất, chạm trần chi hoặc hết giờ. Dành tối đa 5 giờ để chuẩn bị và trả lời.",
      "rationale": "Tao chọn phương án có chi tiền thật nhưng vẫn trong 1,5 triệu, vì cần biết khách có chịu đặt cọc trước hay chỉ thích miễn phí.",
      "status": "approved"
    },
    {
      "id": "D2",
      "type": "result_gate",
      "date": "2026-11-24T16:32:50Z",
      "owner": "rny2s+founder",
      "experiment_id": "E3",
      "decision": "REVISE",
      "rationale": "Chưa chi thêm cho quảng cáo. Chỉ mở thử nghiệm với khách quen nếu mày có thể dành tối đa 5 giờ trong cửa sổ thử, xác nhận được ít nhất 2 suất phục vụ và giải thích rõ tổng giá, bảo hành, cách tính tiền giữ chỗ vào giá gói và điều kiện hoàn tiền trước khi thu.",
      "evidence_ids": [
        "EV1"
      ],
      "status": "proposed"
    }
  ],
  "experiments": [
    {
      "id": "E1",
      "hypothesis": "Ít nhất 3 trong 12 khách quen quanh xưởng sẽ thực trả 100.000 VND giữ chỗ trong 48 giờ sau khi nhận cùng một lời chào có giá và điều kiện rõ ràng.",
      "action": "In một bản chào gói và phiếu xác nhận để dùng tại xưởng, rồi gửi ảnh bản chào qua Zalo cho 12 khách quen còn dùng xe và ở gần. Chỉ mở thu nếu đã làm rõ cách nhận, xác nhận và hoàn tiền; dừng nhận khi có 3 suất. Ghi số khách đã nhận lời chào và số khoản chuyển đủ từ khách khác nhau. Dành tối đa 3 giờ làm việc.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 50000,
        "currency": "VND"
      },
      "success_signal": "Nhận đủ 100.000 VND từ 3 khách khác nhau trong 48 giờ.",
      "failure_signal": "Đã gửi thành công cho đủ 12 khách mà chỉ nhận được 0–2 khoản đủ tiền; nếu chưa đủ lượt mời và chưa đạt 3 khoản thì chưa kết luận.",
      "linked_assumptions": [
        "A1",
        "A2"
      ],
      "tradeoffs": "Chỉ chi tiền in tài liệu thử, không in tờ rơi phát đại trà; kết quả chủ yếu phản ánh nhóm đã biết thợ.",
      "status": "proposed"
    },
    {
      "id": "E2",
      "hypothesis": "Ít nhất 2 trong 8 khách được mời sau lượt sửa sẽ thực trả 100.000 VND để giữ chỗ trong 72 giờ.",
      "action": "In một bảng chào và phiếu xác nhận. Sau khi giao xe, đưa cùng lời chào cho tối đa 8 khách quanh xưởng; nói rõ việc mua gói không ảnh hưởng đến dịch vụ vừa nhận. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; xác nhận từng khoản đã nhận và dừng ở 2 suất. Dành tối đa 3 giờ ngoài công sửa.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 100000,
        "currency": "VND"
      },
      "success_signal": "Nhận đủ 100.000 VND từ 2 khách khác nhau trong 72 giờ.",
      "failure_signal": "Đã mời đủ 8 khách mà chỉ có 0–1 khoản đủ tiền; nếu chưa đủ lượt mời và chưa đạt 2 khoản thì chưa kết luận.",
      "linked_assumptions": [
        "A3"
      ],
      "tradeoffs": "Đo được phản ứng tại quầy, nhưng ca vắng khách có thể khiến thử nghiệm thiếu mẫu.",
      "status": "proposed"
    },
    {
      "id": "E3",
      "hypothesis": "Một bài quảng cáo quanh xưởng có thể đưa tới ít nhất 3 khách mới thực trả 100.000 VND giữ chỗ trong 72 giờ.",
      "action": "Chạy một bài quảng cáo quanh xưởng dẫn về Zalo, không phát tờ rơi song song. Công khai tổng giá, quyền lợi và điều kiện giữ chỗ; ghi riêng khách mới ở gần đến từ bài quảng cáo. Chỉ thu nếu đã làm rõ điều kiện và có thể hoàn tiền; dừng quảng cáo khi đủ 3 suất, chạm trần chi hoặc hết giờ. Dành tối đa 5 giờ để chuẩn bị và trả lời.",
      "window_hours": 72,
      "cost_cap": {
        "amount": 850000,
        "currency": "VND"
      },
      "success_signal": "Nhận đủ 100.000 VND từ 3 khách mới khác nhau đến qua quảng cáo, trong 72 giờ và không vượt trần chi.",
      "failure_signal": "Có ít nhất 10 khách mới ở gần đã nhận đầy đủ lời chào mà chỉ có 0–2 khoản đủ tiền. Dưới 10 khách và chưa đạt 3 khoản thì chưa kết luận về nhu cầu; kênh chưa đưa đủ khách vào thử.",
      "linked_assumptions": [
        "A4"
      ],
      "tradeoffs": "850.000 VND là trần chi quảng cáo, không phải mức phải tiêu hết; một bài không phân biệt được lời chào yếu với quảng cáo phân phối kém.",
      "status": "completed",
      "locked_at": "2026-11-24T16:31:53Z",
      "completed_at": "2026-11-24T16:32:50Z",
      "outcome": {
        "evidence_id": "EV1",
        "verdict": "REVISE",
        "observed": "[declared] “14 người nhắn Zalo, 6 người hỏi giá, 2 người đặt cọc 100.000đ mỗi người (tổng 200.000đ), 1 người hủy sau khi nghe điều kiện bảo hành. Tao chi 850.000đ cho đúng các bước của thử nghiệm, còn 650.000đ trong ngân sách. Tao dùng khoảng 10 giờ.” Founder báo chạy trong “72 giờ”."
      }
    },
    {
      "hypothesis": "Trong 48 giờ, ít nhất 2 khách quen sẽ thực trả đủ 100.000 VND mỗi người sau khi nhận cùng một lời chào ghi rõ tổng giá, quyền lợi, bảo hành và điều kiện giữ chỗ.",
      "action": "Dùng Zalo sẵn có để gửi cùng một lời chào cho tối đa 10 khách quen phù hợp mà xưởng có thể liên hệ. Giữ nguyên gói, tổng giá và mức giữ chỗ của E3; đưa điều kiện bảo hành và hoàn tiền ngay vào lời chào trước khi thu. Không chạy quảng cáo, không in ấn, không giảm giá. Ghi riêng số khách xác nhận đã nhận đủ thông tin, số khoản thực thu, khoản hủy hoặc hoàn và lý do nếu khách tự nguyện chia sẻ. Tối đa 5 giờ công và 2 suất đang giữ cùng lúc; không nhận quá năng lực đã xác nhận.",
      "window_hours": 48,
      "cost_cap": {
        "amount": 0,
        "currency": "VND"
      },
      "success_signal": "Đến hết 48 giờ, có 2 khách quen khác nhau đã trả đủ 100.000 VND mỗi người và cả hai suất vẫn còn hiệu lực.",
      "failure_signal": "Nếu 10 khách quen xác nhận đã nhận đủ lời chào mà đến hết 48 giờ chỉ còn 0–1 suất đã trả đủ tiền và còn hiệu lực, thử nghiệm không đạt. Nếu chưa đủ 10 khách nhận đủ lời chào và chưa đạt mốc 2 suất, kết quả chưa đủ để kết luận về nhu cầu.",
      "linked_assumptions": [
        "A2"
      ],
      "why_this_now": "Mày báo 14 người nhắn, 6 người hỏi giá, 2 người trả tiền và 1 người hủy sau khi nghe điều kiện bảo hành. Với 850000 VND đã chi và khoảng 10 giờ đã dùng, thử cùng mức giữ chỗ với khách quen giúp kiểm tra A2 mà không tốn thêm tiền quảng cáo. Kết quả không đo được hiệu suất kênh quảng cáo hay tác động riêng của cách trình bày bảo hành.",
      "id": "E4",
      "status": "proposed",
      "proposed_at": "2026-11-24T16:32:50Z",
      "source_session": "S2"
    }
  ],
  "locked_experiment_id": "E3",
  "budget_ledger": [
    {
      "date": "2026-11-27T19:00:00+07:00",
      "amount": 850000.0,
      "currency": "VND",
      "purpose": "spend reported for E3",
      "experiment_id": "E3",
      "evidence_id": "EV1",
      "provenance": "declared"
    }
  ],
  "legal_exposures": [
    {
      "issue": "Khoản 100.000 VND giữ chỗ được xử lý thế nào khi khách đổi ý, xưởng không phục vụ được hoặc gói không mở.",
      "linked_action": "E1/E2/E3 — nhận tiền giữ chỗ.",
      "why_now": "Trước khi thu, cần làm rõ khoản này có trừ vào giá gói không, khi nào hoàn, hoàn bằng cách nào và ai xử lý.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Xác nhận thanh toán, chứng từ và cách ghi nhận khoản thu trước.",
      "linked_action": "E1/E2/E3 — nhận chuyển khoản hoặc tiền mặt.",
      "why_now": "Cần kiểm tra chứng từ và cách ghi nhận phù hợp với hình thức kinh doanh của xưởng trước khi nhận tiền.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Nội dung chào bán và thông tin khách hàng.",
      "linked_action": "E1/E2/E3 — gửi lời chào, in bảng hoặc chạy bài và ghi nhận khách giữ chỗ.",
      "why_now": "Tránh để khách hiểu nhầm 100.000 VND là giá cả gói; làm rõ hạng mục tính riêng và chỉ ghi thông tin cần để xác nhận hoặc hoàn tiền.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable"
    },
    {
      "issue": "Cách mô tả khoản giữ chỗ, việc trừ vào tổng giá và cách xử lý nếu khách đổi ý, xưởng không phục vụ được hoặc gói không mở.",
      "linked_action": "Gửi điều kiện giữ chỗ qua Zalo trước khi nhận tiền.",
      "why_now": "Thử nghiệm có thu tiền trước; hai bên cần hiểu cùng một cách về trường hợp giữ hoặc hoàn khoản tiền đó.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Phạm vi bảo hành, ngoại lệ và cách diễn đạt để khách không hiểu khác với khả năng phục vụ của xưởng.",
      "linked_action": "Đưa điều kiện bảo hành vào lời chào ban đầu.",
      "why_now": "Founder báo một khách hủy sau khi nghe điều kiện bảo hành, nhưng điều khoản vướng cụ thể là unknown.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Xác nhận thanh toán, chứng từ có thể cần và cách ghi nhận khoản thu hoặc hoàn.",
      "linked_action": "Nhận và đối soát khoản giữ chỗ.",
      "why_now": "Cần phân biệt tiền đã nhận, tiền đã hoàn và suất còn hiệu lực, tránh nhầm cho cả khách lẫn xưởng.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    },
    {
      "issue": "Việc dùng thông tin liên hệ của khách quen để chào gói và lưu dữ liệu giao dịch trên Zalo.",
      "linked_action": "Nhắn khách quen và ghi nhận phản hồi, thanh toán.",
      "why_now": "Đổi sang nhắn trực tiếp làm phát sinh câu hỏi về phạm vi liên hệ phù hợp và dữ liệu tối thiểu cần giữ.",
      "status": "issue_spotting_unverified",
      "basis": null,
      "freshness": "unavailable",
      "source_session": "S2"
    }
  ],
  "next_actions": [
    {
      "text": "Đối soát 2 khoản của E3: lượt hủy có thuộc nhóm đã trả không và khoản nào đã hoàn.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Chốt sức chứa, giờ rảnh và lời chào thống nhất trước khi nhắn khách quen.",
      "status": "proposed",
      "session_id": "S2"
    },
    {
      "text": "Cuối 48 giờ, đối chiếu số người xác nhận nhận đủ lời chào và số suất đã trả còn hiệu lực với tiêu chí của thử nghiệm.",
      "status": "proposed",
      "session_id": "S2"
    }
  ],
  "open_questions": [
    "Tổng giá gói, số lượt và quyền lợi cụ thể là gì? Khoản 100.000 VND được trừ vào giá gói và hoàn trong trường hợp nào?",
    "Trong 72 giờ tới mày còn trống bao nhiêu giờ, và sau đó xưởng có thể phục vụ chắc chắn bao nhiêu suất mà không chen lịch khách hiện tại?"
  ],
  "sessions": [
    {
      "id": "S1",
      "mode": "intake",
      "started_at": "2026-11-24T16:31:53Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537913.398261,
        "api_call_count": 1,
        "call_started_epoch": 1795537859.094465,
        "call_finished_epoch": 1795537913.545561,
        "latency_seconds": 54.45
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
      "started_at": "2026-11-24T16:32:50Z",
      "model": {
        "model": "gpt-6.2-sol",
        "provider": "openai-codex",
        "billing_mode": "subscription_included",
        "source": "~/.hermes/state.db",
        "verified": true,
        "last_seen_epoch": 1795537969.9128058,
        "api_call_count": 2,
        "call_started_epoch": 1795537913.558742,
        "call_finished_epoch": 1795537970.056795,
        "latency_seconds": 56.5
      },
      "prompt_sha256": "39d35944b2e2ae528153a7e8990db57c29a15237f5f2e0221a1b38e7397c7ef6",
      "parsed_summary": {
        "verdict": "REVISE",
        "assumption_updates": [
          "A4"
        ],
        "next_experiment_hypothesis": "Trong 48 giờ, ít nhất 2 khách quen sẽ thực trả đủ 100.000 VND mỗi người sau khi nhận cùng một lời chào ghi rõ tổng giá, quyền lợi, bảo hành và điều kiện giữ chỗ.",
        "legal_issues": 4
      }
    }
  ]
}
```
