# Phase 6 — Truth Lock & Seven-Reviewer Audit 真相锁定与七审

**Your job in this phase**: Assemble `workspace/truth.json` from all prior artifacts, then run the seven-reviewer audit pipeline. Only when every reviewer returns `pass` does truth.json get locked as immutable.

## Why this phase exists

This is the quality gate. All previous phases produced *drafts* — this phase catches what's wrong with those drafts before the case ships. The seven reviewers each look at the case from a different angle:

1. **Consistency** (mechanical) — does the data make sense across files?
2. **Forensic expert** — would a real forensic pathologist laugh at this?
3. **Criminal psychology** — does the culprit's motive actually motivate this crime?
4. **Picky reader** — is it fair to the player?
5. **Dramatist** — does it have emotional weight?
6. **Game designer** — does it play well?
7. **Red team** — can we break it?

Each reviewer has a checklist. A case that passes all seven is meaningfully better than one that only passes "does this work?" intuitively.

## Files to load

- `review/reviewer_workflow.md` — the exact procedure
- All seven checklist files (load one at a time as you invoke each reviewer):
  - `review/checklists/0_consistency.md`
  - `review/checklists/1_forensic_expert.md`
  - `review/checklists/2_criminal_psychology.md`
  - `review/checklists/3_picky_reader.md`
  - `review/checklists/4_dramatist.md`
  - `review/checklists/5_game_designer.md`
  - `review/checklists/6_red_team.md`
- `references/ground_truth_schema.md` — for assembling truth.json
- All `workspace/*.json` and `workspace/npcs/*.json` — the source material

## Workflow for this phase

### 6a. Assemble `workspace/truth.json`

Pull from all prior artifacts to fill the Ground Truth schema (see `references/ground_truth_schema.md` for the full spec). Key fields:

- `case_id`, `title`, `setting` — from skeleton
- `victim` — from skeleton
- `culprits` — array supporting mastermind/executor/accomplice/instigator/accessory roles with `share_of_responsibility`
- `motive` — category + backstory + contributing_factors
- `method` — summary + steps (ordered, with actor_npc_id, time, produces_evidence) + cover_up_actions
- `timeline` — full minute-precision version (from evidence.json, verified)
- `evidence` — full evidence catalogue (from evidence.json)
- `red_herrings` — from evidence.json
- `npc_refs` — array of NPC ids that exist in `workspace/npcs/`
- `judgement_rubric` — scoring questions for downstream verdict evaluation (see 6b)
- `epilogue_resonance` — the emotional coda field

Run `python scripts/validate_truth.py` after assembly. Fix any errors.

### 6b. Design the judgement rubric

The `judgement_rubric` is what downstream scoring tools will use to grade player verdicts. Design ≥3 core questions (usually who/why/how; can add when/where/who-else). For each:

```json
{
  "id": "q_culprit",
  "question": "谁是凶手?",
  "correct_answer": "npc_hanakawa",
  "acceptable_variants": ["花川", "花川健一", "the gardener named Hanakawa"],
  "weight": 0.35,
  "scoring_method": "exact_match | semantic_similarity | rubric_llm | keyword_coverage",
  "required_evidence_to_justify": ["ev_001", "ev_004"]
}
```

- `scoring_method` tells downstream tools how to grade. `exact_match` for identity; `semantic_similarity` for motives ("out of jealousy" ≈ "because he was jealous"); `rubric_llm` for open-ended method reconstruction; `keyword_coverage` for timeline reconstructions.
- `weight`s sum to 1.0.
- `required_evidence_to_justify` lets downstream scoring penalize guessing-right-for-wrong-reasons.

Also define:
- `scoring_weights` — aggregate weights for culprit_id / motive / method / timeline / evidence_citation / avoided_red_herrings
- `pass_threshold` — e.g., 0.7
- `partial_credit_rules` — e.g., "naming accomplice but not mastermind earns 40% of culprit weight"

### 6c. Run the seven reviewers (sequential)

For each reviewer 0 through 6 in order:

1. Read `review/checklists/<N>_<name>.md`. This file contains the full checklist (10+ items) and the reviewer's "voice" (the persona you'll adopt).
2. Adopt the reviewer persona. Go through each checklist item and produce a `finding`:
   ```yaml
   finding:
     id: F-<reviewer>-<n>
     checklist_item: <which item from the checklist>
     severity: blocker | major | minor | pass
     location: <file#/path/to/issue, e.g., "truth.json#/method/steps/2">
     issue: <what's wrong>
     suggested_fix: <how to fix it>
   ```
3. Write all findings to `workspace/review_reports/<N>_<reviewer>.json`.
4. If there are `blocker`s or >20% `major`s:
   - Revise the affected artifacts to address them
   - Re-run THIS reviewer only
   - If the fix changes something earlier reviewers already checked, re-run those earlier reviewers too
5. Only advance to the next reviewer when the current one has `overall: pass` or `overall: acceptable_with_minor_notes`.

### 6d. Present review results to user

After **each** reviewer completes, show the user a concise summary:

```
Reviewer <N>/7: <name>
已检查 <n> 项 checklist

严重度统计:
- blocker: 0 (通过门槛)
- major: 2 (已处理: X, 已记录: Y)
- minor: 5 (建议修订, 非阻塞)

关键发现:
1. [major] <issue>
   → 已修订: <fix summary>
2. [major] <issue>
   → 记录但未修订(需要你拍板): <decision needed>

完整报告: workspace/review_reports/<N>_<name>.json

继续下一位 (<N+1>/7: <next reviewer name>), 还是先让我暂停等你审这份报告?
```

**User approval between reviewers is optional** (you can batch), but pause if:
- A reviewer surfaces a `blocker` requiring a decision you can't make autonomously (e.g., "the premise requires a dead trick; do we accept this?")
- The user previously asked to see each reviewer

### 6e. Final truth lock

After all 7 reviewers pass:
1. Update `truth.json` with `"locked_at": "<ISO 8601 timestamp>"` and add a top-level field `"_locked": true`.
2. Run `validate_truth.py` one final time.
3. Update `state.phase` → `truth_locked`.
4. Output approval sentinel for phase 6 overall.

**After phase 6 locks, do not edit truth.json.** If phase 7 handoff reveals a problem, the correct response is to roll back `state.phase` to `evidence_approved` and re-run phase 6 — not to patch truth.json silently.

## Output template (final, after all 7 reviewers)

```
Phase 6 七审全部通过 ✅

审查统计:
- Reviewer 0 (Consistency): pass / minor × <n>
- Reviewer 1 (Forensic): pass / minor × <n>
- Reviewer 2 (Criminal Psych): pass / minor × <n>
- Reviewer 3 (Picky Reader): pass / minor × <n>
- Reviewer 4 (Dramatist): pass / minor × <n>
- Reviewer 5 (Game Designer): pass / minor × <n>
- Reviewer 6 (Red Team): pass / minor × <n>

总修订次数: <n>
主要修订内容:
1. <change 1>
2. <change 2>
...

truth.json 已锁定 (locked_at: <timestamp>)。
判定评分量规已设计: <n> 个核心问题, 通过门槛 <threshold>。

回复"继续"进入最后一步: Phase 7(装配交付包)。

[AWAITING_APPROVAL: phase-6]
```

## Common pitfalls

- **Running all reviewers in one mega-turn.** Each reviewer needs real scrutiny. Doing all 7 in one pass tends to produce shallow findings. Give each its own attention span.
- **Auto-resolving findings without user awareness.** Minor auto-fixes are fine. Major fixes that change the story (e.g., "I'm moving the murder from 23:00 to 01:00 to resolve a forensic inconsistency") need user awareness before commit.
- **Re-running earlier reviewers too aggressively.** Only re-run an earlier reviewer when your fix touched something in their scope. Running all 7 every iteration wastes cycles.
- **Accepting a `blocker` because you're eager to finish.** A blocker means the case is broken. Fix it. If the user wants to override (they sometimes will — "yes I know it's a dead trick, I want it anyway"), document the override in `workspace/overrides.json` and note it in the handoff package.
- **Forgetting `epilogue_resonance`.** This is the "bittersweet afterthought" field — what turns a correct-but-sterile case into one that lingers. If empty, the dramatist reviewer will flag it.
