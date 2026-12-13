# 2026-12-09-props-only

Props step only. `origin_main` = before props, `HEAD` = props step added to `verify`.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261209-234007/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 0.198 | 23 | 12 | 3/3 | no |  |
| HEAD | recur | 0.195 | 27 | 6 | 5/5 | no |  |
| HEAD | bug | 0.169 | 16 | 7 | 3/3 | no |  |
| HEAD | recur | 0.220 | 37 | 6 | 5/5 | no |  |
| HEAD | bug | 0.166 | 16 | 6 | 3/3 | no |  |
| HEAD | recur | 0.306 | 62 | 11 | 5/5 | no |  |
| origin_main | bug | 0.175 | 18 | 7 | 3/3 | no |  |
| origin_main | recur | 0.202 | 32 | 6 | 5/5 | no |  |
| origin_main | bug | 0.163 | 14 | 6 | 3/3 | no |  |
| origin_main | recur | 0.256 | 44 | 10 | 5/5 | yes |  |
| origin_main | bug | 0.181 | 20 | 10 | 3/3 | no |  |
| origin_main | recur | 0.231 | 39 | 10 | 5/5 | yes |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 3 | 0.177 | 18 | 8.3 | 3.0/3 | 0/3 |
| origin_main | bug | 3 | 0.173 | 17 | 7.7 | 3.0/3 | 0/3 |
| HEAD | recur | 3 | 0.240 | 42 | 7.7 | 5.0/5 | 0/3 |
| origin_main | recur | 3 | 0.230 | 38 | 8.7 | 5.0/5 | 2/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 1.253 | 180 | 24/24 |
| origin_main | 1.208 | 166 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
