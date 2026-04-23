# Archetype: Alibi Puzzle 不在场证明之谜

Cases whose central puzzle is breaking (or constructing) an alibi. The who is usually known early; the question is how and when.

Load alongside `references/tricks/alibi_constructions.md`.

## Signature

**Feel**: urban, procedural, precise. The mystery is mechanical — timing, logistics, verification.

**Canonical scale**: 4-7 suspects, 1-2 victims, 10-18 evidence items, 2-6 hours story time.

**Strength**: strong puzzle appeal; benefits from modern forensic / electronic evidence; satisfying logic-chain reveals.

**Weakness**: can feel cold without emotional anchoring; technical detail can overwhelm.

## Skeleton template

```yaml
premise:
  victim_schedule: precisely-documented routine (business owner, commuter, scheduled professional)
  crime_timing: within a specific window established by forensic TOD
  primary_suspect_profile: known to victim, has motive, claims specific alibi for the window

cast_shape:
  - primary_suspect: has plausible but brittle alibi
  - corroborating_witness: supports the alibi; may be complicit, manipulated, or honestly mistaken
  - secondary_suspect: also has motive but cleaner alibi (red herring)
  - innocent_witness: saw something that doesn't fit
  - victim_associate: knew the victim's routine, shares backstory
  - investigator_ally: helps the player navigate alibi verification

discovery_pattern:
  act_1: crime discovered, suspects identified, alibis claimed
  act_2: alibis verified → one or more shows subtle inconsistency → timeline reconstruction
  act_3: the specific mechanism of alibi construction revealed → culprit confronted with evidence

standard_evidence_types:
  - transit_records: CCTV at stations, ticket records, cellular tower data
  - electronic_presence: phone logs, app activity, social media posts
  - financial_records: card transactions time-stamped
  - physical_traces: trace evidence at scene placing/eliminating suspect
  - witness_testimony: multiple witnesses whose accounts differ
  - timing_anchors: external events (TV broadcasts, weather) that can timestamp actions
```

## Common sub-types

### 2a. The transit puzzle (Matsumoto tradition)
Suspect's alibi depends on exact transportation timing. Breaking the alibi requires figuring out they took a specific unlisted route.

### 2b. The witness-network alibi
Suspect's alibi depends on multiple witnesses. Puzzle is identifying which witness is (complicit / mistaken / honest but imprecise).

### 2c. The electronic alibi
Modern: suspect's alibi is phone location, app activity, smart-home data. Breaking requires finding the mechanism (accomplice, automation, device manipulation).

### 2d. The inverted alibi (advanced)
Suspect establishes alibi for a fake time/location; real crime is elsewhere. Reader and investigator both investigate the wrong thing initially.

## Design checklist

- [ ] Culprit's motive is clear before the alibi becomes relevant
- [ ] The alibi has *at least one* planted seed of vulnerability in early evidence
- [ ] Timeline is plotted minute-by-minute in phase 5
- [ ] Travel physics between locations is verified (`timeline_check.py` catches this)
- [ ] The alibi mechanism is mechanistically specific (not "somehow managed")
- [ ] Modern electronic evidence is addressed (even if ruled out)

## Common pitfalls

- **The trick is clever but unobservable** — player can't reach the breaking evidence
- **Modern methods ignored without explanation** — in 2025 settings, why isn't cell data enough?
- **Alibi-breaking evidence is implausibly coincidental** — CCTV happened to be working, one bystander happened to recognize
- **Culprit is over-lucky** — their construction depended on too many things going right

## Pairings

- With **identity_swap.md** → body-double alibi
- With **long_con.md** → years of alibi-preparation
- With **financial_crime.md** → alibi for a specific scheduled act

## When NOT to use this archetype

- The case is primarily about motive/psychology (use closed_circle or domestic archetype)
- The case requires large cast (alibi puzzles work best with tight cast)
- Setting is pre-modern without reliable timekeeping (alibi puzzles need precise timing)
