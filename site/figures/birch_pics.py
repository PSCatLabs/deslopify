"""Cut the three steps of examples/coffee-painted to the trimmed sheet, for birch.ps."""
from PIL import Image
E = "../../examples/coffee-painted/"; L = Image.LANCZOS
for n, f in enumerate(("layout.png", "painting.jpg", "poster.png"), 1):
    im = Image.open(E + f).convert("RGB")
    if n < 3:                                   # these two include the bleed: x -18..810, y -9..1233
        k = im.width / 828; im = im.crop((round(18*k), round(9*k), round(810*k), round(1233*k)))
    im.resize((704, 1088), L).save(f"img/birch-{n}.jpg", quality=93)
