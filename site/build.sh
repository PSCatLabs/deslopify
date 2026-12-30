#!/bin/sh
# Rebuild the site's pictures and films from the examples. Run from anywhere.
#   PSANIM=/path/to/psanim sh site/build.sh          (psanim 0.3.0, ffmpeg, Pillow)
set -e
cd "$(dirname "$0")"
PSANIM=${PSANIM:-psanim}; PSCAT=${PSCAT:-pscat}
mkdir -p films/img media
python3 - <<'PY'
from PIL import Image
L = Image.LANCZOS
def put(src, dst, h, q=88):
    im = Image.open(src).convert("RGB")
    im.resize((round(im.width * h / im.height), h), L).save(dst, quality=q, optimize=True)
for d in ("taqueria", "pho", "coffee", "barber"):
    s, p = f"../examples/{d}/slop.png", f"../examples/{d}/poster.png"
    put(s, f"films/img/{d}-slop.jpg", 628); put(p, f"films/img/{d}-poster.jpg", 786)   # 2x their size in problem.ps
    put(s, f"media/{d}-before.jpg", 1300); put(p, f"media/{d}-after.jpg", 1500, 90)
put("../examples/taqueria/poster.png", "films/img/build-final.jpg", 1280, 92)
put("../examples/taqueria/slop.png", "films/img/anatomy.jpg", 1312)
put("../examples/coffee-cold/poster.png", "media/coffee-cold.jpg", 1500, 90)
put("../examples/barber/rounds/round1.png", "media/barber-round1.jpg", 1000, 88)
a = [Image.open(f"../examples/{d}/poster.png").convert("RGB").resize((330, 510), L) for d in ("taqueria", "pho", "coffee", "barber")]
card = Image.new("RGB", (1200, 630), (247, 248, 248))
for i, im in enumerate(a): card.paste(im.resize((272, 420), L), (32 + i * 288, 105))
card.save("media/card.jpg", quality=90)
PY
# media/borrowed-letters.jpg is not rebuilt here: it is the top 400 px of examples/pho rendered with
# Palatino-Bold and -Roman replaced by Chewy-Regular, from pscat's extras font pack (issue 1).
python3 ../essays/build.py
cd figures
python3 measure.py
python3 birch_pics.py
"$PSCAT" --headless --page 1180x640 --dpi 144 --png img/birch.png birch.ps
python3 -c 'from PIL import Image; Image.open("img/birch.png").convert("RGB").save("../media/birch.jpg", quality=88, optimize=True)'
"$PSCAT" --headless --page 1180x700 --dpi 144 --png ../media/hues.png hues.ps
"$PSCAT" --headless --page 1180x440 --dpi 144 --png ../media/agree.png agree.ps
"$PSCAT" --headless --page 1180x470 --dpi 144 --png ../media/enlarge.png enlarge.ps
cd ..
cd films
"$PSCAT" --page 1180x760 --dpi 144 --png ../media/anatomy.png anatomy.ps
for f in problem build workflow narrow; do (
  "$PSANIM" render $f.ps --scale 2 -q -o /tmp/deslopify-$f.mp4
  ffmpeg -y -loglevel error -i /tmp/deslopify-$f.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 20 \
    -preset slow -pix_fmt yuv420p -movflags +faststart -an ../media/$f.mp4
  rm /tmp/deslopify-$f.mp4 ) & done
wait
for p in problem:26 build:20 workflow:37 narrow:12.5; do
  ffmpeg -y -loglevel error -ss ${p#*:} -i ../media/${p%:*}.mp4 -frames:v 1 -q:v 3 ../media/${p%:*}-poster.jpg
done
ls -la ../media
