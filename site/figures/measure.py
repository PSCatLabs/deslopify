#!/usr/bin/env python3
"""Measure the colour of the eight posters and write hues-data.ps for hues.ps.
A pixel is "coloured" when its largest and smallest channels differ by more than 25 of 255.
"Warm" is a hue from 345 degrees through red to 60 (yellow). "Dark" is luminance under a quarter."""
import colorsys
from pathlib import Path
from PIL import Image
here = Path(__file__).resolve().parent; ex = here.parent.parent / "examples"
BINS = 36
def measure(p):
    raw = Image.open(p).convert("RGB").resize((240, 300), Image.LANCZOS).tobytes()
    px = [raw[i:i + 3] for i in range(0, len(raw), 3)]; bins = [0] * BINS; dark = col = warm = 0
    for r, g, b in px:
        dark += .2126 * r + .7152 * g + .0722 * b < 64
        if max(r, g, b) - min(r, g, b) > 25:
            h = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)[0] * 360
            col += 1; warm += h <= 60 or h >= 345; bins[int(h / 360 * BINS) % BINS] += 1
    return [round(100 * warm / col), round(100 * dark / len(px)), round(100 * col / len(px))], [round(v / col, 4) for v in bins]
rows = []
for d in ("taqueria", "pho", "coffee", "barber"):
    for k in ("slop", "poster"):
        s, b = measure(ex / d / f"{k}.png"); rows.append(f"[ {' '.join(map(str, s))} [ {' '.join(map(str, b))} ] ]")
        print(f"{d:9} {k:7} warm {s[0]:3}%  dark {s[1]:3}%  coloured {s[2]:3}%")
(here / "hues-data.ps").write_text("% made by measure.py: warm% dark% coloured% [share of coloured pixels in 36 hue bins], original then redesign\n/hues [\n" + "\n".join(rows) + "\n] def\n")
im = Image.open(ex / "taqueria/slop.png").convert("RGB").crop((1072, 1208, 1156, 1256))
im.resize((im.width * 14, im.height * 14), Image.NEAREST).save(here / "pixels.jpg", quality=95)
