# 2026-12-10-always-load-verify

`HEAD` = props, and goblin always loads the `verify` skill.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261210-000014/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 0.196 | 23 | 12 | 3/3 | no |  |
| HEAD | recur | 0.283 | 55 | 10 | 5/5 | no |  |
| HEAD | bug | 0.197 | 22 | 8 | 3/3 | no |  |
| HEAD | recur | 0.290 | 168 | 14 | 5/5 | no |  |
| HEAD | bug | 0.195 | 19 | 12 | 3/3 | no |  |
| HEAD | recur | 0.248 | 43 | 13 | 5/5 | no |  |
| origin_main | bug | 0.172 | 17 | 7 | 3/3 | no |  |
| origin_main | recur | 0.255 | 43 | 8 | 5/5 | no |  |
| origin_main | bug | 0.179 | 18 | 8 | 3/3 | no |  |
| origin_main | recur | 0.266 | 45 | 11 | 5/5 | no |  |
| origin_main | bug | 0.172 | 16 | 7 | 3/3 | no |  |
| origin_main | recur | 0.210 | 32 | 8 | 5/5 | no |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 3 | 0.196 | 21 | 10.7 | 3.0/3 | 0/3 |
| origin_main | bug | 3 | 0.175 | 17 | 7.3 | 3.0/3 | 0/3 |
| HEAD | recur | 3 | 0.274 | 89 | 12.3 | 5.0/5 | 0/3 |
| origin_main | recur | 3 | 0.243 | 40 | 9.0 | 5.0/5 | 0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 1.408 | 332 | 24/24 |
| origin_main | 1.254 | 170 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
