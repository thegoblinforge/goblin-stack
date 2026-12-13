# 2026-12-13-logic-baseline-only

`logic` task, `4d46c38` (last commit before props) only. Not isolated from user plugins.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261213-114733/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 0.177 | 20 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.177 | 21 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.226 | 35 | 8 | 8/8 | no | none |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 3 | 0.194 | 25 | 6.0 | 8.0/8 | 0/3 | 0/0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| 4d46c38 | 0.581 | 76 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
