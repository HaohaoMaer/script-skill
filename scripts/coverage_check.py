#!/usr/bin/env python3
"""
coverage_check.py — Enforce the Three-Clue Rule and related fairness checks.

For each critical_truth in workspace/evidence.json, verify at least 3 independent
evidence pieces with classification=truth_lead point_to that truth.

Also checks:
  - Every NPC tier-3 secret's required_evidence maps to real evidence
  - Every NPC tier-4 unlock_gate.required_evidence maps to real evidence
  - Every red herring has a non-empty resolvable_by array
  - Red herring count is in the 0.5x - 1.0x range of suspect count (warning only)

Usage:
    python scripts/coverage_check.py
"""
import json
import sys
from pathlib import Path
from collections import defaultdict


def load():
    script = Path(__file__).resolve()
    ws = script.parent.parent / "workspace"

    evidence = None
    if (ws / "evidence.json").exists():
        with open(ws / "evidence.json", encoding="utf-8") as f:
            evidence = json.load(f)

    truth = None
    if (ws / "truth.json").exists():
        with open(ws / "truth.json", encoding="utf-8") as f:
            truth = json.load(f)

    # Fallback: assemble an evidence-like view from truth.json when evidence.json
    # is not a separate file. truth.json#/evidence + truth.json#/core_conclusions
    # + truth.json#/red_herrings hold equivalent fields.
    if evidence is None and truth is not None:
        evidence = {
            "evidence": truth.get("evidence", []),
            "critical_truths": [
                {"id": c.get("id"), "statement": c.get("statement", "")}
                for c in truth.get("core_conclusions", []) or []
                if isinstance(c, dict)
            ],
            "red_herrings": truth.get("red_herrings", []),
        }

    npcs = {}
    npcs_dir = ws / "npcs"
    if npcs_dir.exists():
        for p in sorted(npcs_dir.glob("*.json")):
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            npcs[d.get("id") or p.stem] = d

    skeleton = None
    if (ws / "skeleton.json").exists():
        with open(ws / "skeleton.json", encoding="utf-8") as f:
            skeleton = json.load(f)

    return ws, evidence, npcs, skeleton


def extract_target_truths(evidence_item: dict) -> list:
    """Return list of truth/conclusion ids referenced in points_to.

    Supports two field naming conventions:
      - points_to[].target with "truth_*" prefix (older schema)
      - points_to[].target_conclusion_id with "concl_*" prefix (ground_truth_schema)
    """
    pt = evidence_item.get("points_to", [])
    truth_refs = []
    if isinstance(pt, list):
        for p in pt:
            if isinstance(p, dict):
                # ground_truth_schema.md uses target_conclusion_id
                t = p.get("target_conclusion_id") or p.get("target")
                if t and (str(t).startswith("truth_") or str(t).startswith("concl_")):
                    truth_refs.append(t)
    return truth_refs


def main() -> int:
    ws, evidence, npcs, skeleton = load()

    findings = []

    if not evidence:
        print(f"❌ evidence.json not found at {ws}/evidence.json and no truth.json "
              f"fallback — run phase 5 first")
        return 1

    ev_items = evidence.get("evidence", [])
    critical_truths = evidence.get("critical_truths", [])
    red_herrings = evidence.get("red_herrings", [])

    if not critical_truths:
        findings.append(("error",
            "evidence.json has no critical_truths; phase 5 must define >= 1"))

    # Build evidence id set and classification map
    ev_ids = set()
    ev_classification = {}
    for e in ev_items:
        if isinstance(e, dict) and e.get("id"):
            ev_ids.add(e["id"])
            ev_classification[e["id"]] = e.get("classification", "unknown")

    # --- Three-Clue Rule per critical truth ---
    truth_to_clues = defaultdict(list)
    for e in ev_items:
        if not isinstance(e, dict):
            continue
        if e.get("classification") != "truth_lead":
            continue
        for t in extract_target_truths(e):
            truth_to_clues[t].append(e["id"])

    for ct in critical_truths:
        if not isinstance(ct, dict):
            continue
        tid = ct.get("id")
        statement = ct.get("statement", "")
        clues = truth_to_clues.get(tid, [])
        if len(clues) < 3:
            findings.append(("error",
                f"critical_truth '{tid}' ({statement[:40]}...) has only "
                f"{len(clues)} truth_lead clue(s); need >= 3 (Three-Clue Rule). "
                f"Current clues: {clues}"))
        elif len(clues) < 4:
            findings.append(("warning",
                f"critical_truth '{tid}' has exactly 3 clues — the minimum. "
                f"Consider adding one more for safety margin."))

    # --- NPC secret evidence references ---
    for npc_id, npc in npcs.items():
        secrets = npc.get("secrets", {})
        if not isinstance(secrets, dict):
            continue
        t3 = secrets.get("tier_3_core", {})
        if isinstance(t3, dict):
            for req in t3.get("required_evidence", []) or []:
                if req not in ev_ids:
                    findings.append(("error",
                        f"NPC '{npc_id}' tier-3 secret requires evidence '{req}' "
                        f"which is not in evidence.json"))
        t4 = secrets.get("tier_4_absolute", {})
        if isinstance(t4, dict):
            gate = t4.get("unlock_gate", {})
            if isinstance(gate, dict):
                for req in gate.get("required_evidence", []) or []:
                    if req not in ev_ids:
                        findings.append(("error",
                            f"NPC '{npc_id}' tier-4 unlock_gate requires evidence "
                            f"'{req}' which is not in evidence.json"))

        # lies break conditions
        for i, lie in enumerate(npc.get("lies", []) or []):
            if not isinstance(lie, dict):
                continue
            bu = lie.get("breaks_under", {}) or {}
            for eid in bu.get("evidence_ids", []) or []:
                if eid not in ev_ids:
                    findings.append(("error",
                        f"NPC '{npc_id}' lie[{i}] references unknown evidence "
                        f"'{eid}' in breaks_under"))

    # --- Red herring resolvability ---
    for rh in red_herrings:
        if not isinstance(rh, dict):
            continue
        rid = rh.get("id", "<unnamed>")
        resolvable = rh.get("resolvable_by", [])
        if not resolvable:
            findings.append(("error",
                f"red_herring '{rid}' has no resolvable_by evidence; "
                f"player will never be able to disprove this false theory"))
        else:
            for eid in resolvable:
                if eid not in ev_ids:
                    findings.append(("error",
                        f"red_herring '{rid}' resolvable_by references unknown "
                        f"evidence '{eid}'"))

    # --- Red herring count ratio ---
    suspect_count = len(npcs)
    if skeleton:
        ss = skeleton.get("suspect_slot_plan", {})
        total = ss.get("total_count")
        if total:
            suspect_count = total
    rh_count = len(red_herrings)
    if suspect_count > 0:
        ratio = rh_count / suspect_count
        if ratio < 0.3:
            findings.append(("warning",
                f"red herring count ({rh_count}) is low for {suspect_count} suspects "
                f"(ratio {ratio:.2f}); case may be too easy"))
        elif ratio > 1.5:
            findings.append(("warning",
                f"red herring count ({rh_count}) is high for {suspect_count} suspects "
                f"(ratio {ratio:.2f}); players may feel frustrated"))

    # --- Report ---
    errors = [f for f in findings if f[0] == "error"]
    warnings = [f for f in findings if f[0] == "warning"]

    print(f"coverage_check:")
    print(f"  {len(ev_items)} evidence items, {len(critical_truths)} critical truths, "
          f"{len(red_herrings)} red herrings")
    print(f"  {len(npcs)} NPCs loaded")
    print()

    if not findings:
        print("  ✅ Three-Clue Rule satisfied; all secret/lie evidence refs valid; "
              "red herrings resolvable")
        return 0

    for sev, msg in findings:
        icon = "❌" if sev == "error" else "⚠️"
        print(f"  {icon} [{sev}] {msg}")

    print(f"\nSummary: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
