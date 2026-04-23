# Red Herring Patterns

Red herrings are clues that support a wrong conclusion. Good ones make the player feel clever for *almost* falling for them, then clever again for figuring out the real truth. Bad ones make the player feel cheated.

## What makes a red herring *work*

A working red herring satisfies three tests:

### 1. The self-consistency test
A reasonable player, looking at only the red herring evidence, can construct a **complete, coherent wrong theory**. They're not just "suspicious of someone" — they can articulate who did what, when, why, and how.

**Fails the test**: "The butler acts shifty." (There's no theory to construct; it's just vibes.)
**Passes the test**: "The widow had recently insured her husband for $2M; they'd been fighting for months; the neighbor heard a slap; her alibi has a 45-minute gap. → She killed him for the insurance."

### 2. The resolution test
There is **specific evidence** in the case that, when discovered, dismantles the false theory. The player doesn't have to take Claude's word that they were wrong — the evidence shows them.

**Fails the test**: "The widow's alibi is actually fine; the gap we mentioned doesn't exist." (Just retconning.)
**Passes the test**: "The insurance policy was signed as part of their pending divorce settlement — she was already entitled to it regardless of his death. The settlement document is in the lawyer's files."

### 3. The psychological test
The person implicated by the red herring has a **real human reason** they *could* have done it. They're not implicated arbitrarily. This makes the false theory feel earned, and the correct resolution feel like a proper reading of their character rather than a narrative bait-and-switch.

**Fails the test**: "The butler is implicated because he's a butler." (Archetype, not character.)
**Passes the test**: "The widow had a volatile history with the victim; her anger was documented; the theory that she killed him is psychologically plausible. The resolution doesn't reveal she's saintly — it reveals that this particular anger wasn't enough, or that she found another outlet."

## The eight classic red herring patterns

### 1. Motive misdirection
"This person has an obvious motive, therefore they're the killer." Resolution: they have the motive but not the means/opportunity, or they had the motive but something unrelated also happened to them that alibis them.

**Example**: The disinherited son had every reason to kill his father — but he was attempting suicide in a hotel across town that night. Hotel records and therapist notes confirm.

### 2. Opportunity misdirection  
"This person was seen near the scene at the right time." Resolution: they were there for a different, unrelated reason.

**Example**: The maid was seen leaving the victim's room at 11 PM. → Turns out she was stealing a letter she'd written the victim that incriminated her; not killing him.

### 3. Means misdirection
"This person owned the murder weapon / had access to the poison." Resolution: the means was acquired by the real killer from them, through theft or purchase.

**Example**: The pharmacist had the poison in stock. → But his inventory logs show a specific bottle went missing 2 weeks before the death — someone broke in and took it without his knowledge.

### 4. Behavioral misdirection
"This person is acting suspiciously — hiding things, lying, avoiding the investigation." Resolution: they're hiding an unrelated shame (affair, addiction, crime outside the case).

**Example**: The gardener won't make eye contact and flees when questioned. → He's hiding that he's an undocumented immigrant working under a false name; nothing to do with the murder.

### 5. Identity-implication misdirection
"This person's relationship to the victim makes them a prime suspect" (spurned lover, estranged relative, business rival). Resolution: the relationship was real but the killing wasn't motivated by it.

**Example**: The ex-wife inherits the victim's estate. → She has an airtight alibi (hospital with surgery complications) and isn't even aware yet she's inherited.

### 6. Physical-trace misdirection
"Their hair / fingerprint / DNA is at the scene." Resolution: it's at the scene for an innocent, earlier reason.

**Example**: Suspect A's fingerprint is on the murder weapon. → A had used that knife to cut a wedding cake last week; the killer gloved up and used the pre-existing prints as camouflage.

### 7. Dying message misdirection
"The victim tried to write 'BAKER' before dying — must mean the baker did it." Resolution: the message actually points elsewhere (abbreviation, phonetic clue, interrupted word).

**Example**: Victim writes "JOHN" before dying. John is the son. → Turns out the victim was writing "JOHNSON'S TIE" in their notebook earlier that day as part of a research project; the bloody hand was gripping the page they'd been working on, not accusing.

### 8. Conspiracy misdirection (the anti-Orient-Express)
"These three people have mutual alibis that seem too coordinated — they must be working together." Resolution: their coordination is for an unrelated reason (shared affair, shared business deal, shared shame).

**Example**: Three NPCs all claim to have been playing cards together. It seems suspiciously tight. → They were covering for a fourth person at their card table: a closeted gay NPC whose presence at the game would out them in that era's society.

## Red herring count calibration

The rule of thumb: **0.5× to 1.0× the suspect count**.

- 4 suspects → 2-4 red herrings
- 6 suspects → 3-6 red herrings
- 8 suspects → 4-8 red herrings

Err low on easy difficulty, high on hard difficulty. On "fiendish" you can go up to 1.5×, but every red herring over 1.0× must be especially well-designed (clear false theory, clear resolution).

## Red herring distribution

Don't concentrate all red herrings on one suspect (they become "the obvious wrong answer") or spread them thinly across all suspects (they lose coherence). Good distribution:

- **1-2 red herrings form a strong case against one suspect** who the player will probably commit to and then have to un-commit from
- **1-2 smaller red herrings plant doubt about other suspects** who pass through suspicion briefly
- **Optional: 1 meta red herring** that makes the player distrust a specific piece of evidence (e.g., "this receipt has been tampered with" — but actually the tampering was by the victim for unrelated reasons)

## Integrating red herrings with truth

In `truth.json`, red herrings are indexed separately from truth evidence:

```json
"red_herrings": [
  {
    "id": "rh_widow_insurance",
    "consists_of_evidence": ["ev_insurance_policy", "ev_argument_overheard", "ev_alibi_gap_for_widow"],
    "implicates_npc": "npc_widow",
    "appears_to_indicate": "The widow killed her husband for the $2M insurance payout after a period of marital conflict.",
    "actual_explanation": "The insurance was part of a pending divorce settlement she was already entitled to; the argument was about his confessed infidelity; the 'alibi gap' is 45 minutes she spent crying in her car.",
    "resolvable_by": ["ev_divorce_settlement_document", "ev_car_gps_location_log"]
  }
]
```

This lets the reviewer pipeline and downstream scoring systems explicitly account for red herrings when grading whether the player was fooled vs. insightful.

## Common failure modes

- **Unresolved red herring**: a theory was set up but no evidence to dismantle it. Player leaves the case confused.
- **Over-obvious red herring**: "this is clearly a red herring" — the player never bites, which means you wasted cast space and evidence budget on a thing that did nothing.
- **Unfair red herring**: implicates someone for a reason the player couldn't have reasonably doubted without being told. E.g., "the cook's brother looks like the suspect on camera" when the cook's brother wasn't mentioned until the reveal.
- **Red herring that's more interesting than the real answer**: if the false theory is cooler than the true one, the player feels cheated. The real answer should be at least as satisfying as the thing the player almost went with.
