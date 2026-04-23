#!/usr/bin/env python3
"""
init_state.py — Initialize workspace/state.json for a detective case creation session.

Idempotent: if workspace/ and state.json already exist, leave them alone.
Creates the directory structure needed by the phase files.

Usage:
    python scripts/init_state.py
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def find_workspace_root() -> Path:
    """Locate the workspace/ directory, creating it alongside the skill if needed."""
    # Script lives at <skill>/scripts/init_state.py; workspace is at <skill>/workspace/
    script_path = Path(__file__).resolve()
    skill_root = script_path.parent.parent
    workspace = skill_root / "workspace"
    return workspace


def ensure_directory_structure(workspace: Path) -> None:
    """Create workspace/ and its subdirectories if missing."""
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "npcs").mkdir(exist_ok=True)
    (workspace / "review_reports").mkdir(exist_ok=True)
    (workspace / "handoff").mkdir(exist_ok=True)


def initial_state() -> dict:
    return {
        "phase": "not-started",
        "phase_history": [],
        "session_started_at": datetime.utcnow().isoformat() + "Z",
        "last_updated_at": datetime.utcnow().isoformat() + "Z",
        "case_id": None,
        "notes": (
            "Managed by the detective-case-creator skill. "
            "The 'phase' field drives the router in SKILL.md. "
            "Don't hand-edit unless you know what you're doing."
        ),
    }


def main() -> int:
    workspace = find_workspace_root()
    ensure_directory_structure(workspace)

    state_path = workspace / "state.json"

    if state_path.exists():
        with open(state_path, "r", encoding="utf-8") as f:
            state = json.load(f)
        print(f"[init_state] state.json already exists at {state_path}")
        print(f"[init_state] current phase: {state.get('phase', 'unknown')}")
        print(f"[init_state] last updated: {state.get('last_updated_at', 'unknown')}")
        return 0

    state = initial_state()
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

    print(f"[init_state] created fresh state.json at {state_path}")
    print(f"[init_state] phase: {state['phase']}")
    print(f"[init_state] workspace ready at {workspace}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
