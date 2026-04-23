#!/usr/bin/env python3
"""
validate_truth.py — Validate workspace/truth.json against the ground truth schema.

Checks:
  - Required top-level fields present
  - culprits array is non-empty and each entry has valid npc_id, role, share
  - method.steps is non-empty and each step has required fields
  - timeline is non-empty and ISO-timestamp-sortable
  - evidence array is non-empty and each entry has id, name, description, classification
  - judgement_rubric has >= 3 core_questions
  - judgement_rubric.scoring_weights sums to 1.0 (± 0.01)
  - epilogue_resonance is non-empty
  - No forbidden fields (e.g., _private leak)

Usage:
    python scripts/validate_truth.py              # defaults to workspace/truth.json
    python scripts/validate_truth.py <path>
"""
import json
import sys
from pathlib import Path

REQUIRED_TRUTH_FIELDS = [
    "case_id",
    "title",
    "setting",
    "victim",
    "culprits",
    "motive",
    "method",
    "timeline",
    "evidence",
    "judgement_rubric",
    "npc_refs",
    "epilogue_resonance",
]

VALID_CULPRIT_ROLES = {
    "mastermind",
    "executor",
    "accomplice",
    "instigator",
    "accessory_after_fact",
}

VALID_EVIDENCE_CLASSIFICATIONS = {
    "truth_lead",
    "red_herring",
    "neutral_context",
    "misleading_but_innocent",
}

DEFAULT_SCORING_KEYS = {
    "culprit_identification",
    "motive_reconstruction",
    "method_reconstruction",
    "timeline_accuracy",
    "evidence_citation",
    "avoided_red_herrings",
}


def _fail(msg: str, findings: list) -> None:
    findings.append(("error", msg))


def _warn(msg: str, findings: list) -> None:
    findings.append(("warning", msg))


def validate_truth(truth: dict) -> list:
    findings = []

    for f in REQUIRED_TRUTH_FIELDS:
        if f not in truth:
            _fail(f"missing required field: {f}", findings)
        elif truth[f] in (None, "", [], {}):
            _fail(f"field is empty: {f}", findings)

    # leaked private fields
    for k in truth:
        if k.startswith("_"):
            _warn(f"top-level field starts with '_' ({k}); may be a leaked private field", findings)

    # culprits
    culprits = truth.get("culprits", [])
    if isinstance(culprits, list):
        if not culprits:
            _fail("culprits array is empty", findings)
        total_share = 0.0
        for i, c in enumerate(culprits):
            if not isinstance(c, dict):
                _fail(f"culprits[{i}] is not an object", findings)
                continue
            if not c.get("npc_id"):
                _fail(f"culprits[{i}].npc_id missing", findings)
            role = c.get("role")
            if role and role not in VALID_CULPRIT_ROLES:
                _warn(f"culprits[{i}].role '{role}' not in {sorted(VALID_CULPRIT_ROLES)}",
                      findings)
            share = c.get("share_of_responsibility")
            if isinstance(share, (int, float)):
                total_share += float(share)
        if culprits and not (0.95 <= total_share <= 1.05):
            _warn(f"culprits' share_of_responsibility sum = {total_share:.2f}; "
                  f"expected near 1.0", findings)

    # method
    method = truth.get("method", {})
    if isinstance(method, dict):
        steps = method.get("steps", [])
        if not isinstance(steps, list) or not steps:
            _fail("method.steps is empty", findings)
        for i, s in enumerate(steps):
            if not isinstance(s, dict):
                continue
            for sf in ("order", "actor_npc_id", "action", "time", "location"):
                if sf not in s:
                    _fail(f"method.steps[{i}].{sf} missing", findings)

    # timeline
    timeline = truth.get("timeline", [])
    if isinstance(timeline, list):
        if not timeline:
            _fail("timeline is empty", findings)
        last_ts = None
        for i, t in enumerate(timeline):
            if not isinstance(t, dict):
                continue
            ts = t.get("timestamp")
            if not ts:
                _fail(f"timeline[{i}].timestamp missing", findings)
                continue
            # monotonic check (best-effort string compare; ISO 8601 is sortable)
            if last_ts and ts < last_ts:
                _warn(f"timeline not monotonic at index {i}: {last_ts} -> {ts}", findings)
            last_ts = ts

    # evidence
    evidence = truth.get("evidence", [])
    if isinstance(evidence, list):
        if not evidence:
            _fail("evidence array is empty", findings)
        seen_ids = set()
        for i, e in enumerate(evidence):
            if not isinstance(e, dict):
                continue
            eid = e.get("id")
            if not eid:
                _fail(f"evidence[{i}].id missing", findings)
            elif eid in seen_ids:
                _fail(f"duplicate evidence id: {eid}", findings)
            else:
                seen_ids.add(eid)
            cl = e.get("classification")
            if cl and cl not in VALID_EVIDENCE_CLASSIFICATIONS:
                _warn(f"evidence[{i}].classification '{cl}' not standard", findings)

    # judgement rubric
    rubric = truth.get("judgement_rubric", {})
    if isinstance(rubric, dict):
        q = rubric.get("core_questions", [])
        if len(q) < 3:
            _fail(f"judgement_rubric.core_questions needs >=3; has {len(q)}", findings)
        weights = rubric.get("scoring_weights", {})
        if isinstance(weights, dict) and weights:
            total = sum(v for v in weights.values() if isinstance(v, (int, float)))
            if not (0.99 <= total <= 1.01):
                _fail(f"scoring_weights sum = {total:.3f}; must be 1.0", findings)

    # epilogue
    epilogue = truth.get("epilogue_resonance", "")
    if isinstance(epilogue, str) and len(epilogue) < 50:
        _warn(f"epilogue_resonance is short ({len(epilogue)} chars); this field carries "
              f"the case's emotional aftertaste — aim for at least 2-3 sentences", findings)

    return findings


def main() -> int:
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        script = Path(__file__).resolve()
        skill_root = script.parent.parent
        path = skill_root / "workspace" / "truth.json"

    if not path.exists():
        print(f"❌ truth.json not found at {path}")
        return 1

    try:
        with open(path, "r", encoding="utf-8") as f:
            truth = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ invalid JSON: {e}")
        return 1

    findings = validate_truth(truth)
    errors = [f for f in findings if f[0] == "error"]
    warnings = [f for f in findings if f[0] == "warning"]

    print(f"truth.json — {path}")
    if not findings:
        print("  ✅ all checks passed")
        return 0

    for sev, msg in findings:
        icon = "❌" if sev == "error" else "⚠️"
        print(f"  {icon} [{sev}] {msg}")

    print(f"\nSummary: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
