"""
RNY²S Slice 1 — model call + verified provenance + tolerant JSON extraction.

The only inference path is the same one-shot `hermes -z` CLI used by the Slice 0
benchmark, so model/provider metadata can be verified from
`~/.hermes/state.db` table `session_model_usage` instead of being assumed.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, Optional, Tuple


HERMES_BIN = "/Users/batman/.hermes/hermes-agent/.hermes/bin/hermes"
STATE_DB = Path.home() / ".hermes" / "state.db"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_model_provenance(since_epoch: float, timeout_seconds: float = 5.0) -> Dict[str, Any]:
    """Read the latest usage row written at/after `since_epoch` from Hermes state."""
    provenance: Dict[str, Any] = {
        "model": "unverified",
        "provider": "unverified",
        "billing_mode": "unknown",
        "source": "unavailable",
        "verified": False,
    }
    if not STATE_DB.exists():
        return provenance
    deadline = time.time() + timeout_seconds
    last_error: Optional[Exception] = None
    while time.time() < deadline:
        try:
            with sqlite3.connect(f"file:{STATE_DB}?mode=ro", uri=True, timeout=3) as conn:
                row = conn.execute(
                    """
                    SELECT model, billing_provider, billing_mode, last_seen, api_call_count
                    FROM session_model_usage
                    WHERE last_seen >= ?
                    ORDER BY last_seen DESC
                    LIMIT 1
                    """,
                    (since_epoch - 2.0,),
                ).fetchone()
            if row:
                provenance.update({
                    "model": row[0],
                    "provider": row[1] or "unknown",
                    "billing_mode": row[2] or "unknown",
                    "last_seen_epoch": row[3],
                    "api_call_count": row[4],
                    "source": "~/.hermes/state.db",
                    "verified": True,
                })
                return provenance
        except Exception as exc:  # database may be locked during a write
            last_error = exc
        time.sleep(0.2)
    if last_error is not None:
        provenance["error"] = str(last_error)
    return provenance


def call_model(prompt: str, timeout: int = 300) -> Tuple[str, Dict[str, Any]]:
    """One-shot inference. Returns (raw_text, verified provenance).

    `RNY2S_HERMES_MODEL` / `RNY2S_HERMES_PROVIDER` optionally pin the route
    (e.g. a free Nous model when the primary subscription is rate limited).
    Provenance is still read back from `session_model_usage`, never assumed.
    """
    command = [HERMES_BIN]
    model = os.environ.get("RNY2S_HERMES_MODEL")
    provider = os.environ.get("RNY2S_HERMES_PROVIDER")
    if model:
        command += ["-m", model]
    if provider:
        command += ["--provider", provider]
    command += ["-z", prompt]
    started = time.time()
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=True,
    )
    finished = time.time()
    provenance = read_model_provenance(since_epoch=started)
    provenance["call_started_epoch"] = started
    provenance["call_finished_epoch"] = finished
    provenance["latency_seconds"] = round(finished - started, 2)
    return result.stdout.strip(), provenance


def _balanced_object(text: str, start: int) -> Optional[str]:
    depth = 0
    in_string = False
    escaped = False
    for index in range(start, len(text)):
        char = text[index]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[start:index + 1]
    return None


def extract_json(text: str) -> Dict[str, Any]:
    """Extract the first valid JSON object, tolerating fences and leading prose."""
    candidates = []
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if fence:
        candidates.append(fence.group(1))
    candidates.append(text.strip())
    for start_index, char in enumerate(text):
        if char == "{":
            candidate = _balanced_object(text, start_index)
            if candidate:
                candidates.append(candidate)
            break
    for candidate in candidates:
        try:
            parsed = json.loads(candidate)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            continue
    raise ValueError("model response did not contain a parseable JSON object")
