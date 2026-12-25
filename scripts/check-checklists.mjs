#!/usr/bin/env node
// Checks the review checklists (every */checklists/*.md outside examples/):
// IDs are well-formed, use a known prefix, and are unique across the repository;
// priorities are Must or Should; the Japanese file has the same IDs and priorities in the same order.
import { existsSync, readFileSync, readdirSync, realpathSync } from "node:fs";
import { basename, dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const CONTENT_DIRS = ["phases", "management", "agile"];
const PRIORITIES = new Set(["Must", "Should"]);
const ID_FORMAT = /^([A-Z]+)-\d{2,3}$/;
const HEADER = /^\|\s*ID\s*\|/;
const ITEM_ROW = /^\|?\s*[A-Z]+-\d+\s*\|/;
const SEPARATOR = /^\|[\s:|-]+\|$/;
const PRIORITY_COLUMN = 2;

const cells = (row) =>
  row
    .slice(1, -1)
    .split(/(?<!\\)\|/)
    .map((cell) => cell.trim());

/** Splits a checklist into the rows of its item tables and item rows that are outside of any table. */
function scan(text) {
  const items = [];
  const strays = [];
  let inFence = false;
  let inTable = false;
  for (const [index, raw] of text.split("\n").entries()) {
    const row = raw.trim();
    const line = index + 1;
    if (row.startsWith("```")) inFence = !inFence;
    const isTableRow = !inFence && row.startsWith("|");
    if (isTableRow && HEADER.test(row)) {
      inTable = true;
    } else if (isTableRow && inTable) {
      const columns = cells(row);
      if (!SEPARATOR.test(row)) items.push({ id: columns[0], priority: columns[PRIORITY_COLUMN], line });
    } else {
      inTable = false;
      if (!inFence && ITEM_ROW.test(row)) strays.push(line);
    }
  }
  return { items, strays };
}

/** Returns { id, priority, line } for every row of the tables whose first column is "ID". */
export const parseItems = (text) => scan(text).items;

/** Reads the allowed ID prefixes from the ID rule in CONTRIBUTING.md. */
export function knownPrefixes(guide) {
  const rule = guide.split("\n").find((line) => line.startsWith("- IDs use the phase prefix"));
  if (!rule) throw new Error("CONTRIBUTING.md has no rule that lists the ID prefixes");
  return new Set([...rule.matchAll(/`([A-Z]+)`/g)].map((match) => match[1]));
}

function checkItem(name, { id, priority, line }, prefixes) {
  const where = `${name}:${line}`;
  const prefix = ID_FORMAT.exec(id)?.[1];
  return [
    !prefix && `FORMAT    ${where} ID "${id}" does not look like BD-01`,
    prefix && !prefixes.has(prefix) && `PREFIX    ${where} ${id} uses a prefix that CONTRIBUTING.md does not list`,
    !PRIORITIES.has(priority) && `PRIORITY  ${where} ${id} has priority "${priority}" (use Must or Should)`,
  ].filter(Boolean);
}

function checkPair(name, enItems, jaItems) {
  const enById = new Map(enItems.map((item) => [item.id, item]));
  const jaById = new Map(jaItems.map((item) => [item.id, item]));
  const problems = [
    ...enItems.filter(({ id }) => !jaById.has(id)).map(({ id }) => `MISMATCH  ${name} ${id} is missing in Japanese`),
    ...jaItems.filter(({ id }) => !enById.has(id)).map(({ id }) => `MISMATCH  ${name} ${id} is missing in English`),
    ...enItems
      .filter(({ id, priority }) => jaById.has(id) && jaById.get(id).priority !== priority)
      .map(
        ({ id, priority }) =>
          `MISMATCH  ${name} ${id} has priority ${priority} in English and ${jaById.get(id).priority} in Japanese`,
      ),
  ];
  const ids = (items) => items.map(({ id }) => id).join();
  if (!problems.length && ids(enItems) !== ids(jaItems)) {
    return [`MISMATCH  ${name} has a different order or number of items in Japanese`];
  }
  return problems;
}

function findDuplicates(checklists) {
  const places = new Map();
  for (const { name, en } of checklists) {
    for (const { id, line } of en.items) places.set(id, [...(places.get(id) ?? []), `${name}:${line}`]);
  }
  return [...places]
    .filter(([, where]) => where.length > 1)
    .map(([id, where]) => `DUPLICATE ${id} is used in ${where.join(", ")}`);
}

/** Checks [{ name, en, ja }] and returns a list of problems. */
export function checkChecklists(files, prefixes) {
  const checklists = files.map(({ name, en, ja }) => ({ name, en: scan(en), ja: scan(ja) }));
  const strayRows = (name, language, { strays }) =>
    strays.map((line) => `TABLE     ${name}:${line} (${language}) has a row that starts with an item ID outside the ID tables`);
  return [
    ...checklists.flatMap(({ name, en, ja }) => [
      ...strayRows(name, "English", en),
      ...strayRows(name, "Japanese", ja),
      ...(en.items.length ? [] : [`EMPTY     ${name} has no checklist items`]),
      ...en.items.flatMap((item) => checkItem(name, item, prefixes)),
      ...checkPair(name, en.items, ja.items),
    ]),
    ...findDuplicates(checklists),
  ];
}

function readChecklists() {
  return CONTENT_DIRS.flatMap((dir) => readdirSync(join(ROOT, dir), { recursive: true }).map((path) => join(ROOT, dir, path)))
    .filter((path) => basename(dirname(path)) === "checklists" && path.endsWith(".md") && !path.endsWith(".ja.md"))
    .sort()
    .map((path) => {
      const jaPath = path.replace(/\.md$/, ".ja.md");
      return {
        name: relative(ROOT, path).split(sep).join("/"),
        en: readFileSync(path, "utf8"),
        ja: existsSync(jaPath) ? readFileSync(jaPath, "utf8") : "",
      };
    });
}

function main() {
  const files = readChecklists();
  const problems = checkChecklists(files, knownPrefixes(readFileSync(join(ROOT, "CONTRIBUTING.md"), "utf8")));
  if (problems.length) {
    console.log(problems.join("\n"));
    console.log(`Checklist check failed with ${problems.length} error(s).`);
    process.exit(1);
  }
  const count = files.reduce((sum, { en }) => sum + parseItems(en).length, 0);
  console.log(`Checklist check passed (${count} items in ${files.length} checklists).`);
}

// import.meta.url is the real path, so resolve symbolic links in the command line as well.
if (process.argv[1] && realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)) main();
