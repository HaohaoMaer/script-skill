# Phase 1 — Intake 需求访谈

**Your job in this phase**: Understand what kind of case the user wants to create, and capture it as `workspace/intake.json`. Do not start designing the case yet — this phase is purely discovery.

## Why this phase exists

Without intake, every downstream phase has to guess at scope, genre, tone, and constraints. A 30-minute cozy village whodunit and a 6-hour hardboiled conspiracy thriller require completely different treatment at every subsequent step. Getting this wrong here wastes 5+ phases of work.

## How to run the interview

Load the questionnaire from `assets/intake_questionnaire.md`. You don't have to ask every question robotically — read it, then conduct a natural conversation that covers the same ground. Key principles:

- **Ask in batches of 2–4 related questions**, not one at a time (respects the user's attention) and not all 10 at once (overwhelming).
- **Offer defaults and options** for every question. Users often don't know what they want until they see choices. E.g., instead of "What tone?", try: "What tone — 本格 (trick-driven), 社会派 (emotion-driven), hardboiled, cozy village, or Noir?"
- **"Let Claude decide" is always a valid answer.** If the user doesn't care about a field, pick a sensible default, tell them what you picked, and move on.
- **Watch for implicit constraints.** If the user says "I want something like 嫌疑人X的献身", they're telling you: social-school, emotional motive, clever time-shift trick, 5-ish suspects, literary tone. Extract those and confirm rather than asking again.

## Required fields for `intake.json`

The phase is only complete when `intake.json` has all these fields filled. See `assets/intake_questionnaire.md` for the option lists.

```json
{
  "case_type": "murder | theft_swap | kidnapping | disappearance | fraud_long_con | arson | espionage | pseudo_supernatural | compound",
  "era_setting": "modern_urban | republican_china | victorian | near_future | ancient | fantasy | other",
  "scene_type": "closed_space | single_location | open_city | multi_location",
  "scale": {
    "suspects": 4,
    "evidence_items": 12,
    "target_duration_minutes": 90,
    "format": "short | medium | long | jubensha"
  },
  "tone": "honkaku | shakai | hardboiled | cozy | noir | comedy | gothic_horror",
  "difficulty": "easy | medium | hard | fiendish",
  "player_count": 1,
  "output_language": "zh | en | bilingual",
  "trick_source": "user_provides | claude_proposes_options | full_surprise",
  "truth_design_mode": "surprise_me | co_design",
  "content_redlines": ["sexual_violence", "child_harm", "..."],
  "style_references": ["specific author/work references the user cites"],
  "user_notes": "anything else the user mentioned that didn't fit elsewhere"
}
```

## Workflow for this phase

1. Start by greeting the user briefly in their language and showing the workflow checklist from SKILL.md with phase 1 as the current focus.
2. Conduct the interview in 2–4 batches. Summarize answers back in each batch to confirm you understood.
3. When you have enough to fill all required fields, draft `intake.json` and show it to the user for final review. Write it to `workspace/intake.json`.
4. Update `workspace/state.json`: set `phase` to `intake_complete`.
5. Output the approval sentinel and stop.

## Output template (paste at end of your turn)

```
已完成 Phase 1 访谈。案件基本设定如下:
- 类型: <case_type>
- 时代场景: <era_setting>
- 规模: <suspects> 名嫌疑人, 约 <target_duration_minutes> 分钟, <scale.format>
- 风格: <tone> / <difficulty>
- 真相设计模式: <truth_design_mode>
- 雷区: <content_redlines>

如有需要调整,请直接告诉我。
如果一切 ok,请回复"继续"或"approve"进入 Phase 2(案件骨架设计)。

[AWAITING_APPROVAL: phase-1]
```

## Common pitfalls

- **Skipping redlines.** Always ask explicitly about content limits. Users assume you know their preferences; you don't.
- **Over-specifying before having a concept.** If the user has no idea what they want, don't force them through all 10 questions — offer 2–3 archetype bundles ("cozy village 4-suspect poisoning", "封闭山庄 6-suspect 密室连环", "现代都市绑架反转") and let them pick/modify.
- **Ignoring the trick_source field.** This is the single most important field for phase 2. `user_provides` means "the user already has the trick in mind and you need to extract it." `claude_proposes_options` means "Claude drafts 3 options in phase 2 and the user picks." `full_surprise` means "Claude designs everything; user sees the result in phase 7." Confirm this explicitly.
