# 詳細設計書: {{COMPONENT_NAME}}

[English](detailed-design-document.md) | [日本語](detailed-design-document.ja.md)

| 項目 | 内容 |
|---|---|
| 文書 ID | {{PROJECT}}-DD-001 |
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

## 1. はじめに

### 1.1 目的と対象範囲

> 📝 **記入ガイド:** 本書が対象とするサブシステム／コンポーネントと、明示的に対象外とする範囲を記載する。レビューしやすくするため、1 コンポーネントにつき 1 文書とする。

### 1.2 関連文書

| 文書 | ID／リンク | 関係 |
|---|---|---|
| 基本設計書 | {{PROJECT}}-BD-001 | 上位設計 |
| API 仕様書 | {{PROJECT}}-DD-002 | API の詳細仕様 |
| 物理データベース設計書 | {{PROJECT}}-DD-003 | 本コンポーネントが使用するテーブル |

## 2. コンポーネント概要

> 📝 **記入ガイド:** 責務を 3〜5 項目で要約する。コンポーネントの位置付けと依存先を示す。依存関係はレイヤー規約に従うこと（上位レイヤーへの参照・循環参照は禁止）。

```mermaid
flowchart LR
    UI["Web 画面"] --> API["受注 API<br/>(本コンポーネント)"]
    API --> SVC["受注サービス"]
    SVC --> REPO["受注リポジトリ"]
    SVC --> PAY["決済ゲートウェイクライアント"]
    REPO --> DB[("受注 DB")]
```

## 3. モジュール構成

| モジュール／パッケージ | レイヤー | 責務 | 依存先 |
|---|---|---|---|
| `order.api` | プレゼンテーション | HTTP ハンドラ、入力チェック、DTO 変換 | `order.application` |
| `order.application` | アプリケーション | ユースケース、トランザクション境界 | `order.domain` |
| `order.domain` | ドメイン | エンティティ、値オブジェクト、業務ルール | なし |
| `order.infrastructure` | インフラストラクチャ | DB アクセス、外部クライアント | `order.domain` |

## 4. クラス設計

> 📝 **記入ガイド:** 業務ロジックを持つクラス、または共有される契約となるクラスのみを記載する。DTO をすべて列挙する必要はない。各クラスが保証する不変条件を記述する。

```mermaid
classDiagram
    class Order {
        +OrderId id
        +CustomerId customerId
        +OrderStatus status
        +Money total
        +addLine(product, qty)
        +confirm()
        +cancel(reason)
    }
    class OrderLine {
        +ProductId productId
        +int quantity
        +Money unitPrice
        +subtotal() Money
    }
    class OrderRepository {
        <<interface>>
        +findById(OrderId) Order
        +save(Order)
    }
    class PlaceOrderUseCase {
        +execute(PlaceOrderCommand) OrderId
    }
    Order "1" *-- "1..*" OrderLine
    PlaceOrderUseCase --> OrderRepository
    PlaceOrderUseCase --> Order
```

| クラス | 責務 | 主な不変条件 |
|---|---|---|
| `Order` | 受注の集約ルート | 合計金額は明細小計の合計と一致する。ステータスは `confirm()`／`cancel()` 経由でのみ変化する |
| `PlaceOrderUseCase` | 在庫確認、決済与信、永続化の調停 | 単一トランザクションで実行する。コミット後に `OrderPlaced` を発行する |

## 5. 処理設計

### 5.1 シーケンス: 受注登録

```mermaid
sequenceDiagram
    autonumber
    participant C as クライアント
    participant A as 受注 API
    participant U as PlaceOrderUseCase
    participant R as OrderRepository
    participant P as 決済ゲートウェイ
    C->>A: POST /orders (Idempotency-Key)
    A->>A: 入力チェック
    A->>U: execute(command)
    U->>R: 在庫確認・引当
    U->>P: 決済与信
    alt 与信成功
        P-->>U: authId
        U->>R: save(受注 CONFIRMED)
        U-->>A: orderId
        A-->>C: 201 Created
    else 与信拒否
        P-->>U: declined
        U->>R: 引当解除
        U-->>A: PaymentDeclinedError
        A-->>C: 402 Payment Required
    end
```

### 5.2 処理ロジック

> 📝 **記入ガイド:** 複雑なロジックは手順または擬似コードで記述する。要件定義書の業務ルール ID を参照する。

| 手順 | ロジック | 業務ルール |
|---|---|---|
| 1 | 数量が 1 未満または 99 超の明細があればエラーとする | BR-012 |
| 2 | 顧客割引率を税抜金額に適用し、円未満を四捨五入する | BR-020 |

### 5.3 状態遷移

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> CONFIRMED: confirm()
    DRAFT --> CANCELLED: cancel()
    CONFIRMED --> SHIPPED: ship()
    CONFIRMED --> CANCELLED: 出荷前の cancel()
    SHIPPED --> [*]
    CANCELLED --> [*]
```

## 6. 横断的設計

| 関心事 | 設計方針 |
|---|---|
| トランザクション | ユースケース単位で 1 トランザクション。コミット前に呼び出した外部処理は失敗時に補償する |
| エラー処理 | ドメインエラーは API 層で HTTP ステータスに変換する。想定外エラーは相関 ID 付きで 500 を返す |
| ログ | 構造化 JSON。ユースケースの開始・終了を INFO で出力し、カード番号やトークンは出力しない |
| 排他制御 | `version` 列による楽観ロック。競合時は 1 回だけ再試行する |
| 設定 | タイムアウト・リトライ回数は外部設定化し、接続先をハードコードしない |
| セキュリティ | 認可は受注の所有者でアプリケーション層にて確認し、入力チェックは API 境界で行う |

## 7. エラー・例外設計

| エラーコード | 発生条件 | HTTP ステータス | メッセージキー | 再試行 |
|---|---|---|---|---|
| ORD-E001 | 数量が範囲外 | 400 | `order.quantity.invalid` | 不可 |
| ORD-E010 | 決済拒否 | 402 | `order.payment.declined` | 不可 |
| ORD-E900 | 決済ゲートウェイのタイムアウト | 503 | `system.unavailable` | 可（クライアント側） |

## 8. トレーサビリティ

| 要件 ID | 基本設計 ID | 設計要素（本書） |
|---|---|---|
| FR-031 | BD-SCR-005 | 5.1 受注登録、`PlaceOrderUseCase` |

## 9. 内部結合テストへの考慮事項

> 📝 **記入ガイド:** 内部結合テストで確認すべき内部インターフェース・結合ポイントと、必要なスタブを列挙する。

- `PlaceOrderUseCase` を実際の `OrderRepository` と、スタブ化した決済ゲートウェイ（承認／拒否／タイムアウト）で結合する。

## 10. 未決事項

| No. | 内容 | 担当 | 期限 | 状態 |
|---|---|---|---|---|
| 1 | 決済事業者とリトライ方針を確認する | テックリード | YYYY-MM-DD | 未完了 |
