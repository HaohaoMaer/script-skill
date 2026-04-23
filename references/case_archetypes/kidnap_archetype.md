# Archetype: Kidnapping 绑架案

Cases centered on the abduction of a person, including actual, staged, self-staged, and hoax-kidnap variants.

Load alongside `references/tricks/kidnapping.md`.

## Signature

**Feel**: ticking clock, emotional, high-stakes. Strong interpersonal dimension — family of victim is always in the case.

**Canonical scale**: 5-9 NPCs, 1-2 kidnap victims, 12-20 evidence items, 3-8 hours story time.

**Strength**: inherent urgency, emotional motivation built in, natural pacing.

**Weakness**: risks melodrama, sensitive content requires careful handling, hoax/self-staged variants require careful misdirection.

## Skeleton template

```yaml
premise:
  victim_age_vulnerability: <child / teenager / adult / elder>
  victim_profile: <why them specifically>
  reported_by: <family member / colleague / school / self>
  time_since_abduction: <hours / days / weeks>

case_type_branch:
  ransom_demanded: yes/no (if yes, investigate communications)
  body_found: yes/no (determines if this is also homicide)
  victim_return_possible: yes/no (shapes stakes)

cast_shape:
  - victim: if recoverable; their perspective matters
  - family_of_victim: closest relatives, various relationships to victim
  - family_suspect: family member with motive (inheritance, custody, secret)
  - outside_suspect: person with grievance against victim or family
  - witness_of_abduction: saw something relevant
  - expert: ransom negotiator / forensic / former victim
  - professional_investigator: police contact
  - complicit_party: someone helping (voluntarily or coerced)

discovery_pattern:
  act_1: abduction reported → scene review → initial suspect pool
  act_2: ransom contact (if any) → alternative hypotheses explored → focus narrows
  act_3: location / culprit / true-shape revealed → recovery attempt / post-recovery investigation

standard_evidence_types:
  - abduction_scene_forensics: physical traces at taking point
  - ransom_communications: if present, heavily analyzed
  - victim_patterns: routine that made abduction possible
  - family_dynamics: relationships that bear on motive
  - access_and_opportunity: who could have taken the victim when
  - location_clues: where is the victim being held
  - behavioral_evidence: culprit's actions inconsistent with innocence
```

## Common sub-types

### 6a. The ransom kidnap (classic)
Standard: abduction, demand, negotiation, resolution. Clear arc.

### 6b. The self-kidnap
"Victim" orchestrated it. Investigation reveals inconsistencies. The puzzle is who the victim was evading or extracting from.

### 6c. The custody / relationship kidnap
Kidnapper had prior relationship — often a parent, ex-partner, obsessive connection. Moral complexity.

### 6d. The "they aren't a victim" reveal
Person reported missing was never actually taken — dead by other means, voluntarily elsewhere, never existed as reported.

### 6e. The staged-kidnap cover
The "kidnap" is cover for the real crime: the victim has been killed and the kidnap narrative is meant to buy time / redirect suspicion.

### 6f. The kidnap-in-progress (prospective)
Case begins during abduction. Player races to prevent harm. Different pacing from retrospective.

## Design checklist

- [ ] Victim profile: why this person specifically; not arbitrary target
- [ ] If ransom involved: demand specifics (amount, currency, delivery method) consistent with culprit capability
- [ ] Disposition plan addressed: what does culprit intend to do with victim?
- [ ] Family dynamics explicit — relationships, history, current tensions
- [ ] Time pressure is real but not artificially accelerated
- [ ] Content sensitivity observed (especially for minor victims, violence depiction)

## Common pitfalls

- **Victim is object, not person** — even in absence, the victim's humanity should present through others' recollections
- **"They're fine" endings feel hollow** — recovery without cost feels unearned
- **Over-reliance on last-minute rescue** — cleverness in resolution requires setup
- **Melodramatic family** — one-note grief / anger; real family dynamics in crisis are more varied
- **Ransom demand mechanically convenient** — demands should track culprit's capability and family's means
- **Insensitive handling of child victims** — follow `content_redlines` and avoid graphic harm depiction

## Pairings

- With **identity_swap.md** — especially self-kidnap variant
- With **financial_crime.md** — ransom laundering, insurance angle
- With **long_con.md** — elaborate pre-abduction setup
- With **murder** — kidnap that turned fatal

## When NOT to use this archetype

- Puzzle-pure preferred (kidnaps carry emotional weight that may overwhelm pure puzzle aim)
- Content redlines heavily restrict violence/minor-harm — may not have room to work
- Setting without plausible investigation structure (if no authority exists, cases become different genre)
