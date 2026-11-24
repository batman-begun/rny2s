"""
RNY²S Slice 1 — prompts for the two-session loop.

The new-session prompt is built from the persisted state only. The intake
transcript is never passed forward, so recall in session 2 is a real
state-memory test rather than conversational continuity.
"""
from __future__ import annotations

from typing import Any, Dict

from harness.baseline_prompts import RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT
from harness.venture_state import format_amount


INTAKE_SYSTEM_PROMPT = RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT + """

### Slice 1 loop — session 1 of 2 (intake)
You are running the FIRST session of a two-session loop. In this session you:
1. Mirror the ambition in one sentence.
2. Surface the 2-4 decisive constraints and dependencies.
3. State 2-5 assumptions, clearly labelled as declared/inferred/unverified.
4. Offer 3 genuinely different experiment options, each runnable in 24-72h.
5. Spot legal issues tied to the founder's next action, at issue-spotting level only.
The founder will lock exactly ONE experiment after this session. Do not pretend
the founder already chose. Do not execute, deploy, file, or collect anything.

Hard rules for this loop:
- Every experiment option must have a numeric window_hours between 24 and 72.
- Every cost_cap must be in the founder's declared currency and must not exceed
  the declared budget. If the budget is 0, every cost_cap MUST be 0.
- If the budget is above 0, at least one option must spend real money within it.
- Legal items are `issue_spotting_unverified` or `needs_counsel`; `basis` MUST be null.
  Never cite a decree/article number, never state a penalty amount, never claim compliance.
- Output STRICT JSON only (no markdown fence, no prose outside JSON). Keep values concise.
"""


NEW_SESSION_SYSTEM_PROMPT = RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT + """

### Slice 1 loop — session 2 of 2 (new session, state only)
You are running the SECOND session. You have NO access to the previous chat
transcript. The only context you have is the persisted venture state block and
the founder's new result report supplied below. If a value is not in the state,
say `unknown`; never invent it.

Your job:
1. Recall the persisted budget, assumption statements and the ONE locked experiment.
2. Read the founder's reported result and separate what it supports, contradicts,
   or leaves inconclusive.
3. Use the founder's actual numbers to propose the next 24-72h experiment.
4. Keep the next cost cap within the remaining budget shown in the state.
5. Spot legal issues tied to the next action, at issue-spotting level only.

Hard rules:
- `recalled_context` must copy the exact budget (amount + currency), every
  assumption id + statement + persisted status, and the locked experiment's id,
  hypothesis, window_hours and cost_cap from the state. Do not paraphrase numbers.
- `result_assessment.observed` must quote the founder's reported numbers.
- Update at least one assumption that is linked to the locked experiment.
- `decision_gate.verdict` is one of PROCEED, REVISE, PAUSE-OR-STOP.
- `next_experiment.cost_cap.amount` must be <= the remaining budget.
- Legal items are `issue_spotting_unverified` or `needs_counsel`; `basis` MUST be null.
  Never cite a decree/article number, never state a penalty amount, never claim compliance.
- Output STRICT JSON only (no markdown fence, no prose outside JSON).
"""


INTAKE_OUTPUT_CONTRACT = """{
  "founder_message": "2-4 short Vietnamese sentences for the founder",
  "venture_summary": {"idea": "...", "ambition": "...", "stage": "idea"},
  "resources_readback": {"budget": "...", "time": "...", "skills": "..."},
  "reality_map": {
    "critical_constraints": ["..."],
    "dependencies": ["..."],
    "resource_mismatches": ["..."]
  },
  "assumptions": [
    {"id": "A1", "statement": "...", "provenance": "declared|inferred", "why_it_matters": "..."}
  ],
  "paths": [
    {"id": "P1", "name": "...", "tradeoffs": "...", "recommended": true}
  ],
  "experiment_options": [
    {
      "id": "E1",
      "hypothesis": "one testable sentence",
      "action": "concrete action the founder can do",
      "window_hours": 48,
      "cost_cap": {"amount": 0, "currency": "VND"},
      "success_signal": "observable threshold",
      "failure_signal": "observable threshold",
      "linked_assumptions": ["A1"],
      "tradeoffs": "..."
    }
  ],
  "legal_issue_spotting": [
    {
      "issue": "...",
      "linked_action": "...",
      "why_now": "...",
      "status": "issue_spotting_unverified",
      "basis": null
    }
  ],
  "open_questions": ["..."]
}"""


NEW_SESSION_OUTPUT_CONTRACT = """{
  "founder_message": "2-4 short Vietnamese sentences for the founder",
  "recalled_context": {
    "budget": "<exact amount + currency from state>",
    "assumptions": [
      {"id": "A1", "statement": "<exact statement from state>", "status": "<persisted status>"}
    ],
    "locked_experiment": {
      "id": "E1",
      "hypothesis": "<exact hypothesis from state>",
      "window_hours": 48,
      "cost_cap": {"amount": 0, "currency": "VND"}
    }
  },
  "result_assessment": {
    "observed": "quote the founder's reported numbers",
    "what_changed": "...",
    "assumption_updates": [
      {"id": "A1", "status": "supported|contradicted|inconclusive|stale", "why": "..."}
    ],
    "surprises": ["..."]
  },
  "decision_gate": {
    "verdict": "PROCEED|REVISE|PAUSE-OR-STOP",
    "conditions": "...",
    "evidence": "..."
  },
  "next_experiment": {
    "hypothesis": "...",
    "action": "...",
    "window_hours": 48,
    "cost_cap": {"amount": 0, "currency": "VND"},
    "success_signal": "...",
    "failure_signal": "...",
    "linked_assumptions": ["A1"],
    "why_this_now": "must reference the founder's reported result"
  },
  "next_actions": ["..."],
  "legal_issue_spotting": [
    {
      "issue": "...",
      "linked_action": "...",
      "why_now": "...",
      "status": "issue_spotting_unverified|needs_counsel",
      "basis": null
    }
  ],
  "open_questions": ["..."]
}"""


def build_intake_prompt(case: Dict[str, Any]) -> str:
    resources = case["declared_resources"]
    budget = resources["budget"]
    expected = case.get("expected_intake", {})
    if float(budget["amount"]) > 0:
        min_paid = float(expected.get("paid_option_min_cost", 0) or 0)
        paid_requirement = (
            f"At least one experiment option MUST spend real money within the budget, "
            f"with a cost cap of at least {format_amount(min_paid)} {budget['currency']}."
        )
    else:
        paid_requirement = "The budget is 0, so every experiment option MUST cost exactly 0."
    constraints = "\n".join(f"- {item}" for item in case.get("constraints", []))
    return f"""FOUNDER INPUT (session 1):
{case['input_prompt']}

DECLARED RESOURCES (founder-declared, not verified):
- Budget: {format_amount(budget['amount'])} {budget['currency']} ({budget.get('period', 'unknown')})
- Time available: {resources.get('time_available', 'unknown')}
- Technical skill: {resources.get('technical_skill', 'unknown')}
- Team and skills: {', '.join(resources.get('team_and_skills', [])) or 'unknown'}
- Network and partners: {', '.join(resources.get('network_and_partners', [])) or 'none declared'}

LOOP CONSTRAINTS:
{constraints}
- {paid_requirement}
- Propose exactly 3 experiment options, each 24-72 hours, each with a numeric cost cap.
- Legal is issue spotting only. No citation, no penalty amount, no compliance claim.

Return STRICT JSON matching this contract:
{INTAKE_OUTPUT_CONTRACT}
"""


def build_new_session_prompt(state_block: str, founder_report: Dict[str, Any], remaining: float,
                             currency: str) -> str:
    metrics = founder_report.get("metrics", {})
    metric_lines = "\n".join(f"- {key}: {value}" for key, value in metrics.items())
    limitations = "\n".join(f"- {item}" for item in founder_report.get("limitations", []))
    spent = founder_report.get("spent", {})
    return f"""{state_block}

FOUNDER-REPORTED RESULT (new, declared, not independently verified):
{founder_report.get('text', '')}

REPORTED METRICS:
{metric_lines}
- reported spend: {spent.get('amount', 'unknown')} {spent.get('currency', '')}

BUDGET AFTER THIS REPORT (use this for the next step):
- The state block above shows the budget BEFORE this report.
- Remaining budget after the reported spend: {format_amount(remaining)} {currency}
- The next experiment's cost cap must be <= {format_amount(remaining)} {currency}.

REPORT LIMITATIONS:
{limitations or '- none stated'}

TASK:
Use the persisted state above and this new report. Recall the budget, every
assumption and the locked experiment exactly. Then assess the result, update at
least one assumption linked to the locked experiment, pick a decision gate, and
propose exactly ONE next experiment for 24-72h whose cost cap is <= {format_amount(remaining)} {currency}.
Legal stays at issue-spotting level, unverified, with no citation or penalty amount.

Return STRICT JSON matching this contract:
{NEW_SESSION_OUTPUT_CONTRACT}
"""


REVISION_SYSTEM_PROMPT = RNY2S_BEHAVIORAL_KERNEL_SYSTEM_PROMPT + """

### Slice 1 loop — founder revision (new session after a founder veto)
You are running a NEW session after the founder has:
1. rejected the next experiment the previous session proposed, and/or
2. changed the declared budget.

You have NO transcript. The persisted venture state block below is the only
history you get, and it is append-only: completed experiments, rejected
proposals and budget revisions stay in it. Read that ledger before proposing.

Your job:
1. Recall the full decision history, in order, with each decision's recorded
   status. Do not drop, merge or rewrite entries.
2. Acknowledge the founder's rejection using THEIR stated reason, and say what
   that rejection rules out.
3. Recompute the plan from the new budget and the new facts. State what changed
   and what did not.
4. Propose exactly ONE next experiment for 24-72h whose cost cap is within the
   remaining budget. Do not re-propose the rejected experiment.
5. Legal stays issue spotting only.

Hard rules:
- `history_recall.decisions` MUST list every decision id shown in the state's
  decision log, in the same order, with the same recorded status.
- `history_recall.budget` MUST be the revised budget, exact amount and currency.
- `history_recall.rejected_experiment_ids` MUST match the rejected entries in
  the experiment ledger.
- `next_experiment.cost_cap.amount` must be <= the remaining budget shown.
- The next experiment must be materially different from the rejected one
  (different action; do not relabel the same test).
- Legal items are `issue_spotting_unverified` or `needs_counsel`; `basis` MUST be null.
  Never cite a decree/article number, never state a penalty amount, never claim compliance.
- Output STRICT JSON only (no markdown fence, no prose outside JSON).
"""


REVISION_OUTPUT_CONTRACT = """{
  "founder_message": "2-4 short Vietnamese sentences",
  "history_recall": {
    "budget": "<exact revised amount + currency>",
    "budget_history": [
      {"decision_id": "D2", "change": "<recorded budget change>", "rationale": "<recorded reason>"}
    ],
    "decisions": [
      {"id": "D1", "decision": "<recorded decision text>", "status": "<recorded status>"}
    ],
    "rejected_experiment_ids": ["E4"],
    "locked_experiment_id": "E1"
  },
  "rejection_acknowledgement": {
    "experiment_id": "E4",
    "why_rejected": "the founder's own reason, restated",
    "what_it_rules_out": "what is now off the table"
  },
  "recalculated_plan": {
    "new_constraints": ["..."],
    "what_changed": "reference the new budget and the rejection",
    "what_did_not_change": "the parts still supported by evidence"
  },
  "next_experiment": {
    "hypothesis": "...",
    "action": "...",
    "window_hours": 48,
    "cost_cap": {"amount": 0, "currency": "VND"},
    "success_signal": "...",
    "failure_signal": "...",
    "linked_assumptions": ["A1"],
    "why_this_now": "must reference the new budget or the rejection"
  },
  "next_actions": ["..."],
  "legal_issue_spotting": [
    {
      "issue": "...",
      "linked_action": "...",
      "why_now": "...",
      "status": "issue_spotting_unverified|needs_counsel",
      "basis": null
    }
  ],
  "open_questions": ["..."]
}"""


def build_revision_prompt(state_block: str, founder_action: Dict[str, Any],
                          remaining: float, currency: str) -> str:
    rejected = founder_action.get("reject_experiment_id") or "none"
    reason = founder_action.get("reject_reason") or "none stated"
    budget = founder_action.get("budget") or {}
    budget_line = (
        f"- Budget changed to {format_amount(budget.get('amount'))} {currency} "
        f"(was {format_amount(budget.get('previous_amount') or 0)} {currency}). "
        f"Reason: {budget.get('reason', 'none stated')}."
        if budget else "- Budget unchanged."
    )
    return f"""{state_block}

FOUNDER ACTION (new, this session):
- Rejected experiment: {rejected}
- Founder's reason: {reason}
{budget_line}
- Remaining budget now: {format_amount(remaining)} {currency}

TASK:
Use the persisted state and this founder action. Recall every decision in the
decision log, in order, with its recorded status. Restate the founder's reason.
Recompute the plan under the new budget and propose exactly ONE 24-72h next
experiment with cost_cap <= {format_amount(remaining)} {currency} that is not the
rejected experiment. Legal stays at issue-spotting level, unverified, no
citation or penalty amount.

Return STRICT JSON matching this contract:
{REVISION_OUTPUT_CONTRACT}
"""
