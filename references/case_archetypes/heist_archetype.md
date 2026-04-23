# Archetype: Heist / High-Value Theft 劫案/偷盗

Cases centered on the theft or attempted theft of a high-value object or asset. Often lighter in tone than murder cases; can be structured as "how was it done" or "can we stop it" depending on temporal framing.

Load alongside `references/tricks/theft_swap.md` and optionally `financial_crime.md`.

## Signature

**Feel**: puzzle-logistics, often caper-adjacent. Can be procedural (post-theft investigation) or prospective (ongoing attempted theft).

**Canonical scale**: 5-10 NPCs, 1 main target object, 8-15 evidence items, 2-6 hours story time.

**Strength**: non-homicide tone, clear objective, natural puzzle structure (how did they/can they get in).

**Weakness**: lower emotional stakes in pure theft; often needs a human cost element to feel weighty.

## Skeleton template

```yaml
premise:
  target_object: <artifact / jewel / document / data / valuable item>
  target_value: <financial / historical / sentimental / political>
  target_location: <secured facility / private collection / transport-in-progress>
  security_level: <moderate / high / extreme>

case_framing:
  retrospective: theft has happened; investigate who and how
  prospective: theft is attempted or imminent; prevent or expose
  hybrid: recent theft, but culprit is still in process of disposition

cast_shape:
  - owner_custodian: recently lost the item, may or may not be complicit
  - insider_suspect: access-privileged person, plausible culprit
  - outside_specialist: skilled thief / forger if the theft was sophisticated
  - fence_or_buyer: connection to black market or interested buyer
  - rival_collector: someone who wants the item for their own reasons
  - security_staff: witness / potentially compromised
  - investigator: insurance investigator / police / private

discovery_pattern:
  act_1: theft discovered → initial suspect pool identified → security review
  act_2: method reconstruction → candidate elimination → motive emerges
  act_3: culprit + method + disposition revealed

standard_evidence_types:
  - security_footage: often incomplete but critical
  - access_logs: electronic entry records, keycard data
  - physical_traces: fingerprints, tool marks, fibers
  - financial_tracks: who gained from the theft, where did funds go
  - communication_records: coordination between culprit and accomplices or buyers
  - witness_accounts: staff, guards, visitors who saw something
  - behavioral_anomalies: inconsistent actions around the crime window
```

## Common sub-types

### 4a. The museum / collection heist
Classic art/artifact theft. High security, highly specific target. Investigation often focuses on insider help.

### 4b. The document / information theft
Critical document or data stolen. May cross into espionage archetype if state-connected.

### 4c. The transport theft
Theft during transit — armored car, shipping container, transported artwork. Time window is narrow; culprit needed precise information.

### 4d. The substitution theft
Real item swapped for replica. Discovery delayed. Investigation's key question: when was the substitution made?

### 4e. The "victim is culprit" theft
Owner staged the theft for insurance, to evade tax, to conceal earlier sale. Investigation reveals the staged nature.

### 4f. The crypto / digital heist
Modern: cryptocurrency theft, data breach monetization. Investigation is heavily digital-forensic.

## Design checklist

- [ ] Target has specific value explanation (why *this* object)
- [ ] Security barriers are specific and plantable (the player can verify them)
- [ ] At least one feasible method is reachable via evidence
- [ ] Fence / disposition plan is addressed
- [ ] "Why now" is answered (opportunity + trigger)
- [ ] Cast includes at least one red herring — someone who looks viable but isn't

## Common pitfalls

- **"Priceless" without specifics** — priceless is generic; specify
- **Unrealistically skilled thief** — the theft requires Ocean's-11 skill but no setup
- **Dead-end after recovery** — case ends flat when object recovered; consider emotional cost / layered motive
- **No consequence for the theft** — heist as pure puzzle can feel lightweight; bring in the human cost (the person who lost it cared why)
- **Non-existent security explanation** — "the alarm was off for maintenance" too conveniently

## Pairings

- With **long_con.md** → heist is culmination of extended setup
- With **identity_swap.md** → thief had insider identity for a long time
- With **murder** → heist turned violent when interrupted, or when accomplice was eliminated
- With **financial_crime.md** → theft is entry into a laundering scheme

## When NOT to use this archetype

- Case needs deep emotional resonance of homicide / personal tragedy — heist is usually lighter
- Closed-circle feel is important — heists usually involve outside world
- Large cast with dense relationship web — heist casts are usually function-roles
