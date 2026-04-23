# Phase 3 — Suspects 嫌疑人阵容草图

**Your job in this phase**: Produce `workspace/suspects_draft.json` — a cast of 3-7 suspects matching the `suspect_slot_plan` from the skeleton. This is sketches only; full NPC profiles come in phase 4.

## Why this phase exists

Designing the full NPC schema (20+ fields per suspect) for a poorly-chosen cast is expensive. In this phase we lock the cast — names, rough hooks, role-in-case, relationships — so phase 4 can deepen rather than invent. It's also the right level of abstraction to check cast *diversity*: are all suspects the same archetype? Is the motive landscape rich?

## Files to load

- `workspace/skeleton.json` — required
- `workspace/intake.json` — required
- `references/motive_typology.md` — to ensure motive diversity across cast
- `references/knox_vandine_modernized.md` — to check cast fairness (e.g., no secret twins introduced at phase 7)

## What to produce

`workspace/suspects_draft.json`:

```json
{
  "suspects": [
    {
      "id": "npc_<snake_case_slug>",
      "display_name": "",
      "age_gender_occupation": "",
      "role_in_case": "culprit | accomplice | close_witness | red_herring_suspect | informant | authority_figure",
      "relationship_to_victim": "<one-line>",
      "hook": "<one sentence that makes them memorable — a detail, a mannerism, a secret seed>",
      "obvious_public_motive": "<what the player will see first — a reason to suspect them>",
      "hidden_layer_seed": "<private: the thing they're really hiding, not necessarily the crime>",
      "alibi_direction": "<private: rough sketch — 'says was in study, actually was in greenhouse'>",
      "voice_seed": "<1-2 adjectives + a speech tic or verbal pattern>"
    }
  ],
  "cast_analysis": {
    "motive_diversity": "<which motive categories are covered — pull from motive_typology.md>",
    "demographic_diversity": "<age, gender, class, background range>",
    "suspicion_balance": "<is one suspect immediately obvious? should they be?>",
    "red_herring_count": <n>,
    "fairness_check": "<are all suspects present by end of phase 3? any introduced late?>"
  }
}
```

## Workflow for this phase

1. Read skeleton + intake.
2. Draft the cast. **Key constraint from Knox's first rule**: the culprit must be introduced early. If your skeleton implies someone gets introduced only in act 2, that person cannot be the culprit.
3. **Motive diversity check**: scan `references/motive_typology.md`. If 4 of your 5 suspects have "greed" as the obvious motive, that's boring and often unfair. Aim for ≥3 distinct motive categories across the cast.
4. **Voice seeds are critical.** Phase 4 will expand them into full `voice` objects. If two suspects have identical voice seeds now ("calm professional, speaks precisely"), fix it here — differentiate.
5. **Hook test**: for each suspect, can you summarize them in one vivid sentence that would make you remember them 10 minutes later? If not, make them more specific.
6. Write `suspects_draft.json`. Output the user-visible summary hiding the culprit identity (unless co-design mode).
7. Update `state.json` to `suspects_approved` **only after user approval**.

## Output template (paste at end of your turn)

```
已起草 Phase 3 嫌疑人阵容 (<n> 人):

1. **<display_name>** — <age_gender_occupation>
   关系: <relationship_to_victim>
   印象: <hook>
   表面动机: <obvious_public_motive>

2. **<display_name>** — ...

...

**阵容分析**:
- 动机多样性: <motive_diversity>
- 人群多样性: <demographic_diversity>
- 嫌疑平衡: <suspicion_balance>

<如果 truth_design_mode != "co_design", 不要点明真凶>

这个阵容看起来如何? 有谁需要调整、替换或增减?
如满意,回复"继续"进入 Phase 4(NPC 完整档案)。

[AWAITING_APPROVAL: phase-3]
```

## Common pitfalls

- **All suspects are the same age/class/gender.** Even in a family drama, ensure variety in something. Visually identical casts make the game tedious.
- **The culprit is obviously the culprit.** Counter-intuitively, the culprit should usually have an *apparently* decent motive (visible) and a *truly* strong motive (hidden). If the obvious motive alone is enough for the player to say "it's them" on turn 1, you've leaked the trick.
- **No suspect has a non-case-related secret.** Per the Ace Attorney principle, every suspect should have ≥1 personal secret unrelated to the case — this makes them feel like people, not clue-dispensers, and gives depth to interrogation.
- **Accomplice role left empty when it'd serve the case.** If the method requires a body to be moved or a cover-up phone call, a solo culprit might be physically impossible. Add an accomplice.
- **Red herring suspects have no internal reason to be suspicious.** A red herring must be someone the player has a *self-consistent wrong theory* about. Just "seems shifty" isn't enough.
