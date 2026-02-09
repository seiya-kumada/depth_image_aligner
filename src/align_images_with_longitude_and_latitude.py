#!/usr/bin/env python3
"""経度・緯度グリッドに画像を配置する。"""

import argparse
from pathlib import Path

from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser(description="経度・緯度グリッドに画像を配置する")
    parser.add_argument("--input_dir_path", required=True, help="入力画像ディレクトリ")
    parser.add_argument("--longitude_size", type=int, required=True, help="経度サイズ (A)")
    parser.add_argument("--latitude_size", type=int, required=True, help="緯度サイズ (B)")
    parser.add_argument("--output_dir_path", required=True, help="出力ディレクトリ")
    args = parser.parse_args()

    A = args.longitude_size
    B = args.latitude_size

    input_dir = Path(args.input_dir_path)
    output_dir = Path(args.output_dir_path)

    # 名前順に画像を読み込む
    extensions = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".gif"}
    image_files = sorted([f for f in input_dir.iterdir() if f.is_file() and f.suffix.lower() in extensions])
    images = [Image.open(f) for f in image_files]
    N = len(images)

    # 画像枚数の検証: N = 1 + (A-1)*B + 1 = 2 + (A-1)*B
    expected = 2 + (A - 1) * B
    if N != expected:
        raise ValueError(f"画像枚数が不正です。期待値: {expected}, 実際: {N} " f"(A={A}, B={B})")

    # 全画像が同じサイズであると仮定
    w, h = images[0].size

    # キャンバス作成: (A+1)行 × B列
    canvas_w = B * w
    canvas_h = (A + 1) * h
    canvas = Image.new("RGB", (canvas_w, canvas_h), (0, 0, 0))

    # 1行1列目に1枚目の画像をはめこむ
    canvas.paste(images[0], (0, 0))

    # 2行1列目からA行B列目まで、2枚目〜N-1枚目を順にはめこむ
    idx = 1
    for row in range(1, A):
        for col in range(0, B):
            canvas.paste(images[idx], (col * w, row * h))
            idx += 1

    # A+1行1列目に最後の画像をはめこむ
    canvas.paste(images[-1], (0, A * h))

    # 出力ディレクトリに保存（入力ディレクトリ名.jpg）
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{input_dir.name}.jpg"
    canvas.save(output_path)
    print(f"保存しました: {output_path}")


if __name__ == "__main__":
    main()
