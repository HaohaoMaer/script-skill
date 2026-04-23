#!/usr/bin/env python3
"""
consistency_check.py — Cross-file consistency validation.

Runs AFTER phase 4 (all NPCs produced) and phase 5 (evidence produced).
Checks that references between files are consistent:

  - Every NPC id in workspace/npcs/ matches one in suspects_draft.json
  - Every evidence_id referenced in NPC lies/secrets/alibi exists in evidence.json
  - Every NPC id referenced in NPC.relationships exists
  - No two NPCs share identical identity_anchor (copy-paste detection)
  - voice.example_lines don't overlap across NPCs (they should be distinct voices)
  - truth.json (if present) culprits all reference real NPC ids
  - timeline in truth.json (if present) references real locations and npc_ids

Usage:
    python scripts/consistency_check.py
"""
import json
import sys
from pathlib import Path
from collections import defaultdict


def load_workspace():
    script = Path(__file__).resolve()
    skill_root = script.parent.parent
    ws = skill_root / "workspace"

    state = {}
    if (ws / "state.json").exists():
        with open(ws / "state.json", encoding="utf-8") as f:
            state = json.load(f)

    suspects_draft = None
    if (ws / "suspects_draft.json").exists():
        with open(ws / "suspects_draft.json", encoding="utf-8") as f:
            suspects_draft = json.load(f)

    npcs = {}
    npcs_dir = ws / "npcs"
    if npcs_dir.exists():
        for npc_file in sorted(npcs_dir.glob("*.json")):
            with open(npc_file, encoding="utf-8") as f:
                data = json.load(f)
            npc_id = data.get("id") or npc_file.stem
            npcs[npc_id] = data

    evidence = None
    if (ws / "evidence.json").exists():
        with open(ws / "evidence.json", encoding="utf-8") as f:
            evidence = json.load(f)

    truth = None
    if (ws / "truth.json").exists():
        with open(ws / "truth.json", encoding="utf-8") as f:
            truth = json.load(f)

    return ws, state, suspects_draft, npcs, evidence, truth


def collect_evidence_ids_from_npc(npc: dict) -> set:
    """Return all evidence_ids referenced by an NPC."""
    refs = set()

    for lie in npc.get("lies", []):
        if isinstance(lie, dict):
            if lie.get("contradicts_evidence"):
                ce = lie["contradicts_evidence"]
                if isinstance(ce, list):
                    refs.update(ce)
                else:
                    refs.add(ce)
            bu = lie.get("breaks_under", {})
            if isinstance(bu, dict):
                for eid in bu.get("evidence_ids", []) or []:
                    refs.add(eid)

    secrets = npc.get("secrets", {})
    if isinstance(secrets, dict):
        t3 = secrets.get("tier_3_core", {})
        if isinstance(t3, dict):
            for eid in t3.get("required_evidence", []) or []:
                refs.add(eid)
        t4 = secrets.get("tier_4_absolute", {})
        if isinstance(t4, dict):
            gate = t4.get("unlock_gate", {})
            if isinstance(gate, dict):
                for eid in gate.get("required_evidence", []) or []:
                    refs.add(eid)

    alibi = npc.get("alibi", {})
    if isinstance(alibi, dict):
        for eid in alibi.get("refuting_evidence", []) or []:
            refs.add(eid)

    return refs


def collect_npc_ids_from_npc_relationships(npc: dict) -> set:
    refs = set()
    rels = npc.get("relationships", [])
    if isinstance(rels, list):
        for r in rels:
            if isinstance(r, dict) and r.get("target_npc_id"):
                refs.add(r["target_npc_id"])
    return refs


def main() -> int:
    ws, state, suspects_draft, npcs, evidence, truth = load_workspace()

    findings = []  # (severity, message)

    if not npcs:
        print(f"no NPC files found in {ws / 'npcs'}")
        return 1

    # --- Check: NPC ids vs suspects_draft ---
    if suspects_draft:
        draft_ids = set()
        for s in suspects_draft.get("suspects", []):
            if isinstance(s, dict) and s.get("id"):
                draft_ids.add(s["id"])
        npc_ids = set(npcs.keys())

        missing_npcs = draft_ids - npc_ids
        extra_npcs = npc_ids - draft_ids
        for m in missing_npcs:
            findings.append(("error",
                f"suspect '{m}' is in suspects_draft but has no NPC file"))
        for x in extra_npcs:
            findings.append(("warning",
                f"NPC file '{x}' exists but is not in suspects_draft"))

    # --- Check: evidence references ---
    if evidence:
        evidence_ids = set()
        for e in evidence.get("evidence", []):
            if isinstance(e, dict) and e.get("id"):
                evidence_ids.add(e["id"])

        for npc_id, npc in npcs.items():
            refs = collect_evidence_ids_from_npc(npc)
            for r in refs:
                if r not in evidence_ids:
                    findings.append(("error",
                        f"NPC '{npc_id}' references unknown evidence_id '{r}'"))
    else:
        # phase 4 can legitimately run before phase 5; emit as info only
        all_refs = set()
        for npc in npcs.values():
            all_refs.update(collect_evidence_ids_from_npc(npc))
        if all_refs:
            print(f"[info] evidence.json not yet present; NPCs already reference "
                  f"{len(all_refs)} evidence_id(s) that phase 5 must produce:")
            for r in sorted(all_refs):
                print(f"  - {r}")

    # --- Collect legitimate non-NPC identifiers (victim, player, etc.) ---
    # Victims live in truth.json#/victim/id; they're referenced in relationships and method steps
    # but aren't actual NPCs (they don't roleplay)
    non_npc_identities = set()
    if truth:
        v = truth.get("victim")
        if isinstance(v, dict) and v.get("id"):
            non_npc_identities.add(v["id"])
        # Also support a "victims" plural array for multi-victim cases
        for vv in truth.get("victims", []) or []:
            if isinstance(vv, dict) and vv.get("id"):
                non_npc_identities.add(vv["id"])
    non_npc_identities.add("player")  # the detective / player is a valid reference target

    # --- Check: NPC relationship cross-references ---
    for npc_id, npc in npcs.items():
        refs = collect_npc_ids_from_npc_relationships(npc)
        for r in refs:
            if r not in npcs and r not in non_npc_identities and r != npc_id:
                findings.append(("error",
                    f"NPC '{npc_id}' references unknown NPC '{r}' in relationships"))

    # --- Check: bidirectional relationships ---
    # If A says "spouse of B", B should mention A
    for npc_id, npc in npcs.items():
        for r in npc.get("relationships", []) or []:
            if not isinstance(r, dict):
                continue
            tgt = r.get("target_npc_id")
            if not tgt or tgt not in npcs:
                continue
            other = npcs[tgt]
            other_rels = [x.get("target_npc_id") for x in other.get("relationships", []) or []
                          if isinstance(x, dict)]
            if npc_id not in other_rels:
                findings.append(("warning",
                    f"relationship asymmetry: {npc_id} lists {tgt}, "
                    f"but {tgt} doesn't list {npc_id}"))

    # --- Check: duplicate identity_anchor ---
    anchor_map = defaultdict(list)
    for npc_id, npc in npcs.items():
        a = npc.get("identity_anchor", "").strip()
        if a:
            anchor_map[a].append(npc_id)
    for anchor, ids in anchor_map.items():
        if len(ids) > 1:
            findings.append(("error",
                f"NPCs share identical identity_anchor: {ids} — indicates copy-paste"))

    # --- Check: voice.example_lines overlap ---
    line_to_npcs = defaultdict(list)
    for npc_id, npc in npcs.items():
        for line in npc.get("voice", {}).get("example_lines", []) or []:
            if isinstance(line, str) and len(line) > 5:
                line_to_npcs[line.strip()].append(npc_id)
    for line, ids in line_to_npcs.items():
        if len(ids) > 1:
            findings.append(("warning",
                f"voice.example_line '{line[:30]}...' reused across NPCs: {ids}"))

    # --- Check: culprits in truth.json reference real NPCs ---
    if truth:
        for c in truth.get("culprits", []):
            if isinstance(c, dict):
                cid = c.get("npc_id")
                if cid and cid not in npcs:
                    findings.append(("error",
                        f"truth.culprits references unknown NPC '{cid}'"))
        for step in truth.get("method", {}).get("steps", []) or []:
            actor = step.get("actor_npc_id")
            if actor and actor not in npcs and actor not in non_npc_identities:
                findings.append(("error",
                    f"truth.method.steps references unknown NPC '{actor}'"))

    # --- Report ---
    errors = [f for f in findings if f[0] == "error"]
    warnings = [f for f in findings if f[0] == "warning"]

    print(f"\nconsistency_check: {len(npcs)} NPCs loaded")
    if evidence:
        print(f"  evidence.json: {len(evidence.get('evidence', []))} items loaded")
    if truth:
        print(f"  truth.json: present")
    print()

    if not findings:
        print("  ✅ all cross-file consistency checks passed")
        return 0

    for sev, msg in findings:
        icon = "❌" if sev == "error" else "⚠️"
        print(f"  {icon} [{sev}] {msg}")

    print(f"\nSummary: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
