"""Write the JSON cleanup program to /output/entry.txt.

The entry text is the Node.js 22 (standard library only) JavaScript
source below: it reads a JSON array of objects from stdin, keeps the
first record for each id, sorts survivors by ascending numeric id,
and writes the resulting JSON array to stdout with every field
preserved.
"""

import os

ENTRY = """// JSON Cleanup Sprint -- Node.js 22, standard library only.
// Read a JSON array of objects from stdin, keep the first record
// per id, sort by ascending numeric id, write only the resulting
// JSON array to stdout. One Map pass is O(n), sorting O(m log m).
// Records are never rebuilt, so every field, nested included,
// survives untouched; duplicates drop, empty stays empty.
const fs = require("node:fs");

const input = fs.readFileSync(0, "utf8");
const records = input.trim() === "" ? [] : JSON.parse(input);

// Map keys compare by value: -0 and 0 are one id, first wins.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric compare, never string or subtraction: negative and
// large safe-integer ids order correctly.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
