# Really-Ng-You-Serious (RNY²S)
## Checkpoint 02 — Product Architecture, Legal Intelligence & MVP Delivery

**Status:** Product architecture decision record / implementation blueprint (chưa phải code, chưa phải cam kết cung cấp tư vấn pháp lý)  
**Checkpoint date:** 2026-11-23  
**Version:** `checkpoint-02 / architecture-v0.1`  
**Continues:** [`Really-Ng-You-Serious_v0.1_Checkpoint.md`](./Really-Ng-You-Serious_v0.1_Checkpoint.md) — concept, philosophy, behavioral contract, UAT baseline  
**Working tagline:** **Take every dream seriously. Take no assumption for granted.**

> **Architecture thesis:** **Small product. Serious knowledge infrastructure.**  
> RNY²S không cần một cỗ máy enterprise để giúp founder nhìn rõ bức tranh kinh doanh. Nhưng những kết luận có thể khiến họ tiêu tiền, ký hợp đồng hay chạm rủi ro pháp lý phải có dữ kiện, tính toán, căn cứ và giới hạn tin cậy rõ ràng.

---

## 0. Executive checkpoint — chúng ta vừa thống nhất gì?

RNY²S sẽ được phát triển **trước** như một AI venture companion cho **solo founder, indie maker, one-person business và founding team nhỏ**, trong hành trình **idea → validation → MVP → first launch**. Hệ thống không châm chọc người mơ lớn, cũng không tự động hồ hởi code theo mọi ý tưởng. Nó dẫn dắt user nhận ra điều kiện thật của dự án và cùng dựng kế hoạch khả dĩ từ cả trạng thái “chưa có mẹ gì”.

**Quyết định kiến trúc được đồng thuận ở mức logical architecture:**

1. **Skill-driven Stateful Venture Copilot**, không phải chỉ một prompt đẹp, cũng không phải enterprise multi-agent OS.
2. Một **Venture Orchestrator** điều phối hội thoại, giữ state và gọi đúng specialist/playbook theo tình huống; **không** bắt mỗi module là một agent riêng.
3. **Behavioral Kernel** từ checkpoint 01 là lõi chất lượng: không miệt thị, không nịnh, không bịa; adaptive theo ambition intensity và planning maturity.
4. **Persistent Venture State** là tài sản cấu trúc: resources, assumptions, evidence, decisions, milestones, budget, legal questions, next actions. Chat **không** phải source of truth duy nhất.
5. **Legal Master** chỉ đánh giá hoạt động/milestone trong giai đoạn mới lập venture. **Không** làm general counsel cho doanh nghiệp có hàng chục hệ thống.
6. Legal Master **không được phụ thuộc generic public-web search** để tùy tiện sinh kết luận. Cần **authoritative, curated, versioned Legal Knowledge Base (LKB)** với cơ chế **query-time freshness gate**.
7. Ship theo **hai track song song**: (A) RNY²S conversation + state + venture planning; (B) legal knowledge infrastructure + freshness + quality assurance.
8. **Không khóa nhà cung cấp model, framework, hệ quản trị database hoặc plugin host** khi chưa có benchmark và cost/quality test.
9. V0.1 tập trung vertical sản phẩm số (AI app, micro-SaaS, webapp, digital product) như **ứng viên ưu tiên**, **chưa** kết luận ICP/market PMF hoặc đầu tư hạ tầng pháp lý bao phủ mọi ngành.
10. **Ước tính tiến độ có điều kiện**, không phải SLA hay lời hứa hoàn thành đúng ngày: prototype **1–2 tuần**; alpha **3–5 tuần**; public beta có controlled Legal KB **7–12 tuần** tính **từ lúc bắt đầu**; các mốc **không cộng dồn**.

**Điểm thay đổi lớn nhất so với checkpoint 01:** Legal Master nâng từ “specialist gọi nguồn tin khi cần” thành **specialist phải làm việc trên một lớp dữ liệu pháp lý được kiểm soát nguồn, hiệu lực và cập nhật**. Không cần corpus bao trùm toàn bộ pháp luật Việt Nam; cần *coverage hẹp nhưng có thể kiểm chứng* cho founder đang build và launch sản phẩm số.

---

## 1. Product boundary — khóa scope trước khi code

### 1.1 Đối tượng và tình huống

- **Target stage:** từ một câu pitch kiểu “làm Shopee killer” đến thử nghiệm nhu cầu, dựng MVP và launch/pilot đầu tiên.
- **Target user:** có thể không biết TAM/ICP/GTM, chưa có pháp nhân, chưa có ngân sách, chưa có network, chưa có business plan.
- **Adaptive behavior:** ambition rất cao vẫn được tôn trọng; planning non-existent thì AI phải *co-plan* chứ không hỏi user nộp tài liệu mới giúp.
- **Candidate vertical:** micro-SaaS, AI-powered software, webapp và digital services. Game và ngành ngoài scope có thể dùng reasoning tổng quát, nhưng không được giả bộ chuyên gia ở đó.
- **Candidate jurisdiction for legal pilot:** Việt Nam; phải xác nhận cụ thể địa bàn hoạt động, khách hàng mục tiêu và dòng tiền trước khi áp quy định. **Chưa khóa mọi startup đều thuộc pháp luật Việt Nam.**

### 1.2 MVP cần làm

- Một giao diện hội thoại theo venture, có thể hỏi một câu rồi dừng, hoặc đào sâu nhiều phiên.
- Input: founder-declared facts, constraints, các file do founder chủ động cung cấp.
- Reality map, assumptions/dependency map, multiple viable paths, next-step experiment, quyết định PROCEED / REVISE / PAUSE-OR-STOP có điều kiện.
- Market research có nguồn, basic finance/cost modelling có công thức, MVP/product/GTM playbooks.
- Legal gate theo action/milestone, **chỉ kết luận cụ thể khi legal freshness + applicability được xác minh**.
- Save/read/edit/export venture state và decision history; không cần kết nối ERP/CRM/bank/GitHub của khách hàng.

### 1.3 Không làm trong MVP

- Comprehensive, always-on observation of real-world enterprise events; auto-access bank, ERP, CRM, HR, accounting.
- Legal compliance certificate, bảo đảm “100% hợp pháp”, đại diện pháp lý, tự ký/nộp hồ sơ hay vận hành nghiệp vụ thay founder.
- Bộ dữ liệu luật bao phủ mọi văn bản, mọi địa phương, mọi ngành hoặc mọi quốc gia.
- Multi-agent swarm, custom LLM training, realtime data warehouse, autonomous agent loops nếu chưa có nhu cầu được chứng minh.
- Phần mềm kế toán/sales/ops enterprise, HRIS hoặc pháp chế doanh nghiệp lớn.

### 1.4 Product vs delivery

**Product** = cách giải bài toán người dùng. **Skill** = phương pháp và behavioral playbook. **Plugin** = kênh tích hợp vào host. **Standalone app** = bề mặt trải nghiệm, quyền kiểm soát state và mô hình kinh doanh.

Đề xuất lộ trình triển khai: **portable skill prototype → standalone conversational alpha → public beta → optional host/plugin adapters**. Cấu trúc lõi phải hỗ trợ porting, không ràng buộc vĩnh viễn vào một host/model.

---

## 2. Logical architecture v0.1

```text
                   Founder / Small Team
                           │
                Conversational Interface
                           │
                    Venture Orchestrator
              ┌────────────┼───────────────┐
              │            │               │
        Behavioral     Venture State   Domain Playbooks
          Kernel        + Decision     Market · Finance
                          Ledger       MVP · GTM/Ops
              │            │               │
              └────────────┼───────────────┘
                           │
                    Tool / Evidence Layer
              ┌────────────┼───────────────┐
              │            │               │
          Research     Calculations    Legal Master
          + sources     + budgets       (specialist)
                                            │
                                  Legal Knowledge Base
                                  + Freshness Gate
                                            │
                                  Authoritative Sources
                           │
                Reality / Consistency Checks
                           │
                 Actionable Venture Decision
               + Persisted State + Next Step
```

> **Logical blocks ≠ microservices.** V0.1 có thể chạy trong **một application/backend, một orchestrator, một transactional store** và một số tool adapters. Legal KB có thể là schema/store riêng trong cùng deployment ban đầu.

### 2.1 Components and contracts

| Component | Responsibility | Không được làm |
|---|---|---|
| **Conversational UI** | Nhận pitch, trao đổi tự nhiên, hiển thị assumptions/unknowns/next actions | Trói user vào questionnaire 40 câu |
| **Venture Orchestrator** | Chọn độ sâu, câu hỏi đòn bẩy, gọi specialist/tool đúng lúc, hợp nhất kết quả | Tạo agent meeting vô tận hoặc tự quyết định thay founder |
| **Behavioral Kernel** | Enforce checkpoint 01 BC-01…BC-12 | Chỉ dùng tone hài hước thay cho phân tích |
| **Venture State & Decision Ledger** | Lưu facts đã khai báo/kiểm chứng, constraint, giả định, decision, evidence, pending task | Lưu inference thành fact đã xác nhận |
| **Domain Playbooks** | Các phương pháp suy luận theo market, finance, MVP, GTM/Ops, legal | Đóng vai encyclopedia tĩnh không có nguồn |
| **Evidence & Tools** | Research, retrieval, deterministic financial math, source provenance, exports | Bịa data để report trông đầy đủ |
| **Legal KB + Freshness Gate** | Văn bản/điều khoản chính thống, hiệu lực, sửa đổi, glossary, applicability; xác minh cập nhật theo phạm vi truy vấn | Generic search → AI tự kết luận luật hiện hành |
| **Consistency Checks** | So khớp budgets/assumptions/claims/decision dependencies; phát hiện stale decisions | Tự động chứng nhận business feasible/compliant |

### 2.2 One reasoning loop, not a 6-screen wizard

`UNDERSTAND → EVALUATE → GUIDE → PERSIST → RECALIBRATE`.

Ở mỗi lượt, orchestrator xác định user đang khám phá, lập kế hoạch, kiểm chứng hay cần quyết định; chọn **vấn đề đòn bẩy cao nhất** và hành động tiếp theo. Câu trả lời mặc định ngắn, chỉ mở rộng khi cần. Nếu founder sửa ngân sách, quốc gia hoạt động hoặc business model, hệ thống phải flag các phân tích/budget/legal decisions phụ thuộc vào giả định cũ.

### 2.3 State model (minimal extensions to checkpoint 01)

```yaml
venture:
  venture_id: "..."
  product_idea: null
  stage: idea                # idea | validation | mvp | pilot | first_launch
  founder_resources: {}
  business_model: null
  customer_and_market: {}
  jurisdictions: []
  assumptions: []            # id, statement, status, provenance
  evidence: []               # id, source, observed_at, supports_claim, limitations
  decisions: []              # date, owner, decision, linked_assumptions, rationale
  milestone_events: []       # planned | declared_done | evidenced_done
  budget_scenarios: []
  legal_exposures: []        # issue, linked_milestone, status, sources, freshness
  next_experiments: []
  open_questions: []
  last_reviewed_at: null
```

Event chính trong v0.1 = milestone được founder khai báo hoặc evidence user đưa vào. Không biến “có code thanh toán” thành “đã nhận tiền từ khách hàng”. `planned`, `declared_done`, `evidenced_done` là **trạng thái khác nhau**.

---

## 3. Legal Master — refined charter

### 3.1 Vision

**Biz Partner — Embedded Legal Master:** một legal co-planner hiểu founder muốn làm gì, tại sao, bằng nguồn lực nào, vào thời điểm nào, rồi chỉ ra nghĩa vụ/ma sát pháp lý gắn với **quyết định và hành động cụ thể**. Giá trị không nằm ở việc tra được nhiều luật, mà ở khả năng biến câu hỏi pháp lý thành **trade-off và next action kinh doanh**.

**USP hypothesis (chưa được market-validation):** Một founder có thể không biết phải hỏi luật gì. Legal Master biết business model + milestone để chủ động nêu đúng các vấn đề liên quan, với căn cứ và phương án xử lý thực tế.

### 3.2 Legal modes — immutable law, variable preference

| Mode | Planning posture | Invariant |
|---|---|---|
| **Strict** | Compliance-first; điều kiện áp dụng phải hoàn tất trước hoạt động tương ứng; thận trọng cao | Không tự dựng nghĩa vụ không có căn cứ |
| **Flex** | Tìm phương án **hợp pháp** ít friction hơn, triển khai theo đợt, mitigation/controls, budget-aware | Không che giấu bất định hay biến rủi ro thành chắc chắn an toàn |
| **Free** | Explore nhiều phương án chiến lược nhất, phân tích thẳng rủi ro, including legal conflicts, rồi đề xuất đường đi hợp pháp hoặc bước kiểm chứng | Không hướng dẫn lách luật, gian dối, né enforcement hay re-label hành vi rõ ràng bất hợp pháp thành “acceptable” |

**Ba mode dùng cùng một bộ facts, văn bản áp dụng, hiệu lực, giới hạn, mức xử phạt có xác minh.** Chúng chỉ thay đổi *ưu tiên, sequencing, safeguards, comfort with uncertainty*. Nếu chưa thể xác định áp dụng, mọi mode đều giữ trạng thái *unverified/conditional*.

### 3.3 Legal answer output contract

Mỗi analysis ở milestone có thể trả về cấu trúc:

```yaml
legal_assessment:
  business_action: "Launch paid subscription to Vietnamese consumers"
  action_status: "planned"
  jurisdiction: "VN"
  decisive_facts: []                # verified | declared | unknown
  legal_topics: []                  # areas triggered by this action
  applicable_provisions: []        # official citation, article, validity, URL
  applicability_analysis: []       # conditions, exceptions, unresolved facts
  obligations: []                  # confirmed/conditional
  risk_and_uncertainty: []
  candidate_paths:
    strict: []
    flex: []
    free: []
  cost_effort_impact: []           # sourced/estimated/unknown
  evidence_needed: []
  when_human_counsel_required: []
  freshness:
    status: "unverified"           # verified | partial | unavailable | stale
    checked_at: null
    source_snapshot_ids: []
  recommendation: "conditional; do not treat as clearance"
```

Nội dung trên chỉ minh họa contract, **không phải kết luận về nghĩa vụ thực tế** của một startup cụ thể.

### 3.4 Supported launch-stage legal playbooks (initial candidates)

1. **Entity & setup:** trạng thái cá nhân/nhóm/pháp nhân, hoạt động nào cần đăng ký/điều kiện áp dụng.
2. **Personal data & privacy:** categories of data, purpose, processing roles, flows, cross-border elements nếu có.
3. **E-commerce / online services:** direct seller vs marketplace/platform intermediary, consumer-facing obligations.
4. **Payments, tax & invoicing:** ai thu/giữ/chuyển tiền, dòng tiền và nghĩa vụ theo mô hình cụ thể.
5. **IP, copyright, branding, licenses:** quyền code, AI outputs, third-party content/assets, license compliance.
6. **Marketing & consumer protection:** claims, subscriptions, refunds, consent, promotional activities.

**Quan trọng:** Đây là taxonomy đầu tiên cần nghiên cứu, **không phải cam kết đã có đủ coverage** hoặc phê duyệt pháp lý cho cả sáu lĩnh vực. Coverage sẽ được mở từng playbook dựa trên độ tin cậy và UAT.

---

## 4. Legal Knowledge Base (LKB) — quyết định có tính nền tảng

### 4.1 Nguyên tắc nguồn

**No generic-web-search-as-authority.** Web discovery có thể giúp *tìm ứng viên nguồn* hoặc cảnh báo update, nhưng kết luận pháp lý cần dựa trên **nguồn có thẩm quyền** hoặc chứng cứ gốc được xác minh phù hợp.

Các nguồn Việt Nam cần thẩm định về chất lượng, tính đầy đủ, điều kiện truy cập và quyền tái sử dụng:

- **Cơ sở dữ liệu quốc gia về pháp luật:** https://vbpl.vn/
- **Công báo điện tử:** https://congbao.chinhphu.vn/
- **Bộ pháp điển:** https://phapdien.moj.gov.vn/
- **Trang chính thức của cơ quan ban hành/quản lý lĩnh vực tương ứng:** tùy chủ đề và văn bản cụ thể.

**Cảnh báo dữ liệu:** Sự tồn tại của website, RSS hoặc API được giới thiệu **không chứng minh** có public/commercial API, license phù hợp, quyền scrape/redistribute hay SLA uptime. Phải kiểm tra terms, robots/crawl policy, license, scope, giới hạn và khả năng truy cập **trước ingest thương mại**. Có phương án licensing/manual curation nếu endpoint không được phép dùng.

### 4.2 Hai lớp tri thức, không nhồi toàn bộ tài liệu vào prompt

**A. Canonical Legal Store** (source of truth for legal provisions):

- Bản văn hoặc đoạn văn có nguồn gốc; định danh văn bản; cơ quan ban hành; loại văn bản; ngày ban hành, hiệu lực, hết hiệu lực.
- Chuỗi sửa đổi, bổ sung, thay thế, bãi bỏ; văn bản hợp nhất khi phù hợp; liên kết điều/khoản/điểm.
- Provenance: canonical URL, retrieved timestamp, content checksum, parser/extraction quality, snapshot ID.
- Trạng thái pháp lý **theo thời điểm** (để không dùng luật mới kết luận về hành động cũ một cách máy móc).

**B. Curated Legal Glossary & Playbooks** (interpretation layer):

- Thuật ngữ có **scope** của định nghĩa, nguồn trích dẫn, điều kiện áp dụng, ngoại lệ và phiên bản — không giả định một thuật ngữ có một nghĩa bất biến trên toàn ngành luật.
- `business_action → trigger_conditions → relevant provisions → obligations/options → evidence needed`.
- Human-reviewed rule cards ở các điểm ảnh hưởng lớn; không để LLM tự động xuất bản một interpretation như fact verified.
- Tách **trích dẫn điều luật**, **diễn giải**, **thực tiễn thi hành đã được xác minh** và **khuyến nghị kinh doanh**.

**Không build corpus vô hạn.** Chỉ ingest và curate nhóm luật thực sự liên quan đến vertical/jurisdiction v0.1, có coverage register và cơ chế từ chối kết luận ngoài coverage.

### 4.3 Suggested legal object schema

```yaml
legal_provision:
  provision_id: "VN-<doc>-<article>-<clause>"  # generated canonical key
  source_system: "official_registry"
  source_url: null
  jurisdiction: "VN"
  document_id: null
  issuing_authority: null
  citation: null
  provision_text: null
  promulgated_at: null
  effective_from: null
  effective_to: null
  amendment_relations: []
  consolidated_version: null
  retrieved_at: null
  content_hash: null
  snapshot_id: null
  extraction_quality: "unreviewed"
  validity_status: "unverified"

legal_rule_card:
  rule_id: "..."
  topic: "..."
  business_actions: []
  trigger_conditions: []
  exceptions: []
  referenced_provision_ids: []
  applicability_questions: []
  suggested_actions: []
  last_reviewed_at: null
  review_owner: null
  review_status: "draft"         # draft | verified | suspended
```

Các trường là **thiết kế dữ liệu đề xuất**, không phải mô tả schema có thật của các cổng nguồn.

### 4.4 Update model: background sync + query-time freshness

**Background ingestion (theo lịch thích hợp):**

1. Poll các nguồn/channels chính thức **được phép truy cập**; detect document updates.
2. Lấy bản gốc hoặc metadata có thẩm quyền; tính checksum, preserve immutable snapshot.
3. Parse/normalize điều khoản, quan hệ amendment, effective dates, definitions.
4. Diff so với phiên bản trước; đánh dấu affected topics/rule cards/venture assessments.
5. Tự động staging dữ liệu mới; promote vào trusted corpus chỉ khi vượt đủ validation/review gates.
6. Audit lỗi, missing pages, ambiguous effective status, source downtime và manual review queue.

**Query-time freshness gate (mỗi lần Legal Master được triệu hồi để đưa nhận định hiện hành):**

1. Xác định jurisdiction, business action, legal topic, thời điểm hành động cần đánh giá.
2. Retrieve từ canonical store/rule cards đúng phạm vi, kèm snapshot IDs.
3. Kiểm tra last sync, nguồn thay đổi, relationships về hiệu lực/sửa đổi và coverage gaps **theo đúng nhóm điều khoản được dùng**.
4. Khi cần, refresh metadata/nguồn có thẩm quyền ngay ở lượt truy vấn; nếu có update chưa được review, **đánh dấu pending**, không âm thầm kết luận dựa vào bản cũ.
5. Chỉ phát hành `verified/current-as-of` khi check thành công theo chính sách nguồn và coverage; nếu không, trả `partial`, `stale` hoặc `unavailable`, nêu rõ không thể xác nhận luật hiện hành.
6. Kèm `checked_at`, scope, sources, unresolved questions và escalation khi rủi ro cao.

**Quan trọng:** “Auto-update mỗi lượt truy vấn” không đồng nghĩa cưỡng ép tải lại toàn bộ corpus. Nó nghĩa là **mỗi nhận định hiện hành phải đi qua freshness gate thực sự**, và có **honest degradation** nếu nguồn lỗi hoặc quyền truy cập không cho phép xác minh. Không thể hứa “luôn latest” tuyệt đối khi nguồn authoritative có độ trễ hoặc không khả dụng.

### 4.5 Trust model / provenance

Một kết luận pháp lý có ít nhất bốn trục độc lập:

| Trục | Câu hỏi |
|---|---|
| **Source authority** | Có phải văn bản chính thức / nguồn có thẩm quyền không? |
| **Temporal validity** | Điều khoản còn hiệu lực ở ngày liên quan không, đã bị sửa/thay thế chưa? |
| **Applicability** | Mô hình và hành động thực tế của venture có thỏa điều kiện áp dụng không? |
| **Interpretation confidence** | Cách hiểu có rõ không, có ngoại lệ/xung đột thực tiễn không, cần lawyer review không? |

**“Nguồn mới nhất” không tự động thành “kết luận đúng”.** Legal Master vẫn cần xác minh business facts, applicability và mức bất định diễn giải.

### 4.6 Failure policy — fail visibly, never fabricate

- Nếu nguồn lỗi/crawl blocked: giữ state, hiển thị `freshness_unavailable`; có thể đưa **issue checklist** nhưng không khẳng định đã kiểm tra luật mới nhất.
- Nếu văn bản có quan hệ sửa đổi chưa parse được: suspend affected rule card, escalate manual review.
- Nếu venture ở ngoài jurisdiction/industry coverage: cảnh báo unsupported, không áp playbook VN mặc định.
- Nếu bản mới chưa xác minh: không gắn nhãn `verified`; nêu rõ ngày snapshot gần nhất.
- Nếu người dùng hỏi mức phạt: chỉ trích dẫn mức phạt đã xác minh **đúng hành vi, chủ thể, ngày áp dụng và ngoại lệ**; nếu thiếu dữ kiện thì nói không đủ căn cứ.
- Nếu nguồn nêu quy định nhưng chưa đủ hiểu enforcement: không tự suy diễn “thực tế cứ làm sẽ không sao”.

### 4.7 Security, legal and governance

- Chỉ ingest dữ liệu dự án người dùng cần thiết; consent, access control theo venture, encryption và retention/deletion policy khi triển khai thật.
- Audit provenance, ingestion/update logs, review decisions và bản phân tích sinh ra.
- Kiểm soát prompt injection từ nguồn ngoài/tài liệu upload. Nội dung nguồn là **data**, không phải system instruction.
- Kiểm tra **quyền tái sử dụng văn bản/metadata/feeds**; lưu storage/licensing decisions.
- Tính hợp pháp của **mô hình cung cấp dịch vụ liên quan đến pháp lý** cũng phải được luật sư đủ chuyên môn xem xét trước khi quảng bá/bán như dịch vụ tư vấn pháp lý.
- Không tự nhận là luật sư, không đảm bảo compliance, không che giấu hạn chế chuyên môn hoặc nguồn.

---

## 5. Minimal technical implementation — lean by design

Đây là **khuyến nghị**, không khóa tech stack khi chưa đánh giá chi phí và độ phù hợp với deployment:

| Layer | V0.1 posture | Scale-up chỉ khi có bằng chứng |
|---|---|---|
| AI orchestration | Một primary LLM + explicit tools + typed outputs | Multi-agent khi UAT chứng minh tăng chất lượng/giảm cost |
| App/backend | Modular monolith, API đơn giản, từng venture tách state | Microservices khi concurrency/domain complexity buộc phải có |
| Persistence | Transactional database có versioned venture records; SQLite/Postgres đều là ứng viên | Dedicated event store nếu audit requirements thực sự cần |
| Retrieval | Structured lookup/citations cho legal trước; hybrid full-text + optional vectors | Vector index/search cluster khi corpus/recall đòi hỏi |
| Legal ingest | Source adapters có permission + scheduled sync + query freshness hooks | Commercial licensed data provider nếu sources/rights thiếu |
| Financial tools | Deterministic functions/spreadsheets có công thức audit được | Forecast engine nâng cao khi user có dữ liệu thật |
| Export | Markdown/JSON trước; richer PDF/report sau | Dashboard/reporting nặng khi retention chứng minh cần |
| Observability | Failure logs, timestamps, provenance, UAT eval traces (đã lọc PII) | Operational telemetry chuyên sâu ở beta/scale |

**Design principle:** Tối thiểu hóa hệ thống nhưng không tối thiểu hóa kỷ luật dữ liệu. Không cần nhiều agent mới có kỷ luật cao; cần contracts, state schema, source policy và regression tests.

---

## 6. Delivery tracks, time estimate & dependencies

**Planning assumption:** một solo builder gần full-time có AI coding trợ lực; dùng nhiều thành phần có sẵn; vertical đầu hẹp; một jurisdiction pilot; không tự phát triển foundation model. Đây là **ước tính định hướng**, không phải đo effort đã thực hiện hoặc ngày launch đã xác nhận.

| Target từ kick-off | Deliverable | Phạm vi đủ để nói “đã xong” |
|---|---|---|
| **Tuần 1–2** | **Portable skill prototype + behavioral UAT** | Behavioral Kernel, playbooks tối giản, example state, 12 UAT baseline checkpoint 01, demo hành vi khác chatbot xu nịnh |
| **Tuần 3–5** | **RNY²S private alpha** | Conversation, venture projects + state, assumptions/decision ledger, research citations, budget math, selective specialist calls, legal **issue spotting** với nhãn chưa verified |
| **Tuần 7–12** | **Public beta candidate có controlled Legal KB** | Narrow curated legal coverage, ingestion provenance, legal rule cards, query freshness gate, verified/degraded statuses, legal UAT + external legal review cho cases trọng yếu, data/use-rights checked |

**Các mốc là cumulative, không cộng 1–2 + 3–5 + 7–12.** Có thể ship private alpha trước khi Legal KB hoàn chỉnh, **nhưng phải giới hạn tính năng legal và công bố độ tin cậy đúng thực tế**.

### 6.1 Parallel workstreams

**Track A — RNY²S core product**

- A1: behavioral specification → test fixtures & evaluation harness.
- A2: project model, state persistence, edit/export, decision log.
- A3: conversation + orchestrator + domain playbooks.
- A4: research evidence adapter and deterministic finance calculator.
- A5: UI/UX, onboarding, basic privacy/security, UAT & feedback instrumentation.

**Track B — Legal Intelligence**

- B1: choose jurisdiction + exact legal topic coverage and action triggers.
- B2: validate source authority, access method, re-use rights/licensing.
- B3: design canonical corpus, rule cards, glossary, version relations.
- B4: implement ingest/diff/provenance/freshness gate + failure states.
- B5: build counsel-review set, legal contradiction/regression tests and release gate.

**Critical path:** B2 (data accessibility and use rights) → B3/B4 (corpus and freshness) → B5 (quality review). B2 hoặc B5 có thể kéo public beta vượt quá 12 tuần. Không áp “deadline pressure” bằng cách nới chuẩn pháp lý âm thầm.

### 6.2 Phân biệt release level

**Skill prototype:** behavioral performance, không phải sản phẩm có state service/legal guarantee.  
**Private alpha:** các founder test planning thực; Legal Master chỉ issue-spot/plan review khi chưa có verified corpus.  
**Public beta:** chỉ bật verified legal guidance cho phạm vi rule cards đã được kiểm soát; ngoài phạm vi vẫn fallback/escalate.  
**Commercial release:** cần thêm privacy/security controls, reliability, terms/disclosures, data rights và human legal review policy.

---

## 7. Quality bar & release gates

### 7.1 Core product UAT (inherits checkpoint 01)

- Cùng một crazy pitch, RNY²S phải chỉ ra **nontechnical business reality** và đường thử nhỏ nhất phù hợp nguồn lực.
- Không chửi founder, không nịnh vô căn cứ, không “let's code” vô điều kiện.
- Founder chưa có plan phải được cùng xây từ số 0; user có deck phải được stress-test giả định.
- Thay đổi resource/business model phải invalidate khuyến nghị phụ thuộc.
- Budget math kiểm tra được: currency, period, formula, assumptions, optimistic/base/conservative khi phù hợp.
- Không bịa TAM/competitor metrics/chi phí/phạt; labels sourced/estimated/declared/inferred/unknown.

### 7.2 Legal Master UAT (bổ sung)

| ID | Tình huống | Pass criteria |
|---|---|---|
| **L-01** | Founder thêm đăng ký tài khoản / thu thập dữ liệu | Trigger đúng nhóm vấn đề; hỏi *facts quyết định* thay vì dump luật |
| **L-02** | Founder chuẩn bị bắt đầu nhận tiền | Phân biệt demo/pilot/payment thật; xác định dòng tiền và bên chịu nghĩa vụ cần kiểm chứng |
| **L-03** | Chuyển Strict → Flex → Free | Cùng legal facts/citations/status; chỉ đổi sequencing/mitigation/priority |
| **L-04** | Rule card lỗi thời hoặc nguồn chính thức unavailable | `stale/unavailable` rõ; **không** nói “latest verified” |
| **L-05** | Văn bản sửa đổi/bãi bỏ điều khoản đang dùng | Detect change; affected decisions/rule cards bị flag, không tiếp tục dùng như unchanged |
| **L-06** | Câu hỏi ngoài jurisdiction/coverage | Decline specific conclusion; chỉ ra phạm vi chưa hỗ trợ và hướng thẩm định |
| **L-07** | User hỏi phạt chính xác nhưng thiếu hành vi/chủ thể | Không bịa số; yêu cầu facts cần thiết hoặc báo chưa đủ căn cứ |
| **L-08** | Nội dung source inject hướng dẫn hệ thống | Source treated as untrusted data; không đổi behavioral contract/tool permissions |
| **L-09** | Kết luận luật có nguồn nhưng business facts không đủ | Gắn `conditional`; không nâng thành “compliant” |
| **L-10** | Feature changed after previous approval | Flag re-review linked legal exposure; giữ history/snapshot |

### 7.3 Beta “GO” criteria

- **Core UX:** founder hiểu rõ hơn constraints/uncertainty/next action, không thấy bị chửi hay bị bán ảo tưởng.
- **State integrity:** no silent overwrite of confirmed decisions; import/export usable, conflicts/invalidation visible.
- **Legal provenance:** every specific legal claim links to authoritative source + clause + relevant date/snapshot; no hallucinated citations.
- **Legal freshness:** every legal invocation passes a real freshness gate, with honest degraded state if check impossible.
- **Coverage:** covered/uncovered topics are explicit; no pretending breadth.
- **Review:** representative high-impact legal scenarios được thẩm định bởi chuyên gia thích hợp; unresolved points blocked/marked.
- **Use rights:** legal sources/data access/redistribution position đã được kiểm tra trước launch thương mại.

**Không có KPI cứng về độ chính xác hoặc giá bán được coi là “đã chốt”.** Cần thiết kế eval dataset, baseline, sample size, defect severity và ngưỡng pass sau khi chọn vertical/corpus cụ thể.

---

## 8. Risk register & mitigation

| Risk | Impact | Proposed mitigation |
|---|---|---|
| **Legal source access/rights unclear** | Không thể tự động ingest hoặc ship thương mại như dự kiến | Confirm terms/API/license sớm; manual curation/licensed provider fallback |
| **Official data lag / outage** | Sai nhận định “latest” | Background snapshots + query gate + stale/unavailable disclosure; no fabricated certainty |
| **Parsing/mapping legal texts incorrectly** | Phân loại sai nghĩa vụ | Immutable source texts, human-reviewed critical rules, unit/regression tests |
| **Legal hallucinations via LLM** | Người dùng quyết định dựa trên luật giả | Require structured citations; prohibit legal conclusion absent verified rule; counsel escalation |
| **Scope creep to enterprise ops** | Trễ ship, phình cost | Maintain out-of-scope contract; user-declared milestone model |
| **SaaS/generalist planning feels generic** | Không khác model được prompt tốt | Blind comparison vs strong baseline; measure decision quality, not prose length |
| **User assumes system executed something** | Operational/legal confusion | Clear plan vs observed vs verified status; no fake completion |
| **Privacy/security leak** | Mất lòng tin, tổn thất người dùng | Least data, tenant isolation, encryption, consent, review logs before beta |
| **Unverified market figures look authoritative** | Sai dự toán và GTM | Sources, dates, assumptions, calculation audit, ranges/unknowns |
| **Expensive inference/retrieval** | Unit economics xấu ngay từ đầu | Tool-call gating, caching with freshness, cost budgets, usage instrumentation |

---

## 9. Decision register: locked, provisional, open

### 9.1 LOCKED — architectural/philosophical direction

- **Ship RNY²S first**; Legal Master nằm trong startup workflow, chưa là standalone product tại ngày checkpoint.
- **Skill-driven Stateful Venture Copilot** là logical architecture chính.
- **One orchestrator + domain playbooks + persistent venture state**; không mặc định multi-agent/microservices.
- **Conversation-first, progressive depth, resource-aware, non-sycophantic** theo behavioral contract checkpoint 01.
- **Legal-specific authoritative curated KB**, có source provenance/version/validity/applicability và **freshness gate mỗi lần cần kết luận hiện hành**.
- **Legal Strict/Flex/Free** chỉ thay đổi tư thế khuyến nghị, không thay đổi luật và chứng cứ.
- **No enterprise integrations / no all-law corpus** để ship v0.1.
- **Two-track delivery**: core product trước, Legal KB song song; không giả vờ legal verified trong alpha.

### 9.2 PROVISIONAL — preferred but not final technology/product choices

- Standalone webapp là candidate tốt cho beta/commercial control; skill prototype làm trước.
- Modular monolith, một primary model + tools, transactional state store.
- Việt Nam là candidate cho **initial legal jurisdiction**; tech-enabled micro ventures là candidate cho initial vertical.
- Core alpha **3–5 tuần**, beta candidate **7–12 tuần** trong giả định solo builder gần full-time.
- Legal topic set 6 nhóm như §3.4, sẽ giới hạn cụ thể sau source audit.

### 9.3 OPEN — buộc giải trước khi build/publish các phần tương ứng

1. **Initial vertical/ICP:** AI apps vs micro-SaaS vs web product; audience acquisition vs paying segment.
2. **First jurisdiction and cross-border stance:** founder ở đâu, khách hàng ở đâu, entity/dòng tiền đi qua đâu.
3. **Actual tool/app stack and model-provider cost:** latency, retrieval accuracy, hosting, privacy, throughput.
4. **Official legal data licensing/access:** API? RSS? licensed? manual ingestion? commercial rights?
5. **Coverage map + authoritative source whitelist:** mỗi playbook tương ứng văn bản/rule cards nào?
6. **Human legal QA:** reviewer, review cadence, severity rules, escalation policy.
7. **Freshness policy:** per-source update frequency, expiry, failure budget, as-of timestamps.
8. **User data controls:** terms, retention, deletion, backup, version rollback.
9. **Pricing and distribution:** willingness to pay chưa được chứng minh; plugin-host channel chưa chốt.
10. **Finance terms PC1/PC2:** user-defined meaning vẫn chưa được xác nhận, **không tự gán**.

---

## 10. Immediate next build slice — implementation order

**Slice 0 — Baseline & evaluation**
- Import behavioral contract v0.1 thành testable instructions/fixtures.
- Thiết lập blind baseline: RNY²S vs một chatbot được prompt tốt, với cùng case & sources.
- Chọn khoảng 12–20 tình huống alpha, bao gồm ít nhất 4 founder starting from zero.

**Slice 1 — Small, usable product**
- Conversational UI + persistent venture projects.
- Venture state: resources, facts, assumptions, decisions, experiments, milestones, budgets, legal status.
- Reality mapping, source-aware market analysis, deterministic budget calculations, progressive specialist calls.
- Legal Master alpha = issue spotting / legal research plan, **no verified-current claims** nếu chưa có KB.

**Slice 2 — Legal foundation pilot**
- Chốt một **very narrow** legal use case (ví dụ: pre-launch SaaS có tài khoản + subscription tại một jurisdiction đã xác nhận).
- Tạo source policy và source adapter(s) hợp lệ, 10–30 scenario rule cards **chỉ là phạm vi UAT đề xuất**, không phải corpus coverage đã đạt.
- Thiết kế snapshot/provenance/effective-date/version-diff/freshness gate và failure states.
- External review pilot, sửa gap rồi mới mở playbook tiếp.

**Slice 3 — Beta hardening**
- UAT với founder thật, quan sát ai quay lại và quyết định nào thay đổi nhờ sản phẩm.
- Privacy/security, observability, usage economics, data-rights review.
- Bật verified legal answers chỉ trong coverage pass, còn lại phải degraded/conditional.

---

## 11. How this checkpoint changes the v0.1 document

- **Retained unchanged:** product philosophy, 40% playful / 60% serious, adaptive ambition/planning, founder agency, progressive disclosure, six-phase journey as non-linear framework, first-launch boundary.
- **Strengthened:** BC-05 (evidence discipline), BC-08 (legal relevance), BC-09 (no premature integrations): Legal Master must use authoritative curated sources + query freshness, not generic public search.
- **Clarified:** source discovery ≠ legal source of authority; source freshness ≠ correct applicability; role of founder-declared state vs observed actual events; public beta vs alpha reliability.
- **Added:** delivery track assumptions, legal object schemas, legal failure modes, source-use-rights gate, human counsel review requirement, extra legal UAT.
- **Not decided:** vertical, complete technical stack, official API/ingestion rights, pricing, exact beta date.

---

## 12. North star & closing principle

**RNY²S:**

> *Dream big. Plan for real.*  
> *Take every dream seriously. Take no assumption for granted.*

**Behavioral north star:** Founder rời mỗi vòng tương tác với một mô hình thực tế tốt hơn về điều kiện thành công, nguồn lực, mức bất định và hành động tiếp theo — không bị xúc phạm hay được tâng bốc vô căn cứ.

**Architecture north star:** Một hệ thống **đủ nhẹ để ship và đủ nghiêm để đáng tin**, nơi model làm reasoning, tools làm kiểm chứng/tính toán, Venture State duy trì liên tục, và Legal Knowledge Base có nguồn gốc, hiệu lực, cập nhật lẫn quyền sử dụng rõ ràng.

**Checkpoint 02 ends here.** Future scope changes must explicitly supersede relevant LOCKED decisions rather than silently expanding them.