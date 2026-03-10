"""
report_generator.py
分析結果を Markdown 形式のレポートとして出力するモジュール
"""

import pandas as pd
import os
from datetime import datetime


def generate_report(
    df: pd.DataFrame,
    stats: pd.DataFrame,
    missing: pd.Series,
    graph_paths: list,
    output_path: str,
) -> None:
    """
    分析結果を Markdown レポートとして保存する。

    Parameters:
        df (pd.DataFrame): 元データ
        stats (pd.DataFrame): 基本統計量
        missing (pd.Series): 欠損値の数
        graph_paths (list): 生成したグラフのパスリスト
        output_path (str): レポートの保存先パス
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    lines = []

    # タイトルと日時
    lines.append("# データ分析レポート")
    lines.append("")
    lines.append(f"**生成日時:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    # データ概要
    lines.append("## データ概要")
    lines.append("")
    lines.append(f"- **行数:** {len(df)}")
    lines.append(f"- **列数:** {len(df.columns)}")
    lines.append("")

    # 列名一覧
    lines.append("## 列名一覧")
    lines.append("")
    for col in df.columns:
        dtype = str(df[col].dtype)
        lines.append(f"- `{col}` （型: {dtype}）")
    lines.append("")

    # 欠損値
    lines.append("## 欠損値")
    lines.append("")
    lines.append("| 列名 | 欠損値数 |")
    lines.append("|------|----------|")
    for col, count in missing.items():
        lines.append(f"| {col} | {count} |")
    lines.append("")
    lines.append(f"**合計欠損セル数:** {missing.sum()}")
    lines.append("")

    # 基本統計量
    lines.append("## 基本統計量")
    lines.append("")

    # ヘッダー行
    cols = ["統計量"] + list(stats.columns)
    lines.append("| " + " | ".join(cols) + " |")
    lines.append("| " + " | ".join(["---"] * len(cols)) + " |")

    # 各統計行
    for idx in stats.index:
        row = [idx] + [f"{v:.2f}" for v in stats.loc[idx]]
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    # グラフ一覧
    lines.append("## 生成グラフ一覧")
    lines.append("")
    if graph_paths:
        for path in graph_paths:
            # output/report.md からの相対パスに変換
            rel_path = os.path.relpath(path, os.path.dirname(output_path))
            filename = os.path.basename(path)
            lines.append(f"### {filename}")
            lines.append("")
            lines.append(f"![{filename}]({rel_path})")
            lines.append("")
    else:
        lines.append("グラフは生成されませんでした。")
        lines.append("")

    # ファイルへ書き込み
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[INFO] レポートを保存しました: {output_path}")
