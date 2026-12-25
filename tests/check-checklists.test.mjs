import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, symlinkSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { checkChecklists, knownPrefixes, parseItems } from "../scripts/check-checklists.mjs";

const prefixes = new Set(["BD", "PM"]);
const table = (header, ...rows) => [header, "|---|---|---|---|---|", ...rows, ""].join("\n");
const en = (...rows) => table("| ID | Check item | Priority | Result | Notes |", ...rows);
const ja = (...rows) => table("| ID | チェック項目 | 優先度 | 結果 | 備考 |", ...rows);
const pair = (name, enText, jaText) => ({ name, en: enText, ja: jaText });

test("parses the ID, priority, and line of every item", () => {
  const text = `# Title\n\n${en("| BD-01 | First. | Must | | |", "| BD-02 | Second. | Should | | |")}`;

  assert.deepEqual(parseItems(text), [
    { id: "BD-01", priority: "Must", line: 5 },
    { id: "BD-02", priority: "Should", line: 6 },
  ]);
});

test("ignores tables that are not checklists and tables inside code fences", () => {
  const other = "| Item | Value |\n|---|---|\n| Review date | YYYY-MM-DD |\n";
  const fenced = `\`\`\`markdown\n${en("| BD-01 | Sample. | Must | | |")}\`\`\`\n`;

  assert.deepEqual(parseItems(other + "\n" + fenced), []);
});

test("keeps escaped pipes inside a cell", () => {
  assert.equal(parseItems(en("| BD-01 | A \\| B. | Must | | |"))[0].priority, "Must");
});

test("reads an indented row, which GitHub renders as part of the table", () => {
  assert.deepEqual(
    parseItems(en("| BD-01 | A. | Must | | |", " | BD-02 | B. | High | | |", "| BD-03 | C. | Must | | |")),
    [
      { id: "BD-01", priority: "Must", line: 3 },
      { id: "BD-02", priority: "High", line: 4 },
      { id: "BD-03", priority: "Must", line: 5 },
    ],
  );
});

test("runs the check when the script is started through a symbolic link", () => {
  const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
  const link = join(mkdtempSync(join(tmpdir(), "checklists-")), "repo");
  symlinkSync(root, link);

  const result = spawnSync(process.execPath, [join(link, "scripts", "check-checklists.mjs")], { encoding: "utf8" });

  // Either verdict shows that main() ran; the content of the checklists is checked by the script itself.
  assert.match(result.stdout, /Checklist check (passed|failed)/);
});

test("reads the known prefixes from the ID rule in the contributing guide", () => {
  const guide = "- Other `X`.\n- IDs use the phase prefix (`BD`, `PM`) and are never reused.\n- `Must`.\n";

  assert.deepEqual([...knownPrefixes(guide)], ["BD", "PM"]);
});

test("fails when the contributing guide has no ID rule", () => {
  assert.throws(() => knownPrefixes("# Guide\n"), /prefix/);
});

test("accepts a matching pair", () => {
  const files = [pair("a", en("| BD-01 | A. | Must | | |"), ja("| BD-01 | あ。 | Must | | |"))];

  assert.deepEqual(checkChecklists(files, prefixes), []);
});

const failures = [
  {
    name: "a duplicate ID in one file",
    files: [
      pair(
        "a",
        en("| BD-01 | A. | Must | | |", "| BD-01 | B. | Must | | |"),
        ja("| BD-01 | あ。 | Must | | |", "| BD-01 | い。 | Must | | |"),
      ),
    ],
    expected: /DUPLICATE.*BD-01/,
  },
  {
    name: "the same ID in two files",
    files: ["a", "b"].map((name) =>
      pair(name, en("| BD-01 | A. | Must | | |"), ja("| BD-01 | あ。 | Must | | |")),
    ),
    expected: /DUPLICATE.*BD-01.*a:3.*b:3/,
  },
  {
    name: "an item missing in Japanese",
    files: [pair("a", en("| BD-01 | A. | Must | | |", "| BD-02 | B. | Must | | |"), ja("| BD-01 | あ。 | Must | | |"))],
    expected: /MISMATCH.*BD-02/,
  },
  {
    name: "an item missing in English",
    files: [pair("a", en("| BD-01 | A. | Must | | |"), ja("| BD-01 | あ。 | Must | | |", "| BD-02 | い。 | Must | | |"))],
    expected: /MISMATCH.*BD-02/,
  },
  {
    name: "a different order of items",
    files: [
      pair(
        "a",
        en("| BD-01 | A. | Must | | |", "| BD-02 | B. | Must | | |"),
        ja("| BD-02 | い。 | Must | | |", "| BD-01 | あ。 | Must | | |"),
      ),
    ],
    expected: /MISMATCH.*order/,
  },
  {
    name: "a different priority",
    files: [pair("a", en("| BD-01 | A. | Must | | |"), ja("| BD-01 | あ。 | Should | | |"))],
    expected: /MISMATCH.*BD-01.*Must.*Should/,
  },
  {
    name: "an unknown priority",
    files: [pair("a", en("| BD-01 | A. | High | | |"), ja("| BD-01 | あ。 | High | | |"))],
    expected: /PRIORITY.*BD-01.*High/,
  },
  {
    name: "an unknown prefix",
    files: [pair("a", en("| ZZ-01 | A. | Must | | |"), ja("| ZZ-01 | あ。 | Must | | |"))],
    expected: /PREFIX.*ZZ-01/,
  },
  {
    name: "a malformed ID",
    files: [pair("a", en("| BD-1x | A. | Must | | |"), ja("| BD-1x | あ。 | Must | | |"))],
    expected: /FORMAT.*BD-1x/,
  },
  {
    name: "an item cut off from its table by a blank line",
    files: [
      pair(
        "a",
        en("| BD-01 | A. | Must | | |", "", "| BD-02 | B. | High | | |"),
        ja("| BD-01 | あ。 | Must | | |", "", "| BD-02 | い。 | High | | |"),
      ),
    ],
    expected: /TABLE.*a:5/,
  },
  {
    name: "a checklist without items",
    files: [pair("a", "# A\n", "# あ\n")],
    expected: /EMPTY.*a/,
  },
];

for (const { name, files, expected } of failures) {
  test(`reports ${name}`, () => {
    assert.match(checkChecklists(files, prefixes).join("\n"), expected);
  });
}
