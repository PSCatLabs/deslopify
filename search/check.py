#!/usr/bin/env python3
"""python3 search/check.py NOSEWISE [CATALOG_DIR]: imports the shelf and scores search/queries.json."""
import json, pathlib, subprocess, sys, tempfile
here = pathlib.Path(__file__).parent; nose = sys.argv[1]
d = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp()
run = lambda *a: subprocess.run([nose, "--dir", d, *a], capture_output=True, text=True)
r = run("import", str(here / "fonts.jsonl"))
if r.returncode: sys.exit(r.stderr)
n = 0; Q = json.loads((here / "queries.json").read_text())["queries"]
for q in Q:
    r = run("search", q["q"], "-c", "poster-fonts", "-n", "3", "--json")
    if r.returncode: sys.exit(r.stderr)
    got = [h.get("ref", h.get("id", "")).split("/")[-1] for h in next(v for v in json.loads(r.stdout).values() if isinstance(v, list) and v)]
    ok = bool(set(got) & set(q["good"])); n += ok; print("ok  " if ok else "MISS", q["q"], "->", ", ".join(got))
print(f"{n} of {len(Q)} have a good face in the first three")
