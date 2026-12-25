# 物理データベース設計書: {{DATABASE_NAME}}

[English](physical-database-design.md) | [日本語](physical-database-design.ja.md)

| 項目 | 内容 |
|---|---|
| 文書 ID | {{PROJECT}}-DD-003 |
| 版数 | 0.1 |
| ステータス | 作成中 / レビュー中 / 承認済み |
| 作成者 | |
| レビュアー | |
| 承認者 | |
| 最終更新日 | YYYY-MM-DD |

## 改訂履歴

| 版数 | 日付 | 作成者 | 内容 |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | 初版作成 |

> 📝 **記入ガイド:** 本書は基本設計の論理データモデルを具体的な DBMS に落とし込むものである。リポジトリ内のマイグレーションスクリプト（例: `db/migrations/`）を実行可能な正とし、本書はその背景となる設計判断を記録する。

## 1. データベース概要

| 項目 | 内容 |
|---|---|
| DBMS・バージョン | PostgreSQL 16（例） |
| 論理モデル参照 | {{PROJECT}}-BD-004 データモデル |
| スキーマ | `app`（アプリケーション）、`audit`（監査証跡）、`batch`（ワークテーブル） |
| 文字コード／照合順序 | UTF-8／コード値は `C`、名称は `ja-x-icu` |
| タイムゾーン | UTC で保存し、表示時に変換する |
| マイグレーションツール | Flyway／Liquibase／フレームワーク標準のマイグレーション（例） |

## 2. 命名規約

| オブジェクト | ルール | 例 |
|---|---|---|
| テーブル | スネークケース、複数形 | `orders`、`order_lines` |
| 列 | スネークケース | `customer_id`、`created_at` |
| 主キー | `pk_<テーブル>` | `pk_orders` |
| 外部キー | `fk_<テーブル>_<参照先テーブル>` | `fk_order_lines_orders` |
| 索引 | `ix_<テーブル>_<列>` | `ix_orders_customer_id_ordered_at` |
| 一意制約 | `uq_<テーブル>_<列>` | `uq_customers_email` |

## 3. ER 図

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : "発注する"
    ORDERS ||--|{ ORDER_LINES : "含む"
    PRODUCTS ||--o{ ORDER_LINES : "注文される"
    CUSTOMERS {
        uuid id PK
        varchar email UK
        varchar name
        timestamptz created_at
    }
    ORDERS {
        uuid id PK
        uuid customer_id FK
        varchar status
        numeric total_amount
        timestamptz ordered_at
        int version
    }
    ORDER_LINES {
        uuid order_id PK, FK
        int line_no PK
        varchar product_id FK
        int quantity
        numeric unit_price
    }
    PRODUCTS {
        varchar id PK
        varchar name
        numeric price
    }
```

## 4. テーブル定義

### 4.1 `orders`（受注）

| No. | 列名 | データ型 | NULL | 既定値 | 制約 | 説明 |
|---|---|---|---|---|---|---|
| 1 | `id` | `uuid` | 不可 | `gen_random_uuid()` | PK | 受注 ID |
| 2 | `customer_id` | `uuid` | 不可 | | FK → `customers.id` | 発注顧客 |
| 3 | `status` | `varchar(20)` | 不可 | `'DRAFT'` | CHECK（`DRAFT`、`CONFIRMED`、`SHIPPED`、`CANCELLED`） | 受注ステータス |
| 4 | `total_amount` | `numeric(12,0)` | 不可 | `0` | CHECK `>= 0` | 税込合計金額（円） |
| 5 | `ordered_at` | `timestamptz` | 不可 | `now()` | | 受注日時、パーティションキー |
| 6 | `version` | `integer` | 不可 | `0` | | 楽観ロック用 |
| 7 | `created_at`／`updated_at` | `timestamptz` | 不可 | `now()` | | 監査列 |

> 📝 **記入ガイド:** 金額には厳密な数値型を使用し、`float` は避ける。説明欄には単位（通貨、タイムゾーン）を明記する。

## 5. 索引設計

> 📝 **記入ガイド:** 索引は具体的なクエリから導出する。対象クエリ、想定頻度、選択性を記録する。索引を追加するたびに更新性能は低下する。

| 索引 | テーブル | 列 | 種類 | 対象クエリ／理由 | 頻度 |
|---|---|---|---|---|---|
| `ix_orders_customer_id_ordered_at` | `orders` | `customer_id`、`ordered_at DESC` | B-tree | 顧客別受注履歴（API-ORD-003） | ピーク 50 rps |
| `ix_orders_status_partial` | `orders` | `status`（`status = 'CONFIRMED'` の部分索引） | 部分 B-tree | 出荷バッチの対象抽出 | 10 分ごと |
| `order_lines.product_id` の FK 索引 | `order_lines` | `product_id` | B-tree | FK 結合・削除時チェック | 低 |

## 6. 容量見積りとパーティション

| テーブル | 初期件数 | 月間増加件数 | 1 行サイズ | 5 年後サイズ | 保存期間 |
|---|---|---|---|---|---|
| `orders` | 2,000,000 | 300,000 | 200 B | 約 4 GB | 7 年（法定） |
| `order_lines` | 6,000,000 | 900,000 | 120 B | 約 7 GB | 7 年 |

| テーブル | 方式 | キー | 単位 | 運用 |
|---|---|---|---|---|
| `orders` | レンジパーティション | `ordered_at` | 月次 | 3 か月先までのパーティションをバッチで事前作成し、7 年超のパーティションは切り離してアーカイブする |

## 7. 制約と整合性

- 参照整合性は外部キーで担保する。ただしサービス間の参照は ID のみ保持する。
- 業務上の一意性（例: メールアドレス）は、アプリケーションだけでなく一意制約でも担保する。
- `ON DELETE` は原則 `RESTRICT` とし、`order_lines` のような純粋な子テーブルに限り `CASCADE` とする。
- 論理削除／物理削除の方針: {{POLICY}}。個人情報の削除依頼は {{PROCESS}} で対応する。

## 8. セキュリティとデータ保護

| 項目 | 設計 |
|---|---|
| 接続アカウント | 権限を分離する: マイグレーション用オーナー、アプリケーション用（DML のみ）、参照用（レポート） |
| 暗号化 | ストレージの保存時暗号化。`{{SENSITIVE_COLUMNS}}` は列単位で暗号化する |
| マスキング | 本番以外の環境へのコピーでは個人情報をマスキングする |
| 監査 | DDL と特権アクセスをログに記録し、データ変更履歴は `audit` スキーマに保持する |

## 9. マイグレーション方針

| 項目 | ルール |
|---|---|
| バージョン管理 | 変更ごとに前進用マイグレーションファイルを 1 つ作成し、順番に適用する。適用済みファイルは修正しない |
| ロールバック | 原則は修正マイグレーションで前進する。リスクの高い変更はテスト済みのダウンスクリプトを用意する |
| 無停止変更 | Expand and Contract: NULL 許容列を追加 → バッチで値を移行 → コード切替 → 制約追加 → 後続リリースで旧列削除 |
| 大量データ変更 | 小分け（例: 1 万件ごとにコミット）にし、ピーク時間帯を避けて実行する |
| 検証 | CI で空のデータベースに対して実行し、リリース前に本番相当サイズのコピーでも実行する |
| 初期データ | マスタデータはバージョン管理されたシードスクリプトで投入する。旧システムからのデータ移行は別途移行計画で扱う |

```mermaid
flowchart LR
    A["NULL 許容列を追加<br/>(リリース N)"] --> B["バッチで値を移行"]
    B --> C["アプリが新旧両列に<br/>書き込み"]
    C --> D["読み込みを新列に<br/>切替 (N+1)"]
    D --> E["NOT NULL 制約を<br/>追加"]
    E --> F["旧列を削除<br/>(N+2)"]
```

## 10. バックアップとリカバリ

| 項目 | 内容 |
|---|---|
| バックアップ方式 | 日次フルバックアップ＋WAL の継続アーカイブ |
| RPO／RTO | 5 分／1 時間（非機能要件より） |
| リストア訓練 | 四半期ごとに実施し、結果を記録する |

## 11. 未決事項

| No. | 内容 | 担当 | 期限 | 状態 |
|---|---|---|---|---|
| 1 | 取消済み受注の保存期間を確認する | 業務オーナー | YYYY-MM-DD | 未完了 |
