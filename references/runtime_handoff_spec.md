# Runtime Handoff Specification

This document describes the interface contract between the `detective-case-creator` skill and downstream runtime systems. If you're building the AI interrogation runtime, the scoring agent, or a front-end for this skill's output, read this first.

## What this skill gives you

At the end of phase 7, the skill produces a complete package at `workspace/handoff/<case_id>/`:

```
<case_id>/
├── manifest.json
├── truth.json
├── script.md
├── dm_handbook.md
├── player_briefing.md
├── timeline.md
├── evidence_graph.md
├── evidence/
│   └── evidence.json
├── npcs/
│   └── npc_*.json  (one file per NPC)
└── README.md
```

Every file is plain text (UTF-8) — `.json` for machine-readable data, `.md` for human-readable narrative. No binary assets.

## File roles for each downstream component

### For an NPC roleplay agent

**Read these**:
- `npcs/<id>.json` — feed as part of the roleplay agent's context
- `evidence/evidence.json` — so the agent knows what the player might be holding

**Do NOT read**:
- `truth.json` — contains full case answer; would leak to the NPC
- `dm_handbook.md` — same reason
- Other NPCs' files — one subagent per NPC to preserve information compartmentalization

**Recommended subagent system prompt structure**:
```
You are playing <display_name>. Read your profile below and stay fully in character.

<paste npc_<id>.json as pretty-printed JSON>

Rules:
1. Every turn, silently re-read your `identity_anchor` to stabilize your voice.
2. Use the `voice.example_lines` as stylistic anchors for your speech.
3. `knowledge_scope.does_not_know` lists things you MUST NOT answer about.
   If asked, say some variant of "I don't know about that."
4. Your `secrets` have four tiers. tier_1 you volunteer. tier_2 requires rapport.
   tier_3 requires the specific evidence listed in `required_evidence`.
   tier_4 has an `unlock_gate` — all conditions must be satisfied.
5. Your `lies` list every false statement you make. The player can break each
   lie by presenting the evidence in `lies[].breaks_under.evidence_ids`.
6. The `guardrails.anti_social_engineering` block contains fixed responses to
   common player attacks. Quote these lines literally when triggered.
7. Track your composure internally per `pressure_response`. Let your
   answers degrade (per `thresholds`) as composure drops.
8. Never break character. If asked meta questions, use
   `guardrails.meta_question_response`.
```

### For a verdict scoring agent

**Read these**:
- `truth.json#/judgement_rubric` — the scoring rubric
- `truth.json#/culprits`, `#/motive`, `#/method`, `#/timeline` — reference answers
- `evidence/evidence.json` — to verify citations

**Do NOT read**:
- NPC profiles (unless verifying a cited NPC exists)
- Narrative prose files

**Recommended scoring flow**:
1. Player submits verdict (typically: who, why, how, optionally when/where and evidence citations).
2. For each question in `judgement_rubric.core_questions`, score per its `scoring_method`:
   - `exact_match`: compare against `correct_answer` and `acceptable_variants`
   - `semantic_similarity`: LLM compares player answer to correct answer, returns 0-1
   - `rubric_llm`: LLM grades against a rubric (provide prompt template in `scoring_agent_guidance`)
   - `keyword_coverage`: count overlap with key terms in `correct_answer`
3. Apply `weight` per question, sum to produce per-dimension scores.
4. Apply `scoring_weights` aggregation to produce total score.
5. Compare to `pass_threshold`.
6. Apply `partial_credit_rules`.

### For a game UI / front-end

**Read these**:
- `player_briefing.md` — the intro screen
- `evidence/evidence.json` (filter for `classification != "neutral_context"` to hide world-building flavor if desired; but showing them is also fine)
- `timeline.md` — if you want a player-visible timeline widget (filter by `public_knowledge: true` in truth.json timeline)
- `script.md` — for narrative framing if your UI reads scenes to the player

**Do NOT show the player**:
- `truth.json`
- `dm_handbook.md`
- `evidence_graph.md`
- Other NPC files directly (player interacts via roleplay agent, not by reading JSON)

## JSON schemas (summary)

Full schemas are in:
- NPC: `references/npc_schema.md`
- Truth: `references/ground_truth_schema.md`
- Evidence (subset of truth.evidence): `references/clue_design_principles.md`

Schema version is in `manifest.json#/schema_versions` and `truth.json#/schema_version`. Currently `1` for everything. Bump if the skill makes incompatible changes.

## Integrity and versioning

- `manifest.json` contains SHA256 checksums for every file.
- Downstream systems should verify checksums on load to detect tampering or corruption.
- If you edit any file after packaging, re-run `scripts/package_handoff.py` from the skill to regenerate the manifest.

## Common integration patterns

### Pattern 1: Single-agent runtime

One agent that plays *all* NPCs by swapping profiles per interrogation target.
- Risk: information bleed between NPCs. The agent might remember something NPC A said while playing NPC B.
- Mitigation: start a fresh conversation (fresh context) per NPC interrogation.

### Pattern 2: Per-NPC subagents

One subagent per NPC, each with only its own profile.
- Better isolation.
- Requires orchestration: a parent agent routes player queries to the right subagent.
- This is the architecture the schema is designed for.

### Pattern 3: Mixed

Runtime has per-NPC subagents for interrogation, plus a "narrator" agent that handles scene transitions, evidence presentation, and general Q&A. The narrator reads `script.md` and `evidence.json` but not `truth.json`.

## What the skill doesn't provide

- **Game loop / session state** — you manage this (which NPCs have been interrogated, what evidence is revealed, composure tracking).
- **UI** — this skill is content-only.
- **Multiplayer coordination** — if you support multiple players sharing a case, you handle that.
- **Scoring implementation** — the rubric is data; you run the scoring.
- **Real-time physics** — no simulation of the case world beyond what the scripts describe.

## Versioning and updates

If the creator user re-enters the skill and goes through phases again (e.g., fixing a bug they discovered in playtest), they produce a *new* handoff package with the same `case_id` but a newer `locked_at` timestamp. Downstream systems should either:
- Treat each handoff as a new version (preferred — use `locked_at` as the version tag)
- Diff against the prior version to identify what changed

## Questions / debugging

If `validate_npc.py`, `validate_truth.py`, or `package_handoff.py --verify` emit warnings you want the downstream system to act on, those warnings typically indicate either:
1. Content that's incomplete but playable (e.g., "tier-3 secret has no required_evidence" — means players can't extract it, which may be intentional for a low-intensity NPC).
2. Design choices the creator opted into (e.g., "one lie has no evidence break" — the creator may have wanted an undisprovable lie for atmosphere).

Downstream systems should *not* reject the package on warnings; they should surface them in tooling for the creator to review.
