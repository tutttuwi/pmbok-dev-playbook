# API 仕様書: {{API_NAME}}

[English](api-specification.md) | [日本語](api-specification.ja.md)

| 項目 | 内容 |
|---|---|
| 文書 ID | {{PROJECT}}-DD-002 |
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

> 📝 **記入ガイド:** 機械可読な OpenAPI ファイル（例: `api/openapi.yaml`）を**正（Single Source of Truth）**とする。本書はその周辺の設計ルールと判断を説明するものである。全項目を本書に重複記載せず、リファレンスは OpenAPI ファイルから生成してリンクする。

## 1. 概要

| 項目 | 内容 |
|---|---|
| API 名 | {{API_NAME}} |
| OpenAPI ファイル | `api/openapi.yaml`（リポジトリ上のパス） |
| ベース URL | `https://api.example.com/v1` |
| 利用者 | Web 画面、モバイルアプリ、取引先システム |
| 方式 | HTTPS 上の REST、JSON（UTF-8） |
| 担当チーム | {{TEAM}} |

## 2. 共通ルール

| 項目 | ルール |
|---|---|
| 認証 | OAuth 2.0 Bearer トークン（JWT）。リソースごとのスコープ（`orders:read`、`orders:write`） |
| バージョニング | メジャーバージョンをパスに含める（`/v1`）。同一メジャー内は追加的変更のみ |
| 命名 | リソースは複数形の名詞、パスはケバブケース、JSON プロパティはキャメルケース |
| 日時 | オフセット付き ISO 8601（`2026-04-01T09:00:00+09:00`）。保存は UTC |
| ページング | カーソル方式: `?limit=50&cursor=...`。`limit` の上限は 200 |
| 冪等性 | リソースを作成する `POST` は `Idempotency-Key` を受け付け、24 時間以内の重複は初回結果を返す |
| レート制限 | クライアントごとに 100 リクエスト／分。超過時は `Retry-After` 付きで `429` |
| 相関 ID | `X-Request-Id` を受け取り応答に返す。未指定時は生成する |
| 廃止予告 | 削除の 6 か月以上前から `Deprecation`・`Sunset` ヘッダを返す |

## 3. エンドポイント一覧

| ID | メソッド | パス | 概要 | 認可スコープ | 冪等 | 要件 ID |
|---|---|---|---|---|---|---|
| API-ORD-001 | POST | `/orders` | 受注登録 | `orders:write` | キー指定時 | FR-031 |
| API-ORD-002 | GET | `/orders/{orderId}` | 受注照会 | `orders:read` | 冪等 | FR-032 |
| API-ORD-003 | GET | `/orders` | 受注検索 | `orders:read` | 冪等 | FR-033 |
| API-ORD-004 | POST | `/orders/{orderId}/cancel` | 受注取消 | `orders:write` | 冪等 | FR-034 |

## 4. エンドポイント仕様

> 📝 **記入ガイド:** OpenAPI ファイルだけでは伝わらない振る舞い（業務ルール、副作用、順序性、整合性）を持つエンドポイントについてのみ記載する。項目レベルの定義は OpenAPI に記載する。

### 4.1 API-ORD-001 受注登録

| 項目 | 内容 |
|---|---|
| メソッド／パス | `POST /orders` |
| 事前条件 | 顧客が有効であり、全商品が販売中である |
| 処理概要 | 明細チェック、在庫引当、決済与信、受注の永続化 |
| 事後条件 | 受注が `CONFIRMED` となり、`OrderPlaced` イベントが発行される |
| 副作用 | 在庫引当、決済与信 |
| タイムアウト（サーバー） | 10 秒（決済ゲートウェイ呼び出しは 5 秒） |
| 想定流量 | ピーク時 30 リクエスト／秒 |

| ステータス | 条件 | エラーコード |
|---|---|---|
| 201 | 登録成功 | — |
| 400 | 入力チェックエラー | ORD-E001 |
| 401 / 403 | トークンなし／スコープ不足 | AUTH-E001 / AUTH-E003 |
| 402 | 決済拒否 | ORD-E010 |
| 409 | 同一 `Idempotency-Key` で異なるリクエストボディ | ORD-E020 |
| 503 | 依存先が利用不可 | ORD-E900 |

### 4.2 OpenAPI 抜粋

```yaml
openapi: 3.1.0
info:
  title: Order API
  version: 1.0.0
paths:
  /orders:
    post:
      operationId: createOrder
      summary: Create an order
      security:
        - bearerAuth: [orders:write]
      parameters:
        - name: Idempotency-Key
          in: header
          required: true
          schema:
            type: string
            maxLength: 64
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrderRequest'
      responses:
        '201':
          description: Created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Order'
        '400':
          $ref: '#/components/responses/ValidationError'
components:
  schemas:
    CreateOrderRequest:
      type: object
      required: [customerId, lines]
      properties:
        customerId:
          type: string
          format: uuid
        lines:
          type: array
          minItems: 1
          maxItems: 50
          items:
            type: object
            required: [productId, quantity]
            properties:
              productId:
                type: string
              quantity:
                type: integer
                minimum: 1
                maximum: 99
```

## 5. エラーモデル

すべてのエラーは共通の形式で返す（RFC 9457 Problem Details 互換）。

```json
{
  "type": "https://api.example.com/errors/ORD-E001",
  "title": "Invalid quantity",
  "status": 400,
  "code": "ORD-E001",
  "detail": "quantity must be between 1 and 99",
  "instance": "/orders",
  "requestId": "9f1c2d3e-..."
}
```

> 📝 **記入ガイド:** エラー応答にスタックトレース、SQL、内部ホスト名を含めてはならない。

## 6. API ごとの非機能要件

| エンドポイント ID | 応答時間（p95） | スループット | 可用性 | データ分類 |
|---|---|---|---|---|
| API-ORD-001 | 800 ms 以内 | 30 rps | 99.9% | 機密（個人情報） |
| API-ORD-002 | 200 ms 以内 | 100 rps | 99.9% | 機密（個人情報） |

## 7. 変更管理と互換性

| 変更種別 | 例 | 同一メジャーバージョン内での可否 |
|---|---|---|
| 追加的変更 | 任意項目の追加、エンドポイントの追加 | 可 |
| 破壊的変更 | 項目削除、型変更、必須項目の追加 | 不可（新メジャーバージョンとする） |

- CI で契約差分ツールを実行し、リリース済み OpenAPI ファイルとの破壊的変更を検出する。
- リリースごとに変更履歴（Changelog）を公開する。

## 8. 未決事項

| No. | 内容 | 担当 | 期限 | 状態 |
|---|---|---|---|---|
| 1 | カーソルのエンコード方式を決定する（不透明な Base64） | テックリード | YYYY-MM-DD | 未完了 |
