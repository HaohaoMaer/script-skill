# Phase 5 — Evidence Graph 证据图与红鲱鱼

**Your job in this phase**: Design the full evidence set — physical clues, testimony fragments, documents, electronic records — that the player can discover. Produce `workspace/evidence.json` (structured) + `workspace/evidence_graph.md` (human-readable). Enforce the Three-Clue Rule: every critical conclusion has ≥3 independent paths to discover it.

## Why this phase exists

This is where fair play gets enforced. The detective genre's core contract is: "the player could have solved it with the clues given." TRPG designers (Justin Alexander) extend this: "any conclusion you want players to reach needs ≥3 clues, because they'll miss one, misunderstand another, and find the third." An evidence graph that doesn't meet this bar produces games where players get stuck for hours and blame the case.

This phase also calibrates **red herrings**. Too few → the game is trivial. Too many or unresolvable → it's frustrating. Calibration is numeric (red herrings ≈ 0.5–1.0 × suspect count) and structural (every red herring must be *resolvable* by a specific piece of evidence).

## Files to load

- `references/clue_design_principles.md` — Three-Clue Rule, node-based design, fair play
- `references/red_herring_patterns.md` — how to build red herrings that feel organic and are fairly resolvable
- `references/forensics_constraints.md` — what physical evidence actually looks like
- `references/dead_tricks.md` — to check nothing you're designing relies on a defunct trick
- All previous workspace artifacts: `skeleton.json`, `suspects_draft.json`, `npcs/*.json`

## What to produce

### `workspace/evidence.json` — the structured catalogue

```json
{
  "core_conclusions": [
    {
      "id": "concl_culprit_identity",
      "statement": "<the conclusion the player needs to reach>",
      "required_for_verdict": true,
      "weight_in_rubric": 0.35,
      "clues_pointing_to_it": ["ev_001", "ev_004", "ev_012"]
    },
    {
      "id": "concl_method_main_step",
      "statement": "被害人是先被三氯甲烷麻醉后再被勒毙, 而非直接被勒毙",
      "required_for_verdict": true,
      "weight_in_rubric": 0.15,
      "clues_pointing_to_it": ["ev_002", "ev_008", "ev_015"]
    }
    // ... at least 3 core conclusions: usually who / why / how,
    //     optionally when / where / accomplices
  ],
  "evidence": [
    {
      "id": "ev_001",
      "name": "",
      "description": "<what the player actually sees/reads/hears>",
      "type": "physical | testimony | document | electronic | environmental | forensic_report",
      "discoverable_at": {
        "location": "<scene / NPC / document source>",
        "requires_action": "<search | ask NPC X about Y | examine object | cross-reference>",
        "prerequisite_evidence": []
      },
      "points_to": [
        {
          "target_conclusion_id": "concl_culprit_identity",
          "strength": "strong | medium | weak | corroborative",
          "interpretation": "<why this evidence supports the conclusion>"
        }
      ],
      "classification": "truth_lead | red_herring | neutral_context | misleading_but_innocent",
      "unlocks_npc_tiers": [
        {"npc_id": "npc_butler", "tier_unlocked": 3, "mechanism": "shown_during_interrogation"}
      ],
      "fairness_check": {
        "reachable_without_guessing": true,
        "min_steps_from_start": 2,
        "depends_on_player_specifically_asking_about": null
      }
    }
    // ... 8-25 evidence items depending on scale
  ],
  "red_herrings": [
    {
      "id": "rh_001",
      "consists_of_evidence": ["ev_005", "ev_009"],
      "implicates_npc": "npc_widow",
      "appears_to_indicate": "寡妇独自从丈夫的保险受益中获利, 有强动机",
      "actual_explanation": "她确实是受益人, 但丈夫死前已签署离婚财产分割, 她实际得到的是她本来已经拥有的部分",
      "resolvable_by": ["ev_017_divorce_document"]
    }
  ],
  "timeline": [
    // Full minute-precision event timeline. Extends skeleton.timeline_skeleton.
    {
      "timestamp": "T-03:00",
      "event": "",
      "location": "",
      "participants": [],
      "public_knowledge": false,
      "related_evidence_ids": []
    }
  ]
}
```

### `workspace/evidence_graph.md` — the human-readable map

A narrative overview organized by conclusion, showing each core conclusion and the evidence chain that supports it. This is what DMs and reviewers will read. Format:

```markdown
# Evidence Graph: <case title>

## Conclusion 1: Culprit Identity (weight 0.35)
**Answer**: <culprit name>

**Supporting evidence**:
1. `ev_001` — <one-line description> → strong
2. `ev_004` — <one-line description> → medium
3. `ev_012` — <one-line description> → corroborative

**Discovery path**:
```
[开场] → 调查现场 (ev_001) → 询问 NPC 管家 tier-2 (ev_004)
        → 对比手机基站日志 (ev_012) → [确认结论]
```

**Alternative path** (in case player misses ev_004):
```
[开场] → 询问邻居 (ev_020) → 发现失效保险柜 (ev_022) → [同样确认结论]
```

## Conclusion 2: ...

## Red Herrings
### rh_001: Widow's financial motive
...

## Timeline (minute-precision)
...
```

## Workflow for this phase

### 5a. Enumerate core conclusions

Before designing evidence, list every conclusion the player *must* reach to solve the case. Usually:
- **Who** — culprit identity (+ accomplices if any)
- **Why** — motive (at minimum the primary category; specific backstory is nice-to-have)
- **How** — method, at least at the level the rubric scores

Optionally: **when** (precise TOD), **where** (location of actual crime if different from discovery), **what else** (hidden secrets that aren't the crime but matter).

For each conclusion, assign a `weight_in_rubric` — how much it counts toward the final verdict score. These should sum to 1.0.

### 5b. Apply the Three-Clue Rule

For each core conclusion:
1. List ≥3 pieces of evidence that could lead a reasonable player to it.
2. The 3 clues should be **independent** — not just one fact restated three ways. They should come from different discovery paths (physical inspection vs NPC interrogation vs document vs electronic record).
3. At least one of the 3 should be reachable without needing to interrogate a specific NPC (because the player might never think to press that NPC).

### 5c. Design red herrings (0.5× – 1.0× suspect count)

A good red herring has:
- A self-consistent *wrong explanation* the player can construct from the evidence
- A resolvable mechanism — specific evidence that dismantles the false theory
- Connection to a real human motive (jealousy, greed, fear) rather than "seems shady"

Bad red herring: "The gardener has a knife in his shed." (No false theory to construct.)
Good red herring: "The widow is the insurance beneficiary; she and the victim had publicly argued last week; a neighbor heard a slap. → Player builds case: she killed him for money. Resolution: the argument was about their pending divorce, the slap was her slapping him after he confessed infidelity, and the 'insurance benefit' is already legally hers via the settlement."

### 5d. Link evidence to NPC tiers

Each evidence item that matters should be mapped to which NPC tier it unlocks. This is what makes interrogation meaningful: showing the right physical evidence to the right NPC changes what they'll reveal. Without this mapping, physical evidence and interrogation feel disconnected.

Example: `ev_017_divorce_document`, when shown to `npc_widow` during interrogation, unlocks her tier-3 secret (the real state of her marriage).

### 5e. Verify with scripts

Run, in order:

```bash
python scripts/coverage_check.py
python scripts/timeline_check.py
```

- **coverage_check.py**: verifies every `core_conclusion` has ≥3 clues; every evidence item is discoverable (not dangling); no clue requires prerequisite evidence that's unreachable; no chokepoint (single point of failure in the discovery graph).
- **timeline_check.py**: verifies timeline is monotonic; participants' locations don't violate physical travel distances; alibi `actual.time_window` values from NPC files don't contradict timeline; method `steps` fit within timeline.

Fix any errors before advancing.

### 5f. Show the user

The evidence graph is the most complex artifact so far. Don't dump raw JSON. Show:
1. A list of core conclusions with weights
2. For each conclusion, the 3+ clues with one-line descriptions
3. The red herring summary (what false theory each builds + how it resolves)
4. A visual-ish ASCII of the main discovery path

Ask: "玩家从开场到破案, 这条路径走得通吗? 有没有哪个节点让你觉得'这里玩家会卡住'或者'这里太明显'?"

### 5g. Advance

Once coverage/timeline checks pass and user approves:
- Update `state.phase` → `evidence_approved`
- Output approval sentinel for phase 5

## Output template

```
Phase 5 完成: 证据图与红鲱鱼已设计完毕。

**核心结论 (需玩家达成)**:
1. [0.35] 真凶身份: <answer>
   支撑证据: ev_001, ev_004, ev_012 (3 条独立路径)
2. [0.25] 作案动机: <category + one-line>
   支撑证据: ev_003, ev_011, ev_014
3. [0.20] 作案手法关键步: <one-line>
   支撑证据: ev_002, ev_008, ev_015
4. [0.20] (timeline / accomplice / misc)

**红鲱鱼** (<n> 条, 嫌疑人数 <n> 的 <r> 倍):
- rh_001: <false theory 一句话> → 由 <resolving evidence> 解除
- rh_002: ...

**发现路径主干**:
[开场场景 X 条物证] → [审讯 A → 解锁 A.tier2] → [审讯 B + 展示 ev_?] → [解锁 B.tier3] → [交叉比对] → 收束

**校验通过**:
- coverage_check: 所有核心结论均有 ≥3 条线索; 无 chokepoint
- timeline_check: 时间线单调; 物理可达性 OK; alibi 与 method 无冲突

证据图完整 markdown 已写入 workspace/evidence_graph.md, 建议过目一下发现路径那段。

回复"继续"进入 Phase 6(七位审查者审稿+真相锁定)。

[AWAITING_APPROVAL: phase-5]
```

## Common pitfalls

- **Evidence only reachable through a single NPC.** If 2 of your 3 clues for "who did it" are both inside NPC-A's tier-3 secrets, the player is essentially required to crack NPC-A. If they can't, the case is unsolvable. Distribute clues across NPCs + environment + documents.
- **Red herrings with no resolution.** "The butler acts shifty" with no evidence that explains why he acts shifty (and isn't the culprit) leaves the player suspecting him forever. Always provide the dismantling evidence.
- **Evidence that's "obvious in retrospect".** Look at each clue and ask: is this meaningful *before* I know the answer, or only *after*? If only after, it's not a real clue — it's a reward for already having solved the case. Every clue should have interpretability during play.
- **Timeline drift.** The `method.steps` from truth.json (phase 6) must fit inside the `timeline` you build here. If steps take 45 minutes but the timeline only gives the culprit a 20-minute window, you have a contradiction. timeline_check catches this but you should think about it while designing.
- **Forgetting electronic evidence.** Modern settings: phones ping towers, cars trigger ETC, smart locks log entries. If your case involves a modern smart home and you've written no smart-home evidence, either (a) add some, or (b) explicitly establish in-fiction why it's unavailable (power outage, Faraday room, etc.).
- **Chokepoints hidden by evidence count.** Having 20 evidence items doesn't help if all roads to the conclusion go through a single clue. `coverage_check.py` flags these.
