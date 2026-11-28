# Current state

**Stage:** Slice 1 technical prototype verified on synthetic cases. The next acceptance step is real venture UAT. Deployment record: [software controls](../harness/CONTROLS.md#release-and-recovery).

## Next action

**Run one real venture UAT for the stateful loop before opening the Legal KB.** The project owner supplies or appoints the real founder participant and approves use of their inputs. A scoped operator can prepare/run the loop under the [product policy](../intent/PRODUCT_POLICY.md). The translation post-editing tool is a candidate venture. Its test case and results are pending.

1. Have the founder confirm one feasible 24–72 hour experiment with a resource cap and success criteria. Save the locked state outside Git.
2. Reopen it in a fresh process, apply real founder observations, and propose a next step that fits the remaining resources.
3. Have the founder reject the proposal or change a budget/time constraint. Check that the new proposal responds to that change while retaining the locked terms, prior decisions and evidence.
4. Record a sanitized summary, tested revision and limits in [verification](../verification/INDEX.md). Address a reproducible core-loop defect if the gate fails. If it passes, use the evidence to decide the next slice and private-alpha scope under the [product policy](../intent/PRODUCT_POLICY.md).

## Baseline and handoff

- Slice 0 behavioral baseline and evaluator are in [UAT](../verification/UAT.md) and the [benchmark report](../verification/results/BENCHMARK_REPORT.md). One cached sample set was used for both scorers.
- Slice 1 implements a budgeted lock, portable JSON state, result updates, and issue spotting. The [process gate](../verification/slice1/PROCESS_GATE.md) records two saved live responses replayed through separate processes and a failing update that preserved the locked file. The [revision example](../verification/slice1/S1-01/revision/session3.evaluation.json) covers a rejection on a synthetic case.
- Current engineering checks and evidence limits are in [software verification](../verification/SOFTWARE.md). These fixtures use scripted founder data. Real usage, retention and willingness to pay are open.

## Roadmap

| Stage | Status and dependency |
| --- | --- |
| Slice 0 — behavioral baseline | Merged and verified on the recorded fixture set. |
| Slice 1 — persistent venture loop | Merged. The real-founder acceptance gate is the next action above. |
| Slice 2 — narrow Legal foundation pilot | Planned. Confirm one launch-stage action and jurisdiction, source policy and use rights, review ownership and the freshness/failure-state tests before claiming verified coverage. |
| After Slice 2 | Beta hardening per [Checkpoint 02 §10](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md#10-immediate-next-build-slice--implementation-order). Deterministic financial modeling and a small closed-alpha cohort are backlog candidates. Assign their order through an authorized product decision when evidence is available. |

Open decisions include initial segment and jurisdiction, source access and human legal QA, provider economics, distribution and pricing. The [product policy](../intent/PRODUCT_POLICY.md#readiness-and-go-to-market) defines the path from prototype evidence to release decisions.
