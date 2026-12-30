#!/usr/bin/env python3
"""python3 search/words.py: the baseline. The same requests and descriptions, matched on words alone (BM25, plurals trimmed)."""
import json, math, pathlib, re
from collections import Counter
here = pathlib.Path(__file__).parent
STOP = set("a an the and or for of on in is it that this to with who not was one you could looks like at any".split())
def words(t): return [re.sub(r"(ies|es|s)$", "", w) if len(w) > 3 else w for w in re.findall(r"[a-z0-9]+", t.lower()) if w not in STOP]
docs = {}
for line in (here / "fonts.jsonl").read_text().splitlines():
    r = json.loads(line)
    if r["type"] == "record": docs[r["resource"].split("/")[-1]] = Counter(words(r["title"].split(":")[0] + " " + r["text"]))
N = len(docs); avg = sum(sum(d.values()) for d in docs.values()) / N
idf = lambda w: math.log(1 + (N - (n := sum(w in d for d in docs.values())) + .5) / (n + .5))
def score(q, d): return sum(idf(w) * d[w] * 2.2 / (d[w] + 1.2 * (.25 + .75 * sum(d.values()) / avg)) for w in q if w in d)
Q = json.loads((here / "queries.json").read_text())["queries"]; hit = 0; luck = 0
for q in Q:
    s = sorted(((score(words(q["q"]), d), n) for n, d in docs.items()), key=lambda x: (-x[0], x[1]))
    got = [n for v, n in s[:3] if v > 0]; ok = bool(set(got) & set(q["good"])); hit += ok
    luck += 1 - math.comb(N - len(q["good"]), 3) / math.comb(N, 3)
    print("ok  " if ok else "MISS", q["q"], "->", ", ".join(got) or "nothing")
print(f"{hit} of {len(Q)} have a good face in the first three; picking at random would give about {luck:.1f}")
