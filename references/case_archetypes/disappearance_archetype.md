# Archetype: Disappearance 失踪案

Cases where a person is missing and the first investigative question is *what kind of case is this?* — voluntary departure, accident, abduction, murder, or staged.

Load alongside `references/tricks/disappearance.md` and often `references/tricks/identity_swap.md`.

## Signature

**Feel**: ambiguous, reconstructive, often melancholy. The missing person's absence shapes every scene; their presence is reconstructed through others.

**Canonical scale**: 6-10 NPCs, 1-2 missing persons, 15-25 evidence items, 4-10 hours story time.

**Strength**: distinctive case shape (hypothesis-switching early); emotional depth naturally present; pairs with identity / long-con tricks well.

**Weakness**: requires careful hypothesis management; risks feeling aimless if not tightly paced; emotional handling needs care.

## Skeleton template

```yaml
premise:
  missing_person_profile: <demographic / life situation at time of disappearance>
  disappearance_timestamp: when last seen, by whom
  days_elapsed: <hours / days / years (cold case)>
  reporting_party: <family / employer / roommate / self (returned)>

initial_hypotheses_to_keep_open:
  - voluntary_departure: evidence of prior planning?
  - accident: plausible route to misadventure?
  - foul_play: third-party signs?
  - staged: inconsistencies suggesting fabrication?

cast_shape:
  - reporting_party: who first raised alarm; relationship to missing
  - closest_relations: spouse / parent / best friend — know the most about daily life
  - distant_relations: estranged family with backstory
  - colleague_or_classmate: contemporary witness to recent behavior
  - last_person_who_saw: key timestamp anchor
  - suspect_if_foul_play: person with motive (often close relation)
  - historical_connection: someone from missing person's past whose recent contact matters
  - investigator_ally: professional partner or expert

discovery_pattern:
  act_1: report → initial investigation treating it symmetrically across hypotheses
  act_2: evidence accumulates → one or two hypotheses eliminated → case shape emerges
  act_3: resolution within confirmed hypothesis (found / deceased / fate revealed)

standard_evidence_types:
  - last_known_location_evidence: CCTV, witness, transit records
  - personal_effects_at_home: what's there, what's missing (packed or not)
  - financial_activity: withdrawals, card activity, money flows
  - digital_traces: phone location, social media, email activity
  - relationship_context: who was close, who was distant, current tensions
  - health_psychology: medical history, mental health, prescriptions
  - historical_context: past patterns of leaving, prior disappearances
```

## Common sub-types

### 8a. The recent disappearance (hours to weeks)
Active investigation. Hope of recovery. Ticking clock if kidnap hypothesis in play.

### 8b. The cold case disappearance (years or decades old)
Reopened or being reopened. Recovery unlikely; investigation is reconstructive. Family closure as stake.

### 8c. The staged/self-staged disappearance
Person orchestrated their own vanishing. Investigation reveals the planning; moral question is whether to respect their wishes.

### 8d. The misread disappearance
Initial report is wrong — person is somewhere voluntarily, or died by unrelated means, or was at the hospital under wrong name. Family believes it's kidnapping; case shows them the actual truth.

### 8e. The pattern disappearance
Multiple related disappearances, crosses into serial territory. Pair with `serial_with_pattern.md`.

### 8f. The identity-based disappearance (Miyabe pattern)
Missing person's identity was itself unstable. They weren't who everyone thought. Pair with `identity_swap.md` and the *All She Was Worth* template.

## Design checklist

- [ ] Initial evidence supports ≥2 hypotheses genuinely
- [ ] Each hypothesis has at least one clue specifically supporting it
- [ ] Elimination of hypotheses happens through specific evidence, not fiat
- [ ] Missing person's interiority emerges through reconstruction — they feel like a person, not a mystery
- [ ] "Why now" answered if a triggering event exists (new evidence, anniversary, witness)
- [ ] Resolution gives the player / readers a sense of closure or deliberate lingering

## Common pitfalls

- **Unearned ambiguity** — evidence obviously points to one hypothesis from early on; the ambiguity is performative
- **Missing person feels like absence, not person** — their humanity should grow through the case
- **Over-withholding** — case ends without explaining arc; readers unsatisfied
- **Convenient coincidence** — found-by-accident resolution
- **Melodramatic family** — grief as one-note; real family dynamics are multifaceted
- **Plot bulldozes character** — the missing person's story deserves honoring

## Pairings

- With **identity_swap.md** (very natural)
- With **long_con.md** — disappearance as step in longer scheme
- With **financial_crime.md** — debt / fraud-driven departure
- With **murder** — hypothesis that dominates in crime variants
- With **kidnapping.md** — adjacent archetype; sometimes the case shifts between them

## When NOT to use this archetype

- Tight single-night / closed-circle structure (disappearance needs breath)
- Pure puzzle-over-emotion focus (disappearance carries emotional weight by nature)
- Small cast requirement (<5 NPCs) — reconstructing a life needs multiple perspectives
