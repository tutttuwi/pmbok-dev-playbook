# Contributing Guide

[English](CONTRIBUTING.md) | [日本語](CONTRIBUTING.ja.md)

Thank you for improving this playbook. This guide defines the conventions every document in the repository follows, so that the content stays consistent, reviewable, and bilingual.

## 1. Ground Rules

| Rule | Description |
|---|---|
| Text-only formats | Use Markdown, [Marp](https://marp.app/) (slides), [Mermaid](https://mermaid.js.org/) (diagrams), and [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher) (network diagrams, see section 9). Do **not** commit binary office files such as `.xlsx`, `.docx`, or `.pptx`, or Network Sketcher master files (`.nsm`). |
| Bilingual pairs | Every `xxx.md` written in English must have a Japanese counterpart named `xxx.ja.md` in the same directory, with the same structure and IDs. |
| English is the source | The English file is the primary version. When you change it, update the Japanese file in the same pull request. |
| No copied standard text | Do not paste text from the PMBOK® Guide or other copyrighted standards. Refer to concepts by name and explain them in your own words. |
| Vendor neutral | Mention tools as examples only. Templates must be usable without any specific product. |

## 2. Repository Layout

```text
.
├── docs/                  # Lifecycle overview, PMBOK mapping, review process, tailoring, glossary
├── phases/
│   └── NN-<phase>/
│       ├── README.md      # Process guide for the phase
│       ├── templates/     # Document templates (deliverables of the phase)
│       └── checklists/    # Review checklists for the phase deliverables
├── management/            # Cross-phase project management templates and checklists
├── agile/                 # Agile / hybrid edition: Scrum mapping, DoR/DoD, sprint templates
├── examples/              # Filled-in example documents for fictional projects
├── slides/                # Marp slide decks
├── scripts/               # Repository maintenance scripts (e.g. translation pair check)
└── tests/                 # Tests for the scripts
```

## 3. File Naming

- Use lowercase kebab-case: `requirements-definition.md`, `requirements-definition.ja.md`.
- Marp slides use the `.slides.md` suffix: `project-kickoff.slides.md`, `project-kickoff.slides.ja.md`.
- Every file starts with a language switcher right below the H1:

```markdown
# Requirements Definition

[English](requirements-definition.md) | [日本語](requirements-definition.ja.md)
```

- Slide templates (`slides/`) carry the switcher in the front-matter footer instead, or omit it when the deck is meant to be copied into a project.
- Links inside an English file point to English files; links inside a Japanese file point to `.ja.md` files.

## 4. Phase Guide Structure (`phases/NN-*/README.md`)

Each phase guide uses the following sections in this order.

| # | English heading | Japanese heading |
|---|---|---|
| 1 | Purpose | 目的 |
| 2 | PMBOK Alignment | PMBOK との対応 |
| 3 | Entry Criteria | 開始基準 |
| 4 | Inputs | インプット |
| 5 | Activities (with a Mermaid flowchart) | 作業内容 |
| 6 | Deliverables (table linking to templates) | 成果物 |
| 7 | Roles and Responsibilities (RACI) | 役割と責任（RACI） |
| 8 | Reviews and Quality Gate (exit criteria) | レビューと品質ゲート（終了基準） |
| 9 | Metrics | 測定指標 |
| 10 | Common Pitfalls | よくある落とし穴 |
| 11 | Tailoring | テーラリング |
| 12 | References | 参考資料 |

The guide ends with a navigation line: `← Previous phase | Lifecycle overview | Next phase →`.

## 5. Template Conventions (`templates/`)

Every template starts with a document control table and a revision history:

```markdown
| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-REQ-001 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | |
| Reviewers | |
| Approver | |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |
```

- Placeholders use double braces: `{{SYSTEM_NAME}}`.
- Writing guidance is a blockquote starting with `> 📝 **Guidance:**` (Japanese: `> 📝 **記入ガイド:**`). Authors delete guidance when the document is filled in.
- Sections are numbered (`## 1. Introduction`). Provide at least one example row in tables.
- Use Mermaid for diagrams (flowchart, sequence, ER, state, Gantt, C4-like flowcharts) and Network Sketcher for network diagrams (section 9).

## 6. Review Checklist Conventions (`checklists/`)

Checklists use one table per category with these columns:

```markdown
| ID | Check item | Priority | Result | Notes |
|---|---|---|---|---|
| REQ-01 | Every requirement has a unique ID and an owner. | Must | | |
```

- IDs use the phase prefix (`CON`, `REQ`, `BD`, `DD`, `IMP`, `UT`, `IT`, `EIT`, `PT`, `SEC`, `SIT`, `REL`, `OPS`, `PM`, or `AGL` for agile) and are never reused.
- Priority is `Must` or `Should`. Result is `OK`, `NG`, or `N/A`.
- Japanese files keep the same IDs and priorities (`Must` / `Should` stay in English).
- Each checklist ends with a "Review Record" section (date, reviewers, scope, defect count by severity, decision).

## 7. Writing Style

- Write short, direct sentences. Prefer tables and lists over long paragraphs.
- One H1 per file; do not skip heading levels.
- Leave a blank line around headings, lists, tables, and code fences. Always give fenced code blocks a language (`mermaid`, `text`, `yaml`, ...).
- In Mermaid, wrap labels that contain spaces, parentheses, or non-ASCII characters in double quotes: `A["Requirements (draft)"]`.
- Japanese files use natural Japanese as used in Japanese system integration projects (e.g. 要件定義書, 基本設計書, 単体テスト仕様書), not a word-for-word translation.

## 8. Pull Requests

1. Run `./scripts/check-translations.sh` and make sure every English file has a Japanese pair. If you changed a checklist, also run `node scripts/check-checklists.mjs`, which checks IDs and priorities. If you changed that script, run its tests with `node --test tests/*.test.mjs`.
2. Run `npx markdownlint-cli2 "**/*.md"` and fix the reported issues.
3. If you added a page, run `python3 scripts/build_site.py --strict` (after `pip install -r requirements-docs.txt`). New files appear in the site navigation automatically.
4. If you changed a network diagram, render it again (section 9) and commit the `.sketch.txt` source together with the SVG files.
5. Describe what changed and why, and link related issues.

## 9. Network Diagrams

Network diagrams (sites, devices, VLANs, subnets) are drawn with [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher), an Apache-2.0 tool that works without PowerPoint or Excel. Keep using Mermaid for system context, container, data flow, and trust boundary diagrams.

- The source is a text file named `<name>.sketch.txt` in a `network/` directory next to the document. It holds one Network Sketcher `add`, `rename`, or `delete` command per line; start from the [sample](phases/03-basic-design/templates/network/sample-network.sketch.txt).
- The script writes `<name>.l1.svg` (cabling), `<name>.l2.svg` (VLANs), and `<name>.l3.svg` (subnets). Limit the output with a comment such as `# layers: l1 l3`. Do not edit the SVG files by hand.
- After rendering, check in the diagram that your change is there. The script stops when Network Sketcher reports a failure, but some commands report success without changing anything, such as `rename area` with a misspelled area name.
- Use English device names, because both languages share the same SVG files. Describe each diagram in the image's alternative text in the language of the document.
- Rendering needs Python 3.12 or later (CI uses 3.14).
- Use private (RFC 1918) or documentation (RFC 5737) addresses only.

```bash
git clone --depth 1 --branch Ver3.1.2y https://github.com/cisco-open/network-sketcher ../network-sketcher
python3 -m venv ../network-sketcher-venv
../network-sketcher-venv/bin/pip install -r requirements-network.txt
NETWORK_SKETCHER_HOME=../network-sketcher ../network-sketcher-venv/bin/python scripts/render_network_diagrams.py
```

CI renders every source again and fails when a committed diagram is out of date. To move to a newer Network Sketcher version, update the version here and in `.github/workflows/network-diagrams.yml`, and render all diagrams again.
