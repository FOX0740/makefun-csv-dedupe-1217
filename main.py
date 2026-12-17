"""Fastest CSV Dedupe Sprint in Node — make.fun mini entry.

Writes the judged Node program (main.mjs) to /output/entry.txt
(MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

ENTRY = """// main.mjs — dedupe CSV rows in one O(n) pass: header once,
// unchanged; exact duplicate rows dropped, first and order kept.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
mkdirSync('/output', { recursive: true });
const ids = process.argv[2] ? [process.argv[2].replace(/\\.in$/, '')]
  : readdirSync('/input').filter(f => f.endsWith('.in')).map(f => f.slice(0, -3));
for (const id of ids) {
  const text = readFileSync(`/input/${id}.in`, 'utf8');
  if (!text) { writeFileSync(`/output/${id}.out`, ''); continue; }
  const lines = text.split('\\n');
  if (lines.at(-1) === '') lines.pop(); // one trailing empty line ignored
  const seen = new Set(), out = [lines[0]]; // header, never deduped away
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i], n = seen.size;
    seen.add(row); // one lookup: size grows only for a new row
    if (seen.size !== n) out.push(row);
  }
  writeFileSync(`/output/${id}.out`, out.join('\\n') + '\\n');
}
"""

# Gate for this mini: /output/entry.txt must be 1-1000 UTF-8 characters.
MAX_CHARS = 1000


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError("entry text does not fit the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
