# Benchmarks

What a job costs the goblin, and how each change moved that number. Every number here comes from a real headless run on `claude-sonnet-5-5` at medium effort, against a 50-line Python todo CLI (`bench/fixture/`). Rerun any of it with `bench/run.sh` (see [bench/README.md](bench/README.md)).

## What a job costs

Mean of 3 runs unless noted. Cost is the CLI's `total_cost_usd`.

| Job | Bench task | Cost | Time | Measured | Raw report |
| --- | --- | --- | --- | --- | --- |
| Fix a bug (ids reused after `rm`) | `bug` | $0.180 | 19s | 2026-12-10 | [verify-past-one-line](bench/reports/2026-12-10-verify-past-one-line.md) |
| Small feature with date edge cases | `logic` | $0.111 | 25s | 2026-12-13, isolated | [logic-isolated-reply-rule](bench/reports/2026-12-13-logic-isolated-reply-rule.md) |
| Feature with open behaviour (recurring tasks) | `recur` | $0.242 | 41s | 2026-12-10 | [verify-past-one-line](bench/reports/2026-12-10-verify-past-one-line.md) |
| Vague ask ("make the task list better") | `vague` | $0.224 | 37s | 2026-12-08, 4 runs | [spec-vague](bench/reports/2026-12-08-spec-vague.md) |
| Explain code ("how does add reach disk") | `how` | $0.231 | n/a | 2026-11-25, 1 run | none (pre-bench) |

- Runs before 2026-12-13 also loaded the user's other plugins and 18 MCP servers. That fixed context cost about $0.07-0.08 per run. Isolated runs (`--setting-sources project,local --strict-mcp-config`) cost about $0.10 for the same `logic` task that cost $0.18-0.20 before. Compare rows only within the same setup.
- Single runs vary by 20-40% in cost and turns. Read differences under about 15% as noise.
- The fixture is tiny. Bigger code means bigger numbers.

## goblin-stack vs pstack

Tested 2026-11-25. 3 tasks (bug fix, feature, "how does it work"), one run each per plugin, both on `claude-sonnet-5-5` at medium effort. Costs are measured token counts multiplied by list prices, with cache writes assumed at 1.25 times input.

| | goblin-stack | pstack |
| --- | --- | --- |
| Skill text loaded per feature task | ~16KB | ~58KB |
| Cost, 3 tasks on Sonnet 5.5 | **$0.66** | $0.86 |
| Speed | ~25% faster | baseline |
| Quality checks passed | 12 of 12 | 12 of 12 |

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

- These runs predate the caveman and code-quality skills.
- Most of each run's cost is the cache write for about 70-80K tokens of fixed system and tool context. Skill text is a small share of that.
- The goblin feature run likely hit an already warm cache. With the earlier feature run instead, the saving is 17%.
- The baseline favors pstack. Its default models (opus at xhigh) and its required helper agents did not run on these small tasks.

### Why it costs less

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

pstack loads about 26KB before any work: the 20KB `poteto-mode` skill plus a Cursor-to-Claude adapter. Each cited principle requires reading its own file. Features must go to a delegate or a multi-model arena, `how` spawns up to five agents, and default models run at xhigh effort. goblin-stack changes these points.

- The main skill is under 6KB and uses Claude Code tool names, so there is no adapter.
- All 22 principles sit in one reference file, read only when the one-line index is not enough.
- Work runs inline. Automatic fan-out stops at two agents, used for bulk reads or isolated edits.
- Model choice starts at haiku or sonnet with low or medium effort, and moves up one step only with a stated reason.
- Playbook steps go into the task list in short form. There is no verbatim copy or throughput checkpoint. The decisions log is kept only for step-away runs.

Dropped skills: arena, swarm, architect (now one line about sketching types first), reflect, why, orchestrate, autopilot-full, autopilot-stack, autonomous run, overnight, hillclimb, runtime and trace forensics, statechart, the four verification-skill generators (replaced by `verify`), ketchup, ketchup-video, recall, teach, sharpen, bro, automate-me, make-bot-ui, show-me-your-work, poteto-help, benchmark-checklist (now one principle line), and the bundled scripts (watch-pr, orch, check-plan).

To bring one back, copy it from pstack and remove its mandatory fan-out.

## `spec` and asks-closed `verify`

Tested 2026-12-08. Before vs after the `spec`, asks-closed `verify` and trust changes.

| Task | Runs | Before | After | `spec` fired |
| --- | --- | --- | --- | --- |
| Bug fix, feature, how it works (clear requests) | 1 each | $0.753 total | $0.722 total | 0 of 3 |
| Recurring tasks (flags given, behaviour open) | 3 | $0.215 mean | $0.199 mean | 0 of 3 |
| "Make the task list better" (vague) | 4 | $0.201 mean | $0.224 mean | 4 of 4 |

- `spec` fires on vague requests and stays quiet on clear ones. It adds about 11% in cost and a third in time when it fires, and nothing measurable when it does not.
- No quality gain is established. Both versions passed the same outcome checks on the vague task (5.8 of 6 over 4 runs each).
- Raw: [spec-vague](bench/reports/2026-12-08-spec-vague.md), [spec-vague-early](bench/reports/2026-12-08-spec-vague-early.md).

## Props and the `verify` load

Tested 2026-12-10. Before vs after the `verify` props step, and three ways of loading `verify`.

| Variant | Bug fix | Recurring tasks | Checks | Raw |
| --- | --- | --- | --- | --- |
| Props step only | $0.177 vs $0.173 | $0.240 vs $0.230 | 24/24 on both refs | [props-only](bench/reports/2026-12-09-props-only.md) |
| Always load `verify` | +12% | +13% | 24/24 on both refs | [always-load-verify](bench/reports/2026-12-10-always-load-verify.md) |
| Load `verify` only past a one-line fix (shipped) | $0.180 vs $0.180 | $0.242 vs $0.235 | 24/24 on both refs | [verify-past-one-line](bench/reports/2026-12-10-verify-past-one-line.md) |

- Loading `verify` only past a one-line fix keeps cost level. Loading it on every task costs 12-13% more.
- No quality gain is established. Every variant passed every check on both refs.
- An earlier run from the same evening is kept as [props-first-run](bench/reports/2026-12-09-props-first-run.md). What its `HEAD` held was not recorded.

## Does props catch a real logic bug?

Tested 2026-12-13 with the `logic` task: due dates plus `ls --due-in N`, checked against 20 hidden edge cases (year rollover, leap day, one-digit months, inclusive end). The checker itself was tested on hand-written code: a correct reference passes 8/8, a string-compare version 2/8, an exclusive-end version 3/8.

| Run | `4d46c38` (before props) | props | Checks | Props line | Raw |
| --- | --- | --- | --- | --- | --- |
| Not isolated, rule: load past a one-line fix | $0.177 | $0.200 | 24/24 both | none 6 of 6 | [logic-before-vs-props](bench/reports/2026-12-13-logic-before-vs-props.md) |
| Isolated, rule: required playbook step | $0.103 | $0.110 | 24/24 both | none 6 of 6 | [logic-isolated-playbook-rule](bench/reports/2026-12-13-logic-isolated-playbook-rule.md) |
| Isolated, rule: reply must end with the verify block | $0.114 | $0.111 | 24/24 both | none 6 of 6 | [logic-isolated-reply-rule](bench/reports/2026-12-13-logic-isolated-reply-rule.md) |

- Not answered. `verify` loaded in 0 of 15 runs across three wordings of the rule, so props never ran. Sonnet finishes this task in 3-5 tool calls, writes its own example tests and passes all 20 hidden cases without props.
- On small features, props is effectively off. A Stop hook could enforce it. None was added.
- Two warm-up runs are kept: [logic-same-skills](bench/reports/2026-12-13-logic-same-skills.md) (both refs had the same skill text, so it is all noise) and [logic-baseline-only](bench/reports/2026-12-13-logic-baseline-only.md).
