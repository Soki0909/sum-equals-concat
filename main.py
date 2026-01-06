import csv
import argparse
from solver import find_sum_equals_concat_pairs, count_by_k_digits


def main():
    parser = argparse.ArgumentParser(
        description='n から m までの和が n と m を連結した値に等しいペアを探索し、CSV 形式で出力する'
    )
    parser.add_argument(
        '-k', '--max-k-digits',
        type=int,
        default=6,
        help='探索する最大桁数（デフォルト: 6）'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='results.csv',
        help='出力する CSV ファイル名（デフォルト: results.csv）'
    )
    
    args = parser.parse_args()
    
    print(f"探索中: k = 1 から {args.max_k_digits} まで...")
    results = find_sum_equals_concat_pairs(args.max_k_digits)
    
    # CSV ファイルに出力
    with open(args.output, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['k', 'n', 'm', 'sum', 'diff'])
        for k, n, m, total_sum, diff in results:
            writer.writerow([k, n, m, total_sum, diff])
    
    print(f"\n結果を {args.output} に出力しました。")
    print(f"合計 {len(results)} ペア見つかりました。")
    
    # 桁数ごとの個数を表示
    counts = count_by_k_digits(results)
    print("\n桁数ごとの個数:")
    for k in range(1, args.max_k_digits + 1):
        count = counts.get(k, 0)
        print(f"  k={k}: {count} ペア")


if __name__ == "__main__":
    main()