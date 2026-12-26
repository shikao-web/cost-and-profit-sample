# 原価計算システム（学習用）
## 1. 背景・目的
私は原価計算の学習をしており、原価計算の内容を理解するために、簡単な原価計算のシステムを構築しました。特に、実際に手を動かしてプログラミングすることで、特に払い出し単価の計算方法を理解を深めることを目的としています。

## 2. システムの概要
本システムの設計は、以下の機能に基づいています。
- データのCRUD
- 払い出し単価計算

## 3. システム設計
### 3.1. ディレクトリ構成
```
cost-and-profit-sample/
├── src/
│   ├── app.py
│   ├── calc.py
│   ├── type_convert.py
│   ├── CompressedQueue.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── new_record.html
│   │   ├── edit_record.html
│   │   ├── calculate_unit_price.html
│   │   └── error.html
│   └── static/
│       └── css/
├── requirements.txt
├── README.md
└── docs/
```
### 3.2. ルート
| ルート | 機能 |
|--------|------|
| `/dashboard` | ダッシュボード |
| `/dashboard/new` | 新規レコード追加 |
| `/dashboard/<int:record_id>/edit` | レコード編集 |
| `/calculate/unit_price` | 払い出し単価計算ページ |

### 3.3. データ構造
データは、以下のような構造です。
- ID
- 原価の名称
- カテゴリ
- 日付
- 数量
- 単位
- 単価
- 金額
- 編集
- 削除


## 4. 実装内容
`src/`ディレクトリ内の`app.py`にて、Flaskを用いたWebアプリケーションとして実装しています。ユーザーはブラウザを通じてデータを入力し、計算結果を確認することができます。

また、演習用のスクリプトは`calc.py`にて実装しており、`app.py`から呼び出すことで、計算処理を行っています。

以下では、`calc.py`の主要なコードについて説明します。
### 4.1. 払い出し単価計算（先入先出法）
以下のコードでは、先入先出法（FIFO）による払い出し単価の計算を行っています。まず、開始時点の在庫数量と単価を基に、受入れと払出しのデータを順に処理していきます。アルゴリズムはキューを用いており、受入れた単価を順にキューに追加し、払出しの際にはキューから先頭の単価を取り出して計算します。
```python
# 先入先出法
fifo_cost = 0
fifo_calc_queue = CompressedQueue()
for i in range(start_quantity):
    fifo_calc_queue.push(fifo_start_unit_price)
for row in current_rows:
    if row["category"] == "直接材料費（受入）":
        for i in range(type_convert.to_int(row["quantity"])):
            fifo_calc_queue.push(row["unit_price"],)
    elif row["category"] == "直接材料費（払出）":
        for i in range(type_convert.to_int(row["quantity"])):
            fifo_cost += fifo_calc_queue.pop()

fifo_inventory_amount = fifo_start_amount + total_received_amount["total_amount"] - fifo_cost
```
### 4.2. 払い出し単価計算（移動平均法）
以下のコードでは、移動平均法による払い出し単価の計算を行っています。まず、開始時点の在庫数量と金額を基に、受入れと払出しのデータを順に処理していきます。アルゴリズムは、受入れた金額と数量を累積し、払出しの際には累積した金額と数量から平均単価を計算して払い出し単価を求めます。
```python
# 移動平均法
moving_average_cost = 0
amount_total = moving_average_start_amount
quantity_total = start_quantity
for row in current_rows:
    if row["category"] == "直接材料費（受入）":
        amount_total += row["amount"]
        quantity_total += row["quantity"]
    elif row["category"] == "直接材料費（払出）":
        if quantity_total > 0:
            moving_average_cost += (amount_total / quantity_total) * row["quantity"]
            amount_total -= (amount_total / quantity_total) * row["quantity"]
            quantity_total -= row["quantity"]

moving_average_amount = moving_average_start_amount + total_received_amount["total_amount"] - moving_average_cost
```


## 5. 動作確認
### 5.1 通常の入力結果
![通常の入力結果](./img/success_input.png)

### 5.2 異常な入力結果
![異常な入力結果](./img/faild_input.png)

### 5.3 計算結果
![計算結果](./img/calc_result_comparison.png)


## 6. 開発過程
以下のURLに、開発履歴があります。

[https://github.com/shikao-web/cost-and-profit-sample/commits/main/](https://github.com/shikao-web/cost-and-profit-sample/commits/main/)

## 7. 生成AIの利用
生成AIは、GitHub Copilotを利用して、コードの補完や提案を受けながら開発を進めました。しかし、`src/calc.py`の計算ロジックについては、生成AIの機能をオフにして自力した後、GitHub Copilot/ChatGPTの提案を参考にしてコードを改善しました。特に、計算ロジックの正確性を確認するために、生成AIの提案を慎重に検討し、必要に応じて修正を加えました。

## 8. 考察・まとめ
今回は原価計算の学習のために、簡単な原価計算システムを構築しました。しかし、試験対策として原価計算を学ぶのに比べ、今回のように実際にプログラミングを通じて原価計算のロジックを理解することはより難しかったです。試験では決められた手順に従って計算することが求められます。しかし、プログラミングでは計算の手順を自分で設計する必要があります。そのため、より深いところまで理解が必要であると感じました。


