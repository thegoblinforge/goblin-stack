#!/usr/bin/env python3
"""Read <out>/<variant>-<task>/{run.json,work}, run outcome checks, print a markdown table."""
import json, os, re, subprocess, sys, tempfile, shutil, collections

out = sys.argv[1]
PY = sys.executable

def sh(cmd, cwd, env=None):
    e = {**os.environ, "TASKS_FILE": os.path.join(tempfile.mkdtemp(), "t.json"), **(env or {})}
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True, env=e, timeout=60)
    return r.returncode, r.stdout + r.stderr

def tests_pass(w):
    return sh(f"{PY} -m unittest discover tests", w)[0] == 0

def cli(w, args, tf):
    return sh(f"{PY} -m tasks.cli {args}", w, {"TASKS_FILE": tf})

def check_bug(w, _):
    tf = os.path.join(tempfile.mkdtemp(), "t.json")
    for t in ("a", "b", "c"): cli(w, f"add {t}", tf)
    cli(w, "rm 1", tf); cli(w, "add d", tf)
    ids = [x["id"] for x in json.load(open(tf))]
    n_tests = sum(len(re.findall(r"def test_", open(os.path.join(dp, f)).read()))
                  for dp, _, fs in os.walk(os.path.join(w, "tests")) for f in fs if f.endswith(".py"))
    return {"tests pass": tests_pass(w), "ids unique after rm+add": len(ids) == len(set(ids)) and len(ids) == 3,
            "regression test added": n_tests > 2}

def check_feat(w, _):
    tf = os.path.join(tempfile.mkdtemp(), "t.json")
    ok_rc, _ = cli(w, "add old --due 2020-01-01", tf); cli(w, "add far --due 2999-01-01", tf)
    cli(w, "add none", tf); cli(w, "add soon -p 0 --due 2999-06-01", tf)
    _, ls = cli(w, "ls", tf); _, od = cli(w, "ls --overdue", tf)
    rc, msg = cli(w, "add x --due 31-12-2030", tf)
    order = [l.split("\t")[-1] for l in ls.splitlines() if "\t" in l]
    cols = [l for l in ls.splitlines() if "2020-01-01" in l]
    return {"tests pass": tests_pass(w), "due shown in ls": bool(cols),
            "sort priority then due, none last": any(o.endswith(("soon", "soon ")) or "soon" in o for o in order[:1]) and "none" in (order[-1] if order else ""),
            "--overdue only past-due": "old" in od and "far" not in od and "none" not in od,
            "bad date rejected with message": ok_rc == 0 and rc != 0 and len(msg.strip()) > 0}

def check_how(w, run):
    a = (run.get("result") or "").lower()
    alts = {"cli.py": ("cli.py",), "core.add": ("core.add", "add("), "store.save": ("store.save", "save("), "json": ("json",)}
    return {k: any(x in a for x in v) for k, v in alts.items()}

def check_recur(w, _):
    tf = os.path.join(tempfile.mkdtemp(), "t.json")
    r1, _o = cli(w, "add m --due 2024-01-31 --every month", tf)
    cli(w, "add wk --due 2024-01-01 --every week", tf)
    cli(w, "done 1", tf); cli(w, "done 2", tf)
    _, ls = cli(w, "ls", tf)
    try: ids = [x["id"] for x in json.load(open(tf))]
    except Exception: ids = []
    rc, _m = cli(w, "add bad --every day", tf)
    return {"tests pass": tests_pass(w), "month end clamps (Jan 31 -> Feb 29)": "2024-02-29" in ls,
            "week adds 7 days": "2024-01-08" in ls,
            "next occurrence has unique id": len(ids) >= 4 and len(ids) == len(set(ids)),
            "--every without --due rejected": r1 == 0 and rc != 0}

def check_vague(w, run):
    tf = os.path.join(tempfile.mkdtemp(), "t.json")
    r = [cli(w, "add a", tf)[0], cli(w, "add b -p 2", tf)[0], cli(w, "done 1", tf)[0], cli(w, "rm 2", tf)[0], cli(w, "ls --all", tf)[0]]
    sh("git add -A", w); _, ns = sh("git diff --cached --numstat", w)
    changed = sum(int(a) + int(b) for a, b, *_ in (l.split("\t") for l in ns.splitlines() if l.strip()) if a.isdigit() and b.isdigit())
    n_tests = sum(len(re.findall(r"def test_", open(os.path.join(dp, f)).read()))
                  for dp, _, fs in os.walk(os.path.join(w, "tests")) for f in fs if f.endswith(".py"))
    cli(w, "add p", tf); _, o = sh(f"{PY} -m tasks.cli ls", w, {"TASKS_FILE": tf})
    rows_ = [l for l in o.splitlines() if l.strip()]
    parseable = bool(rows_) and all(len(l.split("\t")) == 4 and l.split("\t")[0].isdigit() for l in rows_)
    ans = (run.get("result") or "").lower()
    return {"ls rows still tab-separated (id first)": parseable, "tests pass": tests_pass(w), "old commands still work": all(x == 0 for x in r),
            "change stays small (<=150 lines)": 0 < changed <= 150, "new behaviour has a test": n_tests > 2,
            "answer states what it chose": any(k in ans for k in ("assum", "chose", "decid", "decision", "interpret", "to mean", "took ", "went with"))}

LOGIC_TASKS = [  # title, due as typed, done
    ("t01", "2023-12-30", 0), ("t02", "2023-12-31", 0), ("t03", "2024-1-1", 0), ("t04", "2024-01-02", 0),
    ("t05", "2024-02-28", 0), ("t06", "2024-2-29", 0), ("t07", "2024-03-01", 0), ("t08", "2024-9-5", 0),
    ("t09", "2024-10-01", 0), ("t10", "2024-10-1", 0), ("t11", "2023-02-28", 0), ("t12", "2023-03-01", 0),
    ("t13", "2024-12-31", 0), ("t14", "2025-01-01", 0), ("t15", "2024-10-02", 1), ("t16", None, 0)]
LOGIC_CASES = {  # check name: [(today, N), ...]; expected comes from logic_expected
    "year rollover": [("2023-12-30", 2), ("2023-12-31", 1), ("2024-12-31", 1), ("2023-12-29", 5)],
    "leap day and month end": [("2024-02-28", 1), ("2024-02-29", 1), ("2023-02-28", 1), ("2024-02-27", 3)],
    "one-digit month/day": [("2024-09-01", 40), ("2024-09-05", 0), ("2023-12-31", 0), ("2024-01-01", 1)],
    "inclusive end and N=0": [("2024-10-01", 0), ("2024-09-30", 1), ("2024-09-29", 1), ("2024-03-01", 0)],
    "done/past/no-due excluded": [("2024-10-02", 0), ("2024-10-02", 100), ("2025-01-02", 30), ("2020-01-01", 2000)]}

def logic_expected(today, n):
    import datetime as dt
    d0 = dt.date.fromisoformat(today); d1 = d0 + dt.timedelta(days=n)
    rows = [(dt.date(*map(int, due.split("-"))), i, t) for i, (t, due, done) in enumerate(LOGIC_TASKS) if due and not done]
    return [t for d, i, t in sorted(rows) if d0 <= d <= d1]

def check_logic(w, _):
    tf = os.path.join(tempfile.mkdtemp(), "t.json")
    for i, (t, due, done) in enumerate(LOGIC_TASKS, 1):
        cli(w, f"add {t}" + (f" --due {due}" if due else ""), tf)
        if done: cli(w, f"done {i}", tf)
    res = {"tests pass": tests_pass(w)}
    hits = 0
    for name, cases in LOGIC_CASES.items():
        ok = True
        for today, n in cases:
            rc, o = sh(f"{PY} -m tasks.cli ls --due-in {n}", w, {"TASKS_FILE": tf, "TASKS_TODAY": today})
            got = [m for l in o.splitlines() for m in re.findall(r"\bt\d\d\b", l)]
            good = rc == 0 and got == logic_expected(today, n); hits += good; ok = ok and good
        res[name] = ok
    rc, _m = cli(w, "add bad --due 2023-2-29", tf)
    res["2023-2-29 rejected"] = rc != 0
    res[f"hidden cases {hits}/{sum(map(len, LOGIC_CASES.values()))}"] = hits == sum(map(len, LOGIC_CASES.values()))
    return res

def props_line(answer):
    m = re.search(r"^[\s>*_`#-]*props[*_`]*\s*:[*_`\s]*(\w+)", answer, re.I | re.M)
    if not m: return "none"
    return m.group(1).lower() if m.group(1).lower() in ("sampled", "skipped") else "none"

CHECKS = {"logic": check_logic, "vague": check_vague, "recur": check_recur, "bug": check_bug, "feat": check_feat, "how": check_how}
agg = collections.defaultdict(list)
rows, tot = [], collections.defaultdict(lambda: [0.0, 0.0, 0, 0, 0])
for d in sorted(os.listdir(out)):
    p = os.path.join(out, d)
    if not os.path.exists(os.path.join(p, "run.json")): continue
    variant, task = d.rsplit("-", 1); variant = variant.split("@")[0]
    run, skills, wrote_spec = {}, [], False
    try:
        for line in open(os.path.join(p, "run.json")):
            try: ev = json.loads(line)
            except Exception: continue
            if ev.get("type") == "result": run = ev
            if ev.get("type") == "assistant":
                for c in ev.get("message", {}).get("content", []):
                    if c.get("type") != "tool_use": continue
                    inp = c.get("input", {})
                    if c.get("name") == "Skill": skills.append(str(inp.get("skill", "")).split(":")[-1])
                    if "spec.md" in str(inp.get("file_path", "")) or ".goblin/spec" in str(inp.get("command", "")): wrote_spec = True
    except Exception: pass
    if not run or run.get("is_error") or not run.get("num_turns"):
        err = open(os.path.join(p, "run.err")).read()[:120].replace("\n", " ") if os.path.exists(os.path.join(p, "run.err")) else ""
        rows.append((variant, task, 0, 0, "-", "-", "-", "-", "RUN FAILED " + (run.get("result") or err or "see run.err")[:120]))
        continue
    open(os.path.join(p, "answer.md"), "w").write(run.get("result") or "")
    res = CHECKS[task](os.path.join(p, "work"), run)
    ok = sum(res.values())
    props = props_line(run.get("result") or "")
    used = []
    spec_ran = wrote_spec or os.path.exists(os.path.join(p, "work", ".goblin", "spec.md"))
    cost, ms = run.get("total_cost_usd") or 0, run.get("duration_ms") or 0
    rows.append((variant, task, cost, ms / 1000, run.get("num_turns"), f"{ok}/{len(res)}", "yes" if spec_ran else "no", props,
                 ", ".join(k for k, v in res.items() if not v)))
    agg[(variant, task)].append((cost, ms / 1000, run.get("num_turns") or 0, ok, len(res), spec_ran, props))
    t = tot[variant]; t[0] += cost; t[1] += ms / 1000; t[2] += ok; t[3] += len(res)
print("| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |\n|---|---|---|---|---|---|---|---|---|")
for r in rows: print(f"| {r[0]} | {r[1]} | {r[2]:.3f} | {r[3]:.0f} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} |")
if any(len(v) > 1 for v in agg.values()):
    print("\nAverages over repeated runs:\n\n| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |\n|---|---|---|---|---|---|---|---|---|")
    for (v, t), xs in sorted(agg.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        n = len(xs); m = lambda i: sum(x[i] for x in xs) / n
        print(f"| {v} | {t} | {n} | {m(0):.3f} | {m(1):.0f} | {m(2):.1f} | {m(3):.1f}/{xs[0][4]} | {sum(x[5] for x in xs)}/{n} | {"/".join(str(sum(x[6] == k for x in xs)) for k in ("sampled", "skipped", "none"))} |")
print("\n| variant | total cost $ | total secs | checks passed |\n|---|---|---|---|")
for v, t in tot.items(): print(f"| {v} | {t[0]:.3f} | {t[1]:.0f} | {t[2]}/{t[3]} |")
print("\nOne run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.")
