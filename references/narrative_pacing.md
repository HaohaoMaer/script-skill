# Narrative Pacing and Three-Act Structure

How to pace a mystery so it lands — with setup, escalation, revelation, and resonance. The Dramatist reviewer in phase 6 uses this as its rubric.

## Why pacing matters

A logically perfect case with bad pacing feels like a textbook. A slightly messier case with great pacing feels like art. Pacing is what turns "I solved the puzzle" into "I was there."

## The three-act structure for mysteries

### Act I: Discovery (roughly 25% of case duration)

**Purpose**: Establish the world, introduce the victim (living or via testimony), present the incident, meet the suspects.

**Beats**:
1. **Atmospheric opening** — the scene before things went wrong, or the moment of discovery. Establishes tone.
2. **The incident** — revealed to the player, either through narration or investigation.
3. **First-pass introductions** — the player meets suspects, sees initial reactions.
4. **Initial working theory** — the player forms their first hypothesis (ideally one that will prove wrong).

**Pacing note**: resist the temptation to explain. Let details accumulate. The player should exit Act I with more questions than answers.

### Act II: Investigation (roughly 60% of case duration)

**Purpose**: Expand the evidence web, deepen character, plant the seeds of the twist.

**Beats**:
1. **Pattern formation** — clues cluster, the player starts seeing a picture.
2. **First reversal** — a piece of evidence contradicts the initial theory. Shift.
3. **Deepening** — one or two NPCs crack their tier-2 secrets. The case becomes personal.
4. **The bottom of the second act** — a moment of "I have no idea who did this." The player is in the dark, confidence at its lowest.
5. **The key clue** — something the player has seen before but didn't understand clicks into place.

**Pacing note**: Act II is where most cases sag or triumph. Variety is key — don't string together seven interrogations in a row; alternate scenes, evidence types, emotional registers.

### Act III: Revelation (roughly 15% of case duration)

**Purpose**: The player commits to a theory, tests it against evidence, and — if correct — watches the truth unfold.

**Beats**:
1. **Commitment** — the player makes their accusation / submits their verdict.
2. **Confrontation or confirmation** — evidence presented, theory validated or rejected.
3. **The full picture** — backstory fills in. The why, not just the who.
4. **Epilogue resonance** — the final note. Bittersweet, moral-cost-acknowledging, quietly devastating, or hopeful.

**Pacing note**: Don't overexplain in Act III. A lean revelation with a resonant final image beats a thorough but dry procedural summary.

## The five structural beats

Across the three acts, five beats must exist. The dramatist reviewer checks for each:

### Beat 1: The hook
The first 60 seconds of the case. One sentence that makes someone want to keep going. Usually tied to `skeleton.pitch`.

### Beat 2: The turn
~25% of the way in. Something changes — a body is found, a second crime occurs, a piece of evidence contradicts the setup. The story shifts from "what's going on" to "someone is investigating what's going on."

### Beat 3: The false bottom
~50-65% of the way in. The player has a theory they're pleased with. Then evidence emerges that breaks it. Sometimes this is the "red herring resolved" moment.

### Beat 4: The click
~75-85% of the way in. A previously-dismissed detail reveals its significance. The real pattern becomes visible.

### Beat 5: The aftertaste
Last 5-10%. The case is solved, but the player is left with something — sympathy for the culprit, unease about the system, a small mystery unresolved, a quiet image of the victim. This is the `epilogue_resonance` field.

## Pacing variables by case scale

| Scale | Duration | Suspects | Evidence | Act I | Act II | Act III |
|---|---|---|---|---|---|---|
| Short | 30-60 min | 3-4 | 5-10 | 10-15 min | 15-35 min | 5-10 min |
| Medium | 2-4 hrs | 5-8 | 10-20 | 30-45 min | 70-140 min | 20-40 min |
| Long | 6+ hrs | 8-12 | 20-40 | 90-120 min | 4-5 hrs | 45-60 min |
| 剧本杀 | per intake | per intake | per intake | introductions + setup | searches + interrogation | discussion + vote + reveal |

## Tension curve design

Draw the player's emotional state over time. A well-paced case rises and falls:

```
Interest ↑
         |          ___.-.   /\        _
         |       .-'     '-./  '\    ./
         |     .'               \.  /
         |   .'                   '.
         | .'                       '
         +--------------------------→ Time
          Hook → Turn → False Bottom → Click → Aftertaste
```

- Never let tension flat-line. If two consecutive scenes are "interrogate NPC, calm conversation," insert something — an unexpected phone call, a found object, a rapid suspect dismissal — to break the rhythm.
- The lowest point of tension should come before the click, not after — players need the valley to make the peak feel like a peak.

## Scene-type variety

Across the case, mix scene types:
- **Investigation scenes** — searching, examining objects
- **Interrogation scenes** — single-NPC focused conversations
- **Crowd scenes** — multiple NPCs in the room, cross-reactions
- **Documentary scenes** — reading letters, watching security footage, examining records
- **Reflective scenes** — alone, considering theories (usually DM-led or narrated)

A 6-hour case with 20 interrogation scenes and nothing else is exhausting. Variety matters.

## Emotional register variety

Each scene has an emotional color. Mix them:
- **Tense** — confrontation, accusation
- **Melancholy** — grief, regret
- **Humorous** — lightness, absurdity, comic relief
- **Eerie** — unsettling atmosphere, dread
- **Warm** — connection, sympathy, unexpected alliance

Cases that stay in one register (all tense, all melancholy) exhaust the player. The single warm scene between suspect and investigator can be the most memorable moment of the case.

## The resonant ending

The last note of the case is what the player remembers longest. Options:

- **Bittersweet**: The crime is solved, but no one's happy. Justice and loss coexist.
- **Moral-cost**: The investigator broke something (trust, a rule, their own conscience) to get the truth. The cost is shown, not lectured about.
- **Ambiguous justice**: The law got its answer, but is this fair? The reader is left to decide.
- **Quiet image**: A specific visual of a specific person in a specific place after everything. No commentary.
- **Small unresolved**: One mystery remains. Doesn't unravel the resolution; lingers as flavor.

Avoid:
- **Over-tied bow**: every thread resolved, every NPC's fate stated, every question answered. Flat.
- **Triumphant**: "Justice wins, case closed." False. Even when justice wins in mystery fiction, there are always losses.
- **Narratorial summary**: "And so we see that the killer was driven by..." Don't tell; show.

## Integration into truth.json

The `epilogue_resonance` field in `truth.json` captures the intended final note. It should be 2-4 sentences describing the image or moment, not an explanation of themes.

Example:
> "雨停了。侦探走过庭院,看见花川伏跪在被害人的牌位前,额头贴着冰凉的木板一动不动。他没有被捕——他求的是被捕。但那不再是这个侦探能决定的事。"

This is what should be rendered in the script's final scene. The scoring agent also uses it as context for evaluating whether the player's verdict achieved the intended emotional arc.

## Pacing checklist (the Dramatist reviewer uses this)

- [ ] Clear hook in the first scene
- [ ] A turn/shift around the 25% mark
- [ ] A false-bottom moment around 50-65%
- [ ] A click/aha moment around 75-85%
- [ ] A resonant aftertaste in the last 10%
- [ ] Scene type variety (≥3 types used)
- [ ] Emotional register variety (≥3 registers used)
- [ ] No 3+ consecutive scenes of the same type
- [ ] `epilogue_resonance` populated with a concrete image, not abstract theme
- [ ] Each NPC has at least one scene that shows them as a person, not a clue-dispenser
