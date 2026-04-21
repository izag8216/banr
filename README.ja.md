![banr](assets/banner.svg)

**[English](README.md)**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-107%20passing-brightgreen?style=flat-square)](tests/)

ターミナルからテキストをASCIIアートバナーに変換。11の内蔵フォント、カスタム塗りつぶし文字、ボーダー、8つの出力フォーマット。

```bash
banr render "MyTool" --font block --fill "#"
banr render "v1.0" --output python
banr compose --title "Tool" --subtitle "v1.0" --border double
```

## 特徴

- **11の内蔵フォント** -- block, slant, mini, shadow, digital, banner, simple, standard, thin, speed, star
- **カスタム塗りつぶし文字** -- `#`の代わりに任意の文字を使用
- **5つのボーダースタイル** -- single, double, rounded, star, hash
- **8つの出力フォーマット** -- plain, python, js, shell, html, markdown, c, css
- **Composeモード** -- タイトル + サブタイトル + ボーダーを1コマンドで
- **Previewモード** -- 全フォントで一括プレビュー
- **依存関係最小** -- clickのみ（フォントレンダリングは自前実装）

## インストール

```bash
pip install banr
```

[pipx](https://pypa.github.io/pipx/)を使用（CLIツールに推奨）:

```bash
pipx install banr
```

## クイックスタート

```bash
# デフォルトフォントでレンダリング
banr render "HELLO"

# フォント指定
banr render "HELLO" --font slant

# カスタム塗りつぶし文字
banr render "HELLO" --fill "@"

# Python docstring形式
banr render "MyApp v2.0" --output python

# ボーダー付きバナー作成
banr compose --title "MyApp" --subtitle "v1.0.0" --border double

# 全フォントプレビュー
banr preview "HELLO"

# フォント一覧
banr fonts

# 出力フォーマット一覧
banr formats

# ボーダースタイル一覧
banr borders
```

## コマンド

| コマンド | 説明 |
|---------|------|
| `banr render TEXT` | テキストをASCIIアートにレンダリング |
| `banr compose` | タイトル、サブタイトル、ボーダー付きバナー作成 |
| `banr preview TEXT` | 全フォントでプレビュー |
| `banr fonts` | 利用可能フォント一覧 |
| `banr formats` | 出力フォーマット一覧 |
| `banr borders` | ボーダースタイル一覧 |

## ライブラリとして使用

```python
from banr.renderer import render
from banr.formatters import format_output
from banr.composer import compose

# テキストをレンダリング
art = render("HELLO", font="block", fill="@")

# フォーマット付き出力
formatted = format_output("HELLO", output="python", font="block")

# バナー作成
banner = compose("MyApp", subtitle="v1.0", font="mini", border="double")
```

## 開発

```bash
git clone https://github.com/izag8216/banr.git
cd banr
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## ライセンス

MIT License - [LICENSE](LICENSE)を参照。
