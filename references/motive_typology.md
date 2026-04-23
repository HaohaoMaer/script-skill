# Motive Typology

A working typology of emotional motives in modern mystery fiction, focused on what actually drives real crimes in believable fiction. Draws on the social-school tradition (Matsumoto, Higashino, Yokoyama, Miyabe) and contemporary criminology.

## Why this matters

"Greed" and "revenge" are lazy motives. Real people commit real crimes — including fictional crimes that feel real — for more specific reasons. The NPC with a precise, layered motive feels human; the NPC with "she wanted the money" feels like a chess piece.

This file is loaded in phase 3 (for motive diversity across cast) and phase 4 (for filling `motivations[]` in NPC profiles), and referenced by the Criminal Psychology reviewer in phase 6.

## The ten motive categories

Each category has: core description, real-world basis, fictional exemplars, common variations.

### 1. Twisted love (扭曲之爱)
Love without reciprocity, escalating to the belief that destroying the beloved or destroying for them is an act of love.

- **Core insight**: The lover believes their pain *is* love. They don't see their act as violence; they see it as the only possible ending to a love story.
- **Exemplars**: *The Devotion of Suspect X* (Ishigami's unrequited love for Yasuko); many classic stalker-murder cases.
- **Variations**: unrequited ("you will love no one if not me"), protection-as-love ("I must kill the threat to you"), parental ("I must save my child from themselves"), sacrificial ("I'll take the blame so you can live free").
- **Design note**: Intensity is almost always ≥0.9. The act doesn't make sense unless the love is overwhelming.

### 2. Sunk-cost resentment (沉没成本式怨恨)
Years of small grievances accumulated into a decision. The triggering event is often minor — it's the last drop, not the whole cup.

- **Core insight**: The culprit can articulate 50 reasons, none of which alone would motivate violence. But all of them together, over 20 years, have.
- **Exemplars**: *Malice* (the long quiet envy beneath politeness); *White Night* (resentment toward the world baked in from childhood trauma).
- **Variations**: sibling resentment, marital, workplace, neighborhood, teacher-student.
- **Design note**: This category requires the backstory to have *density*. A single paragraph won't sell it. In `motivations[].backstory`, write 3-5 specific memories with dates.

### 3. Systemic / generational trauma (代际或系统之创伤)
The culprit's violence is a downstream consequence of systemic injustice — class, race, national trauma, colonial aftermath, organized-crime infrastructure.

- **Core insight**: The "criminal" is also a victim. The story's real antagonist is a structure, not a person, but someone has to be charged.
- **Exemplars**: *Inspector Imanishi Investigates* (postwar class resentment); *All She Was Worth* (consumer-debt trap driving identity theft); *The Token of Sand* (Matsumoto, hereditary shame).
- **Variations**: war veteran, bankruptcy victim, child-of-victim (the crime generations removed), colonized-native, sect survivor.
- **Design note**: This motive is often paired with a sympathetic portrayal. The reader may think "I might have done the same." Mark this in `motivations[].backstory`.

### 4. Group-pressure complicity (群体压力下的共犯)
Individual responsibility diffused across multiple actors. No one person would have done it alone; the group enables what the individuals couldn't.

- **Core insight**: The conspiracy is psychologically comfortable because "I didn't kill them; we did." But legally each is culpable.
- **Exemplars**: *Murder on the Orient Express* (classic); *Mimic* (Miyabe, social-pressure stalker); various school-bullying cases.
- **Variations**: revenge-by-consensus, mob violence, peer-pressure escalation, institutional cover-up.
- **Design note**: Requires 3+ NPCs with linked `motivations` and `culprits[]` with `share_of_responsibility` < 1.0 each.

### 5. Protection of another (为保护他人)
The culprit kills/harms to shield someone else — a child, a lover, an ally.

- **Core insight**: The culprit is often sympathetic. The question shifts from "did they do it" to "should they be punished for it." Moral ambiguity.
- **Exemplars**: *The Wings of the Kirin* (Higashino, father protecting son); *Lament of the Lamb* (blood-curse family protection).
- **Variations**: parent-child, lover, sibling, covering for a friend's addiction, silencing a witness who threatens the loved one.
- **Design note**: Often combined with #1 (twisted love). The act is cruel to the victim but kind in the culprit's internal logic.

### 6. Cognitive-dissonance self-deception (自欺的认知失调)
The culprit genuinely believes something false — that the victim was a demon, that the ghost commanded it, that they're serving a higher purpose — such that the crime is, in their mind, righteous or forced.

- **Core insight**: Unlike straightforward insanity, the belief has coherence and functional consistency. The culprit can argue for it.
- **Exemplars**: Kyōgoku Natsuhiko's 百鬼夜行 series (yōkai-mediated crimes where the culprit believes the supernatural explanation); various cult-violence cases.
- **Variations**: religious/cultic, paranoid-delusional, ideology-driven, culturally-sanctioned honor.
- **Design note**: Pair with pseudo-supernatural case types. The investigation needs to unravel the belief as well as the act.

### 7. Panic escalation (惊慌之下的升级)
Original plan was minor — theft, confrontation, scare. Things went wrong. Now someone's dead and the culprit is scrambling to cover up.

- **Core insight**: The crime is mostly *not* premeditated. The sophisticated part is the cover-up, which is where the "criminal mastermind" energy comes from — but it's improvised, not planned.
- **Exemplars**: Columbo style ("we see you were the killer; the clever cover-up is your mistake"); countless real cases.
- **Variations**: botched robbery, confrontation gone wrong, attempted kidnapping turned fatal, accidentally-fatal pressure tactic.
- **Design note**: The cover-up is where this motive shows its character. The `method.cover_up_actions` should be *rushed* and *imperfect* — that's the character of the crime.

### 8. Greed for specific thing (对特定目标之贪)
Not general "wants money" — wants *this specific* thing. A family heirloom, a controlling share in a company, a specific inheritance, a specific secret.

- **Core insight**: Specificity matters. "Greed" is boring. "Wants the deed to the rice fields his grandfather lost to the victim's family 70 years ago" is interesting.
- **Exemplars**: *The Honjin Murders* (family honor/inheritance); heist genre fiction.
- **Variations**: inheritance, deed, document (damaging or valuable), irreplaceable object, corporate control share.
- **Design note**: Specify what the thing is and why *this* and not money-in-general.

### 9. Fear of exposure (对暴露的恐惧)
The culprit killed to prevent the victim from revealing something. The something isn't always a crime — can be an affair, a past identity, a lie they've built their life on.

- **Core insight**: What do they fear losing if the secret comes out? That's the true motive, not "silencing."
- **Exemplars**: *The Beast Must Die*; many film-noir plots.
- **Variations**: affair, past crime, identity lie, shame (addiction, illegitimate child), financial fraud.
- **Design note**: The feared exposure must be something the player can, in phase 5, actually discover — otherwise the motive is invisible.

### 10. Accident with concealment (意外事故加隐瞒)
Not a murder. An accident happened; the "culprit" is guilty of concealing rather than killing. Fits cases where the "crime" is really a social/legal failure.

- **Core insight**: The legal charge may still be serious (manslaughter, desecration of a corpse, obstruction). But the emotional register is closer to tragedy than villainy.
- **Exemplars**: *Journey Under the Midnight Sun* (second-level events in the layered narrative); *The Sound of the Waterfalls*.
- **Variations**: car accident, workplace accident, drunken argument, medical error.
- **Design note**: Often the best twist-reveal for a mystery that appears to be premeditated murder. Use sparingly.

## Motive intensity scale

For each `motivations[].intensity` (0.0 to 1.0):

- **0.9-1.0**: overwhelming; explains even disproportionate violence
- **0.7-0.8**: strong; explains proportionate violence (e.g., homicide motivated by real grievance)
- **0.5-0.6**: moderate; explains minor crime but needs to combine with other motives for violence
- **0.3-0.4**: weak; background factor, not a driver
- **0.0-0.2**: trace; "they were also mildly annoyed"

For the culprit NPC, the sum of intensities across all motivations should be ≥1.0 (can be a single 0.9 motivation or multiple stacked).

## The "simpler alternative" test

Before locking a culprit motive, ask:

> "Why didn't the culprit just [simpler, less-risky alternative]?"

If the culprit could have gotten what they wanted without committing the crime — by suing, leaving, talking, or waiting — and the motive doesn't explain why they didn't, the motive is weak.

Strong motives have an answer: "She couldn't divorce him because of [specific reason]." "He couldn't just quit because of [specific reason]." "They couldn't go to the police because of [specific reason]." This must be explicitly in `motive.backstory` or `contributing_factors`.

## Motive diversity across cast

In phase 3 when designing the suspect cast:
- Aim for **≥3 different motive categories** across the 4+ suspects
- The culprit's motive should be **hidden** — the obvious motive the player sees first should be different from the real motive
- Red-herring suspects get **plausible-but-not-acted-on** motives from different categories

A cast where everyone's motive is "money" is less interesting than a cast with one money motive, one twisted love, one protection, one fear of exposure.

## Anti-patterns

- **Pure psychopathy / motiveless malignity**: Makes for a flat case. Even when depicting disordered personality, give them a specific thing driving *this* act on *this* day.
- **Motive as afterthought**: Designed the trick first, then slotted in whatever motive. Readers feel the hollowness.
- **Mustache-twirling villain**: "She killed him because she was evil." No. Interesting antagonists think they're justified.
- **Over-layered motives on minor characters**: Spend motive-complexity budget on the culprit and the most impactful witnesses; keep minor NPCs simpler.
