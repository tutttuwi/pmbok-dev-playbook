#!/usr/bin/env python3
"""Build the bilingual documentation site (MkDocs Material + mkdocs-static-i18n).

The repository root cannot be used directly as the MkDocs docs_dir, and README.md files
must become index pages. This script therefore:

1. copies the Markdown content into build/site-src/,
2. renames README*.md to index*.md and rewrites links accordingly,
3. renders the Marp slide decks to HTML (if Marp CLI is available) and links to them,
4. generates mkdocs.yml with a navigation tree and Japanese navigation translations,
5. runs `mkdocs build` (pass --serve to run `mkdocs serve` instead).

Usage:
    python3 scripts/build_site.py [--serve] [--strict]

Environment:
    MARP_CMD   command used to run Marp CLI (default: "npx --yes @marp-team/marp-cli")
    SITE_URL   public URL of the site (default: GitHub Pages URL of this repository)
"""
from __future__ import annotations

import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
SRC = BUILD / "site-src"
SITE = BUILD / "site"

REPO_URL = "https://github.com/tutttuwi/pmbok-dev-playbook"
SITE_URL = os.environ.get("SITE_URL", "https://tutttuwi.github.io/pmbok-dev-playbook/")
CONTENT_DIRS = ["docs", "phases", "management", "agile", "examples"]
ROOT_FILES = ["README.md", "README.ja.md", "CONTRIBUTING.md", "CONTRIBUTING.ja.md", "LICENSE"]

PHASES = {
    "01-concept": ("01 Concept and Initiation", "01 企画・構想"),
    "02-requirements": ("02 Requirements", "02 要求分析・要件定義"),
    "03-basic-design": ("03 Basic Design", "03 基本設計"),
    "04-detailed-design": ("04 Detailed Design", "04 詳細設計"),
    "05-implementation": ("05 Implementation", "05 実装・開発"),
    "06-unit-test": ("06 Unit Test", "06 単体テスト"),
    "07-integration-test": ("07 Integration Test", "07 内部結合テスト"),
    "08-external-integration-test": ("08 External Integration Test", "08 外部結合テスト"),
    "09-performance-test": ("09 Performance Test", "09 性能テスト"),
    "10-security-test": ("10 Security Test", "10 脆弱性テスト"),
    "11-system-integration-test": ("11 System Integration Test", "11 システム統合テスト"),
    "12-release": ("12 Release", "12 リリース"),
    "13-operations": ("13 Operations", "13 運用"),
}
SECTIONS = {
    "Home": "ホーム",
    "Guides": "ガイド",
    "Phases": "工程",
    "Project Management": "プロジェクトマネジメント",
    "Agile": "アジャイル",
    "Examples": "記入例",
    "Slides": "スライド",
    "Templates": "雛形",
    "Checklists": "チェックリスト",
    "Overview": "概要",
    "Contributing": "コントリビュート",
}
SLIDE_TITLES = {
    "process-overview": ("Process overview", "プロセス概要"),
    "project-kickoff": ("Project kickoff", "キックオフ"),
    "phase-gate-review": ("Phase gate review", "フェーズゲートレビュー"),
}

SWITCHER_LINE = re.compile(r"^\[English\]\([^)]*\) \| \[日本語\]\([^)]*\)\n\n?", re.M)
README_LINK = re.compile(r"\]\(([^)\s]*?)README(\.ja)?\.md")
PLACEHOLDER_IN_TITLE = re.compile(r"\s*[:：\-—–]?\s*[（(]?\{\{[^}]+\}\}[）)]?")
SLIDE_LINK = re.compile(r"\]\(([^)\s]*?)([a-z0-9-]+)\.slides(\.ja)?\.md\)")


def log(message: str) -> None:
    print(f"[build-site] {message}", flush=True)


def copy_sources() -> None:
    if SRC.exists():
        shutil.rmtree(SRC)
    SRC.mkdir(parents=True)
    for name in ROOT_FILES:
        shutil.copy2(ROOT / name, SRC / name)
    for name in CONTENT_DIRS:
        if (ROOT / name).is_dir():
            shutil.copytree(ROOT / name, SRC / name)


def rewrite_markdown() -> None:
    """Turn README files into index pages and point slide links to rendered HTML."""
    for path in sorted(SRC.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        # The theme's language selector replaces the in-page language switcher.
        text = SWITCHER_LINE.sub("", text)
        text = README_LINK.sub(lambda m: f"]({m.group(1)}index{m.group(2) or ''}.md", text)
        text = SLIDE_LINK.sub(
            lambda m: f"]({m.group(1)}{m.group(2)}{'-ja' if m.group(3) else ''}.html)", text
        )
        text = add_clean_title(text)
        path.write_text(text, encoding="utf-8")
        if path.name in ("README.md", "README.ja.md"):
            path.rename(path.with_name(path.name.replace("README", "index")))


def add_clean_title(text: str) -> str:
    """Give template pages a navigation title without {{PLACEHOLDERS}}."""
    match = re.search(r"^# (.+)$", text, re.M)
    if not match or "{{" not in match.group(1) or text.startswith("---"):
        return text
    heading = match.group(1)
    parts = re.split(r"[:：]", heading, maxsplit=1)
    if len(parts) == 2 and "{{" in parts[1] and "{{" not in parts[0]:
        title = parts[0]
    else:
        title = PLACEHOLDER_IN_TITLE.sub("", heading)
    title = title.strip(" :：-—–")
    if not title:
        return text
    return f"---\ntitle: \"{title}\"\n---\n\n{text}"


def render_slides() -> bool:
    """Render Marp decks to build/site-src/slides/*.html. Returns False if Marp is unavailable."""
    out_dir = SRC / "slides"
    out_dir.mkdir(exist_ok=True)
    marp = shlex.split(os.environ.get("MARP_CMD", "npx --yes @marp-team/marp-cli"))
    ok = True
    for deck in sorted((ROOT / "slides").glob("*.slides*.md")):
        stem, lang = deck.name.split(".slides")[0], ("-ja" if deck.name.endswith(".ja.md") else "")
        target = out_dir / f"{stem}{lang}.html"
        result = subprocess.run(
            [*marp, "--no-stdin", "--html", str(deck), "-o", str(target)],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=180,
        )
        if result.returncode != 0:
            log(f"Marp failed for {deck.name}: {result.stderr.strip()[:300]}")
            ok = False
    write_slides_index()
    return ok


def write_slides_index() -> None:
    rows_en = "\n".join(
        f"| {en} | [Open slides]({stem}.html) | [Source]({REPO_URL}/blob/main/slides/{stem}.slides.md) |"
        for stem, (en, _) in SLIDE_TITLES.items()
    )
    rows_ja = "\n".join(
        f"| {ja} | [スライドを開く]({stem}-ja.html) | [ソース]({REPO_URL}/blob/main/slides/{stem}.slides.ja.md) |"
        for stem, (_, ja) in SLIDE_TITLES.items()
    )
    (SRC / "slides" / "index.md").write_text(
        "# Slides\n\n"
        "Slide decks written in [Marp](https://marp.app/). Use the arrow keys to move between slides.\n\n"
        "| Deck | View | Markdown source |\n|---|---|---|\n" + rows_en + "\n",
        encoding="utf-8",
    )
    (SRC / "slides" / "index.ja.md").write_text(
        "# スライド\n\n"
        "[Marp](https://marp.app/) で作成したスライドです。矢印キーでページを移動できます。\n\n"
        "| デッキ | 表示 | Markdown ソース |\n|---|---|---|\n" + rows_ja + "\n",
        encoding="utf-8",
    )


def en_pages(directory: Path) -> list[str]:
    """English pages of a directory (index first), as paths relative to SRC."""
    pages = sorted(p for p in directory.glob("*.md") if not p.name.endswith(".ja.md"))
    pages.sort(key=lambda p: (p.name != "index.md", p.name))
    return [p.relative_to(SRC).as_posix() for p in pages]


def section_with_children(directory: Path) -> list:
    """index + pages + Templates/Checklists subsections + nested project folders."""
    items: list = list(en_pages(directory))
    for sub, label in (("templates", "Templates"), ("checklists", "Checklists")):
        pages = en_pages(directory / sub) if (directory / sub).is_dir() else []
        if pages:
            items.append({label: pages})
    for child in sorted(p for p in directory.iterdir() if p.is_dir() and p.name not in ("templates", "checklists")):
        children = section_with_children(child)
        if children:
            items.append({child.name.upper(): children})
    return items


def build_nav() -> tuple[list, dict]:
    translations = dict(SECTIONS)
    phases = []
    for slug, (en, ja) in PHASES.items():
        phases.append({en: section_with_children(SRC / "phases" / slug)})
        translations[en] = ja
    nav = [
        {"Home": "index.md"},
        {"Guides": en_pages(SRC / "docs")},
        {"Phases": phases},
        {"Project Management": section_with_children(SRC / "management")},
    ]
    for folder, label in (("agile", "Agile"), ("examples", "Examples")):
        children = section_with_children(SRC / folder) if (SRC / folder).is_dir() else []
        if children:
            nav.append({label: children})
    nav += [{"Slides": "slides/index.md"}, {"Contributing": "CONTRIBUTING.md"}]
    return nav, translations


def yaml_nav(items: list, indent: int = 2) -> str:
    lines = []
    pad = " " * indent
    for item in items:
        if isinstance(item, str):
            lines.append(f"{pad}- {item}")
            continue
        (title, value), = item.items()
        if isinstance(value, str):
            lines.append(f'{pad}- "{title}": {value}')
        else:
            lines.append(f'{pad}- "{title}":')
            lines.append(yaml_nav(value, indent + 4))
    return "\n".join(lines)


def write_config(nav: list, translations: dict) -> Path:
    nav_translations = "\n".join(f'            "{en}": "{ja}"' for en, ja in translations.items())
    config = f"""# Generated by scripts/build_site.py — do not edit.
site_name: PMBOK Dev Playbook
site_description: PMBOK-aligned software development playbook — phase guides, templates, and review checklists
site_url: {SITE_URL}
repo_url: {REPO_URL}
repo_name: tutttuwi/pmbok-dev-playbook
docs_dir: site-src
site_dir: site
use_directory_urls: true

theme:
  name: material
  language: en
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.indexes
    - navigation.top
    - navigation.footer
    - search.highlight
    - content.code.copy
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      toggle:
        icon: material/weather-night
        name: Switch to dark mode
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      toggle:
        icon: material/weather-sunny
        name: Switch to light mode

plugins:
  - search
  - i18n:
      docs_structure: suffix
      fallback_to_default: true
      reconfigure_material: true
      reconfigure_search: true
      languages:
        - locale: en
          name: English
          default: true
          build: true
        - locale: ja
          name: 日本語
          build: true
          site_name: PMBOK Dev Playbook（日本語）
          nav_translations:
{nav_translations}

markdown_extensions:
  - tables
  - admonition
  - attr_list
  - md_in_html
  - toc:
      permalink: true
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.tasklist:
      custom_checkbox: true

validation:
  links:
    not_found: warn
    absolute_links: ignore
    unrecognized_links: ignore

nav:
{yaml_nav(nav)}
"""
    path = BUILD / "mkdocs.yml"
    path.write_text(config, encoding="utf-8")
    return path


def main() -> int:
    serve = "--serve" in sys.argv
    strict = "--strict" in sys.argv
    log("Copying sources")
    copy_sources()
    rewrite_markdown()
    log("Rendering slides")
    if not render_slides():
        log("Some slides could not be rendered (Marp CLI missing?)")
        if strict:
            return 1
    nav, translations = build_nav()
    config = write_config(nav, translations)
    command = ["mkdocs", "serve" if serve else "build", "-f", str(config)]
    if strict and not serve:
        command.append("--strict")
    log("Running: " + " ".join(command))
    env = {**os.environ, "NO_MKDOCS_2_WARNING": "1"}
    return subprocess.run(command, cwd=BUILD, env=env).returncode


if __name__ == "__main__":
    sys.exit(main())
