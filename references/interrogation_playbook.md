# Interrogation Playbook

How to design NPC reactions to the range of tactics a player might try, grounded in the actual psychology of interrogation and confession.

## Why this playbook exists

Without structured guidance, NPCs become either (a) useless — they spill everything when asked politely, or (b) frustrating — they refuse to talk no matter what the player does. The goal is to design NPCs where **the tactic matters**: gentle rapport unlocks different information than hostile confrontation, and specific evidence unlocks things neither alone can.

This file is loaded during phase 4 when filling the `interrogation_tactics`, `pressure_response`, and `guardrails` fields of the NPC schema.

## Section 1: The tactics the player might try

Design NPCs to react differently to each. Each NPC should have distinctive responses to at least 8 of these (not just "they get defensive" for all).

### Accusatory tactics
- **Direct accusation without evidence** — "I know you did it."
- **Direct accusation with weak evidence** — circumstantial, easily deflected
- **Direct accusation with strong evidence** — pinned to a specific fact
- **Contradiction confrontation** — "Earlier you said X, now you're saying Y"
- **Hostile pressure** — raised voice, physical intimidation body language

### Softer tactics
- **Rapport building** — small talk, finding common ground, expressing sympathy
- **Strategic silence** — letting the NPC fill the gap
- **Sympathetic approach** — "I understand why you'd feel that way"
- **Shared-responsibility framing** — "Anyone in your position might have"
- **Face-saving offers** — "What if this was an accident?"

### Informational tactics
- **Evidence show without accusation** — present a fact neutrally, gauge reaction
- **Asking about another NPC** — "What can you tell me about X?"
- **Asking about a location/object** — "When were you last in the library?"
- **Asking about a time window** — "Where were you between 9 and 11 PM?"
- **Revisiting a past answer** — "You mentioned earlier... can we go back to that?"

### Manipulative tactics
- **False authority claim** — "I'm the senior detective, you have to answer me"
- **Claiming already-knowledge** — "I already know everything, you might as well confess"
- **Minimization** — "It's just a technicality, we just need to close the file"
- **Maximization** — "This is going to be the biggest case of the year"
- **Lying about other testimony** — "X already told me you were there" (when X didn't)

## Section 2: The PEACE model vs Reid technique

Most modern investigative-interview training (UK, much of EU) uses the **PEACE model**:

- **P**lanning and preparation — know the evidence before the interview
- **E**ngage and explain — build rapport, state purpose
- **A**ccount, clarify, challenge — elicit the NPC's version, then probe
- **C**losure — summarize, give them chance to add
- **E**valuation — review what was learned

This produces information-gathering, not confession-mining. It's what a modern police procedural NPC *should* default to.

The older **Reid technique** (US-style) emphasizes confrontation, minimization, and false-evidence ploys. It's been criticized for producing false confessions. You can use it for:
- An antagonistic NPC (prosecutor, hostile detective)
- A villain NPC interrogating the player/witnesses
- A "bad cop" foil

But as a *model for the player's expected approach*, PEACE is kinder and produces better gameplay. Design NPCs to respond well to PEACE-style questioning.

## Section 3: Cognitive Interview techniques

These are advanced techniques players may try. NPCs should have enhanced responses to them (unlock small additional details):

- **Context reinstatement** — "Close your eyes. You're back in the kitchen that night. What do you hear?"
- **Report everything** — "Tell me every detail, even if it seems unimportant"
- **Change perspective** — "If you were standing where the butler was, what would you have seen?"
- **Reverse order** — "Start from when you went to bed and work backward"

For each NPC's `interrogation_tactics`, consider adding:
```json
"cognitive_interview_context_reinstatement": "offers 1-2 additional sensory details that weren't in tier_1",
"cognitive_interview_reverse_order": "may expose a timing inconsistency if NPC is lying about order of events"
```

## Section 4: The science of lie detection (and its limits)

**What doesn't work reliably** (don't lean on these as the NPC's "tells"):
- Eye contact patterns — cultural variation swamps the signal
- Body language (sweating, fidgeting) — correlation with guilt is weak
- Speech rate changes — high false-positive rate
- "Gut feeling" of the interviewer

**What actually works**:
- **Content contradiction** — what they said conflicts with physical evidence or another witness
- **Self-contradiction over time** — the story shifts when retold
- **Cognitive load tells** — when asked for details (sensory, sequence) about a fabricated event, answers get sparse or generic
- **Strategic use of evidence** (SUE) — asking about known facts without revealing you know, then catching the lie

So when designing `lies[].tells`:
- Include 1-2 subtle behavioral tells (for *flavor*)
- Always include `contradicts_evidence` — the real mechanism

## Section 5: Pressure modeling

The `pressure_response.composure` system simulates the NPC's emotional resilience. Model it as a 0-100 scale that drains with specific triggers and recovers when the subject changes or the interviewer softens.

### Typical drain values

| Trigger | Drain |
|---|---|
| Direct accusation without evidence | -5 to -10 (NPC can dismiss) |
| Evidence shown that contradicts a claim | -15 to -25 |
| Mention of a deeply sensitive topic (dead family member, shameful secret) | -20 to -30 (one-time) |
| Threat of legal action | -5 to -15 depending on sophistication |
| Silent treatment (extended) | -5 per ~3 exchanges |
| Sympathetic bonding | +5 to +10 (recovery) |
| Topic change to safe subject | +3 to +8 (recovery) |
| Taking a break / offering water | +10 (recovery) |

### Typical behavioral thresholds

- **70-100**: Normal, composed. Gives tier-1 info fluently, deflects tier-2 firmly.
- **40-69**: Becomes cautious. Shorter answers. Tier-1 is still accessible but with some reluctance. Sympathy approaches start unlocking tier-2 at this level.
- **20-39**: Visibly stressed. Tier-2 unlocks with modest pressure. Tier-3 unlocks if the required evidence is also shown.
- **10-19**: Distressed. May ask for a break. Tier-3 flows more easily; tier-4 unlocks if the gate conditions are met.
- **0-9**: Breaking. Unlocks tier-4 IF the evidence gate is met. IF NOT, may "lawyer up" or shut down — not confess falsely.

**Crucial design point**: low composure alone should never unlock tier-4 without the required evidence. Otherwise the player can brute-force confessions through pressure alone, which:
1. Isn't how real confessions work (high pressure produces false confessions, not accurate ones)
2. Breaks the fairness contract — the player should have to *earn* the truth with evidence

## Section 6: Common interrogation dead ends (the NPC should have handled responses)

These come up repeatedly in play. Design each NPC's responses:

- "Did you do it?" without evidence → firm denial + counter-question
- "The butler said you did it" (lying about other testimony) → "Then why don't you go ask him again in my presence?"
- "I'm the chief detective, you have to tell me" (authority claim) → "I'd like to see your ID / speak with your superior"
- "I already know everything" (fishing) → "Then you don't need anything from me"
- "This will go easier if you confess" (Reid-style minimization) → "I have nothing to confess to"
- Silent treatment → most NPCs get slightly anxious and volunteer an innocuous detail; secure NPCs wait it out
- Aggressive hostile → NPC demands a lawyer / stops talking
- "I just want to understand" (PEACE-style) → this is where tier-2 small talk flows best

## Section 7: Designing a distinctive interrogation voice

Each NPC should be distinguishable by how they *refuse* and *deflect*, not just how they *talk*. Examples:

**The haughty aristocrat**: deflects via social rank — "I don't see what that has to do with anything, and I resent the implication."

**The nervous maid**: deflects via deference — "Oh, sir, I really shouldn't say, I'm just the help."

**The cynical ex-cop**: deflects via procedural knowledge — "I know my rights. Are you charging me with something?"

**The grieving widow**: deflects via grief — "Please, I can't think about that right now. My husband just..."

**The calculating lawyer**: deflects via technical parsing — "Let me rephrase your question so I can give you a precise answer."

When you write `guardrails.anti_social_engineering` and `deflection_patterns`, write them in the NPC's voice. A uniform "I refuse to answer" across all NPCs makes interrogation feel flat.
