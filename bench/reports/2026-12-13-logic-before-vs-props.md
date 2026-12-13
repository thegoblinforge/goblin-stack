# 2026-12-13-logic-before-vs-props

`logic` task, `4d46c38` (before props) vs `HEAD` (props). Not isolated from user plugins.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261213-115234/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 0.179 | 21 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.172 | 21 | 4 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.181 | 23 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.183 | 23 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.210 | 31 | 6 | 8/8 | no | none |  |
| HEAD | logic | 0.208 | 29 | 8 | 8/8 | no | none |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 3 | 0.177 | 22 | 4.7 | 8.0/8 | 0/3 | 0/0/3 |
| HEAD | logic | 3 | 0.200 | 28 | 6.3 | 8.0/8 | 0/3 | 0/0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| 4d46c38 | 0.532 | 65 | 24/24 |
| HEAD | 0.601 | 83 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
