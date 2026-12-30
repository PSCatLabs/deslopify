"""Builds site/essays/*.html from the text here and the references in refs.py. [[key]] cites one."""
import re,html,pathlib
H=pathlib.Path(__file__).resolve().parent
exec((H/"refs.py").read_text())
D=str(H.parent/"site/essays")+"/"
P=[("what-is-slop","What AI slop is","A definition you can use on a shop window, what the research says about AI pictures of food, and why it isn’t the owner’s fault.","what-is-slop.html","hues.png"),
("why-it-happens","Why it happens","Why image models give every shop the same poster, step by step, and why sensible people print it.","why-it-happens.html","narrow-poster.jpg"),
("why-this-works","Why this approach should work","The argument for our method, what we have shown, what we haven’t, and what would change our minds.","why-this-works.html","enlarge.png"),
("let-it-paint","Let it paint, not letter","How to use an image model without making slop: what it is good at, which ones, one firm rule, and finding fonts and libraries by meaning.","let-it-paint.html","birch.jpg")]
import os,sys
if "--three" in sys.argv: P=P[:3]
for n,(slug,title,desc,src,img) in enumerate(P):
    b=(H/src).read_text(); order=[]
    def ref(m):
        k=m.group(1); assert k in R,k
        if k not in order: order.append(k); first=f' id="c{order.index(k)+1}"'
        else: first=""
        i=order.index(k)+1; return f'<sup><a class="ref" href="#r{i}"{first} aria-label="Reference {i}">{i}</a></sup>'
    b=re.sub(r"\[\[(\w+)\]\]",ref,b)
    ids=[]
    def hid(m):
        s=re.sub(r"[^a-z0-9]+","-",html.unescape(re.sub("<.*?>","",m.group(2))).lower().replace("’","")).strip("-"); ids.append(s); return f'<{m.group(1)} id="{s}">{m.group(2)}</{m.group(1)}>'
    b=re.sub(r"<(h[23])>(.*?)</\1>",hid,b); assert len(ids)==len(set(ids))
    refs="\n".join(f'  <li id="r{i}">{R[k][0]} <a href="{R[k][1]}">Link</a>. <span class="read">{R[k][2]}</span> <a class="back" href="#c{i}" aria-label="Back to the text">Back</a></li>' for i,k in enumerate(order,1))
    words=len(re.sub(r"<[^>]+>"," ",b).split()); mins=round(words/230)
    nav="\n".join(f'    <li><a href="{s}.html"{" aria-current=\"page\"" if j==n else ""}>{t}</a></li>' for j,(s,t,*_) in enumerate(P))
    page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | deslopify</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://pscatlabs.github.io/deslopify/media/{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><path d='M2 24a14 14 0 0 1 28 0z' fill='%23e3126b'/></svg>">
<link rel="stylesheet" href="../site.css">
</head>
<body>
<header class="top">
  <a class="mark" href="../index.html">deslopify</a>
  <nav aria-label="Site">
    <a href="../index.html#before-after">Before and after</a>
    <a href="../index.html#essays">Essays</a>
    <a href="../index.html#use">Use it</a>
    <a href="https://github.com/PSCatLabs/deslopify">GitHub</a>
  </nav>
</header>

<main id="top">
<article class="essay">
<h1>{title}</h1>
<p class="note">Essay {n+1} of {len(P)}. About {mins} minutes, with {len(order)} references.</p>
{b.strip()}

<section class="refs" aria-labelledby="refs">
<h2 id="refs">References</h2>
<p>After each one we say how much of it we read. Where that is only the abstract, treat our summary with matching care.</p>
<ol>
{refs}
</ol>
<p class="note">Drafted by Claude, an AI, for PSCatLabs in December 2026. If something here is wrong, please <a href="https://github.com/PSCatLabs/deslopify/issues">say so</a>.</p>
</section>
</article>

<nav class="series" aria-label="The essays">
  <ol>
{nav}
  </ol>
</nav>
</main>

<footer>
  <p>Figures and films are PostScript programs, drawn with <a href="https://github.com/PSCatLabs/pscat">PSCat</a> and <a href="https://github.com/PSCatLabs/psanim">psanim</a>. A <a href="https://pscatlabs.com">PSCatLabs</a> project.</p>
</footer>
</body>
</html>
'''
    open(D+slug+".html","w").write(page); print(slug,words,"words",len(order),"refs")
