# Reviewer Workflow

Phase 6 runs seven reviewers in sequence to stress-test the case before lock. This file describes the mechanics; each checklist file (`checklists/0_*.md` through `checklists/6_*.md`) contains a specific reviewer's checks.

## Why seven, why in this order

Each reviewer catches different classes of problems, and later reviewers assume earlier reviewers have already passed:

| # | Reviewer | Catches | Why this order |
|---|---|---|---|
| 0 | Consistency | JSON structure errors, broken references, missing fields | Must be first — other reviewers assume the data is well-formed |
| 1 | Forensic Expert | Scientific impossibilities, dead tricks | Must be early — if the method is physically impossible, everything built on it is wasted work |
| 2 | Criminal Psychology | Weak motive, unrealistic culprit behavior | After forensic, because motive matters only if the act itself is plausible |
| 3 | Picky Reader | Unfair play, Knox violations, impossible solve paths | Tests the *experience* once the case is physically and psychologically sound |
| 4 | Dramatist | Emotional weight, pacing, voice distinctiveness | Tests the *feel* once the logic is solid |
| 5 | Game Designer | Three-clue rule violations, chokepoints, tactic coverage | Tests the *playability* after everything else |
| 6 | Red Team | Adversarial attacks, meta-game exploits, social engineering against guardrails | Last because it stress-tests what all the others produced |

## The reviewer loop (per reviewer)

For each reviewer 0 through 6:

### Step 1: Load the checklist
Read `review/checklists/<N>_<reviewer_name>.md`. This file contains:
- The reviewer's persona (voice you adopt)
- 10+ specific checks
- Severity calibration guide
- Revision priorities if the checklist fails

### Step 2: Adopt the persona
Write findings in the voice of that reviewer. A forensic pathologist talks differently than a drama critic. This isn't just styling — it helps you notice things from that reviewer's perspective.

### Step 3: Walk the checklist
For each item in the checklist:
1. Check the case artifacts against the item
2. Produce a finding:
```yaml
finding:
  id: "F-<reviewer_num>-<seq_num>"
  checklist_item: "<item text or ID from checklist>"
  severity: blocker | major | minor | pass
  location: "<artifact_file>#/<path/to/issue>"
  issue: "<what's wrong in plain language>"
  suggested_fix: "<concrete fix or 'needs author decision'>"
  auto_fixable: true | false
```

### Step 4: Write the report
Save all findings to `workspace/review_reports/<N>_<reviewer_name>.json`:

```json
{
  "reviewer": "<name>",
  "ran_at": "<ISO 8601>",
  "checklist_items_checked": <n>,
  "findings": [...],
  "summary": {
    "blockers": <n>,
    "majors": <n>,
    "minors": <n>,
    "passes": <n>
  },
  "overall": "pass | needs_revision | blocked",
  "revision_loop_count": <n>
}
```

### Step 5: Decide status

- **No blockers, no majors** → `pass`. Advance to next reviewer.
- **No blockers, <20% majors** → `acceptable_with_minor_notes`. Advance but log notes for user.
- **No blockers, ≥20% majors** → `needs_revision`. Fix, re-run this reviewer, don't advance.
- **Any blocker** → `blocked`. Fix, re-run this reviewer, don't advance.

### Step 6: Auto-fix vs. ask

For each finding with `auto_fixable: true`:
- Minor auto-fixes (typos, consistency, trivial field population) — just do it, log the change.
- Major auto-fixes that alter the story (move a murder time by an hour to resolve a forensic issue) — **ask the user first**. Show the finding, show the proposed fix, wait for approval.

For findings with `auto_fixable: false`:
- Always ask the user. These are design decisions, not bug fixes.

### Step 7: Handle revision loops

When you revise an artifact and re-run the reviewer:
1. Increment `revision_loop_count` in the reviewer's report
2. If `revision_loop_count > 3`, stop and ask the user: "I've revised this 3 times and the reviewer still flags it. Here's what's happening — can you help decide?"
3. If fixing this reviewer's finding changes something an earlier reviewer checked, **re-run the earlier reviewer on the affected scope** (not necessarily on everything).

## Cross-reviewer interaction

Some findings cross reviewer boundaries. Examples:

- **Forensic says**: "The TOD window is 23:00–01:00 but the culprit's alibi claims they were elsewhere 22:00–01:30. The alibi is implausibly precise given the TOD uncertainty."
  - Affects Consistency (alibi vs. timeline), Picky Reader (fair-play of the detection), and Game Designer (whether the player can find the seam).

When this happens, fix once and re-run the affected reviewers.

## Reviewer escalation path

If you, while playing a reviewer, find something that seems to invalidate the whole case premise (e.g., "the core trick is fundamentally impossible"), don't try to auto-fix. Stop, escalate to the user:

```
[CRITICAL] Reviewer <N>: <reviewer_name>

Found a premise-level issue:
<description>

This can't be fixed by minor adjustments to the current artifacts — it requires
either:
(a) rolling back to phase <K> and redesigning <part>
(b) accepting the flaw as a known override in workspace/overrides.json
(c) reconsidering the case premise

Which would you like?
```

Wait for user decision. Don't proceed until resolved.

## Running reviewers in parallel vs. sequential

Default: **sequential**. Each reviewer sees the case as fixed by the previous ones.

If the user is in a hurry, you can run reviewers 3-6 (Picky Reader, Dramatist, Game Designer, Red Team) in parallel batches, since they don't typically edit the same fields. But 0-2 (Consistency, Forensic, Criminal Psychology) should always be sequential — they find foundational issues.

## Output template for the user

After each reviewer:

```
✅ Reviewer <N>/7 complete: <reviewer name>

Checklist items checked: <n>
- pass: <n>
- minor: <n>
- major: <n>
- blocker: 0

Key findings:
1. [major] <issue> → <fix applied>
2. [minor] <issue> → <logged>
3. [minor] ...

Full report: workspace/review_reports/<N>_<name>.json

<continue to next reviewer, or pause if user requested step-through>
```

After all 7 complete:

```
✅ Phase 6 complete — truth.json locked.

Reviewer summary:
- Reviewer 0 (Consistency): pass, <n> minor
- Reviewer 1 (Forensic): pass, <n> minor
- Reviewer 2 (Criminal Psych): pass, <n> minor  
- Reviewer 3 (Picky Reader): pass, <n> minor
- Reviewer 4 (Dramatist): pass, <n> minor
- Reviewer 5 (Game Designer): pass, <n> minor
- Reviewer 6 (Red Team): pass, <n> minor

Total revisions applied: <n>
Key changes from original draft: <list>

locked_at: <timestamp>
```
