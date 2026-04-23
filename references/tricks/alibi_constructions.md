# Alibi Constructions 不在场证明诡计

The culprit claims to have been somewhere else when the crime happened. The trick lies in how this claim is constructed and how it's broken.

## Core structural template

1. Crime occurs in Location A at Time T
2. Culprit has witnesses, evidence, or records placing them in Location B at Time T
3. Investigation reveals one of:
   - The culprit's "Location B" presence was itself fabricated (witnesses lying, evidence planted, records falsified)
   - The "Time T" is wrong — the actual crime was at T' when the culprit's alibi doesn't cover
   - The "Location A" is wrong — the crime actually happened where the culprit admits being

## Classic exemplars

- **Matsumoto Seichō, *Points and Lines*** (1958) — the transit-timetable alibi, using a specific train's timing
- **Ayukawa Tetsuya's railway mysteries** — entire subgenre of alibi tricks using train schedules
- **Agatha Christie, *Evil Under the Sun*** — body-double alibi on a beach
- **Higashino Keigo, *The Devotion of Suspect X*** — inverted alibi (the alibi is for a different crime)

## Sub-types

### 1. The time-shift alibi (still viable, modernized)

The culprit establishes presence at B during T' to T'', while the actual crime was at T (outside that window). Their alibi is real, but for the wrong time.

**Classic mechanisms**:
- Train schedule exploitation — taking a specific train to be seen elsewhere, then returning
- Posted-letter timing — a letter from Location B stamped at a specific time

**Modern viable mechanisms**:
- Working with an accomplice who impersonates them briefly
- Scheduled social media posts from Location B
- Timer-controlled lights/activity in Location B (but see note about smart home logs)

**Modern dead mechanisms**:
- Pre-recorded phone calls (see `dead_tricks.md`)
- Leaving phone at home to spoof location (accelerometer data gives it away)

### 2. The witness-fabricated alibi

The culprit has witnesses who claim they saw them at Location B. The witnesses are:
- Paid or coerced
- Genuinely mistaken (saw someone who looked similar)
- Lying to protect the culprit (accomplices)
- Honestly wrong about when they saw the culprit

**Breaking mechanisms**:
- Physical evidence contradicting witness testimony (camera footage, receipts, transit records)
- Identifying the "look-alike" if impersonation
- Finding the accomplice's motive to lie

### 3. The physical-evidence alibi

The culprit has physical evidence of presence elsewhere — a receipt, a CCTV frame, a signed document. These are:
- Forged
- Real but with manipulated timestamps
- Real but from a previous occasion reused

**Breaking mechanisms**:
- Forensic analysis of the document/photo (metadata, paper analysis, ink analysis)
- Cross-reference with other records (if the store's camera shows the receipt moment, the footage can reveal whether the culprit was actually there)
- Digital metadata analysis (EXIF, file creation timestamps, signal analysis)

### 4. The electronic-evidence alibi

The culprit uses modern electronic traces — phone tower pings, app login records, smart home activity — to place themselves elsewhere.

**This is the most common modern alibi** and also the most thoroughly breakable:

- Phone left at Location B → accelerometer data shows it was stationary for the critical hours; bio-metric patterns mismatch
- Accomplice carrying the phone → cell tower triangulation shows path inconsistent with normal user behavior
- App activity at Location B → network-level analysis can sometimes identify device fingerprint
- Smart home "activity" at Location B → scheduled automation is detectable in logs

### 5. The inverted alibi (most sophisticated)

The culprit creates an alibi not for the crime but for a related *false crime*. The "incident" everyone investigates isn't the real crime. Once the false crime is solved (with the culprit alibied out), the real crime is never examined properly.

The template from **The Devotion of Suspect X**: body substitution. The victim everyone investigates isn't the original victim; the real murder happened earlier, with a different victim. The culprit's "alibi" covers the time of the fake murder (the staged one) but not the real murder.

This is typically the most elaborate alibi trick and requires extensive setup. It combines with identity_swap.

## Seven-elements fit

- **Core mystery**: Strong — "how could they have done it when they were elsewhere?"
- **Information gap**: Very strong — the player's false belief about time/place is the engine
- **Pressure environment**: Moderate — depends on case setup
- **Emotional motive**: Moderate — alibi tricks can be technical (the genre's most "chess-problem" subtype)
- **Foreshadowing payoff**: Strong — when the timeline inverts, earlier details click

## Composition notes

Alibi tricks work naturally with:
- **Identity swap** — especially the body-double alibi (Evil Under the Sun pattern)
- **Locked room** — the culprit's alibi explains why they couldn't have sealed the room, but they did
- **Dying message** — a victim's dying message can time-stamp the crime and break the alibi
- **Long con** — elaborate alibis often require extensive pre-setup

Does NOT compose well with:
- **Crime of passion** (alibi construction requires pre-meditation)
- **Panic escalation** cases (ditto)

## Common pitfalls

- **Over-reliance on transportation specifics** — modern GPS makes train-schedule alibis obsolete in most settings
- **The alibi is the *only* clever thing in the case** — if the alibi is broken, there's nothing left to solve
- **Forgetting the culprit's motive for this particular alibi** — why this specific construction? Usually: because the time window is fixed by external factors (the victim's schedule, another witness)
- **Unfair alibi** — the player should have a path to suspect the alibi's construction. If the only way to solve is to arbitrarily distrust the stated alibi, it's unfair
- **Electronic evidence shortcut** — in a modern setting, the first place to look is electronic evidence. If the case ignores this, it feels anachronistic
