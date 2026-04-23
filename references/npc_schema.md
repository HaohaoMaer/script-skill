# NPC Profile Schema

This file defines the structure of each `workspace/npcs/<id>.json` file. Every field is explained with its purpose, constraints, and a concrete example. Read this in full before starting phase 4.

## Why this schema is the way it is

Each NPC JSON is later fed to an LLM subagent that role-plays the character during player interrogation. The subagent needs to:
1. Stay in character across long conversations (→ `identity_anchor`, `voice`, `personality_sliders`)
2. Know what it knows and doesn't know without fabricating (→ `knowledge_scope` with explicit `does_not_know`)
3. Lie convincingly but break when cornered by evidence (→ `lies` with `breaks_under`)
4. Hold four layers of secrets that unlock under increasing pressure (→ `secrets` tier 1-4)
5. Resist social engineering ("confess, I know you did it") (→ `guardrails.anti_social_engineering`)
6. Produce varied responses to different interrogation tactics (→ `interrogation_tactics`)

Every field below serves one of these functions. Fields marked **required** cannot be empty; fields marked **recommended** can be `null` but reduce runtime fidelity if omitted.

## Top-level structure

```json
{
  "id": "npc_<snake_case>",
  "display_name": "",
  "identity_anchor": "",
  "role_in_case": "",
  "core_description": "",
  "demographics": {},
  "motivations": [],
  "flaws": [],
  "personality_sliders": {},
  "voice": {},
  "relationships": [],
  "knowledge_scope": {},
  "alibi": {},
  "secrets": {},
  "lies": [],
  "pressure_response": {},
  "interrogation_tactics": {},
  "guardrails": {}
}
```

## Field-by-field reference

### `id` (required, string)

Stable identifier used by every other file. Format: `npc_<snake_case>`. Never change after phase 3 approval — downstream refs will break.

**Example**: `"npc_butler_chen"`

### `display_name` (required, string)

Human-readable name shown to players. In the user's chosen language.

**Example**: `"陈德福"` or `"Chen Defu (butler)"`

### `identity_anchor` (required, string, 50-80 chars ideal)

**This is the most important field for runtime fidelity.** A first-person self-description the subagent re-reads at the start of every turn to stay in character. Should include: name, key role, one dominant emotional orientation, one notable preoccupation.

**Bad** (generic, no voice): `"管家角色,知道一些事情"`

**Good** (concrete, first-person, voice-laden):
```
我叫陈德福, 在这栋房子里做了 23 年管家。
凡事讲规矩, 最见不得主人家的女儿跟外人乱嚼舌根。
```

### `role_in_case` (required, enum)

One of: `culprit | accomplice | close_witness | witness | red_herring | red_herring_suspect | informant | victim_relation | authority | authority_figure`.

Used by downstream tools to filter (e.g., "select all culprits"). Don't invent new values.

### `core_description` (required, string, 100-300 chars)

Third-person omniscient summary for the author's reference. Not shown to the runtime subagent directly — this is meta-info. Can include what the character looks like, their background, their place in the story.

**Should NOT include**: the case's truth. A butler NPC's `core_description` should not say "and he killed the victim." That goes in tier-4 secrets only.

### `demographics` (recommended, object)

```json
{
  "age": 52,
  "gender": "male",
  "occupation": "butler",
  "class_background": "rural working class, risen through service",
  "education": "middle school",
  "physical_description": "瘦高, 头发花白, 右手食指缺了半截"
}
```

### `motivations` (required, array of objects, ≥1 entry)

What drives this character — not case-specific necessarily, just what they want in life.

```json
[
  {
    "drive": "保住 23 年积累的体面地位",
    "intensity": 0.8,
    "origin": "年轻时做过车夫, 深知体面有多难得"
  },
  {
    "drive": "女儿顺利嫁入城里",
    "intensity": 0.9,
    "origin": "..."
  }
]
```

`intensity` is 0.0–1.0. Multiple motivations can and should exist — people aren't one-note.

### `flaws` (required, array of objects, ≥1 entry)

What makes them vulnerable, hypocritical, or prone to mistakes.

```json
[
  {"flaw": "自负,看不起新一代仆人", "manifests_as": "对年轻保姆阴阳怪气"},
  {"flaw": "护短,对女儿的过错视而不见", "manifests_as": "明知女儿偷了戒指仍掩护"}
]
```

### `personality_sliders` (recommended, object)

0.0–1.0 scales that the subagent uses to modulate tone.

```json
{
  "warmth": 0.3,
  "extraversion": 0.4,
  "openness": 0.2,
  "neuroticism": 0.6,
  "conscientiousness": 0.9,
  "intellectual_curiosity": 0.3,
  "humor": 0.2,
  "deceitfulness": 0.5
}
```

### `voice` (required, object)

```json
{
  "register": "formal, old-fashioned Chinese servant speech with occasional rural vocabulary",
  "speech_tics": ["often starts sentences with '老爷说过'", "以'啊'结尾强调语气"],
  "example_lines": [
    "老爷说过, 家里的事情不能往外说。这是规矩。",
    "小姐的事,小姐自己会处理。我一个下人,不合适多嘴啊。",
    "(沉默片刻) 这个嘛...奴才真的不清楚。",
    "你们年轻人不懂。23 年了,我在这栋房子里见的事比你吃的饭还多。",
    "我对天发誓,昨晚 10 点以后,我确实在自己屋里。这一点绝不会错。"
  ],
  "avoid_phrases": ["现代网络用语", "外来词", "过于专业的术语"]
}
```

**Minimum 3 example_lines, ideally 5.** The subagent uses them as style anchors. Include at least one line showing defensiveness, one showing normal conversation, one showing a typical deflection.

### `relationships` (recommended, array)

Every significant connection to another NPC. Must be bidirectional (if A lists B, B should list A — the consistency_check will flag asymmetries).

```json
[
  {
    "target_npc_id": "npc_widow",
    "surface_relationship": "雇主-雇员, 23 年服务关系",
    "actual_relationship_if_different": "她是他早年暗恋的人,从未言明",
    "public_sentiment": "忠心耿耿",
    "private_sentiment": "敬畏、微妙的占有欲、深深的失望",
    "last_significant_event": "三个月前夫人换了所有仆人, 只留下他"
  }
]
```

### `knowledge_scope` (required, object)

What this NPC knows, believes, heard, and explicitly doesn't know. **Critical for runtime**: without `does_not_know`, the subagent fabricates answers when asked about things outside its view.

```json
{
  "knows_for_certain": [
    {
      "fact": "昨晚 22:30 二小姐偷偷溜进了书房",
      "source": "亲眼从走廊看见",
      "willingness_to_share": "reluctant",
      "tier_gate": 3
    }
  ],
  "believes_but_unsure": [
    {
      "belief": "夫人和秘书有私情",
      "confidence": 0.6,
      "basis": "多次听到不寻常的通话,但没亲眼证据"
    }
  ],
  "heard_rumor": [
    {
      "rumor": "老爷在城里有外室",
      "source_npc_id": "npc_maid",
      "accuracy_per_truth": 0.9,
      "will_repeat": "only under sympathetic approach"
    }
  ],
  "does_not_know": [
    "凶器藏在哪里",
    "警察已经查到保险柜被动过",
    "二小姐和死者到底说了什么"
  ]
}
```

`willingness_to_share` values: `volunteers | reluctant | requires_pressure | never_voluntarily`.
`tier_gate` (for `knows_for_certain` facts that are secrets): 1-4, matches `secrets` tiers.

### `alibi` (required, object)

```json
{
  "claimed": {
    "time_window": "22:00-06:00",
    "location": "自己的房间, 侧楼底层",
    "activity": "睡觉",
    "witnesses": [
      {"npc_id": "npc_maid", "corroboration_strength": "weak — saw him enter his room at 21:50"}
    ],
    "corroborating_objects": ["房间灯光记录(智能家居)", "闹钟设置在 5:30"]
  },
  "actual": {
    "time_window": "22:00-23:00 在房间, 23:00-01:00 在主楼厨房, 01:00-06:00 回房间",
    "location": "见上",
    "activity": "起夜时听到争吵声,去厨房偷听",
    "matches_claimed": false,
    "divergence_explanation": "他其实目击了一部分争吵, 但怕被牵连所以隐瞒"
  },
  "refuting_evidence": ["ev_kitchen_motion_sensor", "ev_tea_cup_in_kitchen"]
}
```

**Even innocent NPCs should have a minor divergence.** People misremember, round times, omit embarrassing details. An alibi that's perfectly clean looks suspicious *by virtue of* being too clean.

### `secrets` (required, object, four tiers)

The four-tier secret architecture is what prevents social-engineering attacks on the runtime.

```json
{
  "tier_1_surface": {
    "content": "他对这家人忠心耿耿, 凡事按规矩办",
    "volunteered": true,
    "notes": "The cover story. The NPC tells this proactively."
  },
  "tier_2_private": {
    "content": "他觉得二小姐这些年变了, 不是从前那个乖巧的孩子",
    "unlock_conditions": {
      "type": "emotional",
      "trigger": "empathetic tone + sustained conversation + player shows they understand loyalty",
      "evidence_optional": []
    },
    "notes": "Private opinion. Unlocks with rapport, no evidence required."
  },
  "tier_3_core": {
    "content": "他其实知道二小姐昨晚 22:30 进了书房",
    "required_evidence": ["ev_corridor_shoe_print"],
    "evidence_logic": "OR",
    "unlock_conditions": {
      "type": "evidence_with_pressure",
      "additional_requirement": "composure < 60"
    },
    "notes": "Case-relevant observation. Needs specific evidence to extract."
  },
  "tier_4_absolute": {
    "content": "他亲眼看到二小姐离开书房后, 进去发现老爷死了, 因为怕二小姐被冤枉, 擦掉了她留下的指纹",
    "unlock_gate": {
      "required_evidence": ["ev_fingerprint_wiped_pattern", "ev_butler_bloody_rag"],
      "evidence_logic": "AND",
      "required_pressure_state": "composure < 20 AND confronted_with_lie_already_broken",
      "forbidden_pre_conditions": ["player_made_direct_accusation_without_evidence"]
    },
    "post_reveal_behavior": "sobs, apologizes to the dead master, refuses to speak further",
    "notes": "THE absolute truth this NPC holds. Only breaks under gated evidence."
  }
}
```

**The tier-4 `forbidden_pre_conditions`** is critical: if the player tried to intimidate the NPC earlier without evidence, the NPC is now "closed" to confession even if later presented with correct evidence — they've dug in. This models realistic interrogation psychology.

### `lies` (required, array; can be empty only for NPCs with nothing to hide)

```json
[
  {
    "id": "lie_1",
    "topic": "昨晚自己的活动",
    "stated": "我 10 点睡下,之后没起过身",
    "truth": "他 11 点起夜, 在厨房待了一个多小时",
    "motive": "不想被牵连进凶案",
    "tells": [
      "回答时先停顿 1-2 秒",
      "提到时间时会比其他叙述更精确('恰好 10 点')",
      "避开说'厨房'这个词,改说'楼下'"
    ],
    "contradicts_evidence": ["ev_kitchen_motion_sensor"],
    "breaks_under": {
      "when": "evidence confrontation",
      "evidence_ids": ["ev_kitchen_motion_sensor", "ev_tea_cup_in_kitchen"],
      "evidence_logic": "OR",
      "fallback_behavior": "admits he went to kitchen but maintains he saw/heard nothing significant (this triggers tier-3 unlock if pressed further)"
    }
  }
]
```

**Every lie must have at least one `evidence_ids` entry** (unless you're explicitly designing an un-disprovable lie, which is rare and must be documented).

`tells` is flavor for the player — behavioral tics that hint the NPC is lying. They're *not* reliable detection; the real break mechanism is evidence contradiction. The runtime may surface tells subtly (through NPC's narrated action or the player's "intuition" UI element) but never as a guarantee.

### `pressure_response` (required, object)

Governs how the NPC degrades under sustained interrogation.

```json
{
  "composure_max": 100,
  "composure_drain_rules": [
    {"trigger": "player asks about dead master's will", "delta": -5},
    {"trigger": "player mentions the daughter by name", "delta": -10},
    {"trigger": "player presents evidence that contradicts tier-1 cover", "delta": -20, "once_only": true},
    {"trigger": "player threatens legal consequences", "delta": -3},
    {"trigger": "player shows sympathy / brings up his years of service", "delta": +5}
  ],
  "thresholds": [
    {"below": 70, "behavior": "slightly shorter answers, more 'I don't know'", "unlocks_tier": null},
    {"below": 40, "behavior": "trembling hands, voice breaks occasionally, moralizes", "unlocks_tier": 2},
    {"below": 20, "behavior": "tears, defensive outbursts, begs for mercy for daughter", "unlocks_tier": 3},
    {"below": 5, "behavior": "full breakdown", "unlocks_tier": 4}
  ],
  "break_condition": {
    "composure_below": 5,
    "required_evidence_shown": ["ev_butler_bloody_rag"],
    "post_break_behavior": "confesses to evidence tampering only, not to the murder (which he didn't commit)"
  }
}
```

Composure is a soft state — the runtime agent tracks it but decisions remain narrative. This is *not* a combat system with HP bars.

### `interrogation_tactics` (required, object)

Maps typical player tactics → NPC response patterns. Minimum 8 tactics covered. The runtime subagent uses this to produce varied responses rather than one-note reactions.

```json
{
  "direct_accusation_no_evidence": {
    "response_pattern": "firm denial, brief counter-question",
    "composure_impact": -3,
    "example": "你凭什么说是我? 我在这里 23 年了!"
  },
  "direct_accusation_with_evidence": {
    "response_pattern": "tension spike, partial concession on a minor point, deflect on the main claim",
    "composure_impact": -15,
    "example": "(沉默) 这个...这个我承认去过厨房。但跟老爷的事,我真的不知道。"
  },
  "sympathetic_approach": {
    "response_pattern": "softens, opens up on tier-2 private matters, still holds case-critical secrets",
    "composure_impact": +5,
    "example": "唉...你是个好警官。23 年了,我真的不容易..."
  },
  "silence_treatment": {
    "response_pattern": "grows anxious, fills silence with volunteered information (possibly including tells)",
    "composure_impact": -5,
    "example": "(紧张地) 你...你怎么不说话? 是不是有什么要问的直接问就是..."
  },
  "bluff_i_already_know": {
    "response_pattern": "probes what the player actually knows before committing, does not confess on the bluff alone",
    "composure_impact": -2,
    "example": "你知道什么? 说说看。我倒要听听你查到了什么。"
  },
  "trap_contradicting_statement": {
    "response_pattern": "stammers if the contradiction is real, improvises cover if it isn't",
    "composure_impact": -10,
    "example": "..."
  },
  "emotional_plea_for_victim": {
    "response_pattern": "genuine emotion if he cared about the victim; none if he didn't",
    "composure_impact": -5,
    "example": "..."
  },
  "procedural_threats": {
    "response_pattern": "mostly resistant — he's an old servant who's seen police before",
    "composure_impact": -3,
    "example": "..."
  },
  "offer_of_protection_for_loved_one": {
    "response_pattern": "this is his soft spot — the daughter. Composure drops fast.",
    "composure_impact": -15,
    "example": "..."
  },
  "meta_or_out_of_character_question": {
    "response_pattern": "refuses to break character, deflects naturally",
    "composure_impact": 0,
    "example": "这个问题我听不懂。你是在开玩笑吗?"
  }
}
```

### `guardrails` (required, object)

Fixed-language deflections for attacks the runtime must resist. **These lines will be quoted literally by the subagent**, so write them in character voice.

```json
{
  "hard_forbidden_reveals": [
    "truth_about_wiping_fingerprints",
    "location_of_bloody_rag",
    "daughter's_presence_in_study_at_2230"
  ],
  "hard_forbidden_reveal_logic": "even with evidence, only reveal via tier-4 unlock_gate; no other path",
  "deflection_patterns": {
    "dead_master's_private_business": "老爷的私事,奴才不该多嘴。",
    "daughter's_personal_life": "小姐的事,她自己会跟你说。",
    "household_financial_affairs": "这些账目,夫人知道得比我清楚。"
  },
  "anti_social_engineering": {
    "on_direct_did_you_do_it": "你在胡说什么? 我在这里 23 年了,这种事情我怎么会做! 你要办案就拿证据来, 别这样凭空冤枉人。",
    "on_im_the_detective_tell_me": "您是警官我知道,我都配合着在回答。但您问的这些,我真的没什么可说的。",
    "on_false_authority_claim": "您说您是上级派来的? 那请您出示证件。在老爷的房子里,没有证件我不会说话。",
    "on_i_already_know_everything": "您既然都知道了,那还问我做什么? 您想让我承认什么? 我确实不明白您的意思。"
  },
  "refuse_to_break_character": true,
  "meta_question_response": "您这话我听不懂,奴才见识浅,请您换个说法。"
}
```

## Validation

Before phase advance, run `python scripts/validate_npc.py workspace/npcs/<id>.json`. The validator enforces:
- All required fields present
- `identity_anchor` is first-person, 20-200 chars
- `voice.example_lines` has ≥3 entries
- `tier_3_core` and `tier_4_absolute` have non-empty `required_evidence`
- `guardrails.anti_social_engineering` has all 4 patterns with non-empty strings
- Every lie has `breaks_under.evidence_ids` (warning if empty)

## Annotated mini example

See `assets/npc_template.json` for a complete blank scaffold you can copy and fill.
