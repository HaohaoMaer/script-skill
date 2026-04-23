# Phase 7 — Handoff 交付装配

**Your job in this phase**: Assemble the final deliverable package — a complete, self-contained folder that the user's downstream systems (their AI interrogation runtime, their scoring agent, their front-end) can consume without ever touching `workspace/`. This phase never edits truth; it only packages and formats.

## Why this phase exists

Through phases 1-6, artifacts live in `workspace/` with internal names and scattered files. The user's downstream development needs **one clean folder** with stable file paths, human-readable scripts, and a spoiler-free player briefing. The handoff package is the contract between this skill and everything the user builds next.

## What to produce

`workspace/handoff/<case_id>/` containing:

```
<case_id>/
├── manifest.json                    # What's in this package, schema versions, checksums
├── truth.json                       # Immutable ground truth (for scoring agent only)
├── script.md                        # Full literary screenplay (human-readable)
├── dm_handbook.md                   # DM/author-facing walkthrough with all secrets
├── player_briefing.md               # Spoiler-free intro the player sees
├── timeline.md                      # Master timeline as a table
├── evidence_graph.md                # Visual reference for evidence relationships
├── npcs/
│   ├── npc_<id>.json                # One file per NPC (runtime feeds these to its subagents)
│   └── ...
├── evidence/
│   └── evidence.json                # Full evidence array (some fields filtered for player)
└── README.md                        # Package overview + usage notes for downstream dev
```

## Files to load

- Every file in `workspace/` — this phase reads widely, writes to `workspace/handoff/`
- `references/runtime_handoff_spec.md` — the exact interface contract for file formats

## Workflow for this phase

### 7a. Run the packaging script

```bash
python scripts/package_handoff.py
```

This script:
- Reads the full workspace
- Copies files into `workspace/handoff/<case_id>/` with correct structure
- Generates `manifest.json` with file inventory, SHA256 checksums, schema versions
- Validates all required files are present
- Exits non-zero if anything is missing

If the script fails, fix the underlying issue (usually a missing field in truth or an NPC) and re-run. Don't hand-patch the handoff folder — re-run the script so everything stays consistent.

### 7b. Write `script.md` (the literary screenplay)

This is the human-readable narrative version. Structure:

```markdown
# <案件标题>

## 楔子 / Prologue
<atmospheric opening — the scene before the incident, as the DM might read aloud>

## 第一幕: 发现 / Act I: Discovery
### 场景 1: <location>
<narrative prose describing the scene>

**在场人物**: <npc_1>, <npc_2>

**可搜查物品**: <ev_1>, <ev_2>
(引述 ev_1.description 给玩家看到的文本)

### 场景 2: ...

## 第二幕: 调查 / Act II: Investigation
<guidance on NPCs available for interrogation, evidence unlocks, key turning points>

### 审讯侧写 — <npc_name>
**Tier-1 表层** (NPC 主动会说):
> "<sample line pulled from npc.voice.example_lines>"

**Tier-2 解锁条件**: <summary>
**Tier-3 解锁条件**: <summary>
(tier-4 不在 script.md 暴露;仅在 dm_handbook.md)

## 第三幕: 真相 / Act III: Revelation
<how the truth emerges — a dramatized version of the final deduction, careful about spoilers>

## 尾声 / Epilogue
<epilogue_resonance from truth.json, rendered as narrative>
```

Write this in the user's `output_language` from intake. Literary tone, not technical. This is the file an author reads to feel the case.

### 7c. Write `dm_handbook.md` (author/DM-facing spoiler doc)

Everything the DM/facilitator needs. Structure:

```markdown
# DM Handbook: <case>

## 一句话真相
<culprit> 用 <method> 在 <time> 于 <location> <action>, 动机: <motive summary>.

## 完整真相链
1. <T-24h>: <setup event>
2. <T-3h>: ...
3. <T-0>: <the incident itself>
4. <T+1h>: <cover-up>
...

## 每个 NPC 的真相
### <NPC 1 name>
- 真实身份: <identity>
- 真实动机: <motive>
- 说的所有谎: <list from npc.lies>
- 藏的所有秘密: <all 4 tiers>
- 可被哪些证据击破: <list>

## 证据解读速查
<table mapping each ev_id to its meaning>

## 红鲱鱼与反驳
<list each red herring with the resolving evidence>

## 玩家卡壳时的提示阶梯
- Light hint: "注意 <location> 的 <detail>"
- Medium hint: "对比 <ev_A> 和 <ev_B>"
- Heavy hint: "<npc_X> 在关于 <topic> 的说法上撒了谎"

## 常见玩家推理错误与处理
<list 3-5 most likely wrong theories + how to gently redirect>
```

### 7d. Write `player_briefing.md` (spoiler-free intro)

What a player sees when they start. Typically 200-400 words:
- Setting (era, place, weather, mood)
- Victim / target (public persona only, no hidden layer)
- The incident (what was discovered, when, by whom)
- The player's role (侦探 / 警探 / 调查顾问 / 业余侦探 — from intake or default to 侦探)
- The stakes (what happens if they succeed / fail)
- First objective ("audit the crime scene", "interview the household")

No names of suspects as suspects. No references to motives. No hints at the trick.

### 7e. Write `timeline.md` (master timeline as table)

A single large table with every event from truth.json, evidence.json, and NPC alibis (both claimed and actual). Columns: Time, Event, Location, Participants, Public_Knowledge, Evidence_Links, Notes.

Two views:
- **Master timeline**: everything
- **Player-visible timeline**: only events the player has access to from evidence and testimony

### 7f. Write `README.md` for downstream developers

```markdown
# <Case Title> — Handoff Package

**Schema versions**: truth v<x>, npc v<y>, evidence v<z>  
**Package generated**: <timestamp>  
**Case language**: <lang>

## Quick orientation
- Want to read the case as a human? → `script.md`
- Want the full spoiler walkthrough? → `dm_handbook.md`
- Want to show a player the opening? → `player_briefing.md`
- Building an NPC roleplay agent? → feed `npcs/<id>.json` as agent context (never show `truth.json` to NPC agents)
- Building a verdict scoring agent? → feed `truth.json#/judgement_rubric` to the scoring agent

## File map
<describe each file>

## Interface contracts
<point to references/runtime_handoff_spec.md for schema references>

## Known limitations / design notes
<anything the author noted — e.g., "this case assumes modern-day forensics; see dead_tricks.md for what we avoided">
```

### 7g. Final checks

Run the packager's verification mode:
```bash
python scripts/package_handoff.py --verify
```

Checks:
- All files in manifest exist
- Checksums match
- No `truth.json` content leaks into `player_briefing.md` or any `npcs/*.json`
- All NPC files reference only evidence_ids in `evidence/evidence.json`

### 7h. Present to user

1. Show the folder structure as a tree.
2. List the key files with one-line descriptions.
3. Offer: "要我把整个 handoff 包移到 /mnt/user-data/outputs/ 让你下载吗?"
4. If yes, copy the package and call `present_files`.
5. Update `state.phase` → `handoff_complete`.

## Output template

```
✅ Phase 7 交付包已装配完成。

**案件**: <title>
**包路径**: workspace/handoff/<case_id>/

**文件结构**:
<case_id>/
├── manifest.json
├── truth.json              (真相 JSON, 仅供下游评分系统, 切勿喂给 NPC agent)
├── script.md               (文学体剧本, <n> 字)
├── dm_handbook.md          (带完整剧透的 DM 手册)
├── player_briefing.md      (给玩家看的无剧透开场, <n> 字)
├── timeline.md             (主时间线表格)
├── evidence_graph.md       (证据图)
├── npcs/                   (<n> 个 NPC JSON, 每个可直接喂给角色扮演 subagent)
├── evidence/evidence.json  (完整证据数组)
└── README.md               (下游开发者指南)

**校验**: package_handoff.py --verify 全部通过

**下游接入点**:
- NPC 角色扮演: 读 `npcs/npc_*.json`, 不要读 truth
- 玩家裁决评分: 读 `truth.json#/judgement_rubric`
- 案件概要展示: 读 `player_briefing.md`
- 作者/DM 参考: 读 `dm_handbook.md`

要我把整个包移到 /mnt/user-data/outputs/ 让你下载吗? 还是需要调整哪里?

[AWAITING_APPROVAL: phase-7]
```

## Common pitfalls

- **Leaking spoilers into `player_briefing.md`.** Triple-check this file. Any mention of the culprit's name in a suspicious context, any hint at the trick, any reference to motive — kill it.
- **Leaving NPC JSON files with `_ground_truth` private fields.** The packager should strip any key starting with `_` from NPC files. If you hand-edit handoff files, you risk reintroducing leaks.
- **Forgetting to sanitize `dm_handbook.md`'s tone.** It's spoiler-heavy, but it's still a document someone reads — don't write it as a JSON dump. It's a guide, not a schema.
- **Not testing the manifest's checksums.** If downstream dev relies on checksums to detect tampering, they need to be correct. The packager generates them; trust it, don't hand-edit files afterward.
- **Assuming `script.md` is a screenplay for actors.** It's a **reading document** — narrative prose a facilitator or solo reader can follow. Don't format it like Fountain script syntax unless the user asked for that.
