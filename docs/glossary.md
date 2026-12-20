# Glossary

[English](glossary.md) | [日本語](glossary.ja.md)

English–Japanese terminology used in this playbook. Japanese terms follow common usage in Japanese system integration projects.

## 1. Project Management

| English | Japanese | Description |
|---|---|---|
| Acceptance criteria | 受入れ基準 | Conditions a deliverable must satisfy to be accepted by the customer or user |
| Baseline | ベースライン | An approved version of scope, schedule, cost, or a document, changed only through change control |
| Business case | ビジネスケース | Justification of the project in terms of benefits, costs, and risks |
| Change control board (CCB) | 変更管理委員会 | Group that approves or rejects change requests |
| Critical path | クリティカルパス | Longest chain of dependent activities; determines the shortest possible duration |
| Earned value management (EVM) | アーンドバリューマネジメント | Technique that compares planned value, earned value, and actual cost (SPI, CPI) |
| Focus area | フォーカスエリア | PMBOK Eighth Edition grouping of work: Initiating, Planning, Executing, Monitoring and Controlling, Closing |
| Issue | 課題 | A current problem that needs a decision or action (a risk that has occurred) |
| Lessons learned | 教訓 | Knowledge gained during the project, recorded for future projects |
| Milestone | マイルストーン | Significant point or event with zero duration |
| Performance domain | パフォーマンス領域 | PMBOK group of related activities critical to delivering outcomes |
| Phase gate | フェーズゲート | Decision point at the end of a phase to continue, modify, or stop |
| Project charter | プロジェクト憲章 | Document that formally authorizes the project and the PM's authority |
| RACI | RACI | Responsible, Accountable, Consulted, Informed — responsibility assignment |
| Risk | リスク | Uncertain event that may affect objectives positively (opportunity) or negatively (threat) |
| Risk register | リスク登録簿 | List of identified risks with analysis, responses, and owners |
| Stakeholder | ステークホルダー | Person or organization affected by or able to affect the project |
| Steering committee | ステアリングコミッティ | Senior decision-making body overseeing the project |
| Tailoring | テーラリング | Deliberate adaptation of the approach and deliverables to the context |
| Work breakdown structure (WBS) | WBS（作業分解構成図） | Hierarchical decomposition of the total scope into work packages |

## 2. Requirements and Design

| English | Japanese | Description |
|---|---|---|
| Architecture decision record (ADR) | アーキテクチャ決定記録 | Short record of an architecture decision, its context, and consequences |
| Basic design | 基本設計（外部設計） | Design visible from outside the system: screens, reports, external interfaces, architecture, logical data |
| Detailed design | 詳細設計（内部設計） | Internal design: modules, classes, processing logic, physical data |
| Functional requirement | 機能要件 | What the system must do |
| Non-functional requirement (NFR) | 非機能要件 | Quality attributes and constraints: performance, availability, security, operability, etc. |
| Requirements traceability matrix (RTM) | 要件トレーサビリティマトリクス | Table linking requirements to design, code, and tests |
| Use case | ユースケース | Description of how an actor achieves a goal with the system |
| Interface specification | インターフェース設計書（IF 設計書） | Definition of data exchanged with another system: protocol, format, items, timing, errors |
| Logical / physical data model | 論理／物理データモデル | Entity model independent of the DBMS / implementation model including tables and indexes |

## 3. Testing

| English | Japanese | Description |
|---|---|---|
| Unit test | 単体テスト | Test of the smallest testable unit (function, class, module) |
| Integration test (internal) | 内部結合テスト | Test of interactions between components inside the system |
| External integration test | 外部結合テスト | Test of interfaces with external systems and subsystems |
| System integration test | システム統合テスト（総合テスト） | End-to-end test of the whole system in a production-like environment |
| User acceptance test (UAT) | 受入れテスト（ユーザー受入れテスト） | Test by users or the customer to confirm the system meets business needs |
| Performance test | 性能テスト | Test of response time, throughput, and resource usage under load |
| Vulnerability test / security test | 脆弱性テスト（脆弱性診断） | Test to find security weaknesses: SAST, DAST, SCA, penetration test |
| Regression test | 回帰テスト（デグレードテスト） | Test that changes did not break existing behavior |
| Test basis | テストベース | Documents or knowledge from which test cases are derived |
| Coverage (statement / branch) | カバレッジ（C0 / C1） | Ratio of statements / branches executed by tests |
| Stub / driver | スタブ／ドライバ | Substitute for a called component / caller component during testing |
| Defect density | 欠陥密度（バグ密度） | Defects per size unit (e.g. per KLOC or per page) |
| Reliability growth curve | 信頼度成長曲線（バグ曲線） | Cumulative defects over time, used to judge convergence |
| Entry / exit criteria | 開始基準／終了基準 | Conditions to start / finish an activity |

## 4. Release and Operations

| English | Japanese | Description |
|---|---|---|
| Cutover | 本番切替（カットオーバー） | Switching from the old system or state to the new one in production |
| Go / No-Go decision | 本番移行判定 | Formal decision whether to release to production |
| Runbook | 手順書（ランブック） | Step-by-step operational procedure |
| Rollback | 切り戻し（ロールバック） | Returning to the previous version after a failed release |
| Hypercare | ハイパーケア | Period of intensified support right after go-live |
| Service level agreement (SLA) | サービスレベル合意（SLA） | Agreed service targets between provider and customer |
| Service level objective (SLO) | サービスレベル目標（SLO） | Internal target for a service level indicator |
| Service level indicator (SLI) | サービスレベル指標（SLI） | Measured value of service behavior, e.g. success rate, latency |
| Error budget | エラーバジェット | Allowed unreliability (1 − SLO) used to balance change and stability |
| Incident | インシデント | Unplanned interruption or degradation of a service |
| Problem | 問題 | Cause or potential cause of one or more incidents |
| Postmortem | ポストモーテム（障害振り返り） | Blameless analysis of an incident to learn and prevent recurrence |

---

[← Tailoring](tailoring.md) | [README](../README.md)
