#!/usr/bin/env bash
# Verifies that every English Markdown file has a Japanese pair (*.ja.md) and vice versa,
# and that each pair has the same number of H2 / H3 headings, table rows, and Mermaid diagrams.
set -euo pipefail

cd "$(dirname "$0")/.."

errors=0

count() { grep -c -E "$1" "$2" || true; }

while IFS= read -r -d '' en; do
  ja="${en%.md}.ja.md"
  if [[ ! -f "$ja" ]]; then
    echo "MISSING JA : $ja (for $en)"
    errors=$((errors + 1))
    continue
  fi
  for pattern in '^## ' '^### ' '^\|' '^```mermaid'; do
    en_n=$(count "$pattern" "$en")
    ja_n=$(count "$pattern" "$ja")
    if [[ "$en_n" != "$ja_n" ]]; then
      echo "MISMATCH   : '$pattern' count differs ($en_n vs $ja_n): $en <-> $ja"
      errors=$((errors + 1))
    fi
  done
done < <(find . -name '*.md' ! -name '*.ja.md' ! -path './.*/*' ! -path './node_modules/*' ! -path './build/*' -print0)

while IFS= read -r -d '' ja; do
  en="${ja%.ja.md}.md"
  if [[ ! -f "$en" ]]; then
    echo "ORPHAN JA  : $ja (no $en)"
    errors=$((errors + 1))
  fi
done < <(find . -name '*.ja.md' ! -path './.*/*' ! -path './node_modules/*' ! -path './build/*' -print0)

if [[ "$errors" -gt 0 ]]; then
  echo "Translation check failed with $errors error(s)."
  exit 1
fi
echo "Translation check passed."
