# 2026-12-09-props-first-run

Bug and recurring tasks, 3 runs each, during the props work. What `HEAD` held in this run was not recorded; the labelled runs follow.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261209-232935/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 0.173 | 18 | 7 | 3/3 | no |  |
| HEAD | recur | 0.210 | 33 | 7 | 5/5 | no |  |
| HEAD | bug | 0.182 | 21 | 8 | 3/3 | no |  |
| HEAD | recur | 0.245 | 43 | 6 | 5/5 | yes |  |
| HEAD | bug | 0.178 | 20 | 9 | 3/3 | no |  |
| HEAD | recur | 0.277 | 38 | 9 | 5/5 | yes |  |
| origin_main | bug | 0.234 | 23 | 14 | 3/3 | no |  |
| origin_main | recur | 0.230 | 39 | 10 | 5/5 | yes |  |
| origin_main | bug | 0.166 | 16 | 6 | 3/3 | no |  |
| origin_main | recur | 0.246 | 44 | 10 | 5/5 | yes |  |
| origin_main | bug | 0.166 | 17 | 6 | 3/3 | no |  |
| origin_main | recur | 0.246 | 43 | 11 | 5/5 | no |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | bug | 3 | 0.178 | 19 | 8.0 | 3.0/3 | 0/3 |
| origin_main | bug | 3 | 0.189 | 18 | 8.7 | 3.0/3 | 0/3 |
| HEAD | recur | 3 | 0.244 | 38 | 7.3 | 5.0/5 | 2/3 |
| origin_main | recur | 3 | 0.241 | 42 | 10.3 | 5.0/5 | 2/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 1.266 | 172 | 24/24 |
| origin_main | 1.289 | 182 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
