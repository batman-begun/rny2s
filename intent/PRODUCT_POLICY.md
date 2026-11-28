# Product operating policy

GitHub is the operational source of truth for building, verifying and shipping RNY²S. [Current status](../state/STATUS.md) owns the active priority and roadmap. The [decision register](../history/DECISIONS.md) owns durable decisions and rationale. [Verification](../verification/INDEX.md) owns evidence and limits. External project views such as OMNI–LUMOS can hold portfolio context and research. Bring any approved change that affects build, acceptance or release into this repository before it directs work. Private venture records and credentials stay outside Git.

## How to decide what to build

Use the [product intent](INTENT.md), [constraints](../knowledge/CONSTRAINTS.md) and [Checkpoint 02](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md) as the baseline. Start with the decision the next build or experiment will unlock. Prefer the smallest credible test of the most consequential unresolved assumption. For each material decision, record the options considered, evidence and its limits, what changes now, what would reopen the decision, and who's accountable. A roadmap item is a candidate until it has an authorized decision or is the active priority. Keep independent safe work moving when an unresolved decision blocks a particular track.

## Decision authority

**Project owner:** Tâm. The owner appoints and can replace or revoke delegates. The owner can delegate overall direction and milestone or launch go/no-go decisions explicitly. A GitHub or deployment credential is a separate technical permission.

| Role | Available scope when assigned |
| --- | --- |
| Coder | Implement and test assigned changes. Propose scope adjustments with evidence. |
| QA | Verify acceptance and report pass/fail. Block acceptance where the mandate includes that authority. |
| Tech Lead | Choose implementation, coordinate technical work, and review or merge within the assigned scope. |
| PM / Product Lead | Prioritize backlog, run scoped experiments, and revise near-term build order or assess GTM readiness within the mandate. |
| Director | Decide overall product direction, roadmap, and milestone or launch go/no-go where expressly delegated. |

**Standing assignments recorded:** None. The owner retains uncovered decisions. A one-off instruction authorizes the stated task only. A standing appointment belongs in this section with agent identity, role, scope, allowed decisions and actions (including merge, spend or publication if granted), review/expiry or revocation condition, and an owner-approved PR, issue comment or decision link. Record revocations here and adjust relevant platform permissions separately.

If directives conflict, defer the affected decision to its authorized owner and record the conflict. Reviewers and release operators are selected by approved role and permissions across platforms. A candidate PR cannot grant itself authority by editing this document.

## Readiness and go-to-market

- **Technical prototype:** scoped engineering checks and replay evidence at a named revision. See [software verification](../verification/SOFTWARE.md).
- **Private alpha candidate:** a real founder completes intake, returns with observations, and can reject or revise a recommendation while retaining decision history. Review the useful decisions and friction with a narrow target audience. Record an authorized alpha decision and track actual use.
- **Public beta / launch candidate:** document evidence from the chosen audience, distribution and operational readiness, appropriate data controls, and approval for the exact scope marketed. Apply [Checkpoint 02 §7](../docs/checkpoints/Really-Ng-You-Serious_Checkpoint-02_Architecture-Legal-Intelligence.md#7-quality-bar--release-gates). Verified legal coverage requires its own authoritative sources, freshness, rights and review gates. Keep issue spotting clearly labeled where that capability is all that is supported.

Passing a fixture authorizes only the claim its evidence supports. No launch date, commercial pricing or final audience is established here. Record a go/no-go and its evidence in the decision register before changing release stage.
