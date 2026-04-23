# Narrative Tricks in Interactive Games 叙述性诡计在游戏中

Literary mysteries have developed "narrative tricks" (叙述性诡计 / 叙述トリック) where the narration itself deceives the reader. The twist lies not in who did what, but in how the story was *told*.

The challenge: these tricks work in a book because the author controls the narration. In an interactive game, the player asks questions and gets answers. Who is "narrating"? How do you hide the narrative trick when the player can ask "what gender is this character?"

## The challenge in interactive format

Classic narrative tricks include:
- The narrator's gender / age / identity differs from what's assumed
- Two separate storylines are actually the same event from different angles
- The "first-person narrator" is dead / a child / an AI / a ghost
- Events described as sequential actually overlap in time
- Character A and Character B are the same person

In a book, the author simply omits or rephrases. In a game, the NPC will directly answer "are you male or female" — no omission possible.

## Adaptations for interactive mysteries

### 1. The ambiguous descriptor approach
Design NPC descriptions to avoid triggering the trick's key attributes early. E.g., describing by role ("the artist"), nickname ("Robin"), last name only ("Dr. Tanaka"). The player fills in defaults based on conventions — if "Robin" is presented in a professional context, readers default to assuming one gender; if "Dr. Tanaka" is described as an old-school type, readers default to assuming older male.

**Limitation**: If the player asks direct questions, NPCs must answer truthfully. Design so the trick doesn't depend on a lie to a direct question, but on the player never asking.

### 2. The witness framing approach
The "narration" is actually testimony from a specific character. Their testimony has biases. What the player sees in "the scene description" is actually filtered through a specific NPC's recollection. At the reveal, the player realizes the filter.

**Design**: use `player_briefing.md` carefully — note which parts are witnesses' recollections vs. objective scene description. The trick can be in the former.

### 3. The two-threads-one-story approach
Classic narrative trick: two parallel storylines (A's story, B's story) are actually the same events from two perspectives. In game: two NPCs each describe events; the player works out that both were describing the same incident.

**Design**: evidence items and NPC testimonies can have dual interpretations. This works very well in interactive format; the player's job is to figure out the sameness.

### 4. The unreliable witness approach
A key witness systematically lies or misremembers. Their "narration" of events is wrong. The reveal is why.

**Design**: put the witness's story in `tier_1_surface` and the truth in `tier_3_core` or `tier_4_absolute`. Breaking the lie IS the twist.

### 5. The meta-layer approach
Frame: the case IS a document written by a character (a journal, a police report, a letter to a friend). The document's author has bias. The player's "investigation" may also be uncovering what's false in the document.

**Design**: include in `player_briefing.md` that it's a document with an author, then signal gradually that the author has stake in how the story is told.

### 6. The frame-shift reveal
Events appear to be happening in one frame (a normal contemporary case) but turn out to be nested in another (a flashback inside a retelling; a simulation; a memory being reconstructed). Rare and usually gimmicky; use with caution.

## Design rules for narrative tricks in games

### Rule 1: The trick must not require NPC lies-on-direct-question
If the trick depends on NPC Smith saying "I'm male" when they're female, the trick breaks whenever a player asks. Design tricks that work through **omission and implication**, not direct falsehood.

### Rule 2: Plant in `player_briefing.md`
The framing of the briefing is your narrative voice. It's the closest thing to authorial control. Use it for narrative-trick setup.

### Rule 3: NPC descriptions control reader assumptions
First presentation of each NPC in `script.md` can use careful phrasing. "A reserved figure at the back of the room" vs. "A tall man in a black coat" creates different default assumptions.

### Rule 4: The reveal must feel fair
Players tolerate being tricked if, on revelation, they can see the clues were there. They resent being tricked if the author simply lied.

### Rule 5: One narrative trick per case
Multiple narrative tricks stacked become confusing and "cute." Pick one.

## Classic narrative-trick templates adaptable to games

### Template: the hidden gender/age identity
NPC X is consistently described without gendered pronouns or age cues. The player assumes default; the reveal subverts. Works if the NPC's actions make sense under either assumption until the reveal.

**Caution**: avoid using this with trans/non-binary identity as the "twist" — that's harmful tropes. Instead, use it with roles the player stereotypes by gender/age (e.g., a character whose role is "engineer" — player assumes man — actually a woman).

### Template: "the victim" = "the narrator"
Case is told as "X was murdered, here's what we found." Reveal: X is alive, telling the story; the "victim" in the presented scene is someone else. Pairs with identity swap.

### Template: A and B are the same person
Two NPCs presented separately are actually one person. Works if both identities have alibis that cover the other's absences.

### Template: the event described never happened
Player's briefing describes an incident (discovery of body, reporting of crime); the case reveals the incident was fabricated. Alive "victim," staged crime scene.

### Template: the time period assumed is wrong
Case appears contemporary; reveal: it's historical, or vice versa. The subtle difference in language / technology references could be noted but missed. Hard to do; usually a misfire.

## Seven-elements fit

- **Core mystery**: Moderate — narrative trick is a reveal, not usually the puzzle
- **Information gap**: Very strong — asymmetric information is the essence
- **Foreshadowing payoff**: Essential — every narrative trick lives on retrospective "oh!"
- **Emotional motive**: Independent

## Common pitfalls

- **The trick requires a lie that a player will ask about directly** — the trick breaks on contact
- **Over-cleverness** — readers/players feel cheated if the trick is too far afield
- **Using trans identity or disability as the twist** — harmful, use other material
- **The trick is the only thing** — after the reveal, there's no case left to solve; the narrative game ends but the mystery feels empty

## Composition notes

Pairs with:
- **Identity swap** (natural — the narrative obscures identity)
- **Alibi construction** (the alibi works because of the narrative framing)

Does NOT pair well with:
- **Procedural / forensic-heavy cases** — where narrative is less author-controlled and more investigative
- **Open-world investigation with many simultaneous threads** — narrative tricks need a controlled point-of-view
