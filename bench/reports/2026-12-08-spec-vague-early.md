# 2026-12-08-spec-vague-early

`spec` on the vague task. `origin_main` = before `spec`, `HEAD` = with `spec`. Early check set (5 checks); the answer-wording check was widened after this run.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261208-104612/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | vague | 0.210 | 36 | 11 | 4/5 | no | answer states what it chose |
| HEAD | vague | 0.220 | 37 | 12 | 5/5 | yes |  |
| origin_main | vague | 0.235 | 23 | 9 | 4/5 | no | answer states what it chose |
| origin_main | vague | 0.216 | 32 | 12 | 4/5 | no | answer states what it chose |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | vague | 2 | 0.215 | 37 | 11.5 | 4.5/5 | 1/2 |
| origin_main | vague | 2 | 0.226 | 28 | 10.5 | 4.0/5 | 0/2 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 0.430 | 74 | 9/10 |
| origin_main | 0.451 | 56 | 8/10 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
