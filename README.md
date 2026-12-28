# Sum Equals Concatenation Problem

このプロジェクトは、n から m までの和が、n と m を連結した値に等しくなるような k 桁の数のペア (n, m) を探索するプログラムです。

## 問題の定義

k 桁の正整数 n, m について、以下の条件を満たすペアを探索します：

$$\sum_{i=n}^{m} i = \text{concat}(n, m)$$

ここで、 $\text{concat}(n, m)$ は n と m を連結した値です。例えば、n=12, m=34 の場合、concat(12, 34) = 1234 となります。

## アルゴリズム

等差数列の和の公式より：

$$\frac{(n + m)(m - n + 1)}{2} = n \cdot 10^k + m$$

これを m について解くと、判別式 $D = (2n - 1)^2 + 8n \cdot 10^k$ が完全平方数である場合に解が存在します。

$$m = \frac{1 + \sqrt{D}}{2}$$

このアルゴリズムにより、各 k について効率的に全てのペアを見つけることができます。

## ファイル構成

- `solver.py`: コアロジック関数を含むモジュール
  - `find_sum_equals_concat_pairs(max_k_digits)`: ペアを探索する関数
  - `count_by_k_digits(results)`: 桁数ごとの個数を集計する関数
- `main.py`: CSV 形式で結果を出力するスクリプト
- `results_k8.csv`: k=1 から k=8 までの探索結果（実行済み）

## 使い方

### 基本的な使い方

```bash
python main.py
```

デフォルトでは k=6 まで探索し、結果を `results.csv` に出力します。

### オプション

```bash
python main.py -k 8 -o results_k8.csv
```

- `-k`, `--max-k-digits`: 探索する最大桁数（デフォルト: 6）
- `-o`, `--output`: 出力する CSV ファイル名（デフォルト: results.csv）

### ヘルプ

```bash
python main.py -h
```

## 出力形式

CSV ファイルには以下のカラムが含まれます：

- `k`: 桁数
- `n`: 開始値
- `m`: 終了値
- `sum`: n から m までの和（連結値と等しい）
- `diff`: m - n の差

## 探索結果（k=8 まで）

`results_k8.csv` には、k=1 から k=8 までの全てのペアが記録されています。

実行結果の統計：
- k=1: 2 ペア
- k=2: 5 ペア
- k=3: 4 ペア
- k=4: 10 ペア
- k=5: 8 ペア
- k=6: 56 ペア
- k=7: 8 ペア
- k=8: 39 ペア

合計: 132 ペア（k=8 まで）

## 計算時間

k の増加に伴い計算時間が増加します：
- k ≤ 6: 数秒程度
- k = 7: 数十秒程度
- k = 8: 数分程度
- k ≥ 9: より長時間の計算が必要

## ライセンス

[MIT License](LICENSE)
