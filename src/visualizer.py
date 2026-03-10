"""
visualizer.py
数値列ごとにヒストグラムを生成・保存するモジュール
"""

import matplotlib
matplotlib.use("Agg")  # GUI不要のバックエンドを使用（ファイル保存専用）
import matplotlib.pyplot as plt
import pandas as pd
import os


def plot_histograms(df: pd.DataFrame, numeric_cols: list, output_dir: str) -> list:
    """
    数値列ごとにヒストグラムを生成して output_dir に保存する。

    Parameters:
        df (pd.DataFrame): 分析対象のデータ
        numeric_cols (list): ヒストグラムを作成する列名のリスト
        output_dir (str): グラフ画像の保存先ディレクトリ

    Returns:
        list: 保存したグラフのファイルパスのリスト
    """
    os.makedirs(output_dir, exist_ok=True)
    saved_paths = []

    for col in numeric_cols:
        fig, ax = plt.subplots(figsize=(7, 4))

        # ヒストグラムを描画
        ax.hist(df[col].dropna(), bins=15, color="steelblue", edgecolor="white")
        ax.set_title(f"Histogram: {col}", fontsize=14)
        ax.set_xlabel(col)
        ax.set_ylabel("Count")
        ax.grid(axis="y", linestyle="--", alpha=0.7)

        # ファイル名はスペースをアンダースコアに変換して保存
        filename = f"hist_{col.replace(' ', '_')}.png"
        filepath = os.path.join(output_dir, filename)
        fig.tight_layout()
        fig.savefig(filepath)
        plt.close(fig)

        saved_paths.append(filepath)
        print(f"[INFO] グラフを保存しました: {filepath}")

    return saved_paths
