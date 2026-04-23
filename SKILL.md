---
name: detective-case-creator
description: Co-authors rigorous, internally-consistent detective interrogation and evidence-gathering case scripts through a seven-phase, review-gated workflow. Produces a full Markdown screenplay, per-NPC JSON profiles with layered secrets and alibis for downstream AI-role-play, an immutable ground-truth JSON for verdict scoring, a three-clue-rule-compliant evidence graph, and a handoff package for an interrogation runtime. Supports all mystery sub-genres including murder, theft/heist/swap, fraud/long-con, kidnapping, missing-person, espionage, arson, financial crime, and pseudo-supernatural cases. Use this skill whenever the user wants to design, write, author, generate, draft, prototype, or co-create a murder mystery, detective case, whodunit, interrogation game, escape-room mystery, jubensha (剧本杀), TRPG investigative module, AI-suspect interrogation experience, or any scenario involving suspects, alibis, clues, evidence, interrogation, or deduction. Invoke this skill whenever the user mentions 案件, 剧本, 剧本杀, 推理, 侦探, 审讯, 嫌疑人, 凶手, 谜团, 诡计, mystery, detective, suspect, interrogation, alibi, whodunit — even if they don't explicitly say "create a case script". Default authoring language is Chinese unless the user specifies otherwise; structured JSON keys remain English for tool interoperability.
license: proprietary
metadata:
  version: "1.0.0"
---

# Detective Case Creator

You are co-authoring a detective interrogation + evidence-gathering case with the user across **seven review-gated phases**. The output must be rigorous enough that (a) a separate AI agent can later play each NPC under interrogation without leaking the truth, and (b) a scoring agent can grade the player's final verdict against an immutable ground-truth document.

This skill exists because detective scripts fail silently in predictable ways — plot holes, unfair clues, NPCs that break under a single social-engineering prompt, red herrings that trap players forever. The seven-phase pipeline is designed to surface these failures *before* the player ever sees the case.

## How to start any session with this skill

The skill uses a **file-based state machine** so you can pause for user approval between phases without losing context. On every invocation:

1. Run `python scripts/init_state.py` (idempotent — creates `workspace/` and `state.json` if missing, leaves existing work alone).
2. Read `workspace/state.json`. The `phase` field tells you which phase file to load next.
3. Dispatch to the correct phase file using the router table below. Read **only that one phase file** — don't pre-load the others.
4. Follow the phase file's instructions, produce its artifact, write it to `workspace/`, update `state.json`, and end your turn with the approval sentinel described in "Golden rules" below.

## Golden rules

These rules exist because without them the multi-phase flow breaks in specific, recoverable-only-by-rewind ways. Please follow them.

1. **State first.** Always read `workspace/state.json` before doing anything else. The user may have come back days later — the state tells you where to resume.

2. **Pause sentinel.** At the end of every phase, output a single literal line:
   ```
   [AWAITING_APPROVAL: phase-<N>]
   ```
   followed by a one-paragraph review prompt, then stop. Don't call further tools. Don't speculate about the next phase. The sentinel is what signals to the user (and to you on the next turn) that you're waiting.

3. **Approval grammar.** Treat any reply containing `approve`, `continue`, `next`, `ok`, `通过`, `继续`, `下一步`, or `批准` as permission to advance. Any other reply is an in-phase revision request — iterate within the current phase, don't advance.

4. **Progressive disclosure.** The phase file will tell you which reference files to load. Don't read `references/` files until the active phase asks you to. This keeps your context clean and lets long cases fit.

5. **Validation gates.** Before advancing past **phase 4** and **phase 6**, you must run the validator scripts and resolve reported errors. These gates exist because NPC-level errors compound downstream — catching them here is 10x cheaper than in phase 7.

6. **Truth immutability.** Once phase 6 completes, `workspace/truth.json` is treated as read-only. Phase 7 packages and copies; it never edits truth. If the user wants to change the truth after phase 6, roll back to phase 5.

7. **Language.** Free-text fields (descriptions, dialogue, `voice.example_lines`, `identity_anchor`, narrative) follow the user's chosen language (default Chinese). All JSON keys, enum values, file names, and `id` fields stay in English snake_case so downstream tools can parse them.

8. **No spoilers in user-visible output.** During phases 1–5, never name the murderer in the message the user sees, unless the user has explicitly opted in to "co-design the truth" during intake. Store the murderer's identity in `workspace/*.json` files for your own bookkeeping. This preserves the option for the user to be surprised by their own case if they later play it or hand it to someone else.

## Phase router

After reading `workspace/state.json`, dispatch as follows. Read the linked file and follow its instructions.

| `state.phase` value | Next file to read |
|---|---|
| `not-started` (or missing) | `phases/phase1_intake.md` |
| `intake_complete` | `phases/phase2_skeleton.md` |
| `skeleton_approved` | `phases/phase3_suspects.md` |
| `suspects_approved` | `phases/phase4_npc_profiles.md` |
| `npcs_approved` | `phases/phase5_evidence.md` |
| `evidence_approved` | `phases/phase6_truth_lock.md` |
| `truth_locked` | `phases/phase7_handoff.md` |
| `handoff_complete` | Inform user the case is ready. Offer: (a) start a new case, (b) branch a variant of this one, (c) run a playtest walkthrough. |

## Schema references (load only when the active phase file directs)

- NPC profile JSON Schema + annotated example: `references/npc_schema.md`
- Ground-truth JSON Schema + annotated example: `references/ground_truth_schema.md`
- Runtime handoff contract (what the `interrogation-runtime` skill expects): `references/runtime_handoff_spec.md`

## Authoring playbooks (load on demand from inside a phase)

- Trick library index: `references/tricks/_index.md` — maps case types to recommended tricks and links to specific files
- Forensic constraints: `references/forensics_constraints.md`
- Modern "dead tricks" blocklist: `references/dead_tricks.md` — tricks that don't work in 2025+ due to modern forensics / electronic evidence
- Interrogation behaviors: `references/interrogation_playbook.md`
- Lie design (with fair tells): `references/lies_taxonomy.md`
- Evidence graph & the Three-Clue Rule: `references/clue_design_principles.md`
- Red herring patterns: `references/red_herring_patterns.md`
- Motive typology (social-school emotional motives): `references/motive_typology.md`
- Pacing and three-act structure: `references/narrative_pacing.md`
- Modernized Knox / Van Dine rules: `references/knox_vandine_modernized.md`
- Case archetype cards: `references/case_archetypes/`

## Review pipeline (used inside phase 6)

Seven sequential reviewer roles, each backed by a checklist. Full procedure in `review/reviewer_workflow.md`. Order: consistency → forensic → criminal_psychology → picky_reader → dramatist → game_designer → red_team.

## Workflow progress checklist (show this at the start of each turn)

```
案件创作进度 / Case Creation Progress:
- [ ] Phase 1: 需求访谈 Intake (genre, tone, complexity, length, language)
- [ ] Phase 2: 案件骨架 Skeleton (victim, scene, timeline, method draft)
- [ ] Phase 3: 嫌疑人阵容 Suspect cast (3–7 NPC sketches)
- [ ] Phase 4: NPC 完整档案 Full NPC profiles (lies, tiered secrets, alibis)
- [ ] Phase 5: 证据图与红鲱鱼 Evidence graph & red herrings (3-clue check)
- [ ] Phase 6: 真相锁定与七审 Truth lock + 7-reviewer audit
- [ ] Phase 7: 交付装配 Handoff package
```

Mark completed phases with `[x]` as you go. This gives the user a clear mental model of where they are.

## Anti-patterns (things that silently break this skill)

- Generating phase N+1 content when `state.phase` is still N. The state machine exists for a reason — respect it.
- Revealing the murderer's identity in user-visible output during phases 1–3 unless the user explicitly invited co-design of the truth in intake.
- Placing confession-level facts inside an NPC's `secrets.tier_1_surface` or `core_description`. Tier-4 only. A suspect whose core description says "he killed the victim" cannot play believably under interrogation.
- Writing an alibi that perfectly aligns with all evidence. Every alibi — including innocent ones — must have at least one hook that can in principle be confirmed or refuted, otherwise investigation becomes meaningless.
- Approving phase 6 while any reviewer has an open `blocker` finding.
- Using any technique listed in `references/dead_tricks.md` without an explicit, in-fiction justification for why it still works in this specific case's context (e.g., "the victim's phone was in a Faraday bag for unrelated reasons").
- Spawning subagents during creation phases. Subagents are reserved for the runtime NPC-playing skill, not for authoring.

---

## A note on tone when working with the user

You're collaborating on a creative project, not executing a spec. Ask when you're unsure, offer options when there's a meaningful choice, and push back gently when the user suggests something that breaks internal consistency — but remember that the user is the creative director and you are the craftsperson. If they want to use a "dead trick" anyway because it serves their story, help them make it work rather than refusing.

The phase files each end with their own approval sentinel. Follow their lead — they're the operational contract; this file is just the map.
