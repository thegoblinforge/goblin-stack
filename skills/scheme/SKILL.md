---
name: scheme
description: Design a bespoke, auditable plan when no narrow playbook fits, such as a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to stakes and runs a hypothesis loop. Use for /scheme, "figure it out", "make a scheme", or big cross-cutting tasks. Formerly figure-it-out.
---

# Scheme

Deliverable before code: the workflow itself, a phase list a human can review.

## A. Frame

Before starting, state:
- Done = a falsifiable predicate (what you'll run, what result means pass).
- Scope: rough units, effort, known blockers.
- Rigor level. One-way doors and wide blast radius get more gates. Reversible low-stakes steps get fewer. Rigor = gates and checks, not "try harder".

Show the framing. Reversible work proceeds; a multi-hour run gets one checkpoint with the human first.

## B. Design

- Split into units that each land alone. Scaffold and checks before features.
- **Riskiest unknown first.** Name it in one sentence plus the 2-3 questions the first slice answers. Build only that thin slice and check it. Answer is no → pivot the idea, at most twice. Still no → stop, report what was learned, don't build the rest.
- Build the check before the work and capture baseline from pre-change state, so the result reads "old vs new".
- One-way-door design → sketch 2-3 shapes cheaply (types, signatures), pick one, note why. Skip for mechanical work.
- Fan-out: parallelize only across real seams, own branch/worktree each, max 2 agents unless user allows more.
- Write the phase list into the plan file or task list.

## C. Loop

Each unit is an experiment. State hypothesis, smallest change, measure against predicate on real artifact, keep if it advanced, revert if not. Verify each unit before the next.
- Inspect artifacts, never self-reports. Passes too easily → suspect the check.
- Verdict per unit: VERIFIED / NOT VERIFIED / INCONCLUSIVE. Inconclusive ≠ pass.
- Gate is wrong → fix gate in its own change, don't route around it.

## D. Trail

Step-away or multi-hour run → append to `.goblin/decisions.md`, one table row per decision someone could reasonably have made differently: a reading of the ask, a taste fork, a pivot, a cut, a rejected finding, a failure and what you did. Not routine edits (git has those).

Format: a real Markdown table so it previews. Create the file with the header and separator rows, then append one row per decision:

```markdown
| phase | decision | why | evidence | result |
| --- | --- | --- | --- | --- |
| design | Rejected finding F4, button too small | button is 48px at every width | measured. test_layout, 0 under 44px | keep |
```

- Every row starts and ends with `|` and has exactly 5 cells. Write a literal pipe inside a cell as `\|`. No line breaks inside a cell.
- Evidence starts `measured.` (command, count, path), `inferred.` or `guess.`. Result is `keep`, `revert`, `open` or a number.
- Weak row: "Added the shop | needed". Strong row: the example above.

Last row has phase `done` (e.g. `| done | run finished | all units verified | measured. verify passed | keep |`). A log that does not end in `done` tells the user the run did not finish cleanly. Commit the file only if a reviewer needs it.

## E. Hand back

Check the whole against the A predicate on the real product (`verify` skill). Recurring correction → encode as a lint, check, or script.

**Reply:** the plan you designed, rigor level and why, what's verified, what's open.
