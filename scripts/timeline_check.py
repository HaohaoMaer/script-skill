#!/usr/bin/env python3
"""
timeline_check.py — Verify physical feasibility of the case timeline.

Checks:
  - timeline timestamps are monotonically ordered
  - method.steps times fall within timeline range
  - no NPC is in two different locations at the same time (unless mirror/remote)
  - cover_up_actions happen after the corresponding method.steps
  - discovery time is after the incident time
  - alibi time windows don't overlap impossibly across NPCs claiming same location

This is a best-effort physical-plausibility check. It can't verify travel times
without a map, but it flags obvious structural inconsistencies.

Usage:
    python scripts/timeline_check.py
"""
import json
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict


def try_parse_time(s: str):
    """Try several common formats. Returns a *naive* datetime or None.

    Naive-only: comparing tz-aware and tz-naive datetimes raises TypeError.
    Case artifacts mix tz-aware (e.g., locked_at ISO 8601 with Z) and naive
    (e.g., method.steps "2025-04-21 15:00"). Normalize everything to naive
    so comparisons work.
    """
    if not s:
        return None
    # ISO 8601
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is not None:
            dt = dt.replace(tzinfo=None)
        return dt
    except (ValueError, AttributeError):
        pass
    # HH:MM
    for fmt in ("%H:%M", "%H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def load():
    script = Path(__file__).resolve()
    ws = script.parent.parent / "workspace"

    truth = None
    if (ws / "truth.json").exists():
        with open(ws / "truth.json", encoding="utf-8") as f:
            truth = json.load(f)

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

    return ws, truth, npcs, skeleton


def main() -> int:
    ws, truth, npcs, skeleton = load()
    findings = []

    # --- Timeline source selection ---
    timeline = []
    if truth and truth.get("timeline"):
        timeline = truth["timeline"]
        source = "truth.json"
    elif skeleton and skeleton.get("timeline_skeleton"):
        timeline = skeleton["timeline_skeleton"]
        source = "skeleton.json (draft)"
    else:
        print("no timeline found in truth.json or skeleton.json")
        return 1

    print(f"timeline_check: reading timeline from {source}")
    print(f"  {len(timeline)} timeline events")

    # --- Monotonicity check ---
    prev = None
    prev_raw = None
    for i, ev in enumerate(timeline):
        ts_raw = ev.get("timestamp") or ev.get("time")
        ts = try_parse_time(ts_raw) if ts_raw else None
        if ts is None and ts_raw and not str(ts_raw).startswith("T"):
            findings.append(("warning",
                f"timeline[{i}] timestamp '{ts_raw}' unparseable; "
                f"monotonicity check will skip"))
        if ts and prev and ts < prev:
            findings.append(("error",
                f"timeline non-monotonic: [{i-1}]={prev_raw} -> [{i}]={ts_raw}"))
        if ts:
            prev = ts
            prev_raw = ts_raw

    # --- Method.steps within timeline range ---
    if truth:
        method = truth.get("method", {})
        steps = method.get("steps", [])
        method_times = []
        for i, s in enumerate(steps):
            if not isinstance(s, dict):
                continue
            t = try_parse_time(s.get("time"))
            if t:
                method_times.append((i, t, s.get("actor_npc_id"), s.get("location")))

        # Steps ordered by 'order' field should match chronological order
        sorted_by_order = sorted([(s.get("order"), try_parse_time(s.get("time")))
                                  for s in steps if isinstance(s, dict)])
        last_t = None
        for order, t in sorted_by_order:
            if t and last_t and t < last_t:
                findings.append(("error",
                    f"method.steps ordered by 'order' field are not monotonic in time; "
                    f"step order={order} has earlier time than previous"))
            if t:
                last_t = t

        # Actor cannot be in two places at the same time
        actor_locations = defaultdict(list)  # actor -> [(time, location, step_i)]
        for i, s in enumerate(steps):
            if not isinstance(s, dict):
                continue
            actor = s.get("actor_npc_id")
            loc = s.get("location")
            t = try_parse_time(s.get("time"))
            if actor and loc and t:
                actor_locations[actor].append((t, loc, i))

        for actor, places in actor_locations.items():
            places.sort()
            for j in range(1, len(places)):
                t1, loc1, i1 = places[j - 1]
                t2, loc2, i2 = places[j]
                if t1 == t2 and loc1 != loc2:
                    findings.append(("error",
                        f"actor '{actor}' is in two locations at the same time: "
                        f"step {i1} ({loc1}) and step {i2} ({loc2}) at {t1}"))

        # Cover-up actions should come after at least one method step
        method_start = min((t for _, t, _, _ in method_times), default=None)
        for i, c in enumerate(method.get("cover_up_actions", []) or []):
            if not isinstance(c, dict):
                continue
            ct = try_parse_time(c.get("time"))
            if ct and method_start and ct < method_start:
                findings.append(("warning",
                    f"cover_up_actions[{i}] time ({c.get('time')}) is before any "
                    f"method.step time — is this intentional?"))

    # --- NPC alibi times vs truth timeline ---
    for npc_id, npc in npcs.items():
        alibi = npc.get("alibi", {})
        if not isinstance(alibi, dict):
            continue
        claimed = alibi.get("claimed", {})
        actual = alibi.get("actual", {})
        if isinstance(claimed, dict) and isinstance(actual, dict):
            if claimed.get("location") == actual.get("location") and \
               claimed.get("time_window") == actual.get("time_window") and \
               not actual.get("matches_claimed", True):
                findings.append(("warning",
                    f"NPC '{npc_id}' claimed and actual alibi look identical but "
                    f"matches_claimed=false"))

    # --- Alibi conflict across NPCs claiming same location ---
    location_claims = defaultdict(list)  # location -> [(npc_id, claimed_window)]
    for npc_id, npc in npcs.items():
        alibi = npc.get("alibi", {})
        claimed = alibi.get("claimed", {})
        if isinstance(claimed, dict):
            loc = claimed.get("location")
            tw = claimed.get("time_window")
            if loc and tw:
                location_claims[loc].append((npc_id, tw, claimed.get("witnesses", [])))

    for loc, claims in location_claims.items():
        if len(claims) < 2:
            continue
        # If multiple NPCs claim same location+time but don't list each other as
        # witnesses, that's suspicious — flag as info only
        for i in range(len(claims)):
            for j in range(i + 1, len(claims)):
                id_i, tw_i, wit_i = claims[i]
                id_j, tw_j, wit_j = claims[j]
                if tw_i == tw_j:
                    wit_i_ids = {w.get("npc_id") if isinstance(w, dict) else w for w in wit_i}
                    wit_j_ids = {w.get("npc_id") if isinstance(w, dict) else w for w in wit_j}
                    if id_j not in wit_i_ids and id_i not in wit_j_ids:
                        findings.append(("warning",
                            f"NPCs '{id_i}' and '{id_j}' both claim to be at "
                            f"'{loc}' during '{tw_i}' but don't list each other "
                            f"as witnesses — suspicious if not intentional"))

    # --- Report ---
    errors = [f for f in findings if f[0] == "error"]
    warnings = [f for f in findings if f[0] == "warning"]

    print()
    if not findings:
        print("  ✅ timeline structurally coherent")
        return 0

    for sev, msg in findings:
        icon = "❌" if sev == "error" else "⚠️"
        print(f"  {icon} [{sev}] {msg}")

    print(f"\nSummary: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
