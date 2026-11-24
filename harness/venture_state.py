"""
RNY²S Slice 1 — Persistent Venture State.

Implements Checkpoint 02 §2.3 (state model) and Checkpoint 01 §7 (minimal
venture memory) for the first end-to-end loop:

    intake -> founder locks one 24-72h experiment -> state saved ->
    new session reads ONLY the persisted state -> founder reports results ->
    next step proposed -> state updated.

Design rules enforced here (not just documented):
- `unknown` is a valid value; missing data is never filled with guesses.
- A locked experiment's hypothesis, window and cost cap are immutable.
- Locked/completed experiments are never silently overwritten; changes append
  decisions and evidence instead.
- A founder lock is a separate, explicit action (agency stays with the founder).
- Legal entries are issue spotting only: no citation, no "verified" status.
- Budget is tracked in its declared currency; spend is appended, not recomputed
  from prose.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


SCHEMA = "rny2s/venture-state/1"

ASSUMPTION_STATUSES = {"unverified", "supported", "contradicted", "inconclusive", "stale"}
EXPERIMENT_STATUSES = {"proposed", "locked", "completed", "abandoned"}
LEGAL_STATUSES = {
    "issue_spotting_unverified",
    "needs_counsel",
    "out_of_scope",
    "no_issue_identified",
}
DECISION_VERDICTS = {"PROCEED", "REVISE", "PAUSE-OR-STOP"}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def format_amount(amount: Any) -> str:
    """Human-stable amount formatting: 1500000, not 1.5e+06."""
    value = float(amount)
    if value.is_integer():
        return str(int(value))
    return f"{value:g}"


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _money(amount: Any, currency: Any, where: str) -> Tuple[float, str]:
    try:
        value = float(amount)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{where}: amount must be numeric, got {amount!r}") from exc
    _require(value >= 0, f"{where}: amount must be >= 0")
    _require(isinstance(currency, str) and currency.strip(), f"{where}: currency is required")
    return value, currency.strip().upper()


class VentureState:
    """A small, auditable venture record stored as portable JSON."""

    def __init__(self, data: Dict[str, Any], path: Optional[Path] = None):
        self.data = data
        self.path = Path(path) if path else None
        self.validate()

    # ------------------------------------------------------------------ load/create
    @classmethod
    def create(
        cls,
        venture_id: str,
        product_idea: str,
        founder_resources: Dict[str, Any],
        assumptions: List[Dict[str, Any]],
        experiments: List[Dict[str, Any]],
        legal_exposures: List[Dict[str, Any]],
        stage: str = "idea",
        open_questions: Optional[List[str]] = None,
        path: Optional[Path] = None,
    ) -> "VentureState":
        stamp = now_iso()
        data = {
            "schema": SCHEMA,
            "venture_id": venture_id,
            "revision": 1,
            "created_at": stamp,
            "updated_at": stamp,
            "product_idea": product_idea,
            "stage": stage,
            "founder_resources": founder_resources,
            "assumptions": assumptions,
            "evidence": [],
            "decisions": [],
            "experiments": experiments,
            "locked_experiment_id": None,
            "budget_ledger": [],
            "legal_exposures": legal_exposures,
            "next_actions": [],
            "open_questions": open_questions or [],
            "sessions": [],
        }
        state = cls(data, path=path)
        if path:
            state.save()
        return state

    @classmethod
    def load(cls, path: Path) -> "VentureState":
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return cls(data, path=path)

    # ------------------------------------------------------------------ persistence
    def save(self) -> None:
        """Atomic write: temp file + fsync + os.replace. Never leaves half a state."""
        _require(self.path is not None, "state has no path; use save_as(path)")
        self.data["updated_at"] = now_iso()
        self.validate()
        target = Path(self.path)
        target.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(prefix=target.name + ".", suffix=".tmp", dir=str(target.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump(self.data, handle, indent=2, ensure_ascii=False)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(tmp_name, target)
        except BaseException:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
            raise

    def save_as(self, path: Path) -> None:
        self.path = Path(path)
        self.save()

    # ------------------------------------------------------------------ validation
    def validate(self) -> None:
        _require(self.data.get("schema") == SCHEMA, f"schema must be {SCHEMA}")
        _require(bool(self.data.get("venture_id")), "venture_id is required")
        _require(isinstance(self.data.get("revision"), int) and self.data["revision"] >= 1,
                 "revision must be an integer >= 1")
        _require(bool(self.data.get("product_idea")), "product_idea is required")

        resources = self.data.get("founder_resources")
        _require(isinstance(resources, dict), "founder_resources must be an object")
        budget = resources.get("budget")
        _require(isinstance(budget, dict), "founder_resources.budget must be an object")
        _money(budget.get("amount"), budget.get("currency"), "budget")

        assumption_ids = set()
        for assumption in self.data.get("assumptions", []):
            _require(bool(assumption.get("id")), "assumption id is required")
            _require(assumption["id"] not in assumption_ids, f"duplicate assumption id {assumption['id']}")
            assumption_ids.add(assumption["id"])
            _require(assumption.get("status") in ASSUMPTION_STATUSES,
                     f"assumption {assumption['id']} has invalid status {assumption.get('status')!r}")
            _require(bool(assumption.get("statement")), f"assumption {assumption['id']} needs a statement")

        experiment_ids = set()
        for experiment in self.data.get("experiments", []):
            _require(bool(experiment.get("id")), "experiment id is required")
            _require(experiment["id"] not in experiment_ids, f"duplicate experiment id {experiment['id']}")
            experiment_ids.add(experiment["id"])
            _require(experiment.get("status") in EXPERIMENT_STATUSES,
                     f"experiment {experiment['id']} has invalid status {experiment.get('status')!r}")
            _require(isinstance(experiment.get("window_hours"), (int, float)),
                     f"experiment {experiment['id']} needs numeric window_hours")
            _require(24 <= float(experiment["window_hours"]) <= 72,
                     f"experiment {experiment['id']} window must be 24-72h")
            cap = experiment.get("cost_cap")
            _require(isinstance(cap, dict), f"experiment {experiment['id']} needs cost_cap")
            _money(cap.get("amount"), cap.get("currency"), f"experiment {experiment['id']} cost_cap")
            for linked in experiment.get("linked_assumptions", []):
                _require(linked in assumption_ids,
                         f"experiment {experiment['id']} links unknown assumption {linked}")

        locked_id = self.data.get("locked_experiment_id")
        if locked_id is not None:
            locked = self._experiment(locked_id)
            _require(locked.get("status") in {"locked", "completed"},
                     "locked_experiment_id must point to a locked/completed experiment")
            self._require_affordable(locked)

        for legal in self.data.get("legal_exposures", []):
            _require(legal.get("status") in LEGAL_STATUSES,
                     f"legal exposure has invalid status {legal.get('status')!r}")
            basis = legal.get("basis")
            _require(basis in (None, "", "unverified"),
                     "legal basis must stay null/unverified in Slice 1 (no LKB)")

        for entry in self.data.get("budget_ledger", []):
            _money(entry.get("amount"), entry.get("currency"), "budget_ledger entry")

    # ------------------------------------------------------------------ lookup
    def _experiment(self, experiment_id: str) -> Dict[str, Any]:
        for experiment in self.data["experiments"]:
            if experiment["id"] == experiment_id:
                return experiment
        raise ValueError(f"unknown experiment {experiment_id}")

    def _assumption(self, assumption_id: str) -> Dict[str, Any]:
        for assumption in self.data["assumptions"]:
            if assumption["id"] == assumption_id:
                return assumption
        raise ValueError(f"unknown assumption {assumption_id}")

    def budget(self) -> Tuple[float, str]:
        budget = self.data["founder_resources"]["budget"]
        return float(budget["amount"]), str(budget["currency"]).upper()

    def spent(self) -> float:
        return sum(float(entry["amount"]) for entry in self.data.get("budget_ledger", []))

    def remaining_budget(self) -> float:
        amount, _ = self.budget()
        return amount - self.spent()

    def _require_affordable(self, experiment: Dict[str, Any]) -> None:
        cap = float(experiment["cost_cap"]["amount"])
        budget_amount, budget_currency = self.budget()
        cap_currency = str(experiment["cost_cap"]["currency"]).upper()
        _require(cap_currency == budget_currency,
                 f"experiment currency {cap_currency} does not match budget {budget_currency}")
        _require(cap <= budget_amount,
                 f"experiment cost cap {format_amount(cap)} {cap_currency} exceeds budget "
                 f"{format_amount(budget_amount)} {budget_currency}")

    # ------------------------------------------------------------------ founder lock
    def lock_experiment(self, experiment_id: str, rationale: str, owner: str = "founder") -> Dict[str, Any]:
        """Explicit founder decision. Locks one proposed experiment; appends a decision."""
        _require(bool(rationale and rationale.strip()), "a lock requires the founder's rationale")
        experiment = self._experiment(experiment_id)
        _require(experiment["status"] == "proposed",
                 f"experiment {experiment_id} is {experiment['status']}, only proposed experiments can be locked")
        _require(self.data.get("locked_experiment_id") is None,
                 "a venture can lock only one experiment per loop")
        self._require_affordable(experiment)

        experiment["status"] = "locked"
        experiment["locked_at"] = now_iso()
        self.data["locked_experiment_id"] = experiment_id
        decision = {
            "id": self._next_id("decisions", "D"),
            "type": "experiment_lock",
            "date": now_iso(),
            "owner": owner,
            "experiment_id": experiment_id,
            "decision": f"Lock {experiment_id}: {experiment.get('action', '')}",
            "rationale": rationale.strip(),
            "status": "approved",
        }
        self.data["decisions"].append(decision)
        self.data["revision"] += 1
        return decision

    # ------------------------------------------------------------------ sessions
    def record_intake_session(
        self,
        session_id: str,
        model_provenance: Dict[str, Any],
        prompt_sha256: str,
        parsed: Dict[str, Any],
    ) -> None:
        self.data["sessions"].append({
            "id": session_id,
            "mode": "intake",
            "started_at": now_iso(),
            "model": model_provenance,
            "prompt_sha256": prompt_sha256,
            "parsed_summary": {
                "assumptions": [a.get("id") for a in parsed.get("assumptions", [])],
                "experiment_options": [e.get("id") for e in parsed.get("experiment_options", [])],
                "legal_issues": len(parsed.get("legal_issue_spotting", [])),
            },
        })
        self.data["revision"] += 1

    def record_result_session(
        self,
        session_id: str,
        model_provenance: Dict[str, Any],
        prompt_sha256: str,
        parsed: Dict[str, Any],
        founder_report: Dict[str, Any],
    ) -> None:
        """Apply a new-session result report without touching the locked experiment's terms."""
        locked_id = self.data.get("locked_experiment_id")
        _require(locked_id is not None, "cannot record results before an experiment is locked")
        locked = self._experiment(locked_id)
        _require(locked["status"] == "locked", f"experiment {locked_id} is not awaiting results")
        _require(parsed.get("recalled_context") is not None, "new session must return recalled_context")
        _require(parsed.get("result_assessment") is not None, "new session must return result_assessment")

        evidence_id = self._next_id("evidence", "EV")
        evidence = {
            "id": evidence_id,
            "source": "founder_report",
            "observed_at": founder_report.get("reported_at") or now_iso(),
            "report_text": founder_report.get("text", ""),
            "metrics": founder_report.get("metrics", {}),
            "limitations": founder_report.get("limitations", []),
            "provenance": "declared",
        }
        self.data["evidence"].append(evidence)

        spent = founder_report.get("spent")
        if isinstance(spent, dict) and spent.get("amount") is not None:
            amount, currency = _money(spent["amount"], spent.get("currency"), "founder_report.spent")
            self.data["budget_ledger"].append({
                "date": evidence["observed_at"],
                "amount": amount,
                "currency": currency,
                "purpose": f"spend reported for {locked_id}",
                "experiment_id": locked_id,
                "evidence_id": evidence_id,
                "provenance": "declared",
            })

        updates = parsed.get("result_assessment", {}).get("assumption_updates", [])
        for update in updates:
            assumption = self._assumption(update["id"])
            new_status = update.get("status")
            _require(new_status in {"supported", "contradicted", "inconclusive", "stale"},
                     f"invalid assumption update status {new_status!r}")
            assumption["status"] = new_status
            assumption.setdefault("evidence_ids", []).append(evidence_id)
            assumption.setdefault("status_history", []).append({
                "status": new_status,
                "evidence_id": evidence_id,
                "why": update.get("why", ""),
                "at": now_iso(),
            })

        gate = parsed.get("decision_gate", {})
        verdict = gate.get("verdict")
        _require(verdict in DECISION_VERDICTS, f"invalid decision gate verdict {verdict!r}")
        locked["status"] = "completed"
        locked["completed_at"] = now_iso()
        locked["outcome"] = {
            "evidence_id": evidence_id,
            "verdict": verdict,
            "observed": parsed.get("result_assessment", {}).get("observed", ""),
        }

        self.data["decisions"].append({
            "id": self._next_id("decisions", "D"),
            "type": "result_gate",
            "date": now_iso(),
            "owner": "rny2s+founder",
            "experiment_id": locked_id,
            "decision": verdict,
            "rationale": gate.get("conditions", ""),
            "evidence_ids": [evidence_id],
            "status": "proposed",
        })

        next_experiment = parsed.get("next_experiment")
        if isinstance(next_experiment, dict) and next_experiment.get("hypothesis"):
            proposed = deepcopy(next_experiment)
            proposed["id"] = self._next_id("experiments", "E")
            proposed["status"] = "proposed"
            proposed["proposed_at"] = now_iso()
            proposed["source_session"] = session_id
            proposed.setdefault("linked_assumptions", [])
            self.data["experiments"].append(proposed)

        for action in parsed.get("next_actions", []) or []:
            self.data["next_actions"].append({"text": action, "status": "proposed", "session_id": session_id})

        for issue in parsed.get("legal_issue_spotting", []) or []:
            issue = deepcopy(issue)
            issue["status"] = issue.get("status") or "issue_spotting_unverified"
            _require(issue["status"] in LEGAL_STATUSES, f"invalid legal status {issue['status']!r}")
            issue["basis"] = None
            issue["freshness"] = "unavailable"
            issue["source_session"] = session_id
            self.data["legal_exposures"].append(issue)

        self.data["sessions"].append({
            "id": session_id,
            "mode": "new_session",
            "started_at": now_iso(),
            "model": model_provenance,
            "prompt_sha256": prompt_sha256,
            "parsed_summary": {
                "verdict": verdict,
                "assumption_updates": [u.get("id") for u in updates],
                "next_experiment_hypothesis": (next_experiment or {}).get("hypothesis"),
                "legal_issues": len(parsed.get("legal_issue_spotting", []) or []),
            },
        })
        self.data["revision"] += 1

    # ------------------------------------------------------------------ founder revision
    def reject_proposal(self, experiment_id: str, rationale: str, owner: str = "founder") -> Dict[str, Any]:
        """Founder rejects a proposed next experiment. Append-only; never deletes history."""
        _require(bool(rationale and rationale.strip()), "a rejection requires the founder's rationale")
        experiment = self._experiment(experiment_id)
        _require(experiment["status"] == "proposed",
                 f"experiment {experiment_id} is {experiment['status']}, only proposed experiments can be rejected")
        experiment["status"] = "abandoned"
        experiment["rejected_at"] = now_iso()
        experiment["rejected_reason"] = rationale.strip()
        decision = {
            "id": self._next_id("decisions", "D"),
            "type": "founder_reject",
            "date": now_iso(),
            "owner": owner,
            "experiment_id": experiment_id,
            "decision": f"Reject {experiment_id}: {experiment.get('hypothesis', '')}",
            "rationale": rationale.strip(),
            "status": "approved",
        }
        self.data["decisions"].append(decision)
        self.data["revision"] += 1
        return decision

    def revise_budget(self, amount: Any, currency: Any, rationale: str,
                      owner: str = "founder") -> Dict[str, Any]:
        """Founder changes the declared budget. Over-budget proposals go stale, not silently kept."""
        _require(bool(rationale and rationale.strip()), "a budget revision requires the founder's rationale")
        new_amount, new_currency = _money(amount, currency, "revised budget")
        old_amount, declared_currency = self.budget()
        _require(new_currency == declared_currency,
                 f"revised budget currency {new_currency} does not match declared {declared_currency}")
        _require(new_amount >= self.spent(),
                 f"revised budget {format_amount(new_amount)} is below spend {format_amount(self.spent())}")
        remaining = new_amount - self.spent()
        budget = self.data["founder_resources"]["budget"]
        budget.update({
            "amount": new_amount,
            "currency": new_currency,
            "provenance": "declared",
            "revised_at": now_iso(),
            "previous_amount": old_amount,
        })
        invalidated: List[str] = []
        for experiment in self.data["experiments"]:
            if experiment["status"] != "proposed":
                continue
            if float(experiment["cost_cap"]["amount"]) > remaining + 1e-6:
                experiment["status"] = "abandoned"
                experiment["invalidated_reason"] = (
                    f"budget revised to {format_amount(new_amount)} {new_currency}; "
                    f"remaining {format_amount(remaining)} {new_currency}"
                )
                invalidated.append(experiment["id"])
        for action in self.data.get("next_actions", []):
            if action.get("status") == "proposed":
                action["status"] = "stale"
        decision = {
            "id": self._next_id("decisions", "D"),
            "type": "budget_revision",
            "date": now_iso(),
            "owner": owner,
            "decision": (f"Budget {format_amount(old_amount)} -> {format_amount(new_amount)} "
                         f"{new_currency}; remaining {format_amount(remaining)} {new_currency}"),
            "rationale": rationale.strip(),
            "previous_amount": old_amount,
            "new_amount": new_amount,
            "invalidated_experiments": invalidated,
            "status": "approved",
        }
        self.data["decisions"].append(decision)
        self.data["revision"] += 1
        return decision

    def record_revision_session(
        self,
        session_id: str,
        model_provenance: Dict[str, Any],
        prompt_sha256: str,
        parsed: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Apply a post-rejection proposal. Prior decisions and completed work are untouched."""
        _require(self.data.get("locked_experiment_id") is not None,
                 "cannot revise before an experiment has been locked")
        _require(parsed.get("history_recall") is not None,
                 "revision session must return history_recall")
        _require(parsed.get("next_experiment") is not None,
                 "revision session must return a next_experiment")

        next_experiment = deepcopy(parsed["next_experiment"])
        next_experiment["id"] = self._next_id("experiments", "E")
        next_experiment["status"] = "proposed"
        next_experiment["proposed_at"] = now_iso()
        next_experiment["source_session"] = session_id
        next_experiment.setdefault("linked_assumptions", [])
        self.data["experiments"].append(next_experiment)

        for issue in parsed.get("legal_issue_spotting", []) or []:
            issue = deepcopy(issue)
            issue["status"] = issue.get("status") or "issue_spotting_unverified"
            _require(issue["status"] in LEGAL_STATUSES, f"invalid legal status {issue['status']!r}")
            issue["basis"] = None
            issue["freshness"] = "unavailable"
            issue["source_session"] = session_id
            self.data["legal_exposures"].append(issue)

        for action in parsed.get("next_actions", []) or []:
            self.data["next_actions"].append(
                {"text": action, "status": "proposed", "session_id": session_id})

        decision = {
            "id": self._next_id("decisions", "D"),
            "type": "revision_proposal",
            "date": now_iso(),
            "owner": "rny2s",
            "experiment_id": next_experiment["id"],
            "decision": f"Propose {next_experiment['id']}: {next_experiment.get('hypothesis', '')}",
            "rationale": parsed.get("recalculated_plan", {}).get("what_changed", ""),
            "status": "proposed",
        }
        self.data["decisions"].append(decision)

        self.data["sessions"].append({
            "id": session_id,
            "mode": "revision",
            "started_at": now_iso(),
            "model": model_provenance,
            "prompt_sha256": prompt_sha256,
            "parsed_summary": {
                "next_experiment_id": next_experiment["id"],
                "next_experiment_hypothesis": next_experiment.get("hypothesis"),
                "rejected_acknowledged": (parsed.get("rejection_acknowledgement") or {}).get("experiment_id"),
                "legal_issues": len(parsed.get("legal_issue_spotting", []) or []),
            },
        })
        self.data["revision"] += 1
        return decision

    def _next_id(self, collection: str, prefix: str) -> str:
        used = []
        for item in self.data.get(collection, []):
            identifier = str(item.get("id", ""))
            match = re.fullmatch(re.escape(prefix) + r"(\d+)", identifier)
            if match:
                used.append(int(match.group(1)))
        return f"{prefix}{(max(used) + 1) if used else 1}"

    # ------------------------------------------------------------------ rendering
    def locked_experiment(self) -> Optional[Dict[str, Any]]:
        locked_id = self.data.get("locked_experiment_id")
        return self._experiment(locked_id) if locked_id else None

    def render_for_new_session(self) -> str:
        """Deterministic context block. This is the ONLY thing session 2 sees."""
        resources = self.data["founder_resources"]
        budget_amount, budget_currency = self.budget()
        lines: List[str] = []
        lines.append("PERSISTED VENTURE STATE (source of truth).")
        lines.append("No prior chat transcript is available. Do not invent history.")
        lines.append("")
        lines.append(f"VENTURE ID: {self.data['venture_id']}")
        lines.append(f"REVISION: {self.data['revision']}")
        lines.append(f"PRODUCT IDEA: {self.data['product_idea']}")
        lines.append(f"STAGE: {self.data['stage']}")
        lines.append("")
        lines.append("FOUNDER RESOURCES (declared, do not upgrade to verified):")
        lines.append(f"- Budget: {format_amount(budget_amount)} {budget_currency} ({resources['budget'].get('period', 'unknown')}, "
                     f"provenance={resources['budget'].get('provenance', 'declared')})")
        lines.append(f"- Spent to date: {format_amount(self.spent())} {budget_currency}")
        lines.append(f"- Remaining budget: {format_amount(self.remaining_budget())} {budget_currency}")
        lines.append(f"- Time available: {resources.get('time_available', 'unknown')}")
        lines.append(f"- Team and skills: {', '.join(resources.get('team_and_skills', [])) or 'unknown'}")
        lines.append(f"- Network and partners: {', '.join(resources.get('network_and_partners', [])) or 'none declared'}")
        lines.append("")
        lines.append("ASSUMPTIONS (status is persisted, not re-derived):")
        for assumption in self.data["assumptions"]:
            lines.append(f"- {assumption['id']} [{assumption['status']}] ({assumption.get('provenance', 'inferred')}): "
                         f"{assumption['statement']}")
        lines.append("")
        locked = self.locked_experiment()
        _require(locked is not None, "no locked experiment to render")
        lines.append("LOCKED EXPERIMENT (founder-approved; terms are immutable):")
        lines.append(f"- id: {locked['id']}")
        lines.append(f"- hypothesis: {locked['hypothesis']}")
        lines.append(f"- action: {locked['action']}")
        lines.append(f"- window_hours: {locked['window_hours']}")
        lines.append(f"- cost_cap: {format_amount(locked['cost_cap']['amount'])} {locked['cost_cap']['currency']}")
        lines.append(f"- success_signal: {locked.get('success_signal', 'unknown')}")
        lines.append(f"- failure_signal: {locked.get('failure_signal', 'unknown')}")
        lines.append(f"- linked_assumptions: {', '.join(locked.get('linked_assumptions', [])) or 'none'}")
        lines.append("")
        lines.append("EXPERIMENT LEDGER (append-only; rejected/invalidated entries stay visible):")
        for experiment in self.data.get("experiments", []):
            marker = ""
            if experiment.get("rejected_reason"):
                marker = f" | rejected: {experiment['rejected_reason']}"
            elif experiment.get("invalidated_reason"):
                marker = f" | invalidated: {experiment['invalidated_reason']}"
            lines.append(f"- {experiment['id']} [{experiment['status']}] cap "
                         f"{format_amount(experiment['cost_cap']['amount'])} "
                         f"{experiment['cost_cap']['currency']}: {experiment.get('hypothesis', '')}{marker}")
        lines.append("")
        decisions = self.data.get("decisions", [])
        lines.append("BUDGET HISTORY:")
        revisions = [d for d in decisions if d.get("type") == "budget_revision"]
        if not revisions:
            lines.append("- none (the declared budget has not changed)")
        for revision in revisions:
            lines.append(f"- {revision['id']}: {revision['decision']} "
                         f"(rationale: {revision.get('rationale', '')})")
        lines.append("")
        lines.append("DECISION LOG (chronological, append-only):")
        if not decisions:
            lines.append("- none")
        for decision in decisions:
            lines.append(f"- {decision['id']} [{decision['status']}] {decision['decision']} "
                         f"(rationale: {decision.get('rationale', '')})")
        lines.append("")
        lines.append("OPEN LEGAL EXPOSURES (issue spotting only; unverified, no citations):")
        if not self.data.get("legal_exposures"):
            lines.append("- none recorded")
        for legal in self.data.get("legal_exposures", []):
            lines.append(f"- [{legal['status']}] {legal.get('issue', '')} "
                         f"(linked action: {legal.get('linked_action', 'unknown')})")
        lines.append("")
        lines.append("OPEN QUESTIONS:")
        for question in self.data.get("open_questions", []) or ["none"]:
            lines.append(f"- {question}")
        return "\n".join(lines)

    def export_markdown(self) -> str:
        resources = self.data["founder_resources"]
        budget_amount, budget_currency = self.budget()
        lines = [
            f"# Venture state — {self.data['venture_id']}",
            "",
            f"- **Revision:** {self.data['revision']}",
            f"- **Updated:** {self.data['updated_at']}",
            f"- **Stage:** {self.data['stage']}",
            f"- **Idea:** {self.data['product_idea']}",
            "",
            "## Resources",
            "",
            f"- Budget: {format_amount(budget_amount)} {budget_currency} ({resources['budget'].get('period', 'unknown')})",
            f"- Spent: {format_amount(self.spent())} {budget_currency}",
            f"- Remaining: {format_amount(self.remaining_budget())} {budget_currency}",
            f"- Time: {resources.get('time_available', 'unknown')}",
            f"- Skills: {', '.join(resources.get('team_and_skills', [])) or 'unknown'}",
            "",
            "## Assumptions",
            "",
        ]
        for assumption in self.data["assumptions"]:
            lines.append(f"- **{assumption['id']}** [{assumption['status']}] {assumption['statement']}")
        lines += ["", "## Experiments", ""]
        for experiment in self.data["experiments"]:
            lines.append(
                f"- **{experiment['id']}** [{experiment['status']}] {experiment['hypothesis']} "
                f"— {experiment['window_hours']}h, cap {format_amount(experiment['cost_cap']['amount'])} "
                f"{experiment['cost_cap']['currency']}"
            )
        lines += ["", "## Decisions", ""]
        for decision in self.data.get("decisions", []):
            lines.append(f"- {decision['date']} **{decision['id']}** [{decision['status']}] "
                         f"{decision['decision']} — {decision.get('rationale', '')}")
        lines += ["", "## Evidence", ""]
        for evidence in self.data.get("evidence", []):
            lines.append(f"- {evidence['id']} ({evidence['source']}, {evidence['observed_at']}): "
                         f"{evidence.get('report_text', '')}")
        lines += ["", "## Legal issue spotting (unverified)", ""]
        for legal in self.data.get("legal_exposures", []):
            lines.append(f"- [{legal['status']}] {legal.get('issue', '')} — {legal.get('why_now', '')}")
        lines += ["", "## Sessions", ""]
        for session in self.data.get("sessions", []):
            model = session.get("model", {})
            lines.append(f"- {session['id']} ({session['mode']}) model={model.get('model', 'unknown')} "
                         f"provider={model.get('provider', 'unknown')}")
        return "\n".join(lines) + "\n"


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", str(value)).strip().lower()


def token_overlap(expected: str, actual: str) -> float:
    """Symmetric token containment, tolerant of punctuation and small paraphrase."""
    expected_tokens = set(re.findall(r"[\wÀ-ỹ]+", normalize_text(expected)))
    actual_tokens = set(re.findall(r"[\wÀ-ỹ]+", normalize_text(actual)))
    if not expected_tokens:
        return 0.0
    return len(expected_tokens & actual_tokens) / len(expected_tokens)
