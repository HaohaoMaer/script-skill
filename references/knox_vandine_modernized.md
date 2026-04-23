# Knox's Decalogue and Van Dine's Twenty Rules, Modernized

In 1929, Ronald Knox published his "Detection Club Commandments" — ten rules for fair-play mysteries. That same year, S.S. Van Dine published twenty rules for the genre. Together they define the fair-play tradition. Almost a century later, some rules are timeless, some are obsolete, and some were never good ideas.

This file is the fair-play rubric the Picky Reader reviewer uses in phase 6.

## Knox's Decalogue — Modernized

### Rule 1: The criminal must be someone mentioned in the early part of the story.
**Status**: Timeless. **Keep.**

The culprit cannot be introduced in the last third. The reader (player) must have seen them as a suspect or at least as a person early on. Otherwise the mystery isn't solvable — it's just a surprise.

**In the skill**: Phase 3 enforces this by requiring the full cast to be drafted upfront. Phase 6's Picky Reader checklist verifies the culprit appears in the first 33% of the timeline.

### Rule 2: All supernatural or preternatural agencies are ruled out as a matter of course.
**Status**: Softened. **Keep with exception.**

Straight supernatural solutions ("a ghost did it, really") are still forbidden — they violate fair play. But **pseudo-supernatural** cases — where the mystery *appears* supernatural but has a natural explanation — are a legitimate and rich subgenre (see `references/tricks/pseudo_supernatural.md`).

**In the skill**: `intake.case_type == "pseudo_supernatural"` is allowed. The resolution must be mechanistically natural. The Red Team reviewer verifies no residual supernatural elements.

### Rule 3: Not more than one secret room or passage is allowable.
**Status**: Modernized. **Soften but keep the spirit.**

The spirit of the rule: don't rely on arbitrary physical impossibilities the reader can't anticipate. One unexpected architectural feature is a fair surprise; three is the author cheating.

**In the skill**: Multiple physically hidden mechanisms are allowed if they're of different categories (e.g., a hidden safe + a coded diary is fine; three secret passages in a house is not).

### Rule 4: No hitherto undiscovered poisons may be used, nor any appliance which will need a long scientific explanation at the end.
**Status**: Modernized. **Relax, but verify.**

Readers today have much more technical knowledge than in 1929. Contemporary mysteries use real poisons, real chemistry, real forensics. The underlying principle remains: the solution shouldn't require the reader to take on faith a piece of science they have no way to check.

**In the skill**: The Forensic reviewer verifies science. Real-world precedent is acceptable. Fictional "new poisons" or "unknown scientific devices" must be flagged.

### Rule 5: No Chinaman must figure in the story.
**Status**: Removed entirely.

This rule was a racist artifact of its time (targeting the "Yellow Peril" trope). It should be deleted from any modernized version.

**In the skill**: Racial and ethnic stereotyping is explicitly prohibited. The skill respects the user's `content_redlines` from intake and prohibits demeaning caricature of any group.

### Rule 6: No accident must ever help the detective, nor must he ever have an unaccountable intuition which proves to be right.
**Status**: Timeless. **Keep.**

The detective can't solve the case through authorial luck or unjustified hunches. Every deduction must be traceable.

**In the skill**: In the final reveal, every claim in the solution must be citable back to specific evidence. The scoring rubric's `required_evidence_to_justify` field enforces this downstream.

### Rule 7: The detective himself must not commit the crime.
**Status**: Evolved. **Soft rule.**

Knox meant: the viewpoint character / reader-surrogate shouldn't be the culprit, because it violates the reader's trust. In modern fiction, detective-as-culprit is a legitimate twist (e.g., parts of the *Se7en* / *Chinatown* tradition; *Shutter Island* for a psychological variant).

**In the skill**: For player-is-detective interactive cases, the detective (i.e., the player) is not the culprit by default. But the skill supports campaigns where the "detective" NPC the player works with has a secret — that's fair if set up properly.

### Rule 8: The detective must not light on any clues which are not instantly produced for the inspection of the reader.
**Status**: Timeless. **Keep.**

If the detective finds a clue, the player sees it. No "he noticed something but didn't say what." This is the basic reader-sees-what-the-detective-sees fair play contract.

**In the skill**: In phase 5, all evidence in `truth.json#/evidence[]` must also appear in `handoff/evidence/evidence.json` that's visible to downstream player-facing layers.

### Rule 9: The stupid friend of the detective, the Watson, must not conceal any thoughts which pass through his mind.
**Status**: Reframed.

In interactive mystery games, the player *is* the detective (there's no Watson). But the modern equivalent: **any NPC aligned with the player's investigation must not hide their reasoning from the player.** A case where a police partner is also hiding the truth while pretending to help is unfair unless explicitly set up as a reveal.

**In the skill**: NPCs with `role_in_case: "informant"` or `"authority_figure"` who are helping the player should not have `tier_4` secrets that contradict what they're telling the player. If they do, it must be flagged explicitly (the "helper is also a suspect" twist, allowed but labeled).

### Rule 10: Twin brothers, and doubles generally, must not appear unless we have been duly prepared for them.
**Status**: Timeless. **Keep.**

If there are twins, or disguise, or body-doubles, the setup must be planted early. Otherwise it's a cheat.

**In the skill**: Phase 3 requires identity-related tricks to be flagged, and phase 5 requires the evidence for them to be discoverable early.

---

## Van Dine's Twenty Rules — Brief Treatment

Van Dine's rules are more idiosyncratic. Some are timeless, some are dated or simply his personal taste. Here's how to handle each:

### Still binding (aligned with Knox):
- Rule 1: fair play; all clues shared with reader. **Keep.**
- Rule 2: no deliberate deception of the reader. **Keep.**
- Rule 8: the problem must be solved by strictly naturalistic means. **Keep (see Knox 2).**
- Rule 9: there must be only one detective/viewpoint. **Soft rule** in games with multiple players.
- Rule 10: the culprit must have a prominent part in the story. **Keep (see Knox 1).**
- Rule 15: the true solution must be apparent in retrospect. **Keep.**

### Partially obsolete:

- Rule 3: "No love interest." **Obsolete.** Social-school mysteries are explicitly about emotional relationships; this is now a feature, not a bug.
- Rule 4: "The detective himself should not be the culprit." **See Knox 7.**
- Rule 5: "The culprit must be determined by logical deductions, not by accident or confession or unmotivated revelation." **Keep the logical-deductions part; confessions that emerge under evidence pressure are legitimate.**
- Rule 13: "No secret societies, camorras, mafias." **Obsolete.** Cartel / organized-crime mysteries are a major modern subgenre.
- Rule 18: "A crime in a detective story must never turn out to be an accident or a suicide." **Softened.** "Apparent murder turns out to be accident" is a legitimate twist (see motive category #10 in `motive_typology.md`), used sparingly.
- Rule 20: Van Dine's list of "hackneyed devices" (cigarette stubs, fake identities, dog not barking, etc.) **mostly obsolete** as blanket prohibitions; they're techniques that can still work in the right context.

### Discarded:

- Rule 3 (love interest) — see above
- Rule 6 ("the detective must not go outside the work of detection") — too narrow
- Rule 7 ("a corpse is absolutely essential") — not all mysteries need a corpse
- Rule 11 ("servants must not be chosen as culprits") — class-prejudiced nonsense, remove
- Rule 12 ("one culprit only") — conspiracies are legitimate
- Rule 14 ("means and methods of the crime must be rational and scientific") — true in principle, but Van Dine's applications are often narrow; use the Forensic reviewer instead
- Rule 16 (no literary padding) — stylistic preference, not a rule
- Rule 17 (no professional criminals) — obsolete
- Rule 19 (motive must be personal) — see motive typology

---

## The distilled modern fair-play checklist

When the Picky Reader reviewer runs, it checks:

1. ✅ Culprit introduced in first 33% of case
2. ✅ No supernatural solution (pseudo-supernatural allowed with natural resolution)
3. ✅ At most one surprise architectural feature
4. ✅ Science is real or internally consistent per setting
5. ✅ No stereotyped or caricatured portrayal of ethnic/religious/social groups
6. ✅ Every step of the solution is traceable to specific evidence
7. ✅ Player-aligned NPCs don't hide reasoning from player (or twist is flagged)
8. ✅ All clues shown to detective are shown to player
9. ✅ Identity tricks (twins, doubles, disguises) planted in first 50%
10. ✅ No out-of-left-field introductions in the third act
11. ✅ Solution is apparent in retrospect — the clues were there
12. ✅ Red herrings are resolvable with in-case evidence
13. ✅ The culprit's motive is psychologically plausible, not cartoonish
14. ✅ Final reveal doesn't introduce any new major information

## When to deliberately break a rule

Every rule above has been productively violated by masterwork mysteries. The point isn't to follow them mechanically; it's to **know when you're breaking one and have a reason**.

If a case breaks a rule, log the break in `workspace/overrides.json`:

```json
{
  "rule_broken": "knox_7_detective_not_culprit",
  "rationale": "The detective NPC is revealed as the architect of the crime in the final act. Setup in phase 2 establishes the twist.",
  "mitigations": [
    "Evidence planted in acts 1 and 2 suggests the detective's behavior pattern",
    "A second 'detective' NPC is introduced who uncovers the first"
  ]
}
```

The reviewer sees this override and passes the case despite the flag. Without the override, the reviewer flags it as `blocker`.
