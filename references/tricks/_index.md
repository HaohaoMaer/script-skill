# Tricks Library — Index

This directory contains trick design references organized by **case type** (the authoring entry point) with cross-references by **trick mechanism type** (for composition).

Phase 2 (skeleton) and phase 5 (evidence) load 1-3 of these files depending on the case.

## Files in this directory

### Murder-adjacent mechanisms
- `locked_room.md` — Physical, psychological, and generalized locked rooms
- `alibi_constructions.md` — Time-shift tricks, witness fabrications, identity-based alibis
- `dying_message.md` — Victim's last clue left for discovery
- `disappearing_weapon.md` — Weapons that vanish (with modern viability notes)
- `identity_swap.md` — Twins, doubles, body switches, disguise
- `nursery_rhyme_serial.md` — Pattern-driven serial killings
- `narrative_tricks_in_game.md` — How to adapt literary unreliable-narrator tricks to interactive play

### Non-murder case types
- `theft_swap.md` — Heists, substitutions, clever theft
- `long_con.md` — Extended fraud, deception scheme arcs
- `kidnapping.md` — Abduction, ransom, and the tricks unique to this genre
- `disappearance.md` — Missing persons (voluntary vs involuntary)
- `espionage.md` — Intel theft, infiltration, double agents
- `pseudo_supernatural.md` — Apparent supernatural, natural solution
- `arson.md` — Fire-as-method, motive typology for arson
- `financial_crime.md` — White-collar, market manipulation, insider trading

## How to choose which files to load

In phase 2, load the file matching `intake.case_type`. If compound (`case_type: "compound"`), load 2-3 matching files.

In phase 5, load additionally:
- For mystery-style cases: `dying_message.md` if evidence includes a pre-death message
- For pattern-driven cases: `nursery_rhyme_serial.md`
- For cases with identity reveals: `identity_swap.md`

## Case type → trick mechanism cross-reference

Many case types can use tricks primarily categorized elsewhere. Notable combinations:

| Case type | Often combines with |
|---|---|
| Murder | Any of the murder-adjacent files, + `pseudo_supernatural` for atmospheric cases |
| Theft/swap | `identity_swap` (inside job), `long_con` (extended setup) |
| Kidnapping | `identity_swap` (self-kidnap), `long_con` (elaborate prep) |
| Disappearance | `identity_swap` (new identity), `long_con` (cultivated escape plan) |
| Fraud | `long_con`, `financial_crime`, `identity_swap` |
| Espionage | `identity_swap` (cover identities), `alibi_constructions` |
| Pseudo-supernatural | `locked_room` (mechanical seeming supernatural), `identity_swap` (ghost is really a twin) |

## Common file structure

Each trick file follows this structure:

1. **Definition** — what kind of trick this is
2. **Core structural template** — the skeleton of how this trick works
3. **3 classic exemplars** — specific references from mystery tradition
4. **Sub-tricks still viable today** — variants that work in modern settings
5. **Sub-tricks now dead** — variants killed by modern forensics (cross-references `dead_tricks.md`)
6. **Seven-elements fit** — which of the "suspense seven elements" this trick naturally serves
7. **Composition notes** — how this trick combines with others

## On "dead tricks"

Many classic tricks don't work under modern forensics. The trick files explicitly note which sub-tricks are dead and which are viable. Don't use a dead trick without:
- Setting the case in a pre-forensic era, OR
- Providing an in-fiction justification, OR
- Logging the override in `workspace/overrides.json`

See `references/dead_tricks.md` for the canonical blocklist.
