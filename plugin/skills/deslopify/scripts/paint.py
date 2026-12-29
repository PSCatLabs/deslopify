#!/usr/bin/env python3
"""Have an image model paint a layout that pscat drew. The words are set afterwards, by pscat.

  python3 paint.py codex  prompt.txt layout.png painting.jpg
  python3 paint.py flux   prompt.txt layout.png painting.jpg    # local, FLUX.1 schnell through mflux
  python3 paint.py fal    prompt.txt layout.png painting.jpg    # FLUX.2 pro at fal.ai
  python3 paint.py gemini prompt.txt layout.png painting.jpg    # Gemini 3.1 Flash Image

Use "-" for the layout to paint from the words alone. fal and gemini charge for every image:
they print the price and stop, unless --spend is given. Ask the owner of the key first.
Keys come from the environment (FAL_KEY, GOOGLE_API_KEY) and are never printed or saved.
The layout and the prompt are sent to that company. A .json beside the painting records
what made it. An existing painting is never overwritten: paint once, then edit the words.
"""
import argparse, base64, datetime, io, json, math, os, pathlib, shutil, subprocess, sys, tempfile, urllib.error, urllib.request
from PIL import Image

W, H = 1024, 1536
MP = math.ceil(W * H / 1024 ** 2)
MODEL = {"codex": "OpenAI image model, through Codex", "flux": "FLUX.1 schnell, local, mflux",
         "fal": "FLUX.2 pro, fal.ai", "gemini": "gemini-3.1-flash-image"}

def price(b, layout):                     # list prices read on 29 December 2026
    if b == "fal": return .03 + .015 * (MP - 1) + (.015 * MP if layout else 0)
    return .067 if b == "gemini" else 0

def post(url, head, body):
    r = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **head})
    try: return json.loads(urllib.request.urlopen(r, timeout=300).read())
    except urllib.error.HTTPError as e: sys.exit(f"{url.split('/')[2]} said {e.code}: {e.read()[:300].decode(errors='replace')}")

def key(name):
    return os.environ.get(name) or sys.exit(f"{name} is not set")

def codex(prompt, layout, seed):
    d = pathlib.Path(tempfile.mkdtemp()); cmd = ["codex", "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(d)]
    if layout: shutil.copy(layout, d / "layout.png"); cmd += ["-i", str(d / "layout.png")]
    how = "Pass the attached image to the image generation tool as the input image to edit, not only as a description. " if layout else ""
    ask = how + "Make one image with the image generation tool, then copy the finished PNG unchanged to painting.png here. Write no other files.\n\n" + prompt
    r = subprocess.run(cmd + ["-"], input=ask, capture_output=True, text=True)
    out = d / "painting.png"
    return out.read_bytes() if out.exists() else sys.exit("no picture came back: " + (r.stderr or r.stdout)[-400:])

def flux(prompt, layout, seed):
    out = pathlib.Path(tempfile.mkdtemp()) / "p.png"
    cmd = ["mflux-generate", "--model", os.environ.get("FLUX_MODEL", "schnell"), "--prompt", prompt, "--steps", "4",
           "--seed", str(seed), "--width", str(W), "--height", str(H), "--low-ram", "--output", str(out)]
    if layout: cmd += ["--image-path", str(layout), "--image-strength", "0.4"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return out.read_bytes() if out.exists() else sys.exit("mflux made nothing: " + r.stderr[-400:])

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

def fal(prompt, layout, seed):
    body = dict(prompt=prompt, seed=seed, image_size=dict(width=W, height=H), output_format="png")
    if layout: body["image_urls"] = ["data:image/png;base64," + b64(layout)]
    r = post("https://fal.run/fal-ai/flux-2-pro" + ("/edit" if layout else ""), {"Authorization": "Key " + key("FAL_KEY")}, body)
    return urllib.request.urlopen(r["images"][0]["url"], timeout=120).read()

def gemini(prompt, layout, seed):
    parts = [{"text": prompt}] + ([{"inline_data": {"mime_type": "image/png", "data": b64(layout)}}] if layout else [])
    r = post("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-image:generateContent",
             {"x-goog-api-key": key("GOOGLE_API_KEY")},
             {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "2:3", "imageSize": "1K"}}})
    for p in r["candidates"][0].get("content", {}).get("parts", []):
        d = p.get("inlineData") or p.get("inline_data")
        if d: return base64.b64decode(d["data"])
    sys.exit("no picture came back")

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("backend", choices=MODEL); a.add_argument("prompt", type=pathlib.Path)
    a.add_argument("layout"); a.add_argument("out", type=pathlib.Path)
    a.add_argument("--seed", type=int, default=42); a.add_argument("--spend", action="store_true", help="allow a paid call")
    a = a.parse_args(); layout = None if a.layout == "-" else pathlib.Path(a.layout)
    if a.out.exists(): sys.exit(f"{a.out} exists. Move it away if you really want another painting")
    if layout and not layout.exists(): sys.exit(f"no layout at {layout}")
    cost = price(a.backend, layout)
    if cost: print(f"{MODEL[a.backend]}: about ${cost:.3f} for this image")
    if cost and not a.spend: sys.exit("nothing was sent. Add --spend to pay for it")
    text = a.prompt.read_text()
    im = Image.open(io.BytesIO(globals()[a.backend](text, layout, a.seed))).convert("RGB")
    a.out.parent.mkdir(parents=True, exist_ok=True); im.save(a.out, "JPEG", quality=92)
    a.out.with_suffix(".json").write_text(json.dumps(dict(model=MODEL[a.backend], date=str(datetime.date.today()), seed=a.seed if a.backend in ("flux", "fal") else None,
        width=im.width, height=im.height, from_layout=bool(layout), prompt=text), indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {a.out}, {im.width} x {im.height}")
    if abs(im.width / im.height - W / H) > .01: print("  note: not 2:3, so the layout will not line up")

if __name__ == "__main__": main()
