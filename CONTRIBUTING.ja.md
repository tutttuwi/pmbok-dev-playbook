# コントリビューションガイド

[English](CONTRIBUTING.md) | [日本語](CONTRIBUTING.ja.md)

本プレイブックの改善にご協力いただきありがとうございます。本ガイドは、リポジトリ内のすべてのドキュメントが従う規約を定めるものである。内容の一貫性を保ち、レビューしやすく、日英両方で利用できる状態を維持することを目的とする。

## 1. 基本ルール

| ルール | 説明 |
|---|---|
| テキスト形式のみ | Markdown、[Marp](https://marp.app/)（スライド）、[Mermaid](https://mermaid.js.org/)（図）、[Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher)（ネットワーク図。9 章参照）を使う。`.xlsx`、`.docx`、`.pptx` や Network Sketcher のマスターファイル（`.nsm`）などのバイナリファイルはコミットしない。 |
| 日英ペア | 英語の `xxx.md` には、同じディレクトリに同じ構成・同じ ID の日本語版 `xxx.ja.md` を必ず用意する。 |
| 英語版が原本 | 英語版を正とする。英語版を変更した場合は、同じプルリクエストで日本語版も更新する。 |
| 規格本文を転載しない | PMBOK® ガイドなど著作権のある規格の本文を貼り付けない。概念は名称で参照し、自分の言葉で説明する。 |
| ベンダー中立 | ツール名は例示にとどめる。雛形は特定製品がなくても使えるようにする。 |

## 2. リポジトリ構成

```text
.
├── docs/                  # ライフサイクル概要、PMBOK 対応表、レビュープロセス、テーラリング、用語集
├── phases/
│   └── NN-<phase>/
│       ├── README.md      # 工程ガイド
│       ├── templates/     # ドキュメント雛形（工程の成果物）
│       └── checklists/    # 成果物のレビュー観点リスト
├── management/            # 工程横断のプロジェクトマネジメント雛形とチェックリスト
├── agile/                 # アジャイル・ハイブリッド版: スクラムとの対応、DoR/DoD、スプリント雛形
├── examples/              # 架空のプロジェクトの記入例
├── slides/                # Marp スライド
├── scripts/               # リポジトリ保守用スクリプト（日英ペアの確認など）
└── tests/                 # スクリプトのテスト
```

## 3. ファイル命名

- 小文字のケバブケースを使う: `requirements-definition.md`、`requirements-definition.ja.md`。
- Marp スライドは `.slides.md` を付ける: `project-kickoff.slides.md`、`project-kickoff.slides.ja.md`。
- すべてのファイルは H1 の直下に言語切替リンクを置く。

```markdown
# 要件定義書

[English](requirements-definition.md) | [日本語](requirements-definition.ja.md)
```

- スライド（`slides/`）は言語切替リンクを front matter の footer に置く。プロジェクトにコピーして使うスライド雛形では省略してよい。
- 英語版のリンク先は英語版、日本語版のリンク先は `.ja.md` とする。

## 4. 工程ガイドの構成（`phases/NN-*/README.md`）

工程ガイドは次の順で章を構成する。

| # | 英語見出し | 日本語見出し |
|---|---|---|
| 1 | Purpose | 目的 |
| 2 | PMBOK Alignment | PMBOK との対応 |
| 3 | Entry Criteria | 開始基準 |
| 4 | Inputs | インプット |
| 5 | Activities（Mermaid フローチャート付き） | 作業内容 |
| 6 | Deliverables（雛形へのリンク表） | 成果物 |
| 7 | Roles and Responsibilities (RACI) | 役割と責任（RACI） |
| 8 | Reviews and Quality Gate（終了基準） | レビューと品質ゲート（終了基準） |
| 9 | Metrics | 測定指標 |
| 10 | Common Pitfalls | よくある落とし穴 |
| 11 | Tailoring | テーラリング |
| 12 | References | 参考資料 |

末尾には `← 前工程 | ライフサイクル概要 | 次工程 →` のナビゲーション行を置く。

## 5. 雛形の規約（`templates/`）

すべての雛形は、文書管理表と改訂履歴から始める。

```markdown
| 項目 | 内容 |
|---|---|
| 文書 ID | {{PROJECT}}-REQ-001 |
| 版数 | 0.1 |
| ステータス | 作成中 / レビュー中 / 承認済 |
| 作成者 | |
| レビュー者 | |
| 承認者 | |
| 最終更新日 | YYYY-MM-DD |

## 改訂履歴

| 版数 | 日付 | 作成者 | 内容 |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | 初版作成 |
```

- プレースホルダーは二重波括弧で示す: `{{SYSTEM_NAME}}`。
- 記入ガイドは `> 📝 **記入ガイド:**`（英語版は `> 📝 **Guidance:**`）で始まる引用ブロックで書く。記入が終わったら削除する。
- 章には番号を振る（`## 1. はじめに`）。表には記入例を最低 1 行入れる。
- 図は Mermaid（フローチャート、シーケンス図、ER 図、状態遷移図、ガントチャートなど）で描く。ネットワーク図は Network Sketcher で描く（9 章）。

## 6. レビュー観点リストの規約（`checklists/`）

観点リストは、カテゴリごとに次の列を持つ表で構成する。

```markdown
| ID | 確認項目 | 優先度 | 結果 | 備考 |
|---|---|---|---|---|
| REQ-01 | すべての要件に一意の ID と責任者が設定されている。 | Must | | |
```

- ID は工程の接頭辞（`CON`、`REQ`、`BD`、`DD`、`IMP`、`UT`、`IT`、`EIT`、`PT`、`SEC`、`SIT`、`REL`、`OPS`、`PM`、アジャイルは `AGL`）を付け、再利用しない。
- 優先度は `Must` または `Should`、結果は `OK`、`NG`、`N/A` のいずれかとする。
- 日本語版も同じ ID・優先度を使う（`Must` / `Should` は英語のまま）。
- 観点リストの末尾には「レビュー記録」（実施日、レビュー者、対象範囲、重大度別の指摘件数、判定）を置く。

## 7. 文体

- 短く明確な文で書く。長い段落より表や箇条書きを優先する。
- H1 は 1 ファイルに 1 つとし、見出しレベルを飛ばさない。
- 見出し、リスト、表、コードブロックの前後には空行を入れる。コードブロックには必ず言語（`mermaid`、`text`、`yaml` など）を指定する。
- Mermaid では、空白・括弧・日本語を含むラベルを二重引用符で囲む: `A["要件定義書 (確定)"]`。
- 日本語版は直訳ではなく、日本のシステム開発で使われる自然な用語（要件定義書、基本設計書、単体テスト仕様書など）で書く。工程ガイドは「です・ます」調、雛形と観点リストは「である」調とする。

## 8. プルリクエスト

1. `./scripts/check-translations.sh` を実行し、すべての英語ファイルに日本語版があることを確認する。観点リストを変更した場合は、ID と優先度を検査する `node scripts/check-checklists.mjs` も実行する。このスクリプトを変更した場合は、`node --test tests/*.test.mjs` でテストする。
2. `npx markdownlint-cli2 "**/*.md"` を実行し、指摘を修正する。
3. ページを追加した場合は `pip install -r requirements-docs.txt` の後に `python3 scripts/build_site.py --strict` を実行する。新しいファイルはサイトのナビゲーションに自動で追加される。
4. ネットワーク図を変更した場合は描画し直し（9 章）、元データの `.sketch.txt` と SVG を一緒にコミットする。
5. 変更内容と理由を記載し、関連する Issue をリンクする。

## 9. ネットワーク図

ネットワーク図（拠点、機器、VLAN、サブネット）は [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher) で描く。Apache-2.0 ライセンスのツールで、PowerPoint や Excel がなくても動く。システムコンテキスト、コンテナ、データフロー、信頼境界の図には、引き続き Mermaid を使う。

- 元データは `<name>.sketch.txt` というテキストファイルで、文書の隣の `network/` ディレクトリに置く。Network Sketcher の `add`、`rename`、`delete` コマンドを 1 行に 1 つ書く。[サンプル](phases/03-basic-design/templates/network/sample-network.sketch.txt) を出発点にする。
- スクリプトは `<name>.l1.svg`（配線）、`<name>.l2.svg`（VLAN）、`<name>.l3.svg`（サブネット）を出力する。`# layers: l1 l3` のようなコメントで出力を絞れる。SVG ファイルは手で編集しない。
- 描画したら、変更が図に反映されたことを確かめる。Network Sketcher が失敗を報告すればスクリプトは止まるが、エリア名を誤記した `rename area` のように、何も変えずに成功と報告するコマンドもある。
- SVG は日英で共用するため、機器名は英語にする。図の内容は、画像の代替テキストに文書の言語で書く。
- 描画には Python 3.12 以降が必要になる（CI は 3.14 を使う）。
- アドレスは、プライベートアドレス（RFC 1918）か文書用アドレス（RFC 5737）だけを使う。

```bash
git clone --depth 1 --branch Ver3.1.2y https://github.com/cisco-open/network-sketcher ../network-sketcher
python3 -m venv ../network-sketcher-venv
../network-sketcher-venv/bin/pip install -r requirements-network.txt
NETWORK_SKETCHER_HOME=../network-sketcher ../network-sketcher-venv/bin/python scripts/render_network_diagrams.py
```

CI はすべての元データを描画し直し、コミットされた図が古ければ失敗する。Network Sketcher のバージョンを上げるときは、ここと `.github/workflows/network-diagrams.yml` のバージョンを更新し、すべての図を描画し直す。
