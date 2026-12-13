# 2026-12-10-verify-past-one-line

`HEAD` = props, and goblin loads `verify` only past a one-line fix (shipped as 0.8.0).

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261210-001339/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 0.183 | 19 | 8 | 3/3 | no |  |
| HEAD | recur | 0.251 | 42 | 10 | 5/5 | no |  |
| HEAD | bug | 0.172 | 16 | 7 | 3/3 | no |  |
| HEAD | recur | 0.271 | 50 | 13 | 5/5 | yes |  |
| HEAD | bug | 0.185 | 21 | 8 | 3/3 | no |  |
| HEAD | recur | 0.204 | 32 | 6 | 5/5 | no |  |
| origin_main | bug | 0.165 | 15 | 6 | 3/3 | no |  |
| origin_main | recur | 0.209 | 34 | 6 | 5/5 | no |  |
| origin_main | bug | 0.178 | 19 | 8 | 3/3 | no |  |
| origin_main | recur | 0.243 | 42 | 10 | 5/5 | yes |  |
| origin_main | bug | 0.198 | 23 | 14 | 3/3 | no |  |
| origin_main | recur | 0.254 | 44 | 10 | 5/5 | yes |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 3 | 0.180 | 19 | 7.7 | 3.0/3 | 0/3 |
| origin_main | bug | 3 | 0.180 | 19 | 9.3 | 3.0/3 | 0/3 |
| HEAD | recur | 3 | 0.242 | 41 | 9.7 | 5.0/5 | 1/3 |
| origin_main | recur | 3 | 0.235 | 40 | 8.7 | 5.0/5 | 2/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 1.267 | 180 | 24/24 |
| origin_main | 1.246 | 177 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
