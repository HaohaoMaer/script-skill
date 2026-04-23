# Forensic Constraints

This is the scientific-plausibility reference for method, timeline, and evidence design. Read this when designing case methods in phase 2, evidence in phase 5, and when running the Forensic Expert reviewer in phase 6.

## Core principle

Modern forensic science constrains what tricks can work. A case set in 2025 in a first-world urban setting has very different plausibility than one set in 1935 rural England. The skill's default is modern forensics; deviations need to be justified by setting (`intake.era_setting`).

This file covers:
1. Time of death (TOD) estimation and its uncertainty windows
2. Body evidence (lividity, rigor, gastric contents, insect evidence)
3. Wound forensics
4. Blood evidence
5. Poisoning basics
6. Fire forensics
7. Electronic evidence in modern settings

For tricks that *don't* work under modern forensics, see `dead_tricks.md`.

---

## 1. Time of Death estimation

No single method is precise. Real TOD estimates are ranges, and the range is itself a design parameter — it's the window in which alibi tricks and misdirection can live.

### 1a. Body temperature (algor mortis)

- Rule of thumb: body cools ~0.8-1.0°C per hour below ambient, post-mortem.
- The Henssge nomogram refines this with corrections for ambient temperature, body weight, clothing, and covering.
- Reliability: **±2-4 hours** in practice due to compounding uncertainty.
- **Tricks this enables**: manipulating ambient temperature (A/C, heater) to shift apparent TOD. The trick leaves a trace — smart thermostat logs, HVAC records, witnesses noting "it was unusually cold in here."

### 1b. Lividity (livor mortis)

- Appears 30 min - 2 hours post-mortem; fixes (becomes immobile) at 8-12 hours.
- **Distinctive colors indicate specific causes**:
  - Cherry-red: carbon monoxide
  - Dark red / purplish: cyanide
  - Bright red: cold environment or refrigeration
  - Green-black: hydrogen sulfide
  - Brown (methemoglobin): nitrite/nitrate poisoning
- **Tricks this enables**: moving the body after lividity has partially set → double pattern (one on the original surface, one on the new). A sharp detective notes this.

### 1c. Rigor mortis

- 2-4 hours: starts in jaw and eyelids
- 6-12 hours: spreads through body (小 muscles first, then large)
- 12-24 hours: peak stiffness
- 24-48 hours: resolves (muscles relax)
- **Exceptions**:
  - Cadaveric spasm (instant rigor) in cases of violent exertion at death, electrocution, or drowning in struggle — preserves the position/object held
  - Heat accelerates onset and resolution; cold slows
  - Physical condition matters (bodybuilder vs frail elder)

### 1d. Gastric contents

- Solid food gastric emptying: 2-6 hours depending on meal size and composition.
- Can estimate time since last meal by identifying partially-digested food.
- **Tricks this enables**: introducing or removing gastric contents post-mortem (rare, requires medical knowledge; leaves signs of post-mortem intervention).

### 1e. Forensic entomology

- Blowflies arrive within hours on outdoor bodies; lay eggs within 1-2 days.
- Development stages (eggs → 1st/2nd/3rd instar larvae → pupae → adults) progress at temperature-dependent rates, allowing PMI (post-mortem interval) estimation for bodies found days/weeks later.
- Indoor bodies: entomology less applicable; indoor insects (certain flies, carpet beetles) are possible but slower.
- Reliability over long intervals: better than body-temperature methods for PMI > 48 hours.

### 1f. Vitreous humor potassium

- K+ in eye fluid rises post-mortem at a predictable rate; less affected by ambient temperature than core temp.
- Useful for 12-72 hour PMI when other methods fail.
- Rarely central to cases but realistic detail for a forensic report.

### 1g. TOD realism in case design

**Design rule**: specify TOD as a 2-4 hour window, not a single time. E.g., "between 22:15 and 23:00" — not "at 22:30."

The window is where your tricks live. A culprit with an ironclad alibi for 22:30 but not for 22:15-22:30 has room to have done it within the realistic uncertainty.

---

## 2. Wound forensics

### 2a. Sharp force trauma

- Incised wounds (longer than deep) vs stab wounds (deeper than long)
- Wound characteristics reveal blade type: single vs double-edged, width, length, any unusual features
- Angle of entry can identify attacker's handedness and relative position
- Hesitation marks suggest self-infliction

### 2b. Blunt force trauma

- Impact patterns match the weapon: round wounds from hammers, linear from pipes, irregular from fists
- Coup (at impact site) vs contrecoup (opposite side, from brain movement) bruising in head trauma
- Hesitation or defensive wounds on hands/forearms indicate conscious victim

### 2c. Gunshot wounds

- Entry wounds: typically smaller, with an abrasion collar
- Exit wounds: larger, irregular, ragged
- Distance indicators: stippling (gunpowder tattooing) at close range; soot at contact range
- Angle and path reveal shooter position

### 2d. Strangulation

- Ligature: horizontal mark, often with pattern of the ligature
- Manual: fingermark bruises, often with fingernail crescents
- Hanging: inverted-V ligature mark above the larynx, higher than strangulation
- Petechiae in eyes/face common in strangulation, less so in hanging
- **Key distinction**: a body "hanged" post-strangulation can often be identified by double ligature marks (strangulation + hanging) or by absence of the typical hanging furrow pattern.

### 2e. Drowning

- Diatom test: microscopic algae from the water enter bloodstream during active breathing — if victim was dead before entering water, diatoms are absent from marrow/organs
- Froth in airways suggests agonal respiration (conscious at immersion)
- Water in lungs can be from either active inhalation or passive — not sufficient alone

### 2f. Falls

- Antemortem vs postmortem fall: living falls show vital reaction (bleeding, bruising around wounds, inflammation marker release); postmortem staging shows clean impact without these.
- A body "pushed" from a height after death is usually detectable.

---

## 3. Blood evidence

### 3a. Blood spatter

- High-velocity (>100 ft/s): gunshot, explosions — fine mist
- Medium-velocity (~25-100 ft/s): beatings, stabbings — larger droplets
- Low-velocity (<25 ft/s): dripping, passive — large drops
- Direction indicated by droplet shape (tear-shaped points away from source)
- Point of origin via stringing/trigonometry

### 3b. Reconstruction limits

- Spatter patterns are suggestive, not proof. Defense attorneys regularly challenge spatter analysis.
- Reliable as corroboration, not sole evidence.

### 3c. Cleanup attempts

- Luminol detects hemoglobin at dilutions of 1:100,000 to 1:1,000,000 — essentially, even cleaned blood fluoresces.
- **Limitation**: many household substances (bleach, some metals, certain plant materials) also trigger luminol false positives. Modern labs use BlueStar or Hemident as follow-ups.
- Cleaning with bleach destroys DNA but enhances luminol reaction; cleaning with other substances (horseradish peroxidase, copper) can mask blood.

---

## 4. Poisoning

### 4a. Common poisons and detection

| Poison | Onset | Symptoms | Detectable? |
|---|---|---|---|
| Cyanide | Minutes | Gasping, cherry-red lividity, "bitter almond" breath | Yes — GC-MS standard |
| Arsenic | Hours to days (chronic) | GI symptoms, neuropathy, skin changes | Yes — hair analysis retrospective |
| Strychnine | 10-20 min | Convulsions, arched back, conscious throughout | Yes — GC-MS |
| Thallium | Days to weeks | Hair loss, neuropathy (mimics Guillain-Barré) | Yes — specifically tested if suspected |
| Organophosphates | Minutes to hours | Cholinergic crisis (tears, saliva, sweat, vomiting) | Yes — cholinesterase assay |
| Ethylene glycol | Hours | Intoxication, then acidosis and renal failure | Yes — specifically tested |
| Digoxin (and natural digitalis) | Hours | Arrhythmia, GI upset | Yes — standard cardiac panel |
| Succinylcholine | Seconds-minutes | Paralysis without loss of consciousness | Historically hard; modern tests detect metabolites |
| Ricin | Hours to days | Multi-organ failure, GI hemorrhage | Specific antigen test needed |

### 4b. "Undetectable poison" trope

- In classic detective fiction, a "poison unknown to science" was a standard trope.
- **Reality**: modern toxicology screens identify the vast majority of poisons. "Unknown poison" requires a niche substance no one thought to test for — rare but possible (novel synthetic compounds, recently-characterized biotoxins).
- **Design guidance**: if the case hinges on an exotic poison, the forensic plausibility depends on *why* the toxicologist would miss it (e.g., screening panel ordered didn't include it, the substance mimics natural post-mortem changes).

### 4c. Poisoning delivery

- Food/drink: typically detectable by residue in vessels, stomach contents, sometimes fingerprints on container
- Injection: needle marks (may be small — between toes, scalp, under hair)
- Inhalation: requires sealed environment; leaves HVAC or scene traces
- Absorption: can be from contact with a contaminated object; requires high potency

### 4d. Medication overdose vs poisoning

- Prescription records (pharmacy databases) are searchable in minutes.
- An elderly patient on 14 medications overdosing on one is suspicious if the pill count doesn't match dispensing records.

---

## 5. Fire forensics

### 5a. Origin determination

- Point of origin typically shows deepest charring and V-shaped burn pattern on walls
- Accelerant residue detectable via GC-MS weeks after the fire if the debris wasn't completely consumed
- K9 units trained on accelerants can localize pours

### 5b. Victim-in-fire forensics

- **Burned body, but was the victim alive when the fire started?** Key indicators:
  - Soot in airways (below vocal cords) = breathing during fire = alive at start
  - Carboxyhemoglobin in blood (>10-15%) = alive, breathing smoke
  - Heat fracture vs blunt trauma skull fractures have different patterns
  - Pugilistic posture (boxer's stance) is post-mortem — thermal contraction, not defense
- **Common scheme**: kill the victim, then arson to cover up. Forensics catches this through absence of soot/CO.

### 5c. Electrical vs incendiary origin

- Electrical fires have distinctive arc patterns on wiring and often multiple origin points (where fire spread through circuits)
- Incendiary fires typically have one clear origin with accelerant signature

---

## 6. Electronic evidence in modern settings

Modern cases set post-2015 or so must reckon with:

### 6a. Phone data

- **Cell tower records**: phone pinged towers timestamped, triangulation gives approximate location ±100m in cities
- **GPS**: precise, stored on device and in apps, synced to cloud
- **IMEI tracking**: phone identity persists across SIM changes
- **App data**: ride shares, deliveries, health trackers, step counts, social media all have timestamps and locations

**Implication for alibi tricks**: "I was at home all evening" is contradicted by any of: phone tower data showing different location, step counter showing unusual activity, app logs from a restaurant order, etc.

**Defeating these legitimately in a case**: airplane mode (leaves its own trace), phone in Faraday bag (leaves it as a clue), phone genuinely left at home while person goes out (the phone then contradicts the alibi in the *other* direction — it's suspiciously stationary during a time of high supposed activity).

### 6b. Physical tracking

- CCTV in urban settings: public areas, buildings, retail, mass transit
- License plate readers (ALPR): on highways, toll roads, some urban areas
- ETC/toll records: timestamped travel
- Face recognition: increasingly common, esp. in East Asia
- Building access logs: keycard, biometric

### 6c. Home IoT

- Smart locks log every entry/exit
- Smart doorbells record motion and audio
- Smart speakers may have recorded audio in buffer
- Smart thermostats track presence
- Smart TVs track viewing
- Smart watches track heart rate, sleep, location

**Design implication**: If you set a case in a modern smart home, you either (a) include this data as evidence, or (b) explicitly engineer its absence (power out, user disabled, device malfunction — which then becomes evidence itself).

### 6d. Financial evidence

- Bank transactions are timestamped and geolocated to the terminal/ATM
- Mobile payment apps log every transaction
- Credit card pre-auth can reveal presence at a location even without completed purchase

### 6e. Messaging evidence

- Deleted messages often recoverable from device (forensic tools: Cellebrite, GrayKey) and from provider servers (varies by provider and request latency)
- Read receipts and typing indicators can establish presence online
- End-to-end encryption protects content from provider access but not from device extraction

### 6f. How to handle electronic evidence as a case designer

You have three honest options:
1. **Include it as evidence**: electronic records become key clues, possibly the smoking gun.
2. **Engineer its absence**: the victim had their phone smashed, the neighborhood had a blackout, the smart home system was being replaced — and the absence itself is a clue.
3. **Set the case in an era/setting where it doesn't apply**: pre-2005 era, rural/remote setting, off-grid community.

Choosing "none of these and just ignoring it" breaks plausibility for modern-setting cases.

---

## 7. Post-mortem interval summary chart

For quick reference when designing timelines:

| Time since death | Reliable indicators |
|---|---|
| 0-2 hours | body temp, livor onset, rigor onset in jaw |
| 2-6 hours | body temp, livor partial, rigor spreading |
| 6-12 hours | body temp marginal, rigor at peak, gastric partial |
| 12-24 hours | rigor persistent, livor fixed |
| 24-48 hours | rigor resolving, early decomposition, blowfly eggs |
| 2-7 days | decomposition stages, larval development |
| 1-4 weeks | extensive decomposition, entomology primary |
| months+ | skeletonization, anthropological methods |

---

## Using this reference

In phase 2 (skeleton), check: is the cause-of-harm consistent with the TOD window you've specified? If the victim was discovered cold and in rigor at 07:00 and claimed death was at 06:30, rigor shouldn't be present — redesign.

In phase 5 (evidence), use this reference to design forensic evidence items with realistic characteristics.

In phase 6 (forensic reviewer), walk the case's method section and verify each step is physiologically and forensically plausible. Use this reference as the checklist.

If you're using the case in a historical setting, relax the electronic evidence and advanced toxicology sections accordingly — but don't retroactively re-apply modern limits (a 1930s story can use "untraceable poison" freely; a 2020s story cannot).
