#!/usr/bin/env python3
"""Render a deslopify poster: proof PNG, text log, print PDF with bleed, one-file .ps.

  render.py poster.ps [-o OUTDIR] [--dpi 144] [--bleed 9]

The poster names its trim size on a line `%%DeslopTrim: W H` (points).
Needs only Python 3 and pscat (set DESLOP_PSCAT to choose a binary).
"""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "lib" / "poster.ps"
RUN = "(lib/deslop/poster.ps) run"

# pscat before 0.8.0 ignores /PSCatUnicode (accents and dashes come out as junk),
# and 0.7.0-rc.4 also sets the copied font in Helvetica. Both renders lint clean,
# so probe each binary instead of trusting its version string.
PROBE = """/w { findfont 10 scalefont setfont (Taco) stringwidth pop } def
/P /AvantGarde-Demi findfont dup length 1 add dict begin
{ 1 index /FID ne { def } { pop pop } ifelse } forall /PSCatUnicode true def
currentdict end definefont pop
/P w /AvantGarde-Demi w sub abs 0.01 lt
/P findfont 10 scalefont setfont (\u00e9) stringwidth pop (e) stringwidth pop sub abs 0.01 lt
and { (FACE-OK) = } if"""
_found = None

def pscat():
    global _found
    if _found:
        return _found
    tried = []
    home = Path.home()
    for c in (os.environ.get("DESLOP_PSCAT"), shutil.which("pscat"),
              str(home / "Library/Caches/pscat/plugin/bin/pscat"),
              str(home / ".cache/pscat/plugin/bin/pscat"),
              *map(str, sorted(home.glob("Library/Caches/deslopify/pscat-*/*/pscat"), reverse=True)),
              *map(str, sorted(home.glob(".cache/deslopify/pscat-*/*/pscat"), reverse=True))):
        if c and os.path.exists(c):
            r = subprocess.run([c, "--headless", "-"], input=PROBE, text=True, capture_output=True)
            if "FACE-OK" in r.stdout:
                _found = c
                return c
            tried.append(c)
    sys.exit("no usable pscat (0.8.0 or later is needed: older ones garble accents and dashes)."
             + (f" Too old: {', '.join(tried)}." if tried else "")
             + " Get it from https://github.com/PSCatLabs/pscat/releases, or set DESLOP_PSCAT.")

def trim(src):
    m = re.search(r"^%%DeslopTrim:\s*([\d.]+)\s+([\d.]+)", src, re.M)
    if not m:
        sys.exit("the poster has no `%%DeslopTrim: W H` line")
    return float(m[1]), float(m[2])

def program(src, bleed, log):
    if RUN not in src:
        sys.exit(f"the poster does not load the library: add the line {RUN}")
    head = f"/DSBleed {bleed:g} def /DSLog {'true' if log else 'false'} def "
    return src.replace(RUN, head + "\n" + LIB.read_text(), 1)

def where(msg, src):
    """pscat counts lines in the program with the library pasted in; say the poster's own line."""
    at = src[:src.index(RUN)].count("\n") + 1; n = LIB.read_text().count("\n") + 1
    def own(m):
        l = int(m[2])
        return m[1] + (str(l) if l < at else f"{l - at} of lib/poster.ps" if l < at + n else f"{l - n} of the poster")
    return re.sub(r"(\b[Ll]ine:? )(\d+)", own, msg)

def run(prog, args, cwd):
    r = subprocess.run([pscat(), "--lint", *args, "-"], input=prog, text=True,
                       capture_output=True, cwd=cwd)
    return r

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("poster"); ap.add_argument("-o", "--out")
    ap.add_argument("--dpi", type=float, default=144); ap.add_argument("--bleed", type=float, default=9)
    a = ap.parse_args()
    p = Path(a.poster).resolve(); src = p.read_text(); w, h = trim(src)
    out = Path(a.out).resolve() if a.out else p.parent
    out.mkdir(parents=True, exist_ok=True)
    stem = out / p.stem
    print(f"using {pscat()}")
    new = Path(f"{stem}.new.png")
    r = run(program(src, 0, True), ["--page", f"{w:g}x{h:g}", "--dpi", f"{a.dpi:g}", "--png", str(new)], p.parent)
    failed = r.returncode or "Error:" in r.stderr or "run-error" in r.stderr
    Path(f"{stem}.log").write_text(
        "\n".join((["DS-FAILED"] if failed else []) + [l for l in r.stdout.splitlines() if l.startswith("DS-TEXT")]) + "\n--- stderr\n" + r.stderr)
    sys.stderr.write(where(r.stderr, src))
    if failed:
        new.unlink(missing_ok=True)
        sys.stderr.write(where("".join(l + "\n" for l in r.stdout.splitlines() if not l.startswith("DS-TEXT")), src))
        sys.exit("render failed. Any poster.png or PDF here is from the last render that worked.")
    new.replace(f"{stem}.png")
    b = a.bleed
    r2 = run(program(src, b, False), ["--page", f"{w+2*b:g}x{h+2*b:g}", "--pdf", f"{stem}-print.pdf"], p.parent)
    if r2.returncode:
        sys.exit("print PDF failed: " + r2.stderr)
    Path(f"{stem}-standalone.ps").write_text(program(src, 0, False).replace(
        "\n", f"\n<< /PageSize [{w:g} {h:g}] >> setpagedevice\n", 1))
    print(f"{stem}.png  (proof, {w/72:g} x {h/72:g} in at {a.dpi:g} dpi)")
    print(f"{stem}-print.pdf  (vector, {b/72:.3f} in bleed on every side, RGB)")
    print(f"{stem}-standalone.ps  (one file, no library needed; pscat 0.8.0 or later)")

if __name__ == "__main__":
    main()
