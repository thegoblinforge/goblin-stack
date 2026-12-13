# 2026-12-13-logic-same-skills

`logic` task. Both refs had identical skill text (the branch changed only bench files), so differences are noise. Not isolated from user plugins.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261213-114006/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | props | failed |
|---|---|---|---|---|---|---|---|---|
| HEAD | logic | 0.178 | 21 | 5 | 8/8 | no | none |  |
| HEAD | logic | 0.203 | 32 | 6 | 8/8 | no | none |  |
| HEAD | logic | 0.187 | 22 | 6 | 8/8 | no | none |  |
| origin_main | logic | 0.188 | 57 | 5 | 8/8 | no | none |  |
| origin_main | logic | 0.298 | 41 | 10 | 8/8 | no | none |  |
| origin_main | logic | 0.182 | 23 | 5 | 8/8 | no | none |  |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate | props sampled/skipped/none |
|---|---|---|---|---|---|---|---|---|
| HEAD | logic | 3 | 0.189 | 25 | 5.7 | 8.0/8 | 0/3 | 0/0/3 |
| origin_main | logic | 3 | 0.223 | 40 | 6.7 | 8.0/8 | 0/3 | 0/0/3 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 0.568 | 75 | 24/24 |
| origin_main | 0.668 | 121 | 24/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
