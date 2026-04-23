# Archetype: Pseudo-Supernatural 伪超自然

Cases framed as supernatural but resolving to natural explanation. Atmospheric emphasis; investigation peels back mystical framing.

Load alongside `references/tricks/pseudo_supernatural.md`, and usually `references/tricks/locked_room.md` or `references/tricks/nursery_rhyme_serial.md`.

## Signature

**Feel**: gothic, uncanny, atmospheric. Strong setting (old manor, temple, rural village, isolated island). Emphasis on mood.

**Canonical scale**: 5-9 NPCs, 1-3 incidents, 12-20 evidence items, 4-10 hours story time.

**Strength**: distinctive atmosphere, genre-pleasure of "rational explanation for apparent supernatural," emotional stakes often high.

**Weakness**: risks mocking belief, cultural appropriation concerns if based on specific traditions, natural explanation must feel worth the atmospheric setup.

## Skeleton template

```yaml
premise:
  supernatural_framing: <haunting / curse / prophecy / possession / cryptid / divine omen>
  cultural_context: <Japanese folklore / Western gothic / Chinese spiritual / syncretic / secular-urban>
  belief_saturation: how much the in-fiction world takes it seriously
  triggering_event: apparent supernatural occurrence that opens the case

investigation_framing:
  rational_investigator_archetype: skeptical but respectful / believer who doubts / ambiguous
  local_NPC_attitudes: vary across cast (belief, skepticism, cynical exploitation)

cast_shape:
  - the_believer: accepts supernatural framing unreservedly
  - the_skeptic: insists on rational explanation
  - the_profiteer: exploits the belief for personal gain
  - the_frightened: genuinely afraid; may have useful observation
  - the_keeper_of_lore: knows the source text / tradition
  - the_culprit: often has layered relationship with the supernatural framing (believer who's using belief, or exploiter who's now scared)
  - the_victim: affected by the incident; attitudes toward belief vary
  - the_observer: saw something; description is filtered by their framework

discovery_pattern:
  act_1: supernatural incident → witness reports → pattern of similar past events invoked
  act_2: rational investigation runs parallel to belief → natural mechanism hinted → culprit's profile emerges
  act_3: natural explanation fully revealed → but atmospheric weight preserved through culprit's emotional arc

standard_evidence_types:
  - witness_interpretations: same event described differently by skeptics and believers
  - source_texts: folklore, religious text, local history
  - physical_traces_of_staging: mechanism by which "supernatural" was produced
  - timing_patterns: event timing inconsistent with supernatural (suggesting human actor)
  - culprit_knowledge: ties culprit to specific texts or traditions
  - psychological_evidence: culprit's relationship with belief system
```

## Common sub-types

### 7a. The haunted house / ghost
Classic. Ghost seen, heard, felt. Natural explanation: impersonation, hallucination, staging, identity mistake.

### 7b. The ancient curse fulfilled
Pattern of deaths matches curse. Pair with `nursery_rhyme_serial_archetype.md` and `pseudo_supernatural.md`.

### 7c. The prophecy
Old text predicted current events. Resolution: self-fulfilling prophecy, selective pattern-matching, or deliberate replication.

### 7d. The possession
Person acts as if possessed. Resolution: drugs, psychological condition, manipulation, performance.

### 7e. The cryptid
Unknown creature blamed. Resolution: known animal, human disguise, hoax.

## Design checklist

- [ ] Atmosphere committed to — setting, language, witnesses' framing
- [ ] Natural explanation is *complete* — covers all apparent supernatural elements
- [ ] Culprit's relationship to the belief system is developed
- [ ] Rational explanation is at least as emotionally satisfying as supernatural
- [ ] Cultural traditions handled with accuracy and respect (if specific tradition is used)
- [ ] Evidence path to natural explanation is plantable

## Common pitfalls

- **Atmosphere abandoned in Act III** — sudden shift to cold procedure loses the tone
- **Resolution doesn't cover everything** — if supernatural setup had 5 mysteries and resolution addresses 3
- **Mockery of belief** — characters who believe shouldn't be flat foolish
- **Exoticizing culture** — specific traditions as convenient window-dressing rather than respectful engagement
- **Over-reliance on "hallucination" cop-out** — if entire supernatural framing reduces to "imagined it," thin
- **Rational explanation less interesting than supernatural** — disappointing reveal

## Pairings

- With **locked_room.md** — apparent supernatural impossibility
- With **nursery_rhyme_serial.md** — pattern crimes
- With **identity_swap.md** — "ghost" is living person thought dead
- With **cognitive-dissonance motive** — culprit's belief system drives action

## When NOT to use this archetype

- Tone is clean-rational procedural (mismatch)
- Reader / audience not drawn to genre atmosphere
- Cultural / religious tradition at stake is too sensitive / high-risk to handle well
- Intake specified `content_redlines` restrict atmospheric darkness
