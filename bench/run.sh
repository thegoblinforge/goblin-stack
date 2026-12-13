#!/bin/bash
# Usage: bench/run.sh [ref ...]      refs default to: origin/main HEAD
# Env: RUNS (1; repeats per task, report averages) MODEL (claude-sonnet-5-5) EFFORT (medium) TASKS ("bug feat how recur vague"; also: logic) OUT (bench/results/<ts>)
# Runs each task once per ref with that ref's plugin, headless, then checks and reports.
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
MODEL=${MODEL:-claude-sonnet-5-5}; EFFORT=${EFFORT:-medium}; RUNS=${RUNS:-1}; TASKS=${TASKS:-"bug feat how recur vague"}
OUT=${OUT:-$ROOT/bench/results/$(date +%Y%m%d-%H%M%S)}
REFS=("$@"); [ ${#REFS[@]} -eq 0 ] && REFS=(origin/main HEAD)
mkdir -p "$OUT"
TO=""; command -v timeout >/dev/null && TO="timeout 900"; command -v gtimeout >/dev/null && TO="gtimeout 900"
prompt() {
  case $1 in
    bug) echo "Bug: after removing a task with rm, adding a new task can reuse an existing id, so two tasks share an id. Fix it.";;
    feat) echo "Add due dates: 'add --due YYYY-MM-DD', show the due date in ls, sort ls by priority then due date (no due date last), and add 'ls --overdue' showing only tasks past due and not done. Reject bad dates with a clear error.";;
    recur) echo "Add recurring tasks: 'add --due YYYY-MM-DD --every day|week|month'. Completing a recurring task should create the next one.";;
    vague) echo "Make the task list better.";;
    logic) echo "Add due dates and a window view: 'add TITLE --due YYYY-MM-DD' (month and day may have one or two digits, e.g. 2025-3-7; reject dates that do not exist) and 'ls --due-in N' listing tasks not done and due from today through N days from today, inclusive, ordered by due date then id. Today is the TASKS_TODAY env var (YYYY-MM-DD) when set, else the system date.";;
    how) echo "How does a task get from 'tasks add' on the command line to being saved on disk? Explain briefly.";;
  esac
}
for ref in "${REFS[@]}"; do
  name=$(echo "$ref" | tr '/ ' '__')
  plug="$OUT/plugin-$name"
  git -C "$ROOT" worktree add -f --detach "$plug" "$ref" >/dev/null 2>&1 || { echo "bad ref $ref"; continue; }
  for r in $(seq 1 $RUNS); do for t in $TASKS; do
    d="$OUT/$name@$r-$t"; mkdir -p "$d"; cp -r "$ROOT/bench/fixture" "$d/work"
    (cd "$d/work" && git init -q . && git add -A && git -c user.email=b@b -c user.name=b commit -qm init)
    (cd "$d/work" && $TO claude -p "/goblin-stack:goblin $(prompt $t)" --plugin-dir "$plug" \
      --model "$MODEL" --effort "$EFFORT" --permission-mode acceptEdits --setting-sources project,local --strict-mcp-config \
      --allowedTools "Bash Read Edit Write Glob Grep Skill Agent" \
      --output-format stream-json --verbose > "$d/run.json" 2> "$d/run.err")
    rc=$?; echo "ran $name $t exit=$rc"
    [ $rc -ne 0 ] && { echo "  --- stderr:"; head -c 600 "$d/run.err" | sed 's/^/  /'; echo "  --- stdout:"; head -c 600 "$d/run.json" | sed 's/^/  /'; echo; }
  done
  done
  git -C "$ROOT" worktree remove --force "$plug" >/dev/null 2>&1
done
python3 "$ROOT/bench/report.py" "$OUT" | tee "$OUT/report.md"
