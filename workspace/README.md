# workspace/ — runtime state directory

This directory is **empty by design** in the fresh skill distribution. It becomes populated when the skill runs:

- `state.json` — the phase-state machine. Created by `scripts/init_state.py` on first run. Tracks which phase the case is currently in, the case_id, and the session timeline. The router in `SKILL.md` reads this to know what to do next.

- `intake.json` — created at the end of phase 1 (Intake). Holds the user's answers to the 10-question questionnaire.

- `skeleton.json` — created at the end of phase 2 (Skeleton). Holds the core case structure: premise, victim concept, suspect count, high-level arc.

- `suspects_draft.json` — created at the end of phase 3 (Suspects). Holds the suspect sketches before full NPC profile generation.

- `npcs/*.json` — populated during phase 4 (NPC Profiles). One file per NPC, matching the schema in `references/npc_schema.md`.

- `evidence.json` — created at the end of phase 5 (Evidence). Holds the evidence graph, clue → conclusion mappings, and red herrings. (Can also be embedded in `truth.json` for simpler cases; see the example at `assets/example_case/truth.json`.)

- `truth.json` — created and locked at the end of phase 6 (Truth Lock). The ground-truth canonical record. Once `_locked: true`, do not edit.

- `review_reports/*.json` — one file per reviewer (0 through 6), created during phase 6.

- `handoff/<case_id>/` — created at the end of phase 7 (Handoff). Contains the final deliverable package: `truth.json`, `npcs/`, `player_briefing.md`, `script.md`, `dm_handbook.md`, `timeline.md`, `evidence_graph.md`.

- `overrides.json` — optional, created manually by the user or by the skill during review loops. Records deliberate rule-breaks (e.g., using a "dead trick" with in-fiction justification).

## Do not hand-edit during a session

The phase files manage these artifacts carefully. Hand-editing can put the state machine and the artifacts out of sync.

If you want to restart a case from scratch, delete everything in this directory except this README, then invoke the skill — `init_state.py` will rebuild the skeleton.
