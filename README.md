# AI Portfolio

---

## Data Auto Reporter

CSVやExcelファイルを読み込み、基本統計量の計算・グラフ生成・Markdownレポート出力を自動で行うツールです。

### フォルダ構成

```
ai-portfolio/
├── data/
│   └── sample.csv          # 入力データ
├── output/
│   ├── graphs/             # 生成されたヒストグラム画像
│   └── report.md           # 分析レポート（Markdown）
├── src/
│   ├── data_loader.py      # CSV / Excel 読み込み
│   ├── analyzer.py         # 基本統計量・欠損値の計算
│   ├── visualizer.py       # ヒストグラム生成
│   └── report_generator.py # Markdownレポート生成
├── main.py                 # メインスクリプト
└── requirements.txt        # 依存ライブラリ
```

### セットアップ

```bash
pip install -r requirements.txt
```

### 実行方法

```bash
python main.py
```

### 出力

| 出力先 | 内容 |
|--------|------|
| `output/graphs/` | 数値列ごとのヒストグラム画像（PNG） |
| `output/report.md` | データ概要・統計量・欠損値・グラフ一覧を含むMarkdownレポート |

### 対応ファイル形式

- CSV (`.csv`)
- Excel (`.xlsx`, `.xls`)
