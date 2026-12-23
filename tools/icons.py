#!/usr/bin/env python3
"""Writes the icons of CranePurse's own brand, in mobile/brand/cranepurse/res.

The artwork is `assets/cranepurse-source.jpeg` (1024 x 1024, a full square): see ATTRIBUTION.md. This
script only scales it. Android gets a tile with round corners and a thin transparent border; iOS gets
the square, because the system rounds the corners itself.

Needs Pillow. Run from anywhere: python3 tools/icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "assets" / "cranepurse-source.jpeg"
RES = ROOT / "mobile" / "brand" / "cranepurse" / "res"
SIDE = 1024
RADIUS = 225
BORDER = 0.04


def main() -> None:
    art = Image.open(SOURCE).convert("RGB")
    art.save(RES / "ios-1024.png")
    # The mask is drawn four times larger, for smooth corners.
    mask = Image.new("L", (SIDE * 4, SIDE * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SIDE * 4 - 1, SIDE * 4 - 1), RADIUS * 4, fill=255)
    tile = art.convert("RGBA")
    tile.putalpha(mask.resize((SIDE, SIDE), Image.LANCZOS))
    for name, size in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        inner = round(size * (1 - 2 * BORDER))
        icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        icon.paste(tile.resize((inner, inner), Image.LANCZOS), ((size - inner) // 2,) * 2)
        icon.save(RES / f"mipmap-{name}" / "ic_launcher.png")


if __name__ == "__main__":
    main()
