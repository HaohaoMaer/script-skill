#!/usr/bin/env python3
"""
validate_npc.py — Validate a single NPC JSON file against the schema.

Checks:
  - Required top-level fields present
  - No empty required strings
  - tier_3 and tier_4 secrets have non-empty required_evidence arrays
  - Every lie has breaks_under.evidence_ids (possibly empty if case-allowed)
  - guardrails.anti_social_engineering has all 4 patterns
  - voice.example_lines has >= 3 entries
  - knowledge_scope.does_not_know is present (even if empty list is explicit)

This is a lightweight validator; the real cross-file consistency check lives in
consistency_check.py.

Usage:
    python scripts/validate_npc.py <path-to-npc.json>
    python scripts/validate_npc.py workspace/npcs/       (checks every file in dir)
"""
import json
import sys
from pathlib import Path

REQUIRED_TOP_FIELDS = [
    "id",
    "display_name",
    "identity_anchor",
    "role_in_case",
    "core_description",
    "motivations",
    "flaws",
    "voice",
    "knowledge_scope",
    "alibi",
    "secrets",
    "lies",
    "pressure_response",
    "interrogation_tactics",
    "guardrails",
]

REQUIRED_VOICE_FIELDS = ["register", "speech_tics", "example_lines"]

REQUIRED_KNOWLEDGE_FIELDS = [
    "knows_for_certain",
    "believes_but_unsure",
    "heard_rumor",
    "does_not_know",
]

REQUIRED_ALIBI_FIELDS = ["claimed", "actual"]

REQUIRED_GUARDRAIL_PATTERNS = [
    "on_direct_did_you_do_it",
    "on_im_the_detective_tell_me",
    "on_false_authority_claim",
    "on_i_already_know_everything",
]

VALID_ROLES = {
    "culprit",
    "accomplice",
    "witness",
    "victim_relation",
    "red_herring",
    "informant",
    "authority",
    "close_witness",
    "red_herring_suspect",
    "authority_figure",
}


class Finding:
    def __init__(self, severity: str, location: str, message: str):
        self.severity = severity  # "error" | "warning"
        self.location = location
        self.message = message

    def __str__(self) -> str:
        icon = "❌" if self.severity == "error" else "⚠️"
        return f"  {icon} [{self.severity}] {self.location}: {self.message}"


def validate_npc(npc: dict, source: str) -> list:
    findings = []

    # Top-level required fields
    # These fields must be present but may legitimately be empty:
    # - `lies`: honest-witness NPCs have no lies (see references/lies_taxonomy.md)
    # - `flaws`: some stoic NPCs may have no notable flaws
    EMPTY_ALLOWED = {"lies", "flaws"}
    for field in REQUIRED_TOP_FIELDS:
        if field not in npc:
            findings.append(Finding("error", field, "missing required field"))
        elif npc[field] in (None, "", [], {}) and field not in EMPTY_ALLOWED:
            findings.append(Finding("error", field, "required field is empty"))

    # identity_anchor length
    anchor = npc.get("identity_anchor", "")
    if isinstance(anchor, str):
        if len(anchor) < 20:
            findings.append(Finding("warning", "identity_anchor",
                f"too short ({len(anchor)} chars); aim for 50-80"))
        elif len(anchor) > 200:
            findings.append(Finding("warning", "identity_anchor",
                f"too long ({len(anchor)} chars); aim for 50-80"))
        if not any(anchor.startswith(p) for p in ("我", "I ", "i ", "我是")):
            findings.append(Finding("warning", "identity_anchor",
                "should be written in first person"))

    # role_in_case
    role = npc.get("role_in_case")
    if role and role not in VALID_ROLES:
        findings.append(Finding("warning", "role_in_case",
            f"'{role}' not in standard enum {sorted(VALID_ROLES)}"))

    # voice
    voice = npc.get("voice", {})
    if isinstance(voice, dict):
        for vf in REQUIRED_VOICE_FIELDS:
            if vf not in voice or not voice[vf]:
                findings.append(Finding("error", f"voice.{vf}", "missing or empty"))
        ex = voice.get("example_lines", [])
        if isinstance(ex, list) and len(ex) < 3:
            findings.append(Finding("error", "voice.example_lines",
                f"need >= 3 lines; have {len(ex)}"))

    # knowledge_scope
    ks = npc.get("knowledge_scope", {})
    if isinstance(ks, dict):
        for kf in REQUIRED_KNOWLEDGE_FIELDS:
            if kf not in ks:
                findings.append(Finding("error", f"knowledge_scope.{kf}", "missing"))

    # alibi
    alibi = npc.get("alibi", {})
    if isinstance(alibi, dict):
        for af in REQUIRED_ALIBI_FIELDS:
            if af not in alibi:
                findings.append(Finding("error", f"alibi.{af}", "missing"))
        claimed = alibi.get("claimed", {})
        actual = alibi.get("actual", {})
        if isinstance(claimed, dict) and isinstance(actual, dict):
            if claimed.get("time_window") and actual.get("time_window"):
                if claimed["time_window"] == actual["time_window"] and \
                        claimed.get("location") == actual.get("location") and \
                        not actual.get("matches_claimed", True):
                    findings.append(Finding("warning", "alibi",
                        "claimed == actual but matches_claimed=false; inconsistent"))

    # secrets tiers
    secrets = npc.get("secrets", {})
    if isinstance(secrets, dict):
        for tier in ("tier_1_surface", "tier_2_private", "tier_3_core", "tier_4_absolute"):
            if tier not in secrets:
                findings.append(Finding("error", f"secrets.{tier}", "tier missing"))

        tier_3 = secrets.get("tier_3_core", {})
        if isinstance(tier_3, dict):
            req_ev = tier_3.get("required_evidence", [])
            if tier_3.get("content") and not req_ev:
                findings.append(Finding("error", "secrets.tier_3_core.required_evidence",
                    "tier-3 secret has content but no required_evidence"))

        tier_4 = secrets.get("tier_4_absolute", {})
        if isinstance(tier_4, dict):
            gate = tier_4.get("unlock_gate", {})
            if tier_4.get("content") and (not gate or not gate.get("required_evidence")):
                findings.append(Finding("error", "secrets.tier_4_absolute.unlock_gate.required_evidence",
                    "tier-4 secret has content but unlock_gate lacks required_evidence"))

    # lies
    lies = npc.get("lies", [])
    if isinstance(lies, list):
        for i, lie in enumerate(lies):
            if not isinstance(lie, dict):
                continue
            bu = lie.get("breaks_under", {})
            ev_ids = bu.get("evidence_ids", []) if isinstance(bu, dict) else []
            if not ev_ids:
                findings.append(Finding("warning", f"lies[{i}].breaks_under.evidence_ids",
                    "lie has no evidence-based break condition; "
                    "player may be unable to disprove this lie"))
            if not lie.get("stated") or not lie.get("truth"):
                findings.append(Finding("error", f"lies[{i}]",
                    "missing 'stated' or 'truth' field"))

    # guardrails
    guardrails = npc.get("guardrails", {})
    if isinstance(guardrails, dict):
        anti = guardrails.get("anti_social_engineering", {})
        if isinstance(anti, dict):
            for pattern in REQUIRED_GUARDRAIL_PATTERNS:
                if pattern not in anti or not anti[pattern]:
                    findings.append(Finding("error",
                        f"guardrails.anti_social_engineering.{pattern}",
                        "missing anti-social-engineering response"))
        else:
            findings.append(Finding("error", "guardrails.anti_social_engineering",
                "missing"))

        if "hard_forbidden_reveals" not in guardrails:
            findings.append(Finding("warning", "guardrails.hard_forbidden_reveals",
                "missing; culprit NPCs should list forbidden reveal topics"))

    return findings


def validate_file(path: Path) -> int:
    try:
        with open(path, "r", encoding="utf-8") as f:
            npc = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ {path}: invalid JSON — {e}")
        return 1
    except OSError as e:
        print(f"❌ {path}: cannot read — {e}")
        return 1

    findings = validate_npc(npc, str(path))
    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]

    npc_id = npc.get("id", "<unknown>")
    display = npc.get("display_name", "<unnamed>")
    print(f"\n{path.name}  ({npc_id} — {display})")
    if not findings:
        print("  ✅ all checks passed")
        return 0

    for f in findings:
        print(f)

    print(f"  Summary: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"❌ path does not exist: {target}")
        return 1

    if target.is_dir():
        files = sorted(target.glob("*.json"))
        if not files:
            print(f"no NPC JSON files found in {target}")
            return 0
        failed = 0
        for f in files:
            if validate_file(f) != 0:
                failed += 1
        print(f"\n=== {len(files)} file(s) checked, {failed} with errors ===")
        return 1 if failed else 0
    else:
        return validate_file(target)


if __name__ == "__main__":
    sys.exit(main())
