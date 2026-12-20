# 論理データモデル定義書: {{SYSTEM_NAME}}

[English](data-model.md) | [日本語](data-model.ja.md)

| 項目 | 内容 |
|---|---|
| 文書 ID | {{PROJECT}}-BD-004 |
| 版数 | 0.1 |
| ステータス | ドラフト / レビュー中 / 承認済み |
| 作成者 | |
| レビュアー | |
| 承認者 | |
| 最終更新日 | YYYY-MM-DD |

## 改訂履歴

| 版数 | 日付 | 作成者 | 内容 |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | 初版作成 |

## 1. はじめに

> 📝 **記入ガイド:** 論理データモデルは、特定の DBMS に依存せずに業務エンティティ、属性、関連を記述する。画面ではなく業務概念をモデル化する。物理的な側面（テーブル名、インデックス、パーティション、DBMS 固有のデータ型）は詳細設計の物理データベース設計で定義する。

### 1.1 モデリング規約

| 項目 | 規約 |
|---|---|
| 表記法 | IE 記法（鳥の足、Mermaid `erDiagram`） |
| エンティティ名 | 単数形、UPPER_SNAKE_CASE（例: ORDER_LINE） |
| 属性名 | lower_snake_case。同じ意味の属性はエンティティ間で同じ名前にする |
| キー | PK = 主キー、FK = 外部キー、UK = 一意キー |
| 共通属性 | 全トランザクション系エンティティに created_at、created_by、updated_at、updated_by、version（楽観ロック）を持つ |

## 2. エンティティ一覧

| エンティティ ID | エンティティ | 説明 | 種別 | 想定件数（初期 / 年間増加） | 保存期間 | データオーナー |
|---|---|---|---|---|---|---|
| ENT-CUSTOMER | CUSTOMER | 契約法人顧客 | マスタ | 3,000 / +5% | 契約期間 + 5 年 | 営業部 |
| ENT-ADDRESS | DELIVERY_ADDRESS | 顧客の配送先 | マスタ | 9,000 / +5% | 顧客に準ずる | 営業部 |
| ENT-USER | CUSTOMER_USER | 顧客のログイン利用者 | マスタ | 6,000 / +10% | 削除後 1 年 | 営業部 |
| ENT-PRODUCT | PRODUCT | 販売商品（ERP から複製） | マスタ | 20,000 / +3% | 有効期間中 | ERP |
| ENT-ORDER | ORDER | 受注ヘッダー | トランザクション | 30,000 / +360,000 | 7 年 | 営業部 |
| ENT-ORDERLINE | ORDER_LINE | 受注明細 | トランザクション | 150,000 / +180 万 | 7 年 | 営業部 |
| ENT-APPROVAL | APPROVAL | 例外受注の承認 | トランザクション | - / +12,000 | 7 年 | 営業部 |

## 3. ER 図

```mermaid
erDiagram
    CUSTOMER ||--o{ DELIVERY_ADDRESS : "保有する"
    CUSTOMER ||--o{ CUSTOMER_USER : "所属させる"
    CUSTOMER ||--o{ ORDER : "発注する"
    CUSTOMER_USER ||--o{ ORDER : "入力する"
    DELIVERY_ADDRESS ||--o{ ORDER : "配送先となる"
    ORDER ||--|{ ORDER_LINE : "含む"
    PRODUCT ||--o{ ORDER_LINE : "注文される"
    ORDER ||--o| APPROVAL : "必要とする場合がある"

    CUSTOMER {
        string customer_code PK "顧客コード"
        string name "顧客名"
        string erp_code UK "ERP 顧客コード"
        decimal credit_limit "与信限度額"
        string status "状態"
    }
    DELIVERY_ADDRESS {
        string address_id PK "配送先 ID"
        string customer_code FK "顧客コード"
        string postal_code "郵便番号"
        string address "住所"
        boolean is_default "既定フラグ"
    }
    CUSTOMER_USER {
        string user_id PK "利用者 ID"
        string customer_code FK "顧客コード"
        string email UK "メールアドレス"
        string role "ロール"
    }
    PRODUCT {
        string product_code PK "商品コード"
        string name "商品名"
        decimal unit_price "単価"
        string status "状態"
    }
    ORDER {
        string order_no PK "受注番号"
        string customer_code FK "顧客コード"
        string user_id FK "入力者"
        string address_id FK "配送先"
        datetime ordered_at "受注日時"
        date requested_date "希望納期"
        string status "受注状態"
        decimal total_amount "合計金額"
        string erp_order_no "ERP 受注番号"
        int version "版数"
    }
    ORDER_LINE {
        string order_no PK, FK "受注番号"
        int line_no PK "明細番号"
        string product_code FK "商品コード"
        int quantity "数量"
        decimal unit_price "単価"
    }
    APPROVAL {
        string approval_id PK "承認 ID"
        string order_no FK "受注番号"
        string approver_id "承認者"
        string result "承認結果"
        datetime decided_at "判断日時"
    }
```

## 4. エンティティ定義

> 📝 **記入ガイド:** 本表をエンティティごとに複製する。ER 図では表現できない業務上の意味、ドメイン（許容値）、導出ルールを記録する。

### 4.1 ORDER（受注）

| No | 属性 | 論理名 | キー | ドメイン / 型 | 必須 | 説明 / ルール |
|---|---|---|---|---|---|---|
| 1 | order_no | 受注番号 | PK | コード: `ORD` + 数字 9 桁 | 要 | 登録時に採番。再利用しない |
| 2 | customer_code | 顧客コード | FK | コード（8） | 要 | 有効な顧客であること |
| 3 | ordered_at | 受注日時 | | タイムゾーン付き日時 | 要 | 送信時のサーバー時刻 |
| 4 | status | 受注状態 | | コード: ORDER_STATUS | 要 | コード定義を参照 |
| 5 | total_amount | 合計金額 | | 金額（12,0）、税込 | 要 | 明細の合計。端数処理は税法に従う |
| 6 | erp_order_no | ERP 受注番号 | | コード（15） | 否 | IF-001 成功後に設定 |
| 7 | version | 版数 | | 整数 | 要 | 楽観ロック用 |

## 5. コード定義

| コード種別 | 値 | 名称 | 説明 |
|---|---|---|---|
| ORDER_STATUS | 10 | 下書き | 保存済み、未送信 |
| ORDER_STATUS | 20 | 承認待ち | 与信限度額超過 |
| ORDER_STATUS | 30 | 確定 | 受付済み、ERP 連携待ち |
| ORDER_STATUS | 40 | 出荷済み | ERP で出荷済み |
| ORDER_STATUS | 90 | 取消 | 顧客または担当者が取消 |

## 6. データライフサイクルと CRUD マトリクス

> 📝 **記入ガイド:** CRUD マトリクスは、どの機能が各エンティティを登録（C）・参照（R）・更新（U）・削除（D）するかを示す。機能の漏れ（誰も更新しないエンティティなど）やデータオーナーの衝突を発見できる。

| 機能 / エンティティ | CUSTOMER | PRODUCT | ORDER | ORDER_LINE | APPROVAL |
|---|---|---|---|---|---|
| F-01 受注登録 | R | R | C | C | - |
| F-02 受注承認 | R | - | RU | R | C |
| F-03 日次受注集計 | R | R | R | R | R |
| バッチ 商品マスタ取込（IF-003） | - | CU | - | - | - |
| バッチ データ削除（7 年経過） | - | - | D | D | D |

## 7. データ分類

| エンティティ / 属性 | 分類 | 取扱い |
|---|---|---|
| CUSTOMER_USER.email | 個人情報 | 保存時暗号化。非本番環境ではマスキング |
| CUSTOMER.credit_limit | 社外秘 | SALES_ADMIN のみ参照可能 |

## 8. 未決事項

| ID | 内容 | 担当 | 期限 |
|---|---|---|---|
| OI-DM-01 | {{ISSUE}} | {{NAME}} | YYYY-MM-DD |
