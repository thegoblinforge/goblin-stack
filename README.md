# goblin-stack

<p align="center"><img src="assets/goblin-stack.webp" alt="goblin-stack: a goblin munching a potato" width="360"></p>

A token-light fork of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT). Goblins are small, cheap, and get the job done. Its replies come in caveman talk.

goblin-stack started as a skill pack inspired by pstack. It is not that anymore: it is growing into a lightweight development workflow skill pack of its own, from stress-testing a plan to a reviewed, verified change.

goblin-stack keeps pstack's engineering principles and its writing rules. It cuts most of the process that spends tokens without changing the result.

## How it compares

| | goblin-stack | pstack |
| --- | --- | --- |
| Skill text loaded per feature task | ~16KB | ~58KB |
| Cost, 3 tasks on Sonnet 5.5 | **$0.66** | $0.86 |
| Speed | ~25% faster | baseline |
| Quality checks passed | 12 of 12 | 12 of 12 |

This is one small test: one run per task on a small Python CLI fixture, so treat the numbers as a rough guide, not a verdict. Details are in [Measured cost](#measured-cost).

## Who it's for

goblin-stack is for people on a budgeted subscription, such as Claude Pro, who hit usage limits and want every token to count. If you have a large plan or pay per token without a cap, pstack's heavier process may be worth its cost to you.

## Install

```bash
claude plugin marketplace add thegoblinforge/goblin-stack
claude plugin install goblin-stack@goblin-stack
```

From a local clone, pass the folder path to `marketplace add` instead.

Then in a session, type `/goblin-stack:goblin`. Run `/goblin-stack:setup-goblin` once to pick models.

## How to use

Type `/goblin-stack:goblin` and describe the work. It picks a playbook (feature, bug fix, refactoring, investigation, PR) and runs the steps inline.

A typical flow:

1. **Plan is fuzzy?** `/goblin-stack:poke` asks a few option-pick questions. It ends by asking you to **implement with goblin**, **implement with scheme + goblin** (for large work), or **create a ticket** (gives you a ready-to-paste ticket and stops). Either implement pick starts the build in the same session.
2. **Request is ambiguous or touches 3+ files?** `spec` runs on its own and writes a short page of asks, each with a runnable check.
3. **Build.** `goblin` implements, then `verify` proves it with one positive and one negative run, and `review` cleans the diff.
4. **Optional, on request:** `/goblin-stack:tinker` for refactor ideas, `/goblin-stack:interrogate` for adversarial review, `/goblin-stack:how` to explain code, `/goblin-stack:scheme` for large cross-cutting work.

Say "talk normal" to turn off caveman replies.

## What it contains

| Skill | Use |
| --- | --- |
| `goblin` | The main skill and working style. Principles index, autonomy rules, reply rules, and a router to five playbooks (feature, bug fix, refactoring, investigation, PR). |
| `caveman` | Short, blunt replies in small words. Always on in `goblin`; say "talk normal" to turn it off. Vendored from [caveman](https://github.com/akramsystems/caveman) by Ali Akram (MIT). |
| `unslop` | Removes AI writing patterns. Ported from pstack with its rule numbers. |
| `review` | Pre-commit pass over the diff for slop code and useless comments. Runs inline. |
| `spec` | Runs automatically when a request is ambiguous or spans 3+ files. A short page: goal, rules, riskiest unknown, asks that each name a runnable check, one must-not-break line. Goblinized prompt step from [100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) (MIT). |
| `verify` | Minimal proof that a change works: one positive and one negative scenario, run on the real artifact. A new check must fail once on a planted defect. Pure logic gets one seeded random-input rule test, reported as `sampled`. With a spec, every ask is closed with evidence or reported open. |
| `how` | Explains how code works. Inline by default, at most one explorer for wide scopes. |
| `scheme` | Designs a bespoke plan for large or cross-cutting work. Riskiest slice first (pivot at most twice), and a one-row-per-decision table log for step-away runs. Decisions log idea from [100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) (MIT). |
| `poke` | Stress-tests a plan in as few questions as possible, each a pick from options. Ends by asking you to implement with `goblin`, implement with `scheme` + `goblin`, or create a ticket. Goblinized grill-me from [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT). |
| `tinker` | Finds the top 3 refactors using `code-quality` plus module depth (deletion test, interface as test surface), then runs `poke` on the one you pick. Only runs when you ask. Goblinized from Matt Pocock's `improve-codebase-architecture` (MIT). |
| `interrogate` | Adversarial review by at most two reviewers. Only runs when you ask. |
| `setup-goblin` | Writes `~/.claude/rules/goblin-models.md`. Cheapest model first, low or medium effort. |
| `code-quality` | Layered architecture (route, service, repository), one owner per rule, safe refactor steps, and a code-smell table. Used by `goblin` when writing code and by `review`. |
| `typescript` | Ten TypeScript rules on one page: unions, branded types, no `as`, parsing at boundaries. Loads for `.ts` and `.tsx` files. |

The `goblin-agent` subagent handles scoped edits. Its rules live in its own file, so it never reads the main skill.

## Workflow compared

A feature request, start to finish. Orange boxes start a subagent, and each subagent loads its own context again.

```mermaid
flowchart TB
    subgraph P["pstack: /poteto-mode"]
        direction TB
        P1["Read Claude Code adapter (5.7KB)<br/>+ poteto-mode skill (20.5KB)"] --> P2["Read each cited principle file<br/>(22 separate skills)"]
        P2 --> P3["how: 2-4 explorers + 1 explainer"]
        P3 --> P4["architect: parallel design runners<br/>(code crossing a function boundary)"]
        P4 --> P5["Delegate code to poteto-agent<br/>or arena runners + cross-judge"]
        P5 --> P6["Verify on matching surface"]
        P6 --> P7["deslop, then no-comments<br/>(comment-sicko agent)"]
        P7 --> P8["interrogate: one reviewer per model<br/>(if design is contested)"]
        P8 --> P9["Open PR"]
    end

    subgraph M["goblin-stack: /goblin"]
        direction TB
        M1["Read goblin skill (5.9KB)<br/>+ one playbook (under 1KB)"] --> M2["Read code inline<br/>(1 explorer only if scope is wide)"]
        M2 --> M3["Name the data shape<br/>(principles index is inline)"]
        M3 --> M4["Implement inline<br/>(1 goblin-agent only for big mechanical edits)"]
        M4 --> M5["verify: one positive + one negative run,<br/>saved as tests"]
        M5 --> M6["review: inline cleanup of code and comments"]
        M6 --> M7["Open PR<br/>(interrogate only if you ask)"]
    end

    classDef spawn fill:#f4a259,stroke:#b5651d,color:#000
    classDef opt fill:#fde2c4,stroke:#b5651d,color:#000,stroke-dasharray: 4 3
    class P3,P4,P5,P7,P8 spawn
    class M2,M4 opt
```

Dashed orange boxes start a subagent only in the case named in the box. In pstack, a typical feature loads about 58KB of skill text before any subagent re-reads it. In goblin-stack, it loads about 16KB.

## What was cut, and why

pstack loads about 26KB before any work: the 20KB `poteto-mode` skill plus a Cursor-to-Claude adapter. Each cited principle requires reading its own file. Features must go to a delegate or a multi-model arena, `how` spawns up to five agents, and default models run at xhigh effort. goblin-stack changes these points.

- The main skill is under 6KB and uses Claude Code tool names, so there is no adapter.
- All 22 principles sit in one reference file, read only when the one-line index is not enough.
- Work runs inline. Automatic fan-out stops at two agents, used for bulk reads or isolated edits.
- Model choice starts at haiku or sonnet with low or medium effort, and moves up one step only with a stated reason.
- Playbook steps go into the task list in short form. There is no verbatim copy, throughput checkpoint, or decision-log file.

Dropped skills: arena, swarm, architect (now one line about sketching types first), reflect, why, orchestrate, autopilot-full, autopilot-stack, autonomous run, overnight, hillclimb, runtime and trace forensics, statechart, the four verification-skill generators (replaced by `verify`), ketchup, ketchup-video, recall, teach, sharpen, bro, automate-me, make-bot-ui, show-me-your-work, poteto-help, benchmark-checklist (now one principle line), and the bundled scripts (watch-pr, orch, check-plan).

To bring one back, copy it from pstack and remove its mandatory fan-out.

## Measured cost

Tested 2026-11-25 on a small Python CLI fixture. There were 3 tasks (bug fix, feature, "how does it work"), one run each per plugin. Every run used `claude-sonnet-5-5` at medium effort. Costs are measured token counts multiplied by list prices. The cache-write price is assumed at 1.25 times input.

| Model | Input $/M | Cache write $/M | Cache read $/M | Output $/M |
| --- | --- | --- | --- | --- |
| Haiku 5.5 | 0.10 | 0.125 | 0.01 | 0.50 |
| Sonnet 5.5 | 2.00 | 2.50 | 0.10 | 10.00 |
| Opus 5.5 | 4.00 | 5.00 | 0.20 | 20.00 |

| Task | goblin-stack | pstack |
| --- | --- | --- |
| Bug fix | $0.238 | $0.253 |
| Feature | $0.191 | $0.301 |
| How it works | $0.231 | $0.307 |
| **Total on Sonnet 5.5** | **$0.66** | **$0.86** |
| Same tokens priced on Haiku 5.5 | $0.039 | $0.050 |
| Same tokens priced on Opus 5.5 | $1.32 | $1.72 |

These runs predate the caveman and code-quality skills. Both plugins passed all 12 checks. goblin-stack cost 23% less and ran about 25% faster.

- Most of each run's cost is the cache write for about 70-80K tokens of fixed system and tool context. Skill text is a small share of that.
- The goblin feature run likely hit an already warm cache. With the earlier feature run instead, the saving is 17%.
- The baseline favors pstack. Its default models (opus at xhigh) and its required helper agents did not run on these small tasks.

### Cost of `spec` and the new `verify` steps

Tested 2026-12-08 with `bench/run.sh` (rerunnable, see `bench/README.md`) on `claude-sonnet-5-5`, medium effort. It compares goblin-stack before and after the `spec`, asks-closed `verify` and trust changes. Costs are the CLI's `total_cost_usd`.

| Task | Runs | Before | After | `spec` fired |
| --- | --- | --- | --- | --- |
| Bug fix, feature, how it works (clear requests) | 1 each | $0.753 total | $0.722 total | 0 of 3 |
| Recurring tasks (flags given, behaviour open) | 3 | $0.215 mean | $0.199 mean | 0 of 3 |
| "Make the task list better" (vague) | 4 | $0.201 mean | $0.224 mean | 4 of 4 |

- `spec` fires on vague requests and stays quiet on clear ones. It adds about 11% in cost and a third in time when it fires, and nothing measurable when it does not. That is still well below the gap to pstack in the table above, which was measured separately.
- No quality gain is established. Every outcome check passed equally on clear tasks. On the vague task the answer-wording check turned out too narrow, so that comparison is unreliable. Over 4 vague runs each, both versions passed the same outcome checks (5.8 of 6), including keeping `ls` output script-safe. Read side by side, the answers were about equally good.
- Single runs vary by 20-40% in cost and turns. One before-run took 157s against about 30s for the rest. Read differences under about 15% as noise.
- The fixture is a 50-line Python CLI. Larger or more ambiguous work may show a bigger effect in either direction.

### Cost of props and the verify load

Tested 2026-12-10 with `bench/run.sh` on `claude-sonnet-5-5`, medium effort. It compares goblin-stack before and after the `verify` props step, and three ways of loading `verify`. Costs are the CLI's `total_cost_usd`, before vs after.

| Variant | Bug fix | Recurring tasks | Checks |
| --- | --- | --- | --- |
| Props step only | $0.177 vs $0.173 | $0.240 vs $0.230 | 24/24 on both refs |
| Always load `verify` | +12% | +13% | 24/24 on both refs |
| Load `verify` only past a one-line fix (shipped) | $0.180 vs $0.180 | $0.242 vs $0.235 | 24/24 on both refs |
| `logic` task (due-date window, hidden edge cases), 3 runs each, `4d46c38` vs props, isolated | $0.114 vs $0.111 mean | - | 24/24 on both refs |

- Loading `verify` only past a one-line fix keeps cost level. Loading it on every task costs 12-13% more.
- No quality gain is established yet. Every variant passed every check on both refs.
- Props did not run on the `logic` task (2026-12-13, bench isolated from user plugins). `verify` loaded in 0 of 15 runs across three wordings of the rule: load past a one-line fix, a required step in the feature playbook, and a required report block in the reply. Sonnet finishes this task in 3-5 tool calls, checks the edge cases with its own example tests, and passes all 20 hidden cases without props. On small features, props is effectively off. A Stop hook could enforce it but was not added.
- Single runs vary by 20-40% in cost and turns.
