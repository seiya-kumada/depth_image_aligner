# depth-image-aligner

入力ディレクトリ内の20枚の画像を名前順に読み込み、4行×5列の碁盤状に並べた1枚の画像を生成するコマンドラインアプリです。出力はJPEG形式で保存します。

## 依存関係

- Python 3.14+
- Pillow

## セットアップ

```bash
uv sync
```

## 使い方

```bash
uv run python src/align_images.py \
  --input_dir_path /path/to/input_dir \
  --output_dir_path /path/to/output_dir
```

出力ファイル名は入力ディレクトリ名と同じになります（例: `input_dir_name.jpg`）。

## 引数

- `--input_dir_path` : 入力ディレクトリのパス（20枚の画像が入っていること）
- `--output_dir_path` : 出力ディレクトリのパス

## 仕様メモ

- 画像は名前順（ファイル名の辞書順）で並べます。
- 20枚ちょうどであることを前提にチェックします。
- すべて同じサイズの画像であることを前提にチェックします。
