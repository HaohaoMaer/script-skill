# Lies Taxonomy

A typology of lies NPCs tell, how to design them with discoverable tells, and how to ensure every lie has a specific breaking condition.

## Why lies need taxonomy

Not all lies are equal. An alibi lie about location can be broken by CCTV. An identity lie requires documentary proof. An emotional lie about "I felt nothing for her" can't really be "broken" by evidence — it can only be softened by rapport. If you design all lies as the same type, the interrogation feels monotonous and the investigation feels like a single-trick puzzle.

Every lie in `npcs/*.json` must have:
- `truth` — what actually happened/is
- `stated` — what the NPC says
- `motive_for_lying` — why this lie, not some other
- `tells` — subtle behavioral cues (flavor, not reliable detectors)
- `contradicts_evidence` — evidence IDs that disprove the lie
- `breaks_under` — the specific condition under which the lie collapses

## The six categories of lies

### 1. Alibi lies (location/time)
"I was at home that evening." (Actually at the scene.)

**Typical motive**: hiding presence at crime scene, hiding an affair, hiding an embarrassment
**Typical breakers**: CCTV, witness testimony, phone location data, receipts, transit logs
**Design note**: The *actual* location needs to be specifically designable — not "somewhere else", but "at the greenhouse from 10:15 to 10:45". Specific enough that evidence can corroborate the actual, not just contradict the claimed.

### 2. Relationship lies
"I barely knew him." (Actually had a long affair / business partnership / grudge.)

**Typical motive**: hiding a motive, protecting reputation, protecting a third party
**Typical breakers**: letters, photos, financial records, third-party testimony, dating app logs
**Design note**: This class of lie often cracks in layers. First admission: "Okay, we knew each other." Second admission: "We worked together on a project." Third admission: the actual nature. Design `breaks_under.fallback_behavior` to step down one layer at a time.

### 3. Identity lies
"My name is John Smith." (Actually fled fraud conviction 20 years ago.)

**Typical motive**: hiding a past, evading legal consequences, reinventing self
**Typical breakers**: fingerprints, DNA, old photographs, unexpectedly-recognized features (tattoo, scar, accent)
**Design note**: Identity lies are often **not** the central case lie — they're a co-motive. The NPC with a hidden identity may be innocent of the current crime but desperate to keep the identity hidden, causing them to behave suspiciously.

### 4. Knowledge lies
"I don't know what you're talking about." (Actually knows the full scheme.)

**Typical motive**: protecting the culprit, protecting self from implication as accomplice
**Typical breakers**: evidence that places them in the loop (a document they'd have to have seen, a conversation they participated in)
**Design note**: Knowledge lies are the hardest to disprove because the evidence doesn't disprove the lie directly — it proves they *must* have known. The connection requires the player to construct an inference.

### 5. Action lies (what I did)
"I didn't touch the body." (Actually moved it.)

**Typical motive**: hiding direct involvement, hiding help given to the culprit
**Typical breakers**: fingerprints, DNA under victim's fingernails, fiber transfer, chain-of-custody forensics
**Design note**: The strongest category for classic mystery solving. Physical trace + motive reconstruction = high-confidence conviction.

### 6. Emotional lies (what I felt)
"I wasn't angry with her." (Actually seethed for years.)

**Typical motive**: hiding emotional motive, protecting memory of relationship
**Typical breakers**: diaries, therapist records, overheard conversations — but also often *can't* be strictly broken, only rendered implausible
**Design note**: Don't design an emotional lie as a hard `breaks_under` lie. It's a **softening** lie — under rapport and with accumulating context, the NPC gradually acknowledges it. Use `breaks_under.fallback_behavior: "softens_gradually_over_sympathetic_conversation"`.

## Designing the `tells` array

`tells` are subtle behavioral cues the roleplay agent enacts when the NPC is being evasive. They are *not* reliable lie detectors — players who rely solely on tells will be fooled (because tells appear whenever the NPC is uncomfortable, not only when lying). But tells add texture.

**Good tells** (grounded in observable behavior, not stereotypes):
- "Pauses before answering time-specific questions"
- "Becomes more formal in register when the topic arises"
- "Volunteers unrelated detail to change subject"
- "Repeats the question before answering, as if buying time"
- "Shifts from first-person to passive voice"

**Bad tells** (stereotypes, unreliable, culturally fraught):
- "Avoids eye contact" (cultural variation; unreliable)
- "Sweats" (unreliable)
- "Smiles nervously" (stereotype)
- "Hands tremble" (dramatic but cheap)

## Designing the `breaks_under` condition

Three supported patterns:

### Hard break — single sufficient evidence
```json
"breaks_under": {
  "when": "any_listed_evidence_shown",
  "evidence_ids": ["ev_cctv_timestamp"],
  "fallback_behavior": "admit_full_truth_reluctantly"
}
```
One piece of evidence is enough to collapse the lie.

### Compound break — multiple evidences needed
```json
"breaks_under": {
  "when": "all_listed_evidence_shown",
  "evidence_ids": ["ev_phone_log", "ev_eyewitness_testimony"],
  "fallback_behavior": "offer_revised_story_still_partially_true"
}
```
Multiple pieces form a case the NPC can't deflect individually.

### Layered break — gradual admission
```json
"breaks_under": {
  "when": "accumulating_pressure_with_evidence",
  "evidence_tiers": [
    {"evidence_ids": ["ev_receipt"], "admits": "minor_divergence"},
    {"evidence_ids": ["ev_receipt", "ev_photo"], "admits": "partial_truth"},
    {"evidence_ids": ["ev_receipt", "ev_photo", "ev_confession_letter"], "admits": "full_truth"}
  ],
  "fallback_behavior": "step_down_through_layers"
}
```
Good for relationship lies and complex situations.

## Ensuring fair play

Every lie must be **breakable in principle** by evidence the player can reach. In phase 5 after designing evidence, cross-check:

```python
# Pseudocode the coverage_check.py script runs
for each npc in npcs:
    for each lie in npc.lies:
        for each ev_id in lie.breaks_under.evidence_ids:
            assert evidence_is_discoverable(ev_id), \
                f"Lie {lie.id} on {npc.id} cannot be broken — evidence {ev_id} is unreachable"
```

A lie whose breakers aren't all reachable creates a permanent plot hole: the player can never definitively disprove the lie, so any conclusion built on top of it is unstable.

## Ensuring narrative weight

Each NPC should have 2-5 lies (depending on their role). A 10-lie NPC becomes exhausting; a 1-lie NPC is thin.

Suggested distribution:
- **1 primary lie** directly related to the case (alibi lie or action lie)
- **1-2 protective lies** related to tier-2/3 secrets (relationship, personal shame)
- **Optional: 1 "noise" lie** — a small irrelevant lie (white lie, social cover) that adds character without adding case complexity

The culprit typically has more lies (5-7), more interconnected, and with harder break conditions.

## When NOT to design a lie

Some NPCs should be *honest witnesses*. Having every NPC lie feels artificial. Honest NPCs:
- Can still have tier-2/3 secrets (things they're reluctant to share, not things they lie about)
- Can still have limited/flawed memory (`knowledge_scope.believes_but_unsure`)
- Can still mislead the player via honest misinterpretation of what they saw

An innocent witness who misread the situation is more interesting than a witness who lies just because they're in the cast.
