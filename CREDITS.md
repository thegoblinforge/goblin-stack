# Credits

The goblin did not invent much. It grabbed good ideas from other people's skills, chewed off the parts that burn tokens, and kept the rest. Everything it took is MIT licensed. Thanks to everyone below.

| What we took | From | Author | License | Lives in |
| --- | --- | --- | --- | --- |
| Engineering principles, writing rules, playbooks, `unslop` (rule numbers kept), `how`, `interrogate`, and `review` (from deslop plus no-comments) | [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Lauren Tan | MIT | `goblin`, `unslop`, `how`, `interrogate`, `review` |
| Caveman replies | [caveman](https://github.com/akramsystems/caveman) | Ali Akram | MIT | `caveman` (vendored) |
| Prompt-to-spec step, decisions log | [100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | DeadInternetStudios | MIT | `spec`, `scheme` |
| grill-me (stress-test a plan by questions) | [Matt Pocock's skills](https://github.com/mattpocock/skills) | Matt Pocock | MIT | `poke` |
| improve-codebase-architecture (module depth, deletion test) | [Matt Pocock's skills](https://github.com/mattpocock/skills) | Matt Pocock | MIT | `tinker` |

## Where it started

goblin-stack began as a token-light fork of pstack. It still runs on pstack's principles, but it has grown its own skills (`spec`, `verify`, `scheme`, `poke`, `tinker`, `code-quality`, `typescript`) and its own bench. [BENCHMARKS.md](BENCHMARKS.md) has the original side-by-side numbers and the list of pstack skills that were dropped.

## License

goblin-stack is MIT licensed. See [LICENSE](LICENSE), which carries both the pstack copyright (Lauren Tan) and the goblin-stack contributors' copyright. The vendored and adapted skills above keep their authors' MIT terms.
