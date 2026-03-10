"""
analyzer.py
基本統計量と欠損値を計算するモジュール
"""

import pandas as pd


def get_basic_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    数値列の基本統計量を計算する。

    Parameters:
        df (pd.DataFrame): 分析対象のデータ

    Returns:
        pd.DataFrame: 基本統計量（count, mean, std, min, max など）
    """
    stats = df.describe()
    print("[INFO] 基本統計量を計算しました")
    return stats


def get_missing_values(df: pd.DataFrame) -> pd.Series:
    """
    各列の欠損値の数を計算する。

    Parameters:
        df (pd.DataFrame): 分析対象のデータ

    Returns:
        pd.Series: 列ごとの欠損値の数
    """
    missing = df.isnull().sum()
    print(f"[INFO] 欠損値を確認しました（合計欠損セル数: {missing.sum()}）")
    return missing


def get_numeric_columns(df: pd.DataFrame) -> list:
    """
    数値型の列名リストを返す。

    Parameters:
        df (pd.DataFrame): 分析対象のデータ

    Returns:
        list: 数値列の列名リスト
    """
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    print(f"[INFO] 数値列: {numeric_cols}")
    return numeric_cols
