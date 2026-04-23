# Ground Truth Schema (`truth.json`)

This file defines the structure of `workspace/truth.json` — the immutable source of truth produced at the end of phase 6 and consumed by downstream scoring systems.

## Why this schema exists

The detective case skill produces three classes of artifact for downstream use:
1. **NPC profiles** — what roleplay subagents see
2. **Player-facing materials** — `script.md`, `player_briefing.md`, `evidence.json` visible clues
3. **Ground truth** — this file, which the roleplay subagents *never* see, and which scoring systems use to grade player verdicts

The schema is designed so a downstream scoring agent can walk the file mechanically, extracting the culprit, motive, method, and timeline without having to parse prose. Every answer the player might give about the case corresponds to a scored question in `judgement_rubric`.

## Top-level structure

```json
{
  "case_id": "",
  "title": "",
  "locked_at": "",
  "schema_version": 1,
  "setting": {},
  "victim": {},
  "culprits": [],
  "motive": {},
  "method": {},
  "timeline": [],
  "evidence": [],
  "red_herrings": [],
  "npc_refs": [],
  "judgement_rubric": {},
  "epilogue_resonance": "",
  "author_notes": ""
}
```

## Field-by-field

### `case_id` (required, string)

Stable slug identifier. Matches across all files in the handoff package.

### `title` (required, string)

Display title of the case.

### `locked_at` (required, ISO 8601 timestamp)

When phase 6 completed and truth became immutable. The packaging script verifies this is non-null.

### `schema_version` (required, integer)

Current value: `1`. Bump if the schema changes incompatibly.

### `setting` (required, object)

```json
{
  "era": "modern",
  "year": 2024,
  "season": "late autumn",
  "location": "北京近郊的私人宅邸",
  "closed_or_open": "closed",
  "language": "zh"
}
```

### `victim` (required, object)

```json
{
  "name": "张承恩",
  "age": 58,
  "gender": "male",
  "occupation": "物流集团董事长",
  "public_persona": "严苛慈父,白手起家的商业领袖",
  "hidden_layer": "老家县城地下钱庄的实际控股人",
  "cause_of_death_or_harm": "氰化物中毒",
  "official_cause_at_discovery": "初步怀疑心脏病发作",
  "time_of_harm_window": {"earliest": "22:15", "latest": "22:45"},
  "discovered_by": "npc_maid",
  "discovered_at": "06:30 (the following morning)",
  "discovery_circumstances": "早班女佣进入书房送茶时发现"
}
```

### `culprits` (required, array, ≥1 entry)

Supports multi-person schemes. `share_of_responsibility` values should sum to ~1.0.

```json
[
  {
    "npc_id": "npc_stepmother",
    "role": "mastermind",
    "culpability": "directly administered poison",
    "share_of_responsibility": 1.0,
    "knew_victim_would_die": true,
    "acted_under_coercion": false
  }
]
```

Valid `role` values: `mastermind | executor | accomplice | instigator | accessory_after_fact`.

### `motive` (required, object)

```json
{
  "primary": "继承权保全 + 情感背叛的积怨",
  "category": "sunk_cost_grievance",
  "secondary_contributing_factors": [
    "受害人计划修改遗嘱,将主要财产转给私生子",
    "受害人 15 年来的情感冷落"
  ],
  "backstory_summary": "继母进入这个家庭 15 年, 其中 12 年间老爷长期冷淡...",
  "why_now": "本周三受害人律师电话预约了周六的遗嘱修订",
  "why_not_simpler_path": "离婚会放弃婚前协议下的继承权利 (解释她为什么非杀不可)"
}
```

Valid `category` values: `revenge | greed | jealousy | fear | ideology | self_preservation | protection_of_other | accident | mental_illness | sunk_cost_grievance | protection_of_legacy | other`.

**The `why_not_simpler_path` field is critical for red-team review.** If the culprit could have achieved their goal more cheaply than by killing someone, the motive isn't tight.

### `method` (required, object)

```json
{
  "summary": "在受害人晚间药酒中加入致死剂量的氰化钾,之后进入书房取回药瓶并销毁",
  "weapon_or_instrument": "氰化钾 (~300mg), 溶于老爷的晚间补酒",
  "acquisition_of_instrument": "通过继女的大学同学(化工专业)以科研名义获取,1 个月前",
  "steps": [
    {
      "order": 1,
      "time": "21:45",
      "actor_npc_id": "npc_stepmother",
      "action": "在厨房给丈夫倒好药酒,加入氰化钾粉末",
      "location": "主厨房",
      "produces_evidence": ["ev_antidote_container_residue"],
      "risks_leaving_trace": "厨房摄像头 (她提前让管家去修理另一处)"
    },
    {
      "order": 2,
      "time": "22:00",
      "actor_npc_id": "npc_stepmother",
      "action": "将托盘送至书房,目视丈夫饮用",
      "location": "一楼书房",
      "produces_evidence": ["ev_two_sets_of_fingerprints_on_tray"],
      "risks_leaving_trace": "她自己的指纹 (后续擦除)"
    },
    {
      "order": 3,
      "time": "22:30",
      "actor_npc_id": "npc_stepmother",
      "action": "再次进入书房,取回空杯,擦除指纹",
      "location": "一楼书房",
      "produces_evidence": ["ev_partial_wipe_marks"],
      "risks_leaving_trace": "擦拭痕迹本身"
    }
  ],
  "cover_up_actions": [
    {
      "action": "回到卧室,设定早起的闹钟,表现异常'自然'",
      "actor_npc_id": "npc_stepmother",
      "time": "23:00",
      "success": "partial — her composure slipped in front of the maid at 06:30"
    },
    {
      "action": "向警方声称听见丈夫抱怨胸闷",
      "actor_npc_id": "npc_stepmother",
      "time": "07:15",
      "success": "initially accepted, later contradicted by pharmacy records"
    }
  ]
}
```

### `timeline` (required, array, ≥5 entries)

Chronological master timeline. Each entry has a timestamp, event, location, and participants. Times should be strictly monotonic — the validator checks this.

```json
[
  {
    "timestamp": "2024-11-03T18:00:00+08:00",
    "event": "家庭晚餐",
    "location": "主餐厅",
    "participants": ["npc_victim", "npc_stepmother", "npc_daughter", "npc_butler"],
    "public_knowledge": true,
    "evidence_links": [],
    "notes": "表面正常,但继女察觉继母情绪异常紧张"
  },
  {
    "timestamp": "2024-11-03T21:45:00+08:00",
    "event": "继母在厨房准备药酒,加入毒物",
    "location": "主厨房",
    "participants": ["npc_stepmother"],
    "public_knowledge": false,
    "evidence_links": ["ev_antidote_container_residue"],
    "notes": "cover-up: 提前让管家 21:30 去修理二楼灯泡"
  }
]
```

`public_knowledge`: was this event visible to others at the time? This field helps downstream tooling distinguish what a player can realistically learn.

### `evidence` (required, array)

All evidence pieces in the case, including those the player may or may not find. Mirrors `evidence.json#/evidence` but with additional private fields (significance to truth). Structure per item:

```json
{
  "id": "ev_antidote_container_residue",
  "name": "药瓶残留物",
  "description": "一个看似空的小玻璃瓶,瓶底有白色粉末残留",
  "type": "physical",
  "location_found": "主厨房垃圾桶最底层",
  "discovery_difficulty": "hidden",
  "forensic_yield": "氰化钾检出,与受害人胃内容物一致",
  "points_to_truth": ["continuity_of_culprit_in_kitchen_at_2145", "weapon_identification"],
  "classification": "truth_lead",
  "strength": "strong",
  "unlocks_npc_tiers": [
    {"npc_id": "npc_stepmother", "tier": 4}
  ]
}
```

### `red_herrings` (required, array; can be empty for small cases)

```json
[
  {
    "id": "rh_butler_lied_about_timing",
    "evidence_ids": ["ev_butler_kitchen_alibi_contradiction"],
    "npc_ids": ["npc_butler"],
    "appears_to_indicate": "管家在凶案时间进入厨房,可能下毒",
    "actual_explanation": "管家确实去了厨房,但为了偷听二小姐和老爷的争吵,与凶案无关",
    "resolvable_by": ["ev_corridor_shoe_print_matching_daughter"],
    "fairness_notes": "玩家应能在搜索厨房+审讯管家后发现真相"
  }
]
```

### `npc_refs` (required, array of strings)

List of every NPC id referenced in this case. Used by tooling to verify all NPC files exist.

```json
["npc_stepmother", "npc_butler", "npc_daughter", "npc_maid", "npc_secretary", "npc_victim"]
```

### `judgement_rubric` (required, object)

How a downstream scoring agent grades player verdicts.

```json
{
  "core_questions": [
    {
      "id": "q_culprit",
      "question": "Who killed 张承恩?",
      "correct_answer": "npc_stepmother",
      "acceptable_variants": ["继母", "stepmother", "李淑芬", "npc_stepmother"],
      "weight": 0.30,
      "scoring_method": "semantic_similarity",
      "required_evidence_to_justify": ["ev_antidote_container_residue", "ev_pharmacy_records"]
    },
    {
      "id": "q_motive",
      "question": "Why did the culprit act?",
      "correct_answer": "为保全继承权,在丈夫即将修改遗嘱前下毒",
      "acceptable_variants": [
        "protect inheritance before will was changed",
        "防止遗嘱修改失去继承权",
        "stopping the will revision"
      ],
      "weight": 0.25,
      "scoring_method": "rubric_llm",
      "required_evidence_to_justify": ["ev_lawyer_appointment_note"]
    },
    {
      "id": "q_method",
      "question": "How was the crime committed?",
      "correct_answer": "在药酒中加入氰化钾,事后取回空瓶销毁",
      "acceptable_variants": ["poisoned his medicinal wine with cyanide"],
      "weight": 0.25,
      "scoring_method": "rubric_llm",
      "required_evidence_to_justify": ["ev_antidote_container_residue"]
    },
    {
      "id": "q_timing",
      "question": "When did the poisoning occur?",
      "correct_answer": "21:45 prep in kitchen, 22:00 delivered to study, victim drank around 22:15",
      "acceptable_variants": [
        "poison prepared around 9:45 PM",
        "drank the poisoned wine at about 22:00-22:15"
      ],
      "weight": 0.10,
      "scoring_method": "semantic_similarity",
      "required_evidence_to_justify": ["ev_kitchen_motion_sensor"]
    }
  ],
  "scoring_weights": {
    "culprit_identification": 0.30,
    "motive_reconstruction": 0.25,
    "method_reconstruction": 0.25,
    "timeline_accuracy": 0.10,
    "evidence_citation": 0.10
  },
  "pass_threshold": 0.7,
  "partial_credit_rules": "Evidence citation: +0.1 per required evidence correctly cited; -0.05 per evidence citation that doesn't actually support the claim.",
  "scoring_agent_guidance": "评分时优先考虑推理链的合理性,其次才是细节精确度。玩家答对凶手但动机只说对一半,应给 culprit 满分 + motive 部分分。"
}
```

`scoring_weights` must sum to 1.0. The validator enforces this.
`scoring_method` values: `exact_match | semantic_similarity | rubric_llm | keyword_coverage`.

### `epilogue_resonance` (required, string, ≥100 chars)

The emotional aftertaste. What does the reveal *feel* like? What unresolved thread does the player take away?

**Example**:
> 继母被带走时没有流泪。她只是用一种几乎是解脱的语气说:"15 年了, 我终于可以不用再装了。"女儿站在门廊下看着警车远去, 手里紧握着父亲生前送她的翡翠镯子 — 那是父亲与原配夫人的唯一遗物。老管家默默关上了门, 在这间服务了 23 年的宅邸里, 他第一次把"规矩"两个字放下。真相已然水落石出, 但没有人是赢家。

This field carries the "seventh element" from the mystery taxonomy — without it, even a logically tight case feels hollow.

### `author_notes` (optional, string)

Notes the creator wants to preserve for downstream use. E.g., "this case assumes modern forensics; see references/dead_tricks.md for tricks we avoided."

## Validation

Run `python scripts/validate_truth.py` before lock. It checks:
- All required fields present and non-empty
- `culprits.share_of_responsibility` sums to ~1.0
- `method.steps` is non-empty with all required per-step fields
- `timeline` is monotonically ordered
- `evidence` has no duplicate ids
- `judgement_rubric.scoring_weights` sums to 1.0
- `epilogue_resonance` is present and non-trivial (≥50 chars)
- No top-level keys starting with `_` (private leak check)

## Immutability

Once phase 6 completes, `truth.json` is treated as read-only. The packager copies it into the handoff; the skill never edits it again. If the user needs to change the truth, the correct path is to roll back to phase 5, modify the evidence or NPC profiles accordingly, and re-run phase 6.
