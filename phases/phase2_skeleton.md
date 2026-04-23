# Phase 2 — Skeleton 案件骨架

**Your job in this phase**: Produce `workspace/skeleton.json` — the high-concept bones of the case. No suspects yet (or at most named placeholders). The goal is to lock the setup so phase 3 has a stable foundation to design suspects against.

## Why this phase exists

Suspects are expensive to design (phase 4 takes ~70% of total effort). If you design 6 suspects and then the user says "actually, the victim should be dead for 3 days, not 3 hours," you've wasted a lot of work. Locking setup first prevents this.

## Files to load

Load these before drafting:
- `workspace/intake.json` — the setup
- `references/case_archetypes/` — find 1-2 archetype files matching `intake.case_type`
- `references/tricks/_index.md` — scan, then load 1-2 relevant trick files based on `intake.trick_source` and `intake.tone`
- `references/forensics_constraints.md` — if the case involves a body, review the TOD section
- `references/dead_tricks.md` — so you know what to avoid

## What to produce

`workspace/skeleton.json` with these fields:

```json
{
  "case_id": "<short_slug>",
  "title": "<evocative title, ≤12 chars in Chinese or ≤8 words in English>",
  "pitch": "<one-sentence hook that makes someone want to play it>",
  "high_concept": "<2-3 sentence summary including the 'this seems impossible' element>",
  "setting": {
    "era": "<from intake>",
    "location": "<specific place>",
    "closed_or_open": "<closed | semi-closed | open>",
    "atmospheric_notes": "<weather, season, time of day, mood>"
  },
  "victim_or_target": {
    "name": "",
    "age_gender_occupation": "",
    "public_persona": "<how the world saw them>",
    "hidden_layer": "<what wasn't obvious — kept private for now>",
    "cause_of_harm": "<murder weapon, type of theft, nature of disappearance — draft only>",
    "time_of_harm": "<best estimate with uncertainty window>",
    "discovered_by": "",
    "discovery_circumstances": ""
  },
  "core_mystery": {
    "central_question": "<the 'how is this possible' that hooks the player>",
    "apparent_contradiction": "<what seems to defy explanation>",
    "proposed_trick_category": "<e.g., locked_room, alibi_time_shift, identity_swap>",
    "proposed_trick_summary": "<private — 2-4 sentences of how it actually works>"
  },
  "timeline_skeleton": [
    {"time": "T-24h", "event": "<setup event that matters>"},
    {"time": "T-3h", "event": "<prep or meeting>"},
    {"time": "T-0", "event": "<the incident>"},
    {"time": "T+1h", "event": "<discovery or cover-up>"},
    {"time": "T+24h", "event": "<investigation begins, player enters>"}
  ],
  "suspect_slot_plan": {
    "total_count": <from intake.scale.suspects>,
    "role_mix": {
      "culprit": 1,
      "accomplices": 0,
      "close_witnesses": 2,
      "red_herring_suspects": 2,
      "informants": 1
    },
    "notes": "why this mix fits the case"
  },
  "themes_and_resonance": ["<thematic anchors: e.g., sunk-cost love, class resentment, filial duty>"],
  "non_negotiable_scenes": ["<scenes the case must include to deliver on the pitch>"]
}
```

## Workflow for this phase

1. Read intake. If `trick_source == "user_provides"`, extract the trick from whatever the user has already told you; ask clarifying questions if vague. If `claude_proposes_options`, draft 3 trick options of varying complexity and ask the user to pick before proceeding. If `full_surprise`, pick the best trick for the intake yourself and proceed.
2. Load the relevant archetype and trick reference files.
3. Draft `skeleton.json`. Be specific — "a wealthy businessman" is weak; "张承恩, 58岁, 中型物流集团董事长, 公开以严苛慈父形象示人, 私下是老家村里的地下钱庄幕后金主" is specific.
4. Verify against `forensics_constraints.md`: does the TOD / method / discovery timeline survive basic forensic scrutiny? If not, revise before showing the user.
5. Write `skeleton.json` to `workspace/`. Update `state.phase` to `skeleton_approved` **only after user approval**, not here.
6. Present the skeleton to the user (hiding `proposed_trick_summary` if `intake.truth_design_mode == "surprise_me"`). Ask for confirmation.
7. Output the approval sentinel.

## Output template (paste at end of your turn)

```
已起草 Phase 2 案件骨架:

**<title>**
> <pitch>

**设定**: <era>, <location>, <atmospheric_notes>
**被害人/目标**: <victim name>, <age_gender_occupation>
**核心谜团**: <central_question>
**时间跨度**: <T-24h 到 T+24h 关键节点摘要>
**嫌疑人阵容规划**: 共 <n> 人 (<role_mix 简述>)
**主题**: <themes>

<如果 truth_design_mode == "co_design", 在这里展示 proposed_trick_summary 并征求意见>
<否则, 只说: "核心诡计的具体机制已私下记录, 等 Phase 6 向你揭晓。">

有需要调整的地方吗?
如满意,回复"继续"进入 Phase 3(嫌疑人阵容设计)。

[AWAITING_APPROVAL: phase-2]
```

## Common pitfalls

- **Making the victim a cardboard cutout.** Even in whodunit logic, the victim needs enough dimension that the player cares who killed them. Give them `public_persona` + `hidden_layer` at minimum.
- **Leaving `time_of_harm` too precise.** Real forensics always has an uncertainty window — "between 23:00 and 02:00" — and that window is itself a design parameter (it's what the tricks play against). Specify it with a window, not a single time.
- **Picking a trick before confirming forensic feasibility.** If the trick requires a 4-hour TOD displacement in a room with a thermostat, that's fine in a 1935 novel; in a modern smart home with temperature logs, it needs an explanation.
- **Not noting "non-negotiable scenes".** These are the scenes the user pitched the story on. If later phases squeeze them out for logical reasons, the case loses its soul. Note them here so you remember to protect them.
