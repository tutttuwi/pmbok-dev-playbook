#!/usr/bin/env node
// Checks that relative Markdown links point to existing files and that
// English files link to English files and Japanese files link to Japanese files.
import { readFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { join, dirname, resolve, relative } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const skipDirs = new Set([".git", "node_modules", "build"]);

function walk(dir) {
  return readdirSync(dir).flatMap((name) => {
    const full = join(dir, name);
    if (skipDirs.has(name)) return [];
    if (statSync(full).isDirectory()) return walk(full);
    return name.endsWith(".md") ? [full] : [];
  });
}

const linkPattern = /\[[^\]]*\]\(([^)\s]+)\)/g;
const errors = [];

for (const file of walk(root)) {
  const text = readFileSync(file, "utf8").replace(/```[\s\S]*?```/g, "");
  const isJa = file.endsWith(".ja.md");
  const rel = relative(root, file);
  for (const [, rawTarget] of text.matchAll(linkPattern)) {
    if (/^(https?:|mailto:|#)/.test(rawTarget)) continue;
    const target = rawTarget.split("#")[0];
    if (!target) continue;
    const abs = resolve(dirname(file), decodeURIComponent(target));
    if (!existsSync(abs)) {
      errors.push(`BROKEN   ${rel} -> ${rawTarget}`);
      continue;
    }
    if (!target.endsWith(".md") || rel.startsWith(".github")) continue;
    const targetIsJa = target.endsWith(".ja.md");
    if (isJa === targetIsJa) continue;
    // The language switcher is the only place where a file may link to the other language.
    const ownPair = isJa ? file.replace(/\.ja\.md$/, ".md") : file.replace(/\.md$/, ".ja.md");
    if (abs !== ownPair) errors.push(`LANGUAGE ${rel} -> ${rawTarget}`);
  }
}

if (errors.length) {
  console.log(errors.join("\n"));
  console.log(`Link check failed with ${errors.length} error(s).`);
  process.exit(1);
}
console.log("Link check passed.");
