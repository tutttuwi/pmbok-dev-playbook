# AOMS — あおぞら Web 受発注システム（記入例）

[English](README.md) | [日本語](README.ja.md)

> あおぞら商事株式会社、登場人物、数値はすべて架空のものです。本記入例は、1 つのプロジェクトを通じてプレイブックの雛形がどのように記入されるかを示します。

## 1. プロジェクト概要

| 項目 | 内容 |
|---|---|
| 組織 | あおぞら商事株式会社 — 業務用食材・資材の卸売会社 |
| 課題 | 約 800 社の顧客が FAX・メール・電話で発注し、営業事務 40 名が 1 日 1,200 件の受注を ERP に再入力している（月 240 時間、入力ミス率 3%） |
| 解決策 | AOMS: ERP および配送会社の出荷 API と連携する B2B Web 受発注システム |
| 期待効果 | BEN-01 手入力工数 月 240 → 40 時間、BEN-02 ミス率 3% → 0.5%、BEN-03 受注締め時刻 15:00 → 17:00 |
| 予算 | 1 億 8,000 万円（予備費 10% を含む） |
| ライフサイクル | ハイブリッド: 01〜03 は予測型、04〜07 は 2 週間スプリント × 8 回、08〜12 は予測型 |
| 主な役割 | スポンサー 佐藤、PM 高橋、業務責任者 伊藤、アーキテクト 渡辺、QA 小林、運用 山本、セキュリティ 中村、SI パートナー ミライシステムズ |

## 2. タイムライン

```mermaid
gantt
    title AOMS マイルストーン (架空)
    dateFormat YYYY-MM-DD
    axisFormat %Y-%m
    section 上流
    企画・構想                 :done, c, 2027-01-11, 2027-01-29
    G0 構想承認                :milestone, 2027-01-29, 0d
    要件定義                   :done, r, 2027-02-01, 2027-03-26
    G1 要件ベースライン        :milestone, 2027-03-26, 0d
    基本設計・詳細設計         :done, d, 2027-03-29, 2027-06-18
    G2 設計ベースライン        :milestone, 2027-06-18, 0d
    section 製造
    スプリント 1-8             :done, b, 2027-06-21, 2027-09-24
    G3 製造完了                :milestone, 2027-09-24, 0d
    section テスト
    外部結合・性能・脆弱性・システム統合テスト :done, t, 2027-09-27, 2027-12-17
    G4 テスト完了              :milestone, 2027-12-17, 0d
    section リリース
    本番移行判定 G5            :milestone, 2028-01-07, 0d
    本番切替                   :crit, 2028-01-09, 1d
    ハイパーケア               :h, 2028-01-11, 2028-02-10
    G6 プロジェクト終結        :milestone, 2028-02-25, 0d
```

## 3. 文書一覧

| 工程 | 文書 | 雛形 |
|---|---|---|
| 01 企画・構想 | [プロジェクト憲章](01-project-charter.ja.md) | [プロジェクト憲章](../../phases/01-concept/templates/project-charter.ja.md) |
| 01 企画・構想 | [ビジネスケース](01-business-case.ja.md) | [ビジネスケース](../../phases/01-concept/templates/business-case.ja.md) |
| 02 要求分析・要件定義 | [要件定義書（抜粋）](02-requirements-definition.ja.md) | [要件定義書](../../phases/02-requirements/templates/requirements-definition.ja.md) |
| 02 要求分析・要件定義 | [非機能要件定義書（抜粋）](02-non-functional-requirements.ja.md) | [非機能要件定義書](../../phases/02-requirements/templates/non-functional-requirements.ja.md) |
| 03 基本設計 | [基本設計書（抜粋）](03-basic-design-document.ja.md) | [基本設計書](../../phases/03-basic-design/templates/basic-design-document.ja.md) |
| 03 基本設計 | [ADR-001 ERP との非同期連携](03-adr-001-async-erp-integration.ja.md) | [アーキテクチャ決定記録](../../phases/03-basic-design/templates/architecture-decision-record.ja.md) |
| 03 基本設計 | [ネットワーク設計書（抜粋）](03-network-design.ja.md) | [ネットワーク設計書](../../phases/03-basic-design/templates/network-design.ja.md) |
| 04 詳細設計 | [API 仕様書（抜粋）](04-api-specification.ja.md) | [API 仕様書](../../phases/04-detailed-design/templates/api-specification.ja.md) |
| 06 単体テスト | [単体テスト成績書](06-unit-test-report.ja.md) | [単体テスト成績書](../../phases/06-unit-test/templates/unit-test-report.ja.md) |
| 08 外部結合テスト | [外部結合テスト成績書](08-external-integration-test-report.ja.md) | [外部結合テスト成績書](../../phases/08-external-integration-test/templates/external-integration-test-report.ja.md) |
| 09 性能テスト | [性能テスト報告書](09-performance-test-report.ja.md) | [性能テスト報告書](../../phases/09-performance-test/templates/performance-test-report.ja.md) |
| 10 脆弱性テスト | [脆弱性診断報告書](10-vulnerability-assessment-report.ja.md) | [脆弱性診断報告書](../../phases/10-security-test/templates/vulnerability-assessment-report.ja.md) |
| 11 システム統合テスト | [システム統合テスト報告書](11-system-test-report.ja.md) | [システム統合テスト報告書](../../phases/11-system-integration-test/templates/system-test-report.ja.md) |
| 12 リリース | [リリース手順書（抜粋）](12-release-runbook.ja.md) | [リリース手順書](../../phases/12-release/templates/release-runbook.ja.md) |
| 12 リリース | [本番稼働判定チェックリスト（記入済み）](12-go-live-checklist.ja.md) | [本番稼働判定チェックリスト](../../phases/12-release/checklists/go-live-checklist.ja.md) |
| 13 運用 | [障害ポストモーテム 2028-01-12](13-incident-postmortem.ja.md) | [インシデント ポストモーテム](../../phases/13-operations/templates/incident-postmortem.ja.md) |
| プロジェクトマネジメント | [リスク登録簿（G2 時点）](pm-risk-register.ja.md) | [リスク登録簿](../../management/templates/risk-register.ja.md) |
| プロジェクトマネジメント | [フェーズゲートレビュー記録 G1](pm-phase-gate-review-record-g1.ja.md) | [フェーズゲートレビュー記録](../../management/templates/phase-gate-review-record.ja.md) |
| プロジェクトマネジメント | [進捗報告書（システム統合テスト中）](pm-status-report-sit.ja.md) | [進捗報告書](../../management/templates/status-report.ja.md) |
| プロジェクトマネジメント | [プロジェクト完了報告書](pm-project-closure-report.ja.md) | [プロジェクト完了報告書](../../management/templates/project-closure-report.ja.md) |

## 4. ストーリーライン

次の流れを文書横断でたどると、プロジェクトマネジメントの実践がどうつながるかが分かります。

| 流れ | 参照先 |
|---|---|
| ERP の IF 仕様の提示遅延（リスク R-01 の顕在化） | リスク登録簿 → ADR-001（モックを使った非同期連携） → 外部結合テスト成績書 |
| 受注締め時刻を 17:00 に変更（変更要求 CR-003、+600 万円、+2 週間） | ビジネスケース（BEN-03） → 要件定義書（FR-ORD-003） → 進捗報告書 → 完了報告書 |
| 配送会社 API のタイムアウト後に出荷依頼が二重登録される不具合 | 外部結合テスト成績書 → API 仕様書（冪等キー） |
| 性能テスト 1 回目で受注一覧の p95 が 2.8 秒（インデックス不足、N+1 クエリ） | 性能テスト報告書 → 完了報告書の教訓 |
| 受注詳細 API の不適切な直接オブジェクト参照（IDOR） | 脆弱性診断報告書 → 本番稼働判定チェックリスト |
| 稼働 2 営業日目に ERP キューのコンシューマーが停止 | 障害ポストモーテム → 完了報告書 |

---

[← 記入例](../README.ja.md) | [README](../../README.ja.md)
