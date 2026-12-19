"""Write the entry text: a Node.js 22 JSON-cleanup program.

The program reads a JSON array of records from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
"""

# This script writes the embedded entry program to disk.
import os

ENTRY = """\
// JSON cleanup: keep the first record for each id, then sort by id.
// Node.js 22, standard library only; reads stdin, writes stdout.
'use strict';

const fs = require('node:fs');

function cleanRecords(records) {
  // One pass indexes the first record per id in a Map: O(n) time,
  // and later duplicates (whatever data they carry) are dropped.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }
  // Survivors are the original objects, so every field is preserved.
  // The explicit comparison sorts negative and large safe-integer
  // ids numerically, never as strings. Sorting m survivors: O(m log m).
  return [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
  );
}

const records = JSON.parse(fs.readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(cleanRecords(records)));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
