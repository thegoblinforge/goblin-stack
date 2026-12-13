# 2026-12-08-spec-vague

`spec` on the vague task, 4 runs each. `origin_main` = before `spec`, `HEAD` = with `spec`.

Model `claude-sonnet-5-5`, medium effort. Raw output of `bench/report.py`, copied from `bench/results/20261208-112958/report.md`.

| variant | task | cost $ | secs | turns | checks | spec.md written | failed |
|---|---|---|---|---|---|---|---|
| HEAD | vague | 0.207 | 33 | 8 | 6/6 | yes |  |
| HEAD | vague | 0.237 | 39 | 13 | 6/6 | yes |  |
| HEAD | vague | 0.215 | 34 | 11 | 5/6 | yes | answer states what it chose |
| HEAD | vague | 0.236 | 41 | 13 | 6/6 | yes |  |
| origin_main | vague | 0.202 | 28 | 12 | 6/6 | no |  |
| origin_main | vague | 0.206 | 29 | 12 | 6/6 | no |  |
| origin_main | vague | 0.209 | 29 | 12 | 6/6 | no |  |
| origin_main | vague | 0.187 | 24 | 10 | 5/6 | no | answer states what it chose |

Averages over repeated runs:

| variant | task | n | mean cost $ | mean secs | mean turns | mean checks | spec rate |
|---|---|---|---|---|---|---|---|
| HEAD | vague | 4 | 0.224 | 37 | 11.2 | 5.8/6 | 4/4 |
| origin_main | vague | 4 | 0.201 | 28 | 11.5 | 5.8/6 | 0/4 |

| variant | total cost $ | total secs | checks passed |
|---|---|---|---|
| HEAD | 0.895 | 148 | 23/24 |
| origin_main | 0.804 | 111 | 23/24 |

One run per task per variant. Cost is the CLI's `total_cost_usd`. Treat as a rough guide.
