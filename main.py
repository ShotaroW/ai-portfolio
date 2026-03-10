"""
main.py
Data Auto Reporter のメインスクリプト
すべての処理をここから呼び出す。

実行方法:
    python main.py
"""

import sys
import os

# src フォルダをインポートパスに追加
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from data_loader import load_file
from analyzer import get_basic_stats, get_missing_values, get_numeric_columns
from visualizer import plot_histograms
from report_generator import generate_report

# ---- パス設定 ----
INPUT_FILE = "data/sample.csv"          # 読み込むファイル
GRAPH_DIR = "output/graphs"             # グラフの保存先
REPORT_PATH = "output/report.md"        # レポートの保存先


def main():
    print("=" * 50)
    print("  Data Auto Reporter")
    print("=" * 50)

    # 1. データ読み込み
    print("\n[STEP 1] データを読み込んでいます...")
    df = load_file(INPUT_FILE)

    # 2. 基本分析
    print("\n[STEP 2] データを分析しています...")
    stats = get_basic_stats(df)
    missing = get_missing_values(df)
    numeric_cols = get_numeric_columns(df)

    # 3. グラフ生成
    print("\n[STEP 3] グラフを生成しています...")
    graph_paths = plot_histograms(df, numeric_cols, GRAPH_DIR)

    # 4. レポート生成
    print("\n[STEP 4] レポートを生成しています...")
    generate_report(df, stats, missing, graph_paths, REPORT_PATH)

    print("\n" + "=" * 50)
    print("  完了しました！")
    print(f"  グラフ保存先  : {GRAPH_DIR}/")
    print(f"  レポート保存先: {REPORT_PATH}")
    print("=" * 50)


if __name__ == "__main__":
    main()
