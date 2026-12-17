"""JSON Cleanup Sprint — entry program.

Writes the Node.js 22 source code (standard library only) to
/output/entry.txt, where the bounty gate reads it. The program
keeps the first record per id, sorts numerically by id, and
prints the JSON array with every field intact. /output is
created if needed. Empty input prints an empty array.
"""

import os

ENTRY = """const fs = require("fs");

// Read the whole JSON array of records from stdin.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep only the first record seen for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically by id; comparing directly stays exact for
// negative and large safe-integer ids.
const result = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Print only the resulting JSON array, fields untouched.
process.stdout.write(JSON.stringify(result));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
