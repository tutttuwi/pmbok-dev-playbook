# PMBOK Dev Playbook

[English](README.md) | [日本語](README.ja.md)

PMBOK® ガイドに沿ってソフトウェア開発プロジェクトを進めるための、テキストのみで構成した日英対応のプレイブックです。企画・構想から運用までの各工程について、次の情報をまとめています。

- **進め方** — 開始・終了基準、作業内容、RACI、測定指標、よくある落とし穴をまとめた工程ガイド
- **ドキュメント雛形** — 各成果物をそのままコピーして使える Markdown テンプレート
- **レビュー観点リスト** — ID・優先度付きの具体的なレビュー観点と、レビュー記録欄

**Web サイトとして読む: <https://tutttuwi.github.io/pmbok-dev-playbook/ja/>**（日本語 / English）

すべて Markdown、[Mermaid](https://mermaid.js.org/)、[Marp](https://marp.app/) で記述しています。ネットワーク図は、テキストの元データから [Cisco Network Sketcher](https://github.com/cisco-open/network-sketcher) で SVG に描画しています。Excel・Word・PowerPoint などのバイナリファイルは使わないため、差分確認やプルリクエストでのレビューができ、ソースコードと同じようにバージョン管理できます。

## ライフサイクル全体像

```mermaid
flowchart TB
    subgraph DEFINE["定義"]
        direction LR
        P01["01 企画・構想"] --> P02["02 要求分析・要件定義"] --> P03["03 基本設計"] --> P04["04 詳細設計"]
    end
    subgraph BUILD["製造・検証"]
        direction LR
        P05["05 実装・開発"] --> P06["06 単体テスト"] --> P07["07 内部結合テスト"] --> P08["08 外部結合テスト"]
        P08 --> P09["09 性能テスト"] --> P10["10 脆弱性テスト"] --> P11["11 システム統合テスト"]
    end
    subgraph RUN["移行・運用"]
        direction LR
        P12["12 リリース"] --> P13["13 運用"]
    end
    DEFINE --> BUILD --> RUN
    PM["プロジェクトマネジメント (全工程)"] -.- DEFINE
    PM -.- BUILD
    PM -.- RUN
```

V字モデル、フェーズゲート、成果物マトリクスは [ライフサイクル概要](docs/lifecycle.ja.md) を参照してください。

## 工程一覧

| # | 工程 | ガイド | 主な雛形 | レビュー観点 |
|---|---|---|---|---|
| 01 | 企画・構想 | [ガイド](phases/01-concept/README.ja.md) | [企画書](phases/01-concept/templates/concept-proposal.ja.md)、[ビジネスケース](phases/01-concept/templates/business-case.ja.md)、[プロジェクト憲章](phases/01-concept/templates/project-charter.ja.md) | [観点リスト](phases/01-concept/checklists/review-checklist.ja.md) |
| 02 | 要求分析・要件定義 | [ガイド](phases/02-requirements/README.ja.md) | [要件定義書](phases/02-requirements/templates/requirements-definition.ja.md)、[非機能要件定義書](phases/02-requirements/templates/non-functional-requirements.ja.md)、[ユースケース記述](phases/02-requirements/templates/use-case-specification.ja.md)、[要件トレーサビリティマトリクス](phases/02-requirements/templates/requirements-traceability-matrix.ja.md) | [観点リスト](phases/02-requirements/checklists/review-checklist.ja.md) |
| 03 | 基本設計 | [ガイド](phases/03-basic-design/README.ja.md) | [基本設計書](phases/03-basic-design/templates/basic-design-document.ja.md)、[ADR](phases/03-basic-design/templates/architecture-decision-record.ja.md)、[画面設計書](phases/03-basic-design/templates/screen-specification.ja.md)、[インターフェース設計書](phases/03-basic-design/templates/interface-specification.ja.md)、[データモデル](phases/03-basic-design/templates/data-model.ja.md)、[ネットワーク設計書](phases/03-basic-design/templates/network-design.ja.md) | [観点リスト](phases/03-basic-design/checklists/review-checklist.ja.md) |
| 04 | 詳細設計 | [ガイド](phases/04-detailed-design/README.ja.md) | [詳細設計書](phases/04-detailed-design/templates/detailed-design-document.ja.md)、[API 仕様書](phases/04-detailed-design/templates/api-specification.ja.md)、[物理 DB 設計書](phases/04-detailed-design/templates/physical-database-design.ja.md)、[バッチ設計書](phases/04-detailed-design/templates/batch-job-design.ja.md) | [観点リスト](phases/04-detailed-design/checklists/review-checklist.ja.md) |
| 05 | 実装・開発 | [ガイド](phases/05-implementation/README.ja.md) | [コーディング規約](phases/05-implementation/templates/coding-standards.ja.md)、[開発ワークフロー](phases/05-implementation/templates/development-workflow.ja.md)、[環境構築手順書](phases/05-implementation/templates/environment-setup.ja.md) | [観点リスト](phases/05-implementation/checklists/review-checklist.ja.md) |
| 06 | 単体テスト | [ガイド](phases/06-unit-test/README.ja.md) | [計画書](phases/06-unit-test/templates/unit-test-plan.ja.md)、[仕様書](phases/06-unit-test/templates/unit-test-specification.ja.md)、[成績書](phases/06-unit-test/templates/unit-test-report.ja.md) | [観点リスト](phases/06-unit-test/checklists/review-checklist.ja.md) |
| 07 | 内部結合テスト | [ガイド](phases/07-integration-test/README.ja.md) | [計画書](phases/07-integration-test/templates/integration-test-plan.ja.md)、[仕様書](phases/07-integration-test/templates/integration-test-specification.ja.md)、[成績書](phases/07-integration-test/templates/integration-test-report.ja.md) | [観点リスト](phases/07-integration-test/checklists/review-checklist.ja.md) |
| 08 | 外部結合テスト | [ガイド](phases/08-external-integration-test/README.ja.md) | [計画書](phases/08-external-integration-test/templates/external-integration-test-plan.ja.md)、[IF テスト仕様書](phases/08-external-integration-test/templates/interface-test-specification.ja.md)、[成績書](phases/08-external-integration-test/templates/external-integration-test-report.ja.md) | [観点リスト](phases/08-external-integration-test/checklists/review-checklist.ja.md) |
| 09 | 性能テスト | [ガイド](phases/09-performance-test/README.ja.md) | [計画書](phases/09-performance-test/templates/performance-test-plan.ja.md)、[シナリオ](phases/09-performance-test/templates/performance-test-scenario.ja.md)、[報告書](phases/09-performance-test/templates/performance-test-report.ja.md) | [観点リスト](phases/09-performance-test/checklists/review-checklist.ja.md) |
| 10 | 脆弱性テスト | [ガイド](phases/10-security-test/README.ja.md) | [脅威モデル](phases/10-security-test/templates/threat-model.ja.md)、[計画書](phases/10-security-test/templates/security-test-plan.ja.md)、[脆弱性診断報告書](phases/10-security-test/templates/vulnerability-assessment-report.ja.md) | [観点リスト](phases/10-security-test/checklists/review-checklist.ja.md) |
| 11 | システム統合テスト | [ガイド](phases/11-system-integration-test/README.ja.md) | [計画書](phases/11-system-integration-test/templates/system-test-plan.ja.md)、[シナリオ](phases/11-system-integration-test/templates/system-test-scenario.ja.md)、[報告書](phases/11-system-integration-test/templates/system-test-report.ja.md) | [観点リスト](phases/11-system-integration-test/checklists/review-checklist.ja.md) |
| 12 | リリース | [ガイド](phases/12-release/README.ja.md) | [リリース計画書](phases/12-release/templates/release-plan.ja.md)、[リリース手順書](phases/12-release/templates/release-runbook.ja.md)、[リリースノート](phases/12-release/templates/release-notes.ja.md)、[運用引継書](phases/12-release/templates/operations-handover.ja.md) | [観点リスト](phases/12-release/checklists/review-checklist.ja.md)、[本番移行判定](phases/12-release/checklists/go-live-checklist.ja.md) |
| 13 | 運用 | [ガイド](phases/13-operations/README.ja.md) | [運用設計書](phases/13-operations/templates/operations-design.ja.md)、[サービスレベル定義書](phases/13-operations/templates/service-level-definition.ja.md)、[障害ポストモーテム](phases/13-operations/templates/incident-postmortem.ja.md)、[運用報告書](phases/13-operations/templates/operations-report.ja.md) | [観点リスト](phases/13-operations/checklists/review-checklist.ja.md) |

## 工程横断のプロジェクトマネジメント

全工程を通じて使う [プロジェクトマネジメント](management/README.ja.md) の雛形です。プロジェクトマネジメント計画書、WBS、スケジュール、ステークホルダー登録簿、コミュニケーション計画書、RACI、リスク登録簿、課題管理表、変更要求書、進捗報告書、議事録、品質マネジメント計画書、不具合管理ガイドライン、フェーズゲートレビュー記録、教訓（振り返り）、プロジェクト完了報告書を含みます。ゲート判定と健全性確認には [フェーズゲートチェックリスト](management/checklists/phase-gate-checklist.ja.md) と [プロジェクト健全性チェックリスト](management/checklists/project-health-checklist.ja.md) を使います。

## アジャイル・ハイブリッドのプロジェクト

[アジャイル版](agile/README.ja.md) では、13 工程をスクラムのイベントと作成物に対応付けています。[準備完了の定義（DoR）](agile/templates/definition-of-ready.ja.md)、[完成の定義（DoD）](agile/templates/definition-of-done.ja.md)（ストーリー・スプリント・リリースの 3 段階）、ユーザーストーリー、スプリント計画、スプリントレビュー、レトロスペクティブ、リリースバーンアップの雛形と、[スプリントレビュー観点リスト](agile/checklists/sprint-review-checklist.ja.md) を用意しています。

## 記入例

[AOMS の記入例](examples/aoms/README.ja.md) では、ERP と連携する B2B 受発注システムという架空のプロジェクトについて、プロジェクト憲章から本番稼働後の障害ポストモーテムまで 20 文書を記入しています。[記入例の一覧](examples/README.ja.md) も参照してください。

## 参照ドキュメント

| ドキュメント | 内容 |
|---|---|
| [ライフサイクル概要](docs/lifecycle.ja.md) | 工程の流れ、V字モデル、フェーズゲート、成果物マトリクス |
| [PMBOK 対応表](docs/pmbok-mapping.ja.md) | 原則・パフォーマンス領域・フォーカスエリアと各工程の対応 |
| [レビュープロセス](docs/review-process.ja.md) | レビューの計画と実施方法、重大度の定義、レビュー指標 |
| [テーラリングガイド](docs/tailoring.ja.md) | 規模、アジャイル／ハイブリッド、契約形態に応じた調整方法 |
| [用語集](docs/glossary.ja.md) | 英日用語対訳 |

## スライド（Marp）

| デッキ | 用途 |
|---|---|
| [プロセス概要](slides/process-overview.slides.ja.md) | 本プレイブックをチームに説明する |
| [キックオフ](slides/project-kickoff.slides.ja.md) | キックオフ会議の雛形 |
| [フェーズゲートレビュー](slides/phase-gate-review.slides.ja.md) | ゲート判定会議の雛形 |

[Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) 拡張機能か、次の CLI で表示できます。

```bash
npx @marp-team/marp-cli slides/project-kickoff.slides.ja.md --html -o kickoff.html
```

## 使い方

1. [ライフサイクル概要](docs/lifecycle.ja.md) と [テーラリングガイド](docs/tailoring.ja.md) を読み、プロジェクトに必要な工程・成果物・ゲートを決めます。
2. 必要な雛形をプロジェクトのリポジトリ（例: `docs/project/`）にコピーします。文書 ID と改訂履歴は残してください。
3. 各フェーズゲートの前に、工程のレビュー観点リストで成果物をレビューし、結果を [フェーズゲートレビュー記録](management/templates/phase-gate-review-record.ja.md) に残します。
4. 得られた教訓は Issue やプルリクエストで本プレイブックに還元します。

## 準拠と免責事項

- 構成は **PMBOK® ガイド 第8版**（6つの原則、7つのパフォーマンス領域、5つのフォーカスエリア）に沿っており、多くの組織で現在も使われている **第6版** の知識エリアとも対応付けています。詳細は [PMBOK 対応表](docs/pmbok-mapping.ja.md) を参照してください。
- 工程名は、日本のシステム開発で一般的なウォーターフォール／V字モデルの呼称に合わせています（IPA 共通フレームも参照）。アジャイルやハイブリッドへの適用は [テーラリングガイド](docs/tailoring.ja.md) で扱います。
- 本リポジトリはすべて独自に作成した解説であり、PMBOK® ガイドの本文は転載していません。PMI、PMBOK、PMP は Project Management Institute, Inc. の登録商標です。本プロジェクトは PMI とは関係がなく、PMI の承認も受けていません。

## Web サイトのビルド

サイトは [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) でビルドし、`main` への push のたびに GitHub Pages へ公開します。

```bash
pip install -r requirements-docs.txt
python3 scripts/build_site.py --serve
```

## コントリビュート

[CONTRIBUTING.ja.md](CONTRIBUTING.ja.md) を参照してください。英語のドキュメントには必ず日本語版（`*.ja.md`）が必要です。CI で `./scripts/check-translations.sh` により確認します。

## ライセンス

[MIT](LICENSE)
