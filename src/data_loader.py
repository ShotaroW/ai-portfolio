"""
data_loader.py
CSV または Excel ファイルを読み込むモジュール
"""

import pandas as pd
import os


def load_file(file_path: str) -> pd.DataFrame:
    """
    指定されたファイルパスから CSV または Excel を読み込む。

    Parameters:
        file_path (str): 読み込むファイルのパス

    Returns:
        pd.DataFrame: 読み込んだデータ
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"ファイルが見つかりません: {file_path}")

    # 拡張子で読み込み方法を切り替える
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".csv":
        df = pd.read_csv(file_path)
        print(f"[INFO] CSVファイルを読み込みました: {file_path}")
    elif ext in (".xlsx", ".xls"):
        df = pd.read_excel(file_path)
        print(f"[INFO] Excelファイルを読み込みました: {file_path}")
    else:
        raise ValueError(f"対応していないファイル形式です: {ext}")

    print(f"[INFO] 行数: {len(df)}, 列数: {len(df.columns)}")
    return df
