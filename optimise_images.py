"""Optimise JPEG study notes for fast GitHub rendering before committing.

Usage:
    pip install pillow
    python optimise_images.py
"""

from pathlib import Path
from PIL import Image

MAX_WIDTH = 1400
JPEG_QUALITY = 82


def optimise_all(root: Path) -> None:
    images = list(root.rglob("*.jpeg")) + list(root.rglob("*.jpg"))
    if not images:
        print("No JPEG files found.")
        return

    for img_path in sorted(images):
        before_kb = img_path.stat().st_size / 1024
        with Image.open(img_path) as img:
            rgb = img.convert("RGB")
            if rgb.width > MAX_WIDTH:
                ratio = MAX_WIDTH / rgb.width
                new_height = int(rgb.height * ratio)
                rgb = rgb.resize((MAX_WIDTH, new_height), Image.Resampling.LANCZOS)
            rgb.save(img_path, format="JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)

        after_kb = img_path.stat().st_size / 1024
        print(f"{img_path}: {before_kb:.0f} KB -> {after_kb:.0f} KB")


if __name__ == "__main__":
    optimise_all(Path("."))
