# goblin-stack

<p align="center"><img src="assets/goblin-stack.webp" alt="goblin-stack: a goblin munching a potato" width="360"></p>

Small goblin. Cheap goblin. Goblin get job done.

goblin-stack is a skill pack for Claude Code. It takes a job from "plan is fuzzy" to "change is reviewed and proven", and it spends as few tokens as it can on the way. It works inline, sends out helpers only when it must, starts on the cheapest model, and talks to you in caveman.

A bug fix on the bench costs about $0.18. A small feature costs $0.11 to $0.24. Receipts in [BENCHMARKS.md](BENCHMARKS.md).

## Who it's for

People on a budgeted plan, such as Claude Pro, who hit usage limits and want every token to count. If you pay per token with no cap, heavier process may be worth it to you. Goblin no judge.

## Install

```bash
claude plugin marketplace add thegoblinforge/goblin-stack
claude plugin install goblin-stack@goblin-stack
```

From a local clone, pass the folder path to `marketplace add` instead. Run `/goblin-stack:setup-goblin` once to pick models.

## Feed the goblin

Type `/goblin-stack:goblin` and say what you want. It picks a playbook (feature, bug fix, refactoring, investigation, PR) and does the steps itself.

1. **Plan fuzzy?** `/goblin-stack:poke` asks a few pick-one questions, then offers to build with `goblin`, build with `scheme` + `goblin` for big work, or hand you a ticket.
2. **Ask vague, or touches 3+ files?** `spec` wakes up on its own and writes a short page of asks, each with a check that can run.
3. **Build.** `goblin` writes the code. `verify` proves it with one run that must work and one that must fail. `review` scrapes the slop off the diff.
4. **Only when you ask:** `tinker` for refactor ideas, `interrogate` for a hostile review, `how` to explain code, `scheme` for big cross-cutting work.

Say "talk normal" and the goblin stops grunting.

## What's in the sack

| Skill | What it does |
| --- | --- |
| `goblin` | The main skill. Principles index, autonomy and trust rules, reply rules, and five playbooks. |
| `caveman` | Short, blunt replies. Always on in `goblin`. |
| `spec` | Fires on vague or 3+ file asks. Goal, rules, riskiest unknown, and asks that each name a runnable check. |
| `verify` | One positive and one negative run on the real thing. A new check must fail once on a planted bug. Pure logic gets one seeded random-input test, reported as `sampled`. |
| `review` | Pre-commit pass that strips slop code and comments that don't earn their place. |
| `unslop` | Removes AI writing tells from docs, commits and PR bodies. |
| `scheme` | Plans big or step-away work. Riskiest slice first, and a decisions log you can audit later. |
| `poke` | Stress-tests a plan in as few questions as possible. |
| `tinker` | Finds the top 3 refactors, then pokes the one you pick. On request only. |
| `interrogate` | Hostile review by at most two reviewers. On request only. |
| `how` | Explains how code works. One explorer at most. |
| `code-quality` | Layers (route, service, repository), one owner per rule, safe refactor steps, smell table. |
| `typescript` | Ten type-safety rules on one page. Loads for `.ts` and `.tsx`. |
| `setup-goblin` | Writes your model picks to `~/.claude/rules/goblin-models.md`. Cheapest first. |

The `goblin-agent` subagent takes scoped edits. It has its own short rules, so it never reads the main skill.

## Goblin rules

- **Inline first.** Every helper reloads context, so the goblin does small work itself. At most two helpers per task unless you ask.
- **Cheap model first.** Haiku or Sonnet at low or medium effort. Moves up one step only with a reason it tells you.
- **Prove it.** "Compiles" is not done. A real run is.
- **Small diffs.** Delete before adding. Smallest change that does the job.
- **No goblin lies.** Every claim says if it was measured, inferred or guessed.

## How it measures itself

`bench/run.sh` runs each task headless against a tiny Python CLI, on two versions of the plugin, and checks the results with plain scripts, no model involved. [BENCHMARKS.md](BENCHMARKS.md) has every result, including the ones that showed nothing. Raw reports live in [bench/reports/](bench/reports/). How to rerun is in [bench/README.md](bench/README.md).

## Credits

goblin-stack started as a fork of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan and picks up good ideas from other skill packs too. Who made what: [CREDITS.md](CREDITS.md). MIT licensed, see [LICENSE](LICENSE).
