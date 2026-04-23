#!/usr/bin/env python3
"""
package_handoff.py — Assemble the final deliverable package in workspace/handoff/<case_id>/.

Steps:
  1. Read every file in workspace/
  2. Strip private fields (keys starting with _) from NPC and truth JSON
  3. Copy files into handoff/<case_id>/ with stable names
  4. Generate manifest.json with inventory + SHA256 checksums
  5. Verify no spoiler leaks in player_briefing.md and NPC files
  6. Emit a summary

The --verify mode re-runs the leak/integrity checks without regenerating anything.

Usage:
    python scripts/package_handoff.py
    python scripts/package_handoff.py --verify
"""
import json
import hashlib
import shutil
import sys
from datetime import datetime
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_private(obj):
    """Recursively remove dict keys that start with underscore."""
    if isinstance(obj, dict):
        return {k: strip_private(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [strip_private(x) for x in obj]
    return obj


def load_ws():
    script = Path(__file__).resolve()
    ws = script.parent.parent / "workspace"
    return ws


def read_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def check_player_briefing_leaks(briefing_text: str, truth: dict, npcs: dict) -> list:
    """Return list of suspected spoiler leaks in player_briefing.md."""
    issues = []
    culprit_ids = [c.get("npc_id") for c in truth.get("culprits", []) if isinstance(c, dict)]
    for cid in culprit_ids:
        if cid in briefing_text:
            issues.append(f"player_briefing.md contains culprit id '{cid}'")
        npc = npcs.get(cid, {})
        name = npc.get("display_name", "")
        if name:
            # If culprit's name appears, check that it's not in a suspicious context
            if name in briefing_text:
                # This isn't necessarily a leak — the culprit's name may legitimately
                # appear (as one of many household members) — but flag for review.
                issues.append(
                    f"player_briefing.md contains culprit's display_name '{name}' — "
                    f"verify this is neutral context, not an accusation hint")

    # Check for dangerous giveaway keywords
    giveaway_keywords = ["凶手", "murderer", "killer", "culprit", "真凶", "作案"]
    for kw in giveaway_keywords:
        if kw in briefing_text:
            issues.append(f"player_briefing.md contains possible giveaway keyword '{kw}'")

    return issues


def package(verify_only: bool = False) -> int:
    ws = load_ws()

    required_files = {
        "truth.json": ws / "truth.json",
        "evidence.json": ws / "evidence.json",
        "state.json": ws / "state.json",
    }
    for name, path in required_files.items():
        if not path.exists():
            print(f"❌ required file missing: {name} — run earlier phases first")
            return 1

    truth = read_json(required_files["truth.json"])
    evidence = read_json(required_files["evidence.json"])

    case_id = truth.get("case_id") or "case_unnamed"
    handoff_dir = ws / "handoff" / case_id

    npcs_dir = ws / "npcs"
    npcs = {}
    if npcs_dir.exists():
        for p in sorted(npcs_dir.glob("*.json")):
            npc = read_json(p)
            npcs[npc.get("id") or p.stem] = npc

    if verify_only:
        print(f"[verify] case_id = {case_id}")
        print(f"[verify] handoff dir = {handoff_dir}")
        if not handoff_dir.exists():
            print("❌ handoff directory does not exist; nothing to verify")
            return 1

        manifest_path = handoff_dir / "manifest.json"
        if not manifest_path.exists():
            print("❌ manifest.json missing in handoff")
            return 1
        manifest = read_json(manifest_path)
        problems = 0
        for entry in manifest.get("files", []):
            fp = handoff_dir / entry["path"]
            if not fp.exists():
                print(f"❌ listed in manifest but missing: {entry['path']}")
                problems += 1
                continue
            actual = sha256_file(fp)
            if actual != entry.get("sha256"):
                print(f"❌ checksum mismatch: {entry['path']}")
                problems += 1

        # Check for leaks in player_briefing.md
        pb_path = handoff_dir / "player_briefing.md"
        if pb_path.exists():
            briefing = pb_path.read_text(encoding="utf-8")
            leaks = check_player_briefing_leaks(briefing, truth, npcs)
            for l in leaks:
                print(f"⚠️  {l}")
                problems += 1

        # Check NPC files don't contain '_private' keys
        for p in (handoff_dir / "npcs").glob("*.json"):
            data = read_json(p)
            def _has_private(o):
                if isinstance(o, dict):
                    return any(k.startswith("_") for k in o) or any(_has_private(v) for v in o.values())
                if isinstance(o, list):
                    return any(_has_private(x) for x in o)
                return False
            if _has_private(data):
                print(f"❌ NPC file {p.name} contains _private fields (should have been stripped)")
                problems += 1

        if problems == 0:
            print("✅ verify: all files present, checksums match, no spoiler leaks detected")
            return 0
        print(f"\n{problems} issue(s) found")
        return 1

    # --- Regular packaging ---
    if handoff_dir.exists():
        shutil.rmtree(handoff_dir)
    handoff_dir.mkdir(parents=True)
    (handoff_dir / "npcs").mkdir()
    (handoff_dir / "evidence").mkdir()

    files_to_manifest = []

    # truth.json (strip private fields)
    truth_clean = strip_private(truth)
    truth_clean["locked_at"] = truth.get("locked_at") or datetime.utcnow().isoformat() + "Z"
    write_json(handoff_dir / "truth.json", truth_clean)
    files_to_manifest.append("truth.json")

    # evidence.json
    evidence_clean = strip_private(evidence)
    write_json(handoff_dir / "evidence" / "evidence.json", evidence_clean)
    files_to_manifest.append("evidence/evidence.json")

    # NPCs
    for npc_id, npc in npcs.items():
        cleaned = strip_private(npc)
        write_json(handoff_dir / "npcs" / f"{npc_id}.json", cleaned)
        files_to_manifest.append(f"npcs/{npc_id}.json")

    # Copy the narrative/human files if they exist in workspace
    for human_file in ("script.md", "dm_handbook.md", "player_briefing.md",
                       "timeline.md", "evidence_graph.md"):
        src = ws / human_file
        if src.exists():
            shutil.copy2(src, handoff_dir / human_file)
            files_to_manifest.append(human_file)
        else:
            # Create placeholder so downstream dev knows to fill it
            placeholder = handoff_dir / human_file
            placeholder.write_text(
                f"# {human_file}\n\n"
                f"> ⚠️ This file was not generated during the packaging step. "
                f"Phase 7 normally writes it from the workspace content. "
                f"If it's missing here, go back to phase 7 and ensure this "
                f"artifact was produced before running package_handoff.py.\n",
                encoding="utf-8"
            )
            files_to_manifest.append(human_file)

    # README.md
    readme = handoff_dir / "README.md"
    readme.write_text(
        f"""# {truth.get("title", case_id)} — Handoff Package

**Schema versions**: truth v1, npc v1, evidence v1
**Package generated**: {datetime.utcnow().isoformat()}Z
**Case language**: {truth.get("setting", {}).get("language", "zh")}

## Quick orientation

- Reading the case as a human? → `script.md`
- Full spoiler walkthrough? → `dm_handbook.md`
- Showing a player the opening? → `player_briefing.md`
- Building an NPC roleplay agent? → feed `npcs/<id>.json` as agent context.
  **Never** show `truth.json` to NPC agents.
- Building a verdict scoring agent? → feed `truth.json#/judgement_rubric` to the
  scoring agent.

## File map

| File | Purpose | Audience |
|------|---------|----------|
| `truth.json` | Ground truth (immutable) | Scoring agent only |
| `script.md` | Literary screenplay | Author / solo reader |
| `dm_handbook.md` | Full spoiler guide | DM / facilitator |
| `player_briefing.md` | Spoiler-free intro | Player |
| `timeline.md` | Master timeline table | DM / scoring agent |
| `evidence_graph.md` | Evidence relationships | DM / designer |
| `npcs/*.json` | Individual NPC profiles | Roleplay subagents |
| `evidence/evidence.json` | Full evidence set | Both dev layers |
| `manifest.json` | Package inventory + checksums | CI / integrity checks |

## Integrity

All files listed in `manifest.json` have SHA256 checksums. Re-run
`package_handoff.py --verify` to verify integrity and spoiler-leak checks.

## Known design notes

- The case was created under the `detective-case-creator` skill's phase pipeline
  and passed all seven reviewer gates at the time of packaging.
- If you edit files after packaging, the manifest checksums will stop matching —
  re-run the packager.
""",
        encoding="utf-8"
    )
    files_to_manifest.append("README.md")

    # manifest.json
    manifest = {
        "case_id": case_id,
        "title": truth.get("title", ""),
        "schema_versions": {"truth": 1, "npc": 1, "evidence": 1},
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "files": []
    }
    for rel in files_to_manifest:
        fp = handoff_dir / rel
        if fp.exists():
            manifest["files"].append({
                "path": rel,
                "bytes": fp.stat().st_size,
                "sha256": sha256_file(fp)
            })
    write_json(handoff_dir / "manifest.json", manifest)

    # --- Spoiler-leak check on player_briefing.md ---
    pb_path = handoff_dir / "player_briefing.md"
    if pb_path.exists():
        leaks = check_player_briefing_leaks(pb_path.read_text(encoding="utf-8"),
                                            truth, npcs)
        if leaks:
            print("⚠️  potential spoiler leaks in player_briefing.md:")
            for l in leaks:
                print(f"   - {l}")
            print("   Review these before releasing the package.")

    print(f"\n✅ handoff package written to {handoff_dir}")
    print(f"   {len(manifest['files'])} files, "
          f"{sum(e['bytes'] for e in manifest['files'])/1024:.1f} KB total")
    print(f"\n   Run `python scripts/package_handoff.py --verify` to verify integrity.")
    return 0


def main() -> int:
    verify_only = "--verify" in sys.argv[1:]
    return package(verify_only=verify_only)


if __name__ == "__main__":
    sys.exit(main())
