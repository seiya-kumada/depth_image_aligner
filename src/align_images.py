from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from PIL import Image

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
ROWS = 4
COLS = 5
EXPECTED_COUNT = ROWS * COLS


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Align 20 images into a 4x5 grid.")
    parser.add_argument("--input_dir_path", required=True, help="Input directory path")
    parser.add_argument("--output_dir_path", required=True, help="Output directory path")
    return parser.parse_args()


def collect_image_paths(input_dir: Path) -> list[Path]:
    if not input_dir.is_dir():
        raise ValueError(f"Input directory not found: {input_dir}")

    paths = [
        path
        for path in sorted(input_dir.iterdir(), key=lambda p: p.name)
        if path.is_file() and path.suffix.lower() in IMAGE_EXTS
    ]

    if len(paths) != EXPECTED_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_COUNT} images, found {len(paths)} in {input_dir}"
        )

    return paths


def load_images(paths: Iterable[Path]) -> list[Image.Image]:
    images: list[Image.Image] = []
    for path in paths:
        with Image.open(path) as img:
            images.append(img.convert("RGB"))
    return images


def validate_sizes(images: Iterable[Image.Image]) -> tuple[int, int]:
    iterator = iter(images)
    first = next(iterator)
    width, height = first.size

    for idx, image in enumerate(iterator, start=2):
        if image.size != (width, height):
            raise ValueError(
                "All images must be the same size. "
                f"Image {idx} has size {image.size}, expected {(width, height)}."
            )

    return width, height


def compose_grid(images: list[Image.Image], tile_width: int, tile_height: int) -> Image.Image:
    canvas = Image.new("RGB", (tile_width * COLS, tile_height * ROWS))

    for index, image in enumerate(images):
        row = index // COLS
        col = index % COLS
        x = col * tile_width
        y = row * tile_height
        canvas.paste(image, (x, y))

    return canvas


def build_output_path(output_dir: Path, input_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / f"{input_dir.name}.jpg"


def main() -> int:
    args = parse_args()
    input_dir = Path(args.input_dir_path)
    output_dir = Path(args.output_dir_path)

    image_paths = collect_image_paths(input_dir)
    images = load_images(image_paths)
    tile_width, tile_height = validate_sizes(images)
    grid = compose_grid(images, tile_width, tile_height)

    output_path = build_output_path(output_dir, input_dir)
    grid.save(output_path, "JPEG", quality=95)

    print(f"Saved: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
