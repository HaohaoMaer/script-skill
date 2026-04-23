# Dead Tricks — 在现代刑侦下已经不成立的诡计

This file catalogs detective tricks that **no longer work** under modern (2015+) forensic science and electronic evidence. If your case set in 2020+ relies on any of these without explicit in-fiction justification, it will fail the Forensic Expert review in phase 6.

## Why "dead" tricks matter

A classic 1935 mystery with an ice-pick weapon that melts into a puddle of water is charming in period context. The same trick in a 2025 smart-home setting is a plot hole — modern crime scene analysis would detect the water pooling pattern, the microscopic ice crystallization in the wound, the fiber traces from the handle, and the temperature anomaly on the thermostat log within hours.

The goal of this list is not to forbid these tricks — it's to force **explicit authorial decision**. You can still use them if:
1. The case is set in a period before the relevant forensic capability existed, **or**
2. The case establishes an in-fiction reason why the usual detection failed (e.g., the lab is corrupt, the evidence was destroyed by fire, the investigation jurisdiction is underequipped), **or**
3. The trick is explicitly labeled as the culprit's flawed plan that partially fails — which is often a more interesting story anyway.

---

## Physical trick failures

### ❌ Melting-weapon tricks (ice pick, icicle, frozen meat)
- **Why it's dead**: Water pooling patterns, fiber traces, microscopic ice crystallization in wound margins, and temperature gradient evidence all remain. Modern scene photography + microscopy catches these.
- **Period-safe until**: ~1970s
- **Modern workaround**: Use a **disposable biological weapon** — e.g., frozen meat bolt (cooked and eaten after) in a non-scrutinized setting, or a weapon the culprit can take with them and dispose of (leaves trace evidence but no weapon, which is a different problem class).

### ❌ Licking postage stamps with poison
- **Why it's dead**: GC-MS (gas chromatography–mass spectrometry) detects vanishingly small toxin quantities. Saliva/residue analysis on any remaining stamp edge is routine.
- **Period-safe until**: ~1990s
- **Modern workaround**: Contact poisons absorbed through skin (still detectable but harder to pin to a specific vector), or slow-acting rare compounds not on standard screening panels.

### ❌ Identical twin perfect substitution
- **Why it's dead**: Somatic SNP (single-nucleotide polymorphism) mutations accumulate post-conception. Forensic twin-differentiation via targeted sequencing is now available in major labs (since ~2014).
- **Period-safe until**: ~2010
- **Modern workaround**: **Fraternal** twins or siblings of very close resemblance (not genetically identical). Or: identical twins where the second twin is unknown/unregistered (adopted out, concealed birth) — now you have an identity-hiding trick *around* the DNA problem, not reliant on defeating it.

### ❌ "Perfect" blood cleanup
- **Why it's dead**: Luminol, phenolphthalein, and BlueStar detect hemoglobin at dilutions of 1:100,000 or more. Most household cleaners don't break the heme group. Blood remains detectable in grout, wood grain, and between floorboards for years.
- **Period-safe until**: ~1980s (when luminol became standard)
- **Modern workaround**: Kill somewhere that was never suspected (body moved to the "crime scene"), or commit a bloodless method.

### ❌ Shadowing through monitoring dead zones in a city
- **Why it's dead**: Dense CCTV coverage in urban areas, ANPR (automatic number plate recognition) on highways, cell tower triangulation, smartphone MAC/Bluetooth emissions, and toll/ETC records mean that cross-city travel without leaving a digital trail is nearly impossible.
- **Period-safe until**: ~2005–2010 depending on jurisdiction
- **Modern workaround**: The culprit *plans for* the digital trail and uses it as a false alibi (e.g., leaves their phone at home, or has someone else carry it). Now the question becomes: how do we catch the phone/person mismatch?

### ❌ Pre-recorded phone call as alibi
- **Why it's dead**: Cell tower records place the phone; call metadata shows carrier routing; voice forensics can flag recorded vs. live audio (breath patterns, room tone, turn-taking latency).
- **Period-safe until**: ~2000
- **Modern workaround**: Live VoIP call from a secondary location the culprit claims to be at — but now you need to explain how they got there without cell tower evidence. Stacks with the shadow-travel problem.

---

## Death-reconstruction tricks

### ❌ Faking suicide by jumping (actually killed first, then pushed)
- **Why it's dead**: Vital reaction around injuries shows whether the fall happened pre- or post-mortem. Pre-mortem falls cause hemorrhage into surrounding tissue; post-mortem falls cause clean fractures with minimal bleeding. Bone callus formation, Vitalität proteins, and wound microscopy all reveal the difference.
- **Period-safe until**: ~1960s
- **Modern workaround**: Victim is *rendered unconscious* before the fall so that they're still alive at the moment of impact (vital reactions present). Now you need to explain the sedation — which is its own investigable thread.

### ❌ Faking drowning by dumping body in water
- **Why it's dead**: Diatom test — microscopic algae enter the bloodstream and bone marrow only if the victim was alive when submerged. Absence of diatoms in bone marrow + presence of other water = post-mortem submersion.
- **Period-safe until**: ~1960s
- **Modern workaround**: Drown the victim for real (live), but stage the surrounding circumstances to look like suicide or accident.

### ❌ Manual strangulation staged as hanging
- **Why it's dead**: Hanging leaves an upward-angled ligature mark (inverted V), often incomplete around the nape. Manual strangulation leaves a horizontal ligature + thumbprints + fingernail crescents + hyoid bone fracture pattern differing from hanging. Pathology exam distinguishes reliably.
- **Period-safe until**: Always dangerous — this was used in pre-1900 fiction and was already skeptically received by pathologists.
- **Modern workaround**: Engineer a genuine hanging under duress (drugs + positioned environment) — much harder to fake *as hanging* if the victim was already dead.

---

## Electronic & digital trick failures

### ❌ Spoofing location by leaving phone at home
- **Status**: Not dead — **but the "tell" is now obvious**: the phone sits stationary while the user's activity pattern (accelerometer, location heat map, step count) deviates from baseline. Modern forensic phone exam catches this.
- **Workaround**: Establish a plausible reason for phone to be stationary (left on charger because it was dying, put in drawer because of important meeting, etc.)

### ❌ Untraceable burner phone purchase
- **Why it's weakening**: Store CCTV captures purchase; payment records (even cash → ATM withdrawal is pre-traceable); and when the burner *first activates* near the user's home/work, the temporal co-location with their main phone creates a statistical link.
- **Period-safe until**: Partially safe until ~2015, now weak
- **Modern workaround**: Acquire the burner far from one's usual location, activate far from home, discard before linkage.

### ❌ "I was working from home all day" with no digital proof
- **Why it's dead in corporate settings**: VPN logs, keyboard/mouse activity tracked by company MDM, video-call attendance, Slack/Teams activity, OAuth session tokens — all create a positive or negative alibi.
- **Period-safe until**: ~2018 for most modern corporate environments
- **Modern workaround**: Set up automations (scheduled messages, keep-alive mouse jigglers) — now the investigation is about discovering those automations.

### ❌ Smart home "witness" assumed silent
- **Why it's dead**: Alexa/Google/Siri devices often have always-listening triggers, door locks log entries, smart TVs log on/off, smart fridges log door opens, smart thermostats log occupancy heuristics. If a culprit claims to be at home at a specific time, these devices form an independent witness.
- **Modern workaround**: Disable specific devices (itself suspicious and logged), or perform the crime without entering rooms where smart devices are active.

---

## Still-viable tricks (to actively prefer over dead ones)

These work in 2025+ settings:

- **Psychological manipulation / induced suicide** — no physical trace, requires proving intent via communications (often possible but subtle)
- **Jurisdictional displacement** — evidence distributed across multiple legal jurisdictions that don't share quickly
- **Exploiting routine blind spots** — deaths initially categorized as natural causes or accident, never subjected to full forensic exam
- **Slow poisoning disguised as chronic disease** — thallium mimics Guillain-Barré, rare compounds not on standard panels
- **Novel/designer substances** — synthetic cannabinoids, new benzodiazepines, not yet in reference databases
- **Leveraging smart-device data in reverse** — constructing false alibis from devices the culprit controls
- **Group conspiracy (Orient Express pattern)** — responsibility diffusion, multiple culprits, mutual alibi
- **Self-sacrificing accomplice** — the real mastermind is shielded by a confessor (Higashino's *Devotion of Suspect X* template)
- **Victim-as-architect** — the "victim" is really the mastermind setting up the scene for someone else to be framed

## Using this list

In phase 5 when designing evidence, and in phase 6 with the Forensic reviewer, check your method and evidence against this list. If you're using something here:

1. Note it in `workspace/overrides.json` with justification
2. Add the justification to the case's in-fiction setting
3. Make sure the case doesn't assert the dead trick as "clever" — the story should acknowledge (at least implicitly) that this was a risky bet by the culprit

A case that knowingly uses a dead trick with explicit justification is fine. A case that uses one because the author didn't know it was dead is a bug.
