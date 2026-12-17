import os

ENTRY = """// Keep the first record per id, then sort by ascending numeric id.
const { readFileSync } = require("node:fs");

const records = JSON.parse(readFileSync(0, "utf8"));
const firstById = new Map();

// One pass: a later duplicate never replaces the first record,
// so every field of the surviving record stays exactly as read.
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly, not by subtraction, so negative and
// large safe-integer ids order exactly as numbers, not strings.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(cleaned));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
