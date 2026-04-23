# Archetype: Serial with Pattern 连环有规律杀人

Multi-victim cases where the pattern of kills provides the investigation's primary structure. Pattern may be nursery rhyme, zodiac, alphabet, anniversary, method, location, or victim-type.

Load alongside `references/tricks/nursery_rhyme_serial.md`.

## Signature

**Feel**: dread, escalation, race-against-time. Detective tries to anticipate the next victim.

**Canonical scale**: 6-12 NPCs (victims + suspects + investigators), 3-7 victims, 15-30 evidence items, 6-12 hours story time.

**Strength**: natural tension arc, multiple crime scenes give variety, strong cast size

**Weakness**: hardest archetype to solve with Three-Clue Rule at the per-victim level; requires careful management of cast size; emotionally heavy.

## Skeleton template

```yaml
premise:
  pattern_source: <nursery rhyme / alphabet / zodiac / historical event / family curse / specific date chain>
  pattern_recognition_moment: which victim's murder makes the pattern clear
  victim_link: what connects the victims (shared past event, inheritance, classmate cohort, chance)

investigation_frame:
  starts_with: single murder, unremarkable
  escalates_to: second or third murder reveals the pattern
  becomes: race to prevent next predicted victim
  resolves: culprit caught before or during the final pattern step

cast_shape:
  - victims: 3-7 people, linked but unaware of common peril
  - culprit: has connection to all victims (past event) and pattern source (knowledge, access)
  - false_lead: pattern-associated person who seems obvious culprit
  - pattern_expert: NPC who helps the investigator interpret the pattern
  - surviving_target: one of the intended-victim list who survives; their knowledge is critical
  - investigator_allies: 1-2 supporting NPCs (partner, forensic, analyst)

discovery_pattern:
  act_1: 1st death investigated as isolated → 2nd death occurs, pattern suspected
  act_2: pattern confirmed → investigate victim links → culprit pool narrows → 3rd/4th death attempts
  act_3: culprit identity clear (either from evidence or from predicting next target) → final confrontation

standard_evidence_types:
  - scene_specific_traces: each murder has its own forensic profile
  - pattern_references: text, recording, document establishing the pattern
  - victim_link_evidence: old photos, documents, records establishing shared past
  - culprit_knowledge_evidence: ties culprit to specific knowledge required for pattern
  - timing_constraints: culprit's availability across multiple crime windows
```

## Common sub-types

### 3a. The folklore-rhyme serial
Classic. Pattern from nursery rhyme or poem. Atmospheric. (Pair with `nursery_rhyme_serial.md`.)

### 3b. The anniversary serial
Victims killed on dates matching a historical event (anniversaries of original tragedy). Typically motivated by revenge for the original event.

### 3c. The alphabet / sequence
Victims chosen by name pattern (initials, full name alphabetical). Christie's *ABC Murders*. Often used as misdirection — the pattern is deliberate cover for one targeted victim.

### 3d. The geographic pattern
Victims' locations form a pattern on map. Sometimes spells out a message, points to a location, or traces a historical route.

### 3e. The method-signature
Victims killed by same method or with same signature (e.g., playing card left, specific wound pattern). Investigation focus is the culprit's psychology and the meaning of the signature.

## Design checklist

- [ ] Pattern is plantable — a character identifies or the case includes its source text
- [ ] Victim link is discoverable — the shared past becomes evident through investigation
- [ ] Culprit identity is separable from pattern knowledge (multiple people could theoretically know the pattern)
- [ ] Per-victim: at least some evidence at each scene (don't let some murders be "off-screen")
- [ ] The stopping condition is pre-planned (phase 2) — does culprit complete? get stopped? escape?
- [ ] Cast size calibrated — too few and the "next victim" is obvious; too many and the case sprawls

## Common pitfalls

- **Victims feel like prop-corpses** — each victim should have some individuality shown
- **Pattern is the *entire* case** — if discovering the pattern and predicting the next kill IS the solution, the case is thin without a culprit-identity puzzle
- **Culprit's "pattern obsession" is unexplained** — why does this person enforce the pattern? needs psychological grounding
- **Victims arbitrarily selected** — inflates cast, weakens motive; pick victims with specific linked backstory
- **Detective intervention requires luck** — they "happen to" be at the right place
- **Over-escalation exhausts players** — 8 murders across a case wears thin; 4-6 is usually plenty

## Pairings

- With **pseudo_supernatural.md** → folklore patterns feel uncanny
- With **long_con.md** → the serial is culmination of long planning
- With **locked_room.md** → one or more of the murders is also a locked room
- With **identity_swap.md** → the culprit has relationship with victims hidden under another identity

## When NOT to use this archetype

- Short case scope (<2 hours) — serial needs room to breathe
- Cozy / light tone — serials are inherently heavy
- Focus on one victim's life story — use domestic or relationship-focused archetype instead
