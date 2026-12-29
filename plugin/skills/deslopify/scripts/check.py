#!/usr/bin/env python3
"""Hard gates for a deslopify poster. Measures the rendered poster, not the plan.

  check.py content.json poster.ps            one poster (run render.py first)
  check.py --set a/poster.ps b/poster.ps ... do these look like the same shop?

Exit 0: every gate passes. 1: a gate failed. Needs Pillow.
These gates cannot tell you a poster is beautiful. They stop you from shipping
a wrong or swapped price, a missing phone number, unreadable type or a swapped font.
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path
from PIL import Image
from render import pscat

MIN_PT = 18        # smallest type on an 11 x 17 poster, scaled with the page
SAFE = 27          # points from the trim edge that text must keep clear (3/8 in)
BIG = 24           # points: at or over this, contrast 3:1 is enough; under it, 4.5:1
MAX_FACES = 3

def norm(s):
    s = unicodedata.normalize("NFC", s).casefold()
    s = re.sub(r"[‐‑‒–—]", "-", s).replace("’", "'")
    return re.sub(r"\s+", " ", s).strip()

def lum(c):
    f = [(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c]
    return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]

def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)

PRICE = re.compile(r"^(?:[$€£¥₩₫]\s?\d[\d.,]*|\d[\d.,]*\s?[$€£¥₩₫¢])$")

def gap(a, b):
    """How far apart two lines of text read: down the page counts far more than across it."""
    ax, ay, aX, aY = a; bx, by, bX, bY = b
    return max(0, ay - bY, by - aY) + abs(ay + aY - by - bY) / 4 + max(0, ax - bX, bx - aX) / 10

def pairs(spec, rows):
    """Is each price beside its own item? Pair items and prices by position alone, then compare."""
    fails, items = [], []
    for f in spec["facts"]:
        parts = [norm(p) for p in f.get("set_as", [f["text"]])]
        price = [p for p in parts if PRICE.match(p)]
        if price and len(price) == len(parts):
            fails.append(f"fact {f['id']} is a price on its own: write the item and its price as one fact, split with set_as")
        elif len(price) == 1:
            own = [r["box"] for r in rows if norm(r["text"]) in parts and norm(r["text"]) != price[0]]
            if own: items.append((f, price[0], own))
    slots = [r for r in rows if norm(r["text"]) in {p for _, p, _ in items}]
    if len(slots) < len(items): return fails          # a price is missing: reported as such
    cost = lambda i, s: min(gap(o, slots[s]["box"]) for o in items[i][2])
    pick, better = list(range(len(slots))), True       # pick[i]: the slot item i reads with
    while better:
        better = False
        for i in range(len(items)):
            for j in range(i + 1, len(slots)):
                now = cost(i, pick[i]) + (cost(j, pick[j]) if j < len(items) else 0)
                alt = cost(i, pick[j]) + (cost(j, pick[i]) if j < len(items) else 0)
                if alt < now - 1e-6: pick[i], pick[j], better = pick[j], pick[i], True
    for i, (f, want, _) in enumerate(items):
        got = slots[pick[i]]["text"]
        if norm(got) != want:
            fails.append(f"wrong price beside {f['id']}: it reads as {got!r}, the fact is {f['text']!r}")
    return fails

def unsourced(spec, rows):
    """Lines that are not a fact, a set_as part, or consecutive pieces of one."""
    ok = {norm(p) for f in spec["facts"] for p in [f["text"], *f.get("set_as", [])]}
    t, seen = [norm(r["text"]) for r in rows], set()
    for i in range(len(t)):
        for j in range(i + 1, min(len(t), i + 8) + 1):
            if " ".join(t[i:j]) in ok: seen.update(range(i, j))
    return [r["text"] for i, r in enumerate(rows) if i not in seen]

def read_log(ps):
    log = ps.with_suffix(".log")
    if not log.exists() or log.stat().st_mtime < ps.stat().st_mtime:
        sys.exit(f"{log} is missing or older than the poster: run render.py first")
    body, _, err = log.read_text().partition("--- stderr\n")
    if "DS-FAILED" in body: sys.exit("FAIL: the last render failed, so there is nothing to check. Fix the program and run render.py")
    rows = []
    for l in body.splitlines():
        if not l.startswith("DS-TEXT"): continue
        head, _, text = l.partition("|")
        f = head.split()
        rows.append(dict(box=[float(v) for v in f[1:5]], size=float(f[5]),
                         rgb=[float(v) for v in f[6:9]], face=f[9], text=text))
    if not rows: sys.exit("FAIL: no text on the poster was set with the library's helpers")
    return rows, err

def bases(src):
    return dict(re.findall(r"/(\S+)\s+/(\S+)\s+face\b", src))

def backdrop(im, box, rgb, H):
    """The colours behind a line of text: what is in its box that isn't the ink."""
    k = im.height / H
    x0, y0, x1, y1 = box
    crop = im.crop((max(0, int(x0 * k)), max(0, int((H - y1) * k)),
                    min(im.width, int(x1 * k) + 1), min(im.height, int((H - y0) * k) + 1)))
    crop.thumbnail((160, 160), Image.NEAREST)
    raw = crop.tobytes()
    px = [tuple(v / 255 for v in raw[i:i + 3]) for i in range(0, len(raw), 3)]
    n, seen = len(px), {}
    for p in px:
        if sum(abs(a - b) for a, b in zip(p, rgb)) > .15:
            key = tuple(round(v * 12) for v in p); seen.setdefault(key, []).append(p)
    # ignore antialiasing: a colour must cover 6% of the box to count as behind the text
    return [tuple(sum(c) / len(v) for c in zip(*v)) for v in seen.values() if len(v) > .06 * n]

def one(content, ps):
    src = ps.read_text(); rows, err = read_log(ps)
    W, H = map(float, re.search(r"^%%DeslopTrim:\s*([\d.]+)\s+([\d.]+)", src, re.M).groups())
    im = Image.open(ps.with_suffix(".png")).convert("RGB")
    spec = json.loads(Path(content).read_text())
    fails, warns = [], []
    # 1. every fact is on the poster, and nothing is on it that is not a fact
    drawn = [norm(r["text"]) for r in rows]
    joined = " ".join(drawn)
    for f in spec["facts"]:
        parts = [norm(p) for p in f.get("set_as", [f["text"]])]
        # a set_as may only break a fact up, never reword it
        if norm(" ".join(parts)) != norm(f["text"]) and norm("".join(parts)) != norm(f["text"]):
            fails.append(f"fact {f['id']}: set_as does not spell the fact: {f['text']!r}")
        missing = [p for p in parts if p not in drawn and p not in joined]
        if missing:
            fails.append(f"fact {f['id']} is not on the poster: {f['text']!r}")
        if f.get("status") == "confirm":
            warns.append(f"ask the owner about {f['id']}: {f['text']!r} ({f.get('note', 'unconfirmed')})")
    for t in unsourced(spec, rows):
        fails.append(f"text with no source in content.json (invented?): {t!r}")
    fails += pairs(spec, rows)
    bleeds = {norm(p) for f in spec["facts"] if f.get("bleeds") for p in f.get("set_as", [f["text"]])}
    # 2. type
    scale = min(W / 792, H / 1224) if W < H else min(W / 1224, H / 792)
    for r in rows:
        if r["size"] < MIN_PT * scale - .05:
            fails.append(f"too small to read: {r['size']:.1f} pt (floor {MIN_PT * scale:.0f}): {r['text']!r}")
        x0, y0, x1, y1 = r["box"]
        s = SAFE * scale
        if norm(r["text"]) in bleeds: continue        # runs off the page on purpose
        if x0 < s or x1 > W - s or y0 < s or y1 > H - s:
            fails.append(f"text outside the safe area: {r['text']!r}")
        for bg in backdrop(im, r["box"], r["rgb"], H):
            need = 3 if r["size"] >= BIG * scale else 4.5
            c = ratio(r["rgb"], bg)
            if c < need:
                fails.append(f"contrast {c:.1f}:1, needs {need}:1: {r['text']!r}")
                break
    names = bases(src)
    known = {w for l in subprocess.run([pscat(), "--fonts"], capture_output=True, text=True).stdout.splitlines()
             if not l.startswith("#") for w in l.split() if w != "->"}
    for n in sorted(set(names.values()) - known):
        fails.append(f"no font called {n}: pscat sets it in Helvetica without saying so (see pscat --fonts)")
    used = {names.get(r["face"], r["face"]) for r in rows}
    fam = {re.split(r"-", f)[0] for f in used}
    if len(used) > MAX_FACES: fails.append(f"{len(used)} faces, at most {MAX_FACES}: {sorted(used)}")
    if len(fam) > 2: fails.append(f"{len(fam)} families, at most 2: {sorted(fam)}")
    for i, a in enumerate(rows):            # overlapping lines
        for b in rows[i + 1:]:
            ax, ay, aX, aY = a["box"]; bx, by, bX, bY = b["box"]
            ox, oy = min(aX, bX) - max(ax, bx), min(aY, bY) - max(ay, by)
            if ox > 2 and oy > .45 * min(aY - ay, bY - by):
                warns.append(f"boxes overlap, look at it: {a['text']!r} / {b['text']!r}")
    # 3. the source
    code = re.sub(r"\((?:\\.|[^()\\])*\)", "()", re.sub(r"(?m)%.*$", "", src))
    if re.search(r"(?<![\w/-])(a|width|awidth|k|x|y|xy|c)?show(?![\w-])", code):
        fails.append("a bare show: set text with say, sayr, sayc, fitsay, wrapsay or arcsay")
    if "lint: clean" not in err: fails.append("pscat --lint is not clean")
    if re.search(r"warning: font", err): fails.append("a font was substituted")
    if re.search(r"\bDCTDecode\b", src) and not spec.get("photo_credit"):
        fails.append("a photo is used but content.json has no photo_credit")
    return fails, warns, dict(faces=sorted(used), palette=palette(im))

def palette(im, n=4):
    q = im.resize((120, 180)).quantize(8).convert("RGB")
    c = sorted(q.getcolors(1 << 16), reverse=True)
    return [tuple(v) for _, v in c[:n]]

def setcheck(files):
    """The gate a single-poster review cannot apply: are these interchangeable?"""
    info = []
    for f in files:
        rows, _ = read_log(f); names = bases(f.read_text())
        top = max(rows, key=lambda r: r["size"])
        info.append((f, palette(Image.open(f.with_suffix(".png")).convert("RGB"), 1)[0],
                     re.split("-", names.get(top["face"], top["face"]))[0]))
    fails = []
    for i, (fa, ca, ta) in enumerate(info):
        for fb, cb, tb in info[i + 1:]:
            near = sum((a - b) ** 2 for a, b in zip(ca, cb)) ** .5 < 60
            if near and ta == tb:
                fails.append(f"{fa.parent.name} and {fb.parent.name}: same ground colour and same lead face ({ta})")
            elif near or ta == tb:
                print(f"  note  {fa.parent.name} / {fb.parent.name} share a {'ground colour' if near else 'lead face'}")
    return fails

def main():
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "--set":
        fails, warns = setcheck([Path(p) for p in a[1:]]), []
    elif len(a) == 2:
        fails, warns, facts = one(a[0], Path(a[1]))
        print(f"  faces {', '.join(facts['faces'])}")
    else:
        sys.exit(__doc__)
    for w in warns: print("  ask   " + w if w.startswith("ask") else "  look  " + w)
    for f in fails: print("  FAIL  " + f)
    print("FAIL" if fails else "PASS", f"({len(fails)} failed, {len(warns)} to look at)")
    sys.exit(bool(fails))

main()
