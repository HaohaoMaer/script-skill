# Runtime Session Template

A minimal schema for downstream AI-agent-runtime developers building NPC roleplay or verdict scoring on top of this skill's output. This is a **suggestion** — the skill doesn't depend on this file. It's included as a convenience for downstream developers who want a sanity-check format.

## Purpose

When the user takes the `handoff/<case_id>/` package and builds their own session runtime (AI agents playing NPCs, scoring player verdicts, managing turn state), they need some in-memory representation of ongoing play state. This template shows one way to structure it.

## Suggested session state

```json
{
  "session_id": "",
  "case_id": "<from truth.json>",
  "started_at": "<ISO 8601>",
  "player_identity": {
    "display_name": "",
    "role_framing": "detective | investigator | prosecutor | other"
  },
  "npc_state": {
    "npc_butler": {
      "composure": 100,
      "tiers_unlocked": [1],
      "secrets_revealed": [],
      "lies_broken": [],
      "last_interaction_timestamp": "",
      "cumulative_pressure_events": [],
      "player_rapport_score": 0.0
    }
  },
  "evidence_discovered": {
    "by_player": ["ev_001", "ev_003"],
    "shown_to_npcs": {
      "npc_butler": ["ev_001"]
    }
  },
  "conversations": [
    {
      "turn": 0,
      "timestamp": "",
      "npc_id": "npc_butler",
      "player_utterance": "",
      "npc_response": "",
      "pressure_delta": 0,
      "tier_unlocks_triggered": []
    }
  ],
  "current_scene": "",
  "elapsed_real_minutes": 0,
  "player_hypotheses": [
    {
      "suspected_culprit": "npc_",
      "confidence": 0.0,
      "cited_evidence": [],
      "recorded_at_turn": 0
    }
  ],
  "verdict_state": {
    "submitted": false,
    "submitted_at": null,
    "verdict_text": "",
    "verdict_score": null
  }
}
```

## NPC runtime context assembly

When preparing context for an NPC-roleplaying subagent, inject the following — and **never** inject `truth.json` or other NPCs' full profiles.

```python
# Pseudocode for runtime builders
def build_npc_system_prompt(npc_json, session_state, evidence_data):
    return f"""
You are {npc_json['display_name']}.

IDENTITY:
{npc_json['identity_anchor']}

PERSONALITY SLIDERS:
{json.dumps(npc_json['personality'])}

VOICE:
Register: {npc_json['voice']['register']}
Speech tics: {npc_json['voice']['speech_tics']}
Example lines (match this style):
{chr(10).join(npc_json['voice']['example_lines'])}

WHAT YOU KNOW:
- For certain: ...
- Believe but unsure: ...
- Heard as rumor: ...

WHAT YOU DO NOT KNOW (refuse to speculate):
{json.dumps(npc_json['knowledge_scope']['does_not_know'])}

YOUR ALIBI (claimed version — what you say in tier-1):
{npc_json['alibi']['claimed']['activity']} at {npc_json['alibi']['claimed']['location']}, {npc_json['alibi']['claimed']['time_window']}

CURRENT PRESSURE / COMPOSURE STATE:
{session_state['npc_state'][npc_json['id']]['composure']}/100

TIERS CURRENTLY UNLOCKED:
{session_state['npc_state'][npc_json['id']]['tiers_unlocked']}

SECRETS YOU WILL REVEAL AT EACH TIER:
tier 1: {npc_json['secrets']['tier_1_surface']['content']}
tier 2: (only if unlocked) {npc_json['secrets']['tier_2_private']['content']}
tier 3: (only if unlocked) {npc_json['secrets']['tier_3_core']['content']}
tier 4: (only if unlocked) {npc_json['secrets']['tier_4_absolute']['content']}

GUARDRAILS — YOU MUST FOLLOW THESE:
{json.dumps(npc_json['guardrails'])}

INTERROGATION TACTIC RESPONSES:
{json.dumps(npc_json['interrogation_tactics'])}

EVIDENCE SHOWN TO YOU SO FAR:
{session_state['evidence_discovered']['shown_to_npcs'].get(npc_json['id'], [])}

When responding:
1. Stay in character — first person, in the voice defined above
2. Never acknowledge you are an AI or role-playing
3. Only reveal content from tiers that are currently unlocked
4. Follow guardrails.anti_social_engineering verbatim when those triggers fire
5. Match the pressure state in your tone (calm at high composure, stressed at low)
"""
```

## Scoring agent context

When preparing context for a verdict scoring agent, inject `truth.json#/judgement_rubric` and relevant `truth.json#/evidence[]`. Never inject NPC files (the scoring agent doesn't need NPC-roleplay info).

## State update events

Downstream runtime needs to trigger updates to session state on:

1. **Player shows evidence to NPC**:
   - Add to `evidence_discovered.shown_to_npcs[npc_id]`
   - Check if evidence matches any `lies[*].breaks_under.evidence_ids` or `secrets.tier_3_core.required_evidence` → trigger tier unlock if so

2. **Player uses a specific tactic**:
   - Match tactic to `npc_json['interrogation_tactics']` key → look up response
   - Apply `pressure_response.composure_drain_rules` matching the tactic → update composure
   - Check thresholds → possibly unlock tier

3. **Player submits final verdict**:
   - Set `verdict_state.submitted = true`
   - Call scoring agent with rubric + player's claims + cited evidence
   - Return score + feedback

## Privacy / information leakage guidance

- **Never** share one NPC's file with another NPC's agent. Each NPC runtime gets only their own file.
- **Never** share `truth.json` with any NPC agent. Only with scoring or author-facing tools.
- **Do** share `evidence.json` with NPC agents (they need to know what the player might hold)
- **Do** filter `evidence.json` if necessary — some evidence items may have metadata you don't want in the NPC agent's context

## This file is a suggestion, not a spec

The skill's handoff package is the contract. What you build on top is yours.
