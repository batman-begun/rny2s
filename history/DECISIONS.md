# Decision register

| Status | Decision |
| --- | --- |
| APPROVED | Start with a portable skill prototype. Logical architecture is one orchestrator, a Behavioral Kernel, domain playbooks, and persistent Venture State. |
| APPROVED | Run the core venture product and Legal Intelligence tracks. Verified legal answers require a curated Legal Knowledge Base, source provenance, applicability and freshness. |
| APPROVED | Strict, Flex and Free vary risk posture while using the same legal facts. |
| APPROVED | **ADR-001 (Slice 0): Freeze Behavioral Contract into 16 Fixtures with Deterministic Rubric Evaluator.** Established 16 testable evaluation fixtures in `fixtures/uat_cases.json` (5 bootstrap cases, exceeding >=4 requirement) and a 4-metric deterministic rubric evaluator (`harness/evaluator.py`) before building runtime infrastructure. |
| PROPOSED | Standalone conversational app, digital product vertical, Vietnam as initial legal jurisdiction and the implementation stack. |
| OPEN | Initial ICP and jurisdiction, rights and coverage of legal data, legal QA, provider economics and distribution. |

## Architecture Decision Records (ADRs)

### ADR-001: Behavioral Evaluation Baseline & Fixture Engine (Slice 0)
- **Date:** 2026-11-24
- **Status:** APPROVED
- **Context:** Checkpoint 02, §10.1 mandates establishing the evaluation baseline (Slice 0) before developing application runtime code. We need objective, reproducible behavioral benchmarks to prevent sycophancy, contempt, action overload, and hallucinated legal assertions.
- **Decision:**
  1. Store 16 structured scenarios in `fixtures/uat_cases.json`, mapping UAT-01 to UAT-12 from Checkpoint 01 plus 4 additional bootstrap/from-zero scenarios (UAT-13 to UAT-16).
  2. Evaluate responses across 4 core quantitative rubrics (Separation Ratio, Resource Awareness, Agency Preservation, Next Feasible Experiment Clarity) and 5 zero-tolerance violation scanners.
  3. Use standard Python `unittest` framework to guarantee zero external dependency overhead.
- **Consequences:** Every future slice (Slice 1 Orchestrator, Slice 2 Legal Master) can be tested deterministically against these frozen behavioral criteria.

Source and full status register: [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md), §9. Scope changes should cite the decision they supersede.
