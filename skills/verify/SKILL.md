---
name: verify
description: Minimal proof that a change works. Runs one positive and one negative scenario on the real artifact and pastes the output. Use before saying a task is done, after a fix or feature, or when asked to verify, prove it works, or test the change.
---

# Verify

Smallest check that proves the change, run for real. Reasoning about code is not verification.

1. **Surface.** Pick the one closest to the user: CLI run, HTTP call (`curl`), test runner, browser, script. Prefer an existing test command if it covers the change.
2. **Positive.** One scenario where intended behavior must happen. Run it. Paste command + key output.
3. **Negative.** One scenario that must fail or be rejected correctly: bad input, old bug path, forbidden action. Expect a clear error, a rejection, or unchanged state. Run it. Paste command + key output.
   For a bug fix, the negative is the original repro, which must now behave correctly; show it failing before the fix when you can.
4. **Verdict.** VERIFIED only if both ran and matched expectation. Couldn't run, wrong surface, or ambiguous output → INCONCLUSIVE; say what's missing. Don't hide a failure.
5. **Red first.** New test or check → plant one real defect in a throwaway copy (`git archive HEAD | tar -x -C /tmp/red`), watch it fail with a message naming the defect, then undo. Never fails = not testing the change. Clean input must pass, flawed input must fail.
6. **Close the asks.** `.goblin/spec.md` exists → each ask gets `[x] ask (evidence: cmd, file, number)` or `[~] ask (dropped: reason)`. The must-not-break line gets the hard check, once. Ask with no evidence stays open and is reported open.
7. **Props.** Pure logic with a rule that must hold for any input (sort order, id uniqueness, round-trip, date clamp, parse→format) → add one test that checks it on ~100 seeded random inputs, stdlib only (`random.Random(0)`; use the repo's property lib if it already has one). Print the seed on failure. Report it as `sampled`, never `proved`. Glue, UI, I/O, one-line fix → skip. Always print the `props:` report line, `skipped` included.
8. **Keep it.** Repo already has tests (`test_*`, `*_test.*`, `*.spec.*`, `tests/`) → save both scenarios as tests in its existing style, next to similar ones, and run them. New behavior with no test covering its surface (e.g. CLI exit codes) → add one for that surface. Reason: next change reruns it for free. No test setup in repo → skip; don't add a framework. Note in report which test file holds them.

No feature maps, no live-session drivers, no formal models. Need more than two scenarios → add only the edge that the change itself touches.

**Report:**
```
verify: VERIFIED | NOT VERIFIED | INCONCLUSIVE
+ <positive cmd> → <observed>
- <negative cmd> → <observed>
tests: <file> | none (no test setup)
props: sampled <rule> x<n> | skipped
asks: <n> of <n> closed (open: <list>)   # only with a spec
```
