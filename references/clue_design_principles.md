# Clue Design Principles

How to design evidence so that the case is *solvable* (the player can actually deduce the truth) and *fair* (the player has a realistic chance of deducing it without luck). This file is the central reference for phase 5.

## The Three-Clue Rule

Originated by TTRPG designer Justin Alexander, the Three-Clue Rule is the most important single principle in clue design:

> **For every conclusion you want the player to reach, provide at least three independent clues pointing to it.**

The justification: "the players will miss the first clue, misunderstand the second, and arrive at the answer through the third." Alexander observed this pattern across thousands of hours of TTRPG play and found it holds — three is the minimum buffer for real-world player cognition.

### Why three (not two, not five)

- **Two is not enough**: if you have two clues and the player misses one, they have 50% of the evidence and often can't build confident inference.
- **Three is a safety margin**: if the player misses one, they still have two, which is often enough. If they misinterpret one, the other two outvote it.
- **More than three is wasteful**: doesn't meaningfully improve solvability, but increases authorial work and scene real estate.

### What counts as "independent"

Three clues that are all "the butler's fingerprint on three different objects" aren't three clues — they're one clue restated. Independence means:

- **Different source types**: physical trace, NPC testimony, document, electronic record
- **Different locations**: scattered so the player doesn't get all three by searching one room
- **Different discovery mechanisms**: one from searching, one from interrogating, one from cross-referencing

Example of three independent clues for "the butler is lying about being in the kitchen":
1. **Physical**: fingerprint on the study door handle (searched the study)
2. **Testimony**: gardener saw him walk toward the study (interrogated gardener)
3. **Electronic**: smart-lock log shows study door opened during the time in question (examined smart home logs)

## Clue strength levels

In the evidence schema, each `points_to` relation has a `strength` field. Four levels:

- **Strong** — definitive alone, or nearly so. "Security camera footage of the suspect at the scene."
- **Medium** — substantial but not conclusive. "Suspect's car was seen near the scene by a neighbor."
- **Weak** — suggestive, one of many factors. "Suspect knew the victim's schedule."
- **Corroborative** — supports other clues but doesn't stand alone. "Suspect failed to mention knowing the victim."

For each core conclusion, the mix should be roughly:
- 1 strong OR 2 medium (the primary evidence)
- 1-2 weak or corroborative (backing up the primary)
- The player should be able to build a case on strong-or-medium alone

## Chokepoints

A **chokepoint** is a single point of failure in the evidence graph — if the player misses this one clue or can't access this one NPC, they can't reach the conclusion.

Chokepoints are the #1 cause of "stuck for 3 hours" frustration. Common chokepoint patterns:

- **Single-NPC chokepoint**: 2 of the 3 clues for "who did it" are both inside NPC-A's tier-3. If the player can't crack NPC-A, they effectively have 1 clue.
- **Sequential dependency chokepoint**: clue B requires clue A to be found first, and both are needed. Miss A → can't use B.
- **Interpretation chokepoint**: a clue is only meaningful if the player already suspects the right thing. "A blue thread" means nothing unless the player already knows to look for blue clothing.
- **Specialized knowledge chokepoint**: the clue requires the player to know a specific fact (e.g., the exact cooking time of ikizukuri) that they can't reasonably be expected to know.

`coverage_check.py` automatically flags chokepoints: any node in the evidence graph that, when removed, makes a conclusion unreachable.

## Clue placement strategies

### By location
- **Crime scene clues**: 30-40% of total. First place the player searches. Most are physical traces.
- **NPC knowledge clues**: 40-50% of total. Distributed across multiple NPCs' tier 1-3 secrets.
- **Document/record clues**: 10-20% of total. Letters, diaries, business records, phone logs.
- **Environmental clues**: 5-15%. Observed patterns (e.g., "the victim's plants haven't been watered in a week" implying they expected to die).

### By tier accessibility
- **Tier 1 (visible on first investigation)**: 40-50%. Sets the initial direction.
- **Tier 2 (requires moderate effort)**: 30-40%. Confirms or complicates tier-1 theories.
- **Tier 3 (requires specific evidence combination)**: 10-20%. The "payoff" clues that lock in conclusions.

### By time of useful discovery
Evidence should come online across the investigation, not all at once. In a 2-hour case:
- 0-30 min: bulk of tier-1 clues accessible
- 30-90 min: tier-2 unlocks via interrogation with tier-1 evidence
- 90-120 min: tier-3 unlocks allow final deduction

## Red herring design (cross-reference to red_herring_patterns.md)

Red herrings are clues that support a **wrong conclusion**. They must be:
- **Self-consistent** — a reasonable player can construct a complete theory from them
- **Resolvable** — there's specific evidence that dismantles the false theory
- **Psychologically motivated** — the person the red herring implicates has a real reason they *could* have done it

Red herring count: roughly 0.5× to 1.0× the suspect count. Too few and the case is too easy; too many and it's frustrating.

See `red_herring_patterns.md` for specific patterns.

## Designing the "aha" moment

The best cases have a moment where an earlier-dismissed clue suddenly *clicks* — the player realizes what it meant. Design for this by:

1. **Planting early, resolving late.** In phase 2 when drafting the timeline, note "here is the clue that looks innocent but will be crucial." Make sure the player has the opportunity to see it *before* it's meaningful.
2. **Making the innocent-reading plausible.** The clue shouldn't scream "I'm important" on first encounter. The whole point is that the player saw it, filed it as irrelevant, and only later sees its significance.
3. **Leaving the player to connect it themselves.** Don't have an NPC spell out the connection at the end — let the player realize it. This is the difference between "the case was solved" and "*I* solved the case."

For each case, aim for ≥1 aha moment per core conclusion.

## Fairness checklist

Before advancing phase 5, verify:

- [ ] Every core conclusion has ≥3 independent clues
- [ ] No chokepoint (verified by `coverage_check.py`)
- [ ] Every red herring has a resolving evidence
- [ ] All clues are discoverable without guessing (no "ask about the blue vase" when nothing suggests asking about blue vases)
- [ ] All evidence referenced in NPC lies/secrets as `breaks_under` or `required_evidence` actually exists in the evidence array
- [ ] The culprit is introduced in the first third of the case (Knox rule)
- [ ] No clue requires out-of-universe knowledge (player shouldn't need to know obscure trivia)

## Anti-patterns

- **Clue dumps.** A room with 30 items to examine, only 3 of which matter, wastes player attention. Curate.
- **Clue gating on NPC mood.** If whether you get a clue depends on whether the NPC "likes" the player in a way the player can't predict, it's unfair.
- **Clues that only make sense in retrospect.** If a clue's meaning is only clear *after* you know the answer, it's not a clue — it's a reward for already having solved the case.
- **"Here is the evidence" cutscenes.** If the game just gives the player clues on a plate without their action, the game isn't a mystery; it's a narrative.
- **Hidden clues requiring exhaustive search.** If a critical clue requires searching 15 generic drawers, most players will quit.
