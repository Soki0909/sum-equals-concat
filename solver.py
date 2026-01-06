import math


def find_sum_equals_concat_pairs(max_k_digits):
    """
    n から m までの和が、n と m を連結した値に等しいペア (n, m) を探索する。
    
    条件:
    - n と m は k 桁の数
    - Σ(i=n to m) i = concat(n, m)
    
    Args:
        max_k_digits (int): 探索する最大桁数
    
    Returns:
        list: (k, n, m, total_sum, diff) のタプルのリスト
              k: 桁数
              n: 開始値
              m: 終了値
              total_sum: n から m までの和（または連結値）
              diff: m - n
    """
    results = []

    for k in range(1, max_k_digits + 1):
        limit_m = 10 ** k
        lower_m = 10 ** (k - 1)
        term_10k = 10 ** k

        for n in range(1, limit_m):
            # 判別式 D = (2n - 1)^2 + 8n * 10^k
            D = (2 * n - 1) ** 2 + 8 * n * term_10k
            
            sqrt_D = math.isqrt(D)

            # D が完全平方数の場合のみ処理
            if sqrt_D * sqrt_D == D:
                # m = (1 + sqrt(D)) / 2
                # sqrt(D) は理論上必ず奇数になるため、2で割り切れる
                m = (1 + sqrt_D) // 2

                # m が k 桁の範囲内か判定
                if lower_m <= m < limit_m:
                    # 検算処理
                    # concat_val: n と m を連結した値
                    concat_val = n * term_10k + m
                    # total_sum: n から m までの和
                    total_sum = (n + m) * (m - n + 1) // 2

                    # 検算: 連結値と和が一致するか
                    if concat_val == total_sum:
                        diff = m - n
                        results.append((k, n, m, total_sum, diff))

    return results


def count_by_k_digits(results):
    """
    結果を桁数ごとにカウントする。
    
    Args:
        results (list): find_sum_equals_concat_pairs の返り値
    
    Returns:
        dict: {k: count} の辞書
    """
    counts = {}
    for k, n, m, total_sum, diff in results:
        counts[k] = counts.get(k, 0) + 1
    return counts
