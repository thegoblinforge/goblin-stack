# 2026-12-13-logic-isolated-playbook-rule

`logic` task, isolated runs. `HEAD` = verify as a required feature-playbook step. Never loaded.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261213-120344/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 0.106 | 22 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.102 | 21 | 5 | 8/8 | no | none |  |
| 4d46c38 | logic | 0.102 | 21 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.110 | 24 | 7 | 8/8 | no | none |  |
| HEAD | logic | 0.112 | 23 | 6 | 8/8 | no | none |  |
| HEAD | logic | 0.107 | 24 | 5 | 8/8 | no | none |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |
|---|---|---|---|---|---|---|---|---|
| 4d46c38 | logic | 3 | 0.103 | 21 | 5.0 | 8.0/8 | 0/3 | 0/0/3 |
| HEAD | logic | 3 | 0.110 | 24 | 6.0 | 8.0/8 | 0/3 | 0/0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| 4d46c38 | 0.310 | 64 | 24/24 |
| HEAD | 0.329 | 71 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
