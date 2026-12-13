# 2026-12-13-logic-isolated-reply-rule

`logic` task, isolated runs. `HEAD` = reply must end with the verify report block. Never loaded.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261213-120802/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 0.133 | 29 | 13 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.106 | 22 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.103 | 21 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.105 | 23 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.118 | 28 | 7 | 8/8 | no | none |  |
| HEAD | logic | 0.110 | 25 | 6 | 8/8 | no | none |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 3 | 0.114 | 24 | 7.7 | 8.0/8 | 0/3 | 0/0/3 |
| HEAD | logic | 3 | 0.111 | 25 | 6.0 | 8.0/8 | 0/3 | 0/0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| 4d46c38 | 0.342 | 73 | 24/24 |
| HEAD | 0.333 | 76 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
