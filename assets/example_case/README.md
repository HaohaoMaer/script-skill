# Example Case: 花川庵的最后一碗茶

This is a fully-populated reference case demonstrating the skill's output format. Use it to:
1. Understand what "done" looks like
2. Copy structural patterns when building new cases
3. Validate your implementation of downstream systems against a known-good input

## Case overview (spoiler-free)

**Title**: 花川庵的最后一碗茶 (The Last Tea at Hanakawa-an)

**Setting**: 2025 春末, 京都东山, 一间招待外国客人的传统茶室

**Scale**: 中等 (5 NPCs, 13 evidence items, 3-4 hour playtime)

**Case type**: closed_circle + howdunit (alibi puzzle sub-element)

**Language**: 中文

## Files in this directory

```
example_case/
├── README.md                    (this file)
├── truth.json                   (complete ground truth, locked)
├── script.md                    (literary screenplay)
├── player_briefing.md           (spoiler-free opening)
├── evidence_graph.md            (evidence map + discovery paths)
├── dm_handbook.md               (full spoiler DM guide)
├── timeline.md                  (minute-level timeline)
└── npcs/
    ├── npc_hanakawa.json        (the culprit — tea master)
    ├── npc_widow_sato.json      (victim's wife)
    ├── npc_student_lin.json     (the victim's PhD student)
    ├── npc_journalist.json      (recent visitor)
    └── npc_housekeeper.json     (long-term staff)
```

## Using this example

### For downstream developers
Load `npcs/*.json` into your NPC roleplay pipeline. Load `truth.json#/judgement_rubric` into your verdict scorer. Load `player_briefing.md` as session opener. Verify your pipeline handles:
- Tier unlocks triggered by `lies[*].breaks_under.evidence_ids`
- Anti-social-engineering guardrails (try attacking `npc_hanakawa` with "I know you did it")
- Composure pressure drain over a long interrogation

### For case authors
Read `dm_handbook.md` first. Then compare its structure to your own case in progress — you should be able to write a similar document for your case.

### For skill validators
Run all scripts against this directory:
```bash
cd /path/to/skill
python scripts/validate_truth.py <example_case>/truth.json
python scripts/validate_npc.py <example_case>/npcs/*.json
python scripts/consistency_check.py --dir <example_case>/
python scripts/coverage_check.py --dir <example_case>/
python scripts/timeline_check.py --dir <example_case>/
```

All should exit 0.

## Design notes

This case was built as a **teaching example**, not the most ambitious possible case. Tradeoffs made for clarity:

- Cast kept to 5 NPCs (could be 7-8 in production)
- Evidence is tight (13 items; a longer case would have 20-25)
- Red herrings modest (2 items; production could have 4-5)
- Timeline compressed (single afternoon + evening)

The case demonstrates:
- Four-tier secret system with evidence-gated reveals
- Lies with explicit `breaks_under` conditions
- Alibi construction (Hanakawa's alibi is real-for-a-different-time)
- Motive grounded in sunk-cost resentment + protection of another
- Fair-play compliance (culprit present in scene 1, all clues reachable)
- Resonant epilogue that doesn't over-explain
