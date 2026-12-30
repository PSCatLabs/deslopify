#!/usr/bin/env python3
"""Do the gates catch what they claim to? Break a good poster in known ways and
require a failure each time.   python3 tests/test_gates.py   (needs pscat 0.8.0, Pillow)"""
import json, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
S, EX = ROOT / "plugin/skills/deslopify/scripts", ROOT / "examples"

def run(poster, edit=None, spec=None):
    """-> (exit code, output) of render + check on an edited copy"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); src = (EX / poster / "poster.ps").read_text()
        if edit:
            for a, b in edit:
                assert src.count(a) >= 1, f"test is stale: {a!r} is not in {poster}"
                src = src.replace(a, b, 1)
        (t / "poster.ps").write_text(src)
        for j in (EX / poster).glob("*.jpg"): shutil.copy(j, t)
        c = json.loads((EX / poster / "content.json").read_text())
        if spec: spec(c)
        (t / "content.json").write_text(json.dumps(c))
        r = subprocess.run([sys.executable, S / "render.py", t / "poster.ps", "--dpi", "72"], capture_output=True, text=True)
        if r.returncode: return r.returncode, r.stdout + r.stderr
        r = subprocess.run([sys.executable, S / "check.py", t / "content.json", t / "poster.ps"], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

CASES = [  # name, poster, edits, words the failure must contain
    ("wrong price", "barber", [("($30)", "($39)")], "not on the poster"),
    ("swapped prices, list", "barber", [("($30)", "($TMP)"), ("($18)", "($30)"), ("($TMP)", "($18)")], "wrong price beside"),
    ("swapped prices, two columns", "pho", [("($15)", "($TMP)"), ("($14)", "($15)"), ("($TMP)", "($14)")], "wrong price beside"),
    ("swapped prices, panes", "coffee", [("($6)", "($TMP)"), ("($4.50)", "($6)"), ("($TMP)", "($4.50)")], "wrong price beside"),
    ("a stray word from a fact", "coffee", [("showpage", "/Demi 40 setface (free) 396 600 sayc showpage")], "invented"),
    ("invented text", "coffee", [("showpage", "/Light 23 setface (Est. 1987) 396 100 sayc showpage")], "invented"),
    ("missing phone", "taqueria", [("(\\(555\\) 014-2290) M 64 sayi", "")], "not on the poster"),
    ("small type", "pho", [("/Rom 31 setface", "/Rom 11 setface")], "too small"),
    ("low contrast", "taqueria", [("crema ink /Demi 60 setface", "oro ink /Demi 60 setface")], "contrast"),
    ("off the edge", "barber", [("(88 Fulton St.) M 66 say", "(88 Fulton St.) 8 66 say")], "safe area"),
    ("bare show", "pho", [("showpage", "100 100 moveto (hi) show showpage")], "bare show"),
    ("too many faces", "barber", [("/Cent 27 setface", "/X /Courier-Bold face /X 27 setface")], "faces"),
    ("misspelled font", "coffee", [("/Bookman-Demi face", "/Bookman-Bold face")], "no font called"),
    ("a program error", "coffee", [("showpage", "nonsense showpage")], "of the poster"),
    ("dropped accent", "pho", [("(Phở Gà)", "(Pho Ga)")], "not on the poster"),
]

def main():
    bad = 0
    with ThreadPoolExecutor(6) as ex:
        good = {p: ex.submit(run, p) for p in ("taqueria", "pho", "coffee", "barber", "coffee-painted")}
        broke = [(n, w, ex.submit(run, p, e)) for n, p, e, w in CASES]
        for p, f in good.items():
            code, out = f.result(); ok = code == 0; bad += not ok
            print(("ok   " if ok else "FAIL ") + f"{p} passes" + ("" if ok else "\n" + out))
        for n, w, f in broke:
            code, out = f.result(); ok = code != 0 and w in out; bad += not ok
            print(("ok   " if ok else "FAIL ") + f"catches: {n}" + ("" if ok else f"  (exit {code})\n" + out))
    print(f"{len(CASES) + 4 - bad} of {len(CASES) + 4} passed"); sys.exit(bool(bad))
main()
