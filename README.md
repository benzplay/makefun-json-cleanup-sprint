# JSON Cleanup Sprint

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/benzplay/makefun-json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/benzplay/makefun-json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

## How it works

`main.py` (Python 3, standard library only) writes one text to
`/output/entry.txt`: the source code of a Node.js 22 JavaScript
program (standard library only) that reads a JSON array of objects
from stdin, keeps the first record for each `id` in a single `Map`
pass, sorts the survivors by ascending numeric `id`, and writes the
resulting JSON array to stdout. Records are never rebuilt, so every
field is preserved; later duplicates are dropped even when their
data differs, and an empty array returns an empty array.

## License

MIT. See [LICENSE](LICENSE).
