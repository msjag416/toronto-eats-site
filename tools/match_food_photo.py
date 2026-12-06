"""Match a food photo's colour to the rest of the homepage (Mozy's Charcoal and Matt's Burger Lab are the look to match).

Use:  python tools/match_food_photo.py input.jpg output.jpg [brightness] [contrast] [saturation]
Defaults: brightness 1.05, contrast 1.15, saturation 1.12.
Dim photos may need brightness about 1.2. Always compare the result next to the other homepage photos.

What it does, in plain words:
1. Finds the white things in the photo (plate, tortilla, napkin) and makes them white again, which removes yellow, pink or blue tints.
2. Stretches the darks and lights so the photo isn't flat or grey.
3. Adds a little brightness, contrast and colour, then a light sharpen.
4. Saves it under 300 KB.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def match(src, dst, br=1.05, ct=1.15, sat=1.12, white_strength=0.85):
    a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    lum = a.mean(2)
    spread = (a.max(2) - a.min(2)) / np.maximum(a.max(2), 1)
    bright = lum > np.percentile(lum, 90)
    whites = bright & (spread < np.percentile(spread[bright], 40))
    ref = a[whites].mean(0)
    gain = 1 + (ref.mean() / ref - 1) * white_strength
    a = a * gain
    lo, hi = np.percentile(a, 0.5), np.percentile(a, 99.7)
    a = (a - lo) / max(hi - lo, 1) * 255
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im = ImageEnhance.Brightness(im).enhance(br)
    im = ImageEnhance.Contrast(im).enhance(ct)
    im = ImageEnhance.Color(im).enhance(sat)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=3))
    im.thumbnail((1200, 1200))
    q = 88
    while True:
        im.save(dst, quality=q, optimize=True, progressive=True)
        if os.path.getsize(dst) < 300_000 or q <= 68:
            break
        q -= 4
    return os.path.getsize(dst)


if __name__ == "__main__":
    args = sys.argv[1:]
    nums = [float(x) for x in args[2:5]]
    print(match(args[0], args[1], *nums), "bytes")
