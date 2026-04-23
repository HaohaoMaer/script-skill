# Archetype: Locked Room / Closed Circle 密室/暴风雪山庄

A reusable case skeleton for locked-room and closed-circle mysteries. Use this as a template in phase 2 when `intake.case_type` is "locked_room" or "closed_circle".

Load alongside `references/tricks/locked_room.md` for specific trick mechanics.

## Signature

**Feel**: isolation + impossibility. A small group cut off from outside help; a crime that couldn't have been committed by any of them.

**Canonical scale**: 5-8 suspects, 1-3 victims, 8-15 evidence items, 10-16 hours of story time (single night + following morning typically).

**Strength**: pure puzzle pleasure, controlled cast, impossibility hook.

**Weakness**: risks feeling sterile; emotional stakes can be lower than case types with external-world texture.

## Skeleton template

```yaml
premise:
  isolation_mechanism: <storm / landslide / cut bridge / island / snowed-in resort / pre-modern rural area>
  closed_duration: <hours_or_days>
  guest_count: <5-8>
  host_type: <mansion owner / inn proprietor / group organizer>
  gathering_pretext: <reunion / inheritance reading / business meeting / wedding / anniversary>

victim_pattern:
  primary_victim_role: <host / guest with hidden history / known enemy of group>
  impossibility_type: <physical locked room / no-footprints / on-water / psychological>

cast_shape:
  - host: visible authority, may or may not be culprit
  - outsider: recent arrival with less-known background
  - old_friend: deep history with victim, possible grudge
  - family_member: inheritance angle
  - staff: access to everything, low-suspicion default
  - specialist: (doctor / lawyer / butler) useful for exposition
  - second_victim_candidate: whose death shifts investigation

discovery_pattern:
  act_1_shape: gathering introductions → sense of wrongness → first body discovered
  act_2_shape: impossibility established → each suspect interrogated → second body or escalation
  act_3_shape: the "Lecture" scene where the impossibility is broken down → reveal

standard_evidence_types:
  - physical_traces_at_scene: 3-5 items
  - testimony_contradictions: 2-4 items
  - architectural_details: 1-3 items (blueprint, hidden passage, dumbwaiter)
  - backstory_links: 3-5 items (why these people together)
  - timing_reconstruction: 2-3 items

typical_solutions:
  physical:
    - delayed-action sealing
    - unknown secondary access
    - misreading of the seal state
    - timing is different from presumed
  psychological:
    - manipulated suicide
    - induced paranoia
  framing:
    - one suspect sets up scene to implicate another
  group:
    - multiple culprits share the act (the Orient Express variant)
```

## Common sub-types

### 1a. The country manor
Classic English-cozy-adjacent: gathered guests, old family home, multiple generations of secrets. Tone: ironic, class-observant.

### 1b. The snowed-in resort
Contemporary, often alpine or rural. Modern comms cut off (power, phone, internet). Tone: isolation and practical problem-solving.

### 1c. The island
Most extreme isolation. Tone: paranoid, Christie-like (*And Then There Were None*). Often combines with nursery_rhyme_serial archetype.

### 1d. The ship
Closed vessel. Often cruise (modern) or pre-modern voyage. Architectural complexity: cabins, corridors, restricted access.

### 1e. The locked institution
Asylum, monastery, lab, research station. Cast is institutional — staff and residents. Tone: procedural + gothic.

## Design checklist

- [ ] Isolation mechanism is verifiable (how exactly is the group cut off? would they trust it?)
- [ ] Cast is varied enough — different occupations, generations, relationships
- [ ] The impossibility has at least one mechanism that suggests it
- [ ] ≥3 clues point to the culprit (Three-Clue Rule)
- [ ] ≥1 red herring per ~2 suspects
- [ ] The solution's "trick" is hinted at in the first half
- [ ] The gathering pretext generates plausible tension among cast
- [ ] Service/staff NPCs have purpose beyond "servant stereotype"

## Common pitfalls

- **Isolation feels artificial** — the characters choose to stay (phones work fine; why?)
- **Cast too homogenous** — all same type (all businessmen, all old friends) creates sameness
- **Locked room mechanism unhinted** — reveal feels like author pulling rabbit from hat
- **Over-reliance on "servants know nothing"** — modern audiences read servants as rounded characters

## Pairings

- With **nursery_rhyme_serial.md** → And Then There Were None structure
- With **identity_swap.md** → guest is not who they claim
- With **pseudo_supernatural.md** → the house feels haunted
- With **long_con.md** → gathering is itself part of a scheme

## When NOT to use this archetype

- Your intake wants modern-urban-procedural feel (use serial or murder-procedural archetypes)
- Your intake wants non-homicide case (use heist, long_con, or kidnap archetypes)
- Scale needs to be large (10+ suspects) — locked circles rarely scale well past 8
