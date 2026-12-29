#!/usr/bin/env python3
"""Before/after image: compare.py before.png after.png out.png   (needs Pillow)
   or a set, for the family-resemblance test: compare.py --set out.png a.png b.png ..."""
import sys
from PIL import Image
H, PAD, BG = 1500, 40, (232, 232, 230)

def load(p):
    im = Image.open(p).convert("RGB")
    return im.resize((round(im.width * H / im.height), H), Image.LANCZOS)

def main():
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "--set":
        out, ims = a[1], [load(p) for p in a[2:]]
    elif len(a) == 3:
        out, ims = a[2], [load(a[0]), load(a[1])]
    else:
        sys.exit(__doc__)
    sheet = Image.new("RGB", (sum(i.width for i in ims) + PAD * (len(ims) + 1), H + 2 * PAD), BG)
    x = PAD
    for im in ims:
        sheet.paste(im, (x, PAD)); x += im.width + PAD
    sheet.save(out); print(out)

main()
