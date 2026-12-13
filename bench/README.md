# bench

Rerunnable cost and quality check for goblin-stack changes.

```bash
bench/run.sh                    # compares origin/main vs HEAD
bench/run.sh v0.5.0 HEAD        # any refs; each ref's plugin is checked out in a temp worktree
RUNS=3 bench/run.sh               # repeat each task 3 times; the report adds averages
MODEL=claude-haiku-5-5 EFFORT=low TASKS="bug how" bench/run.sh
```

Each run loads only the ref's plugin: `--setting-sources project,local --strict-mcp-config` drops your user plugins, synced claude.ai plugins, MCP servers and user rule files. Results from before 2026-12-13 had those loaded.

Needs `claude` CLI logged in, `python3`, `git`. About 6 runs, roughly $1-2 and 10-15 minutes on Sonnet 5.5.

**What runs.** A tiny Python todo CLI (`fixture/`) and five default tasks per ref: `bug` (id reused after `rm`), `feat` (due dates plus `ls --overdue`, large enough to trigger `spec`), `how` (explain the add-to-disk path), `vague` ("make the task list better": no right answer, so checks look at scope, tests and whether the answer states its choices; the one task where `spec` should fire), `recur` (flag names fixed, behaviour left open; checks month-end clamping, id uniqueness, rejection without a due date). A sixth task, `logic`, runs only when named (`TASKS="logic"`): due dates plus `ls --due-in N`, with one-digit months and days allowed. A natural implementation has edge-case bugs that example tests miss (string date compare, exclusive end, year rollover). The check runs 20 hidden `(today, N)` cases against the CLI, with `TASKS_TODAY` setting today. A correct reference passes 8/8 checks; a string-compare version passes 2/8 and an exclusive-end version 3/8. Each run is headless in a fresh copy of the fixture.

**What is checked** (`report.py`, no model involved): tests pass, the bug repro or feature behaviour works, a regression test was added, the answer names the right files. It also shows whether `.goblin/spec.md` was written, and a `props` column (`sampled`, `skipped` or `none`) read from the final answer's `props:` line.

Results land in `bench/results/<timestamp>/` (gitignored) with `report.md`. Reports worth keeping get copied to `bench/reports/<date>-<label>.md` with a line on what each ref held, and summarized in [BENCHMARKS.md](../BENCHMARKS.md). Single runs swing 20-40% in cost and turns, so use `RUNS=3` or more to compare. Each run's final answer is saved as `answer.md`. One run per task is noisy: rerun before trusting a small difference, and check that the `base` row is not simply on a warm cache.
