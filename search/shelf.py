#!/usr/bin/env python3
"""The font shelf: every typeface PSCat 0.8.0 can set, described by look and use.

Writes  plugin/skills/deslopify/references/fonts.md   to read
        search/fonts.jsonl                            to search, with nosewise

The descriptions were written by Claude after looking at specimens. Which characters are
missing was measured: from the font files, and for the decorative faces by drawing each one.
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
B, X, L = "built in", "font pack: pscat fonts install --pack extras", "library"
V = "Sets Vietnamese."
NV = "Accents for Spanish and French, but not Vietnamese."
CAPS = "Has no $ & : / % ( ) + # @: they come out blank with no warning, so never set a price or a time in it. Lowercase comes out as capitals."
# name, other weights, source, look, mood, suits, avoid, characters
F = [
("AvantGarde-Demi","AvantGarde-Book, -BookOblique, -DemiOblique",B,"Geometric sans-serif: round letters are near-perfect circles, strokes are one even width","clean, confident, 1970s modern","bold flat posters, taquerias, record shops, salons, short names set large","long text, and anything meant to feel old",V),
("Bookman-Demi","Bookman-Light, -LightItalic, -DemiItalic",B,"Heavy, wide serif with a large lowercase and soft rounded serifs","warm, friendly, a little nostalgic","coffee shops, bakeries, diners, packaging, children's books","narrow columns: it is very wide",V),
("Courier-Bold","Courier, -Oblique, -BoldOblique",B,"Monospaced: every character is the same width. This one is a plain sans-like monospace, not an inky typewriter","technical, plain, receipt-like","price lists that must line up, tickets, labels, repair shops","headlines, and a real typewriter look: use SpecialElite or CourierPrime for that",V),
("Helvetica-Bold","Helvetica, -Oblique, -BoldOblique",B,"Neutral sans-serif, medium width, no ornament","plain, official, invisible","signs, notices, opening hours, small print beside a louder face","giving a shop a character of its own",V),
("Helvetica-Narrow-Bold","Helvetica-Narrow, -Oblique, -BoldOblique",B,"Condensed heavy sans-serif, tall and tightly packed","loud, direct, newspaper headline","long names in little width, sale posters, hardware shops, gig posters","anything gentle or luxurious",V),
("NewCenturySchlbk-Bold","NewCenturySchlbk-Roman, -Italic, -BoldItalic",B,"Sturdy, open serif with round ball ends and strong thick and thin strokes","trustworthy, bookish, old family firm","menus, barbers, law offices, schools, text for tired eyes","sleek or futuristic things",V),
("Palatino-Bold","Palatino-Roman, -Italic, -BoldItalic",B,"Old-style serif shaped by a broad pen, with calligraphic details","dignified, humanist, crafted","restaurants, wine lists, bookshops, florists, funeral notices, certificates","shouting from across the street",V),
("Times-Bold","Times-Roman, -Italic, -BoldItalic",B,"Narrow serif with sharp contrast, made for a newspaper","formal, economical, default","dense small text, legal notices","headlines: it looks as if nobody chose it",V),
("ZapfChancery-MediumItalic","one weight",B,"Slanted calligraphy written with a broad pen, with swinging capitals","festive, personal, formal","invitations, diplomas, one word on a wine label","all capitals, prices, and most shop signs: it is a cliche of restaurant menus",V),
("AbrilFatface","one weight",X,"Very heavy display serif with hairline thin strokes","glamorous, magazine cover, elegant and loud","beauty salons, cocktail bars, boutiques, fashion","small sizes: the hairlines vanish",NV),
("AlfaSlabOne","one weight",X,"Extremely heavy slab serif with block feet","loud, sturdy, fairground or woodblock poster","burgers, barbecue, gyms, sales, one short word filling a sheet","long lines",V),
("Anton","one weight",X,"Very tall, heavy, condensed sans-serif","urgent, sporty, headline","boxing gyms, concerts, match days, big prices","quiet or refined shops",V),
("AtkinsonHyperlegible","one weight here",X,"Plain sans-serif whose letters are drawn to be told apart easily","helpful, clear, modern","clinics, pharmacies, low-vision readers, signs with codes and numbers","decoration",NV),
("Audiowide","one weight",X,"Wide, rounded, joined-up techno letters","electronic, racing, 1990s future","car audio, arcades, phone repair","food",NV),
("BagelFatOne","one weight",X,"Puffy, bulging, rounded heavy letters like dough","soft, cute, edible","doughnuts, bagels, ice cream, toys, bubble tea","serious services",NV),
("Bangers","one weight",X,"Slanted comic-book capitals, bold and bouncing","noisy, action, cartoon","comic shops, children's parties, hot wings","elegance: also overused",V),
("BebasNeue","one weight",X,"Tall, narrow, even capitals. No real lowercase","strong, cool, industrial","film posters, breweries, bike shops, gyms","text that needs lowercase, and originality: it is everywhere",NV),
("Bungee","one weight",X,"Blocky sign-painter capitals made to stack vertically","urban, storefront, chunky","vertical shop signs, food trucks, skate shops","delicate subjects",V),
("Caveat","one weight here",X,"Quick, neat handwriting in a pen","casual, personal, note on the fridge","a short remark or daily special beside a printed face","the main headline, and faking a human touch",NV),
("Chewy","one weight",X,"Fat, wobbly, rounded cartoon letters","silly, sweet, childish","sweets, pet shops, children's play","adults buying anything serious",NV),
("Cinzel","one weight here",X,"Capitals after Roman stone inscriptions, light and wide. Lowercase comes out as small capitals","classical, carved, solemn","jewellers, law, theatre, headstones and memorials","fast food, and fantasy-film cliche",NV),
("ComicNeue","one weight here",X,"Tidy, upright casual hand, like comic lettering","approachable, childlike, plain","nurseries, community notices","anything that must look costly",NV),
("CourierPrime","one weight here",X,"True typewriter slab serif, every character the same width","screenplay, office, archival","writers' cafes, bookshops, menus that look typed","tight spaces",NV),
("Creepster","one weight",X,"Ragged, dripping horror letters","spooky, trashy film","Halloween, haunted houses","all other days of the year",NV),
("EBGaramond","one weight here",X,"Fine, light Renaissance book serif","literary, quiet, refined","fine dining, bookshops, chamber music, tasting menus","signs read from far away",V),
("Graduate","one weight",X,"Blocky slab capitals with cut corners, like a college sweater","varsity, team, American high school","sports teams, reunions, school fairs","non-sporting trades",NV),
("GreatVibes","one weight",X,"Flowing copperplate script with long looped capitals","romantic, formal, wedding","wedding invitations, one name on a cake shop card","all capitals, prices, small sizes",V),
("HomemadeApple","one weight",X,"Loose, connected, old-fashioned pen handwriting","intimate, letter from a grandparent","a signature or one line on a preserves label","anything a customer must read quickly",NV),
("JetBrainsMono","one weight here",X,"Modern monospaced sans-serif for code","technical, precise","computer repair, tables of numbers","warmth",V),
("Jost","one weight here",X,"Light geometric sans-serif after 1920s German type","modernist, Bauhaus, airy","galleries, architects, eyewear, minimalist cafes","needing weight at a distance",NV),
("LibreBaskerville","one weight here",X,"Wide, open English book serif with crisp contrast","established, tasteful, calm","tea rooms, solicitors, inns, long reading","loud sales",NV),
("Limelight","one weight",X,"Art deco capitals split between solid black and thin line","1920s cinema, jazz age, theatre","cocktail bars, picture houses, revivals","small text, everyday food",NV),
("Lora","one weight here",X,"Contemporary book serif with brushed curves","warm, literate, current","independent restaurants, blogs, menus with descriptions","headlines that must shout",V),
("MedievalSharp","one weight",X,"Uneven medieval letters as if cut with a knife","fantasy, tavern, game","renaissance fairs, board-game shops","real history, or real taverns",NV),
("Monoton","one weight",X,"Capitals drawn as parallel lines, like bent neon tube","disco, nightclub, 1970s","a single word for a bar, roller rink or record night","more than one word, small sizes",NV),
("Orbitron","one weight here",X,"Square-shouldered geometric science-fiction letters","spaceship, digital","arcades, laser tag, electronics","food and crafts",NV),
("Oswald","one weight here",X,"Condensed newspaper gothic, medium weight","brisk, factual, urban","long headlines, timetables, delis","luxury",V),
("Pacifico","one weight",X,"Heavy, rounded, joined brush script","surf, holiday, retro diner","ice cream, beach shops, one word","all capitals, and originality: many cafes use it",V),
("PermanentMarker","one weight",X,"Capitals in a fat felt pen","handmade, urgent, garage sale","market stalls, temporary notices","pretending a printed poster was handwritten",NV),
("PirataOne","one weight",X,"Condensed blackletter, simplified and bold","pirate, tattoo, metal band","tattoo parlours, rum bars, breweries","long text",NV),
("PlayfairDisplay","one weight here",X,"High-contrast serif for large sizes, with 18th-century shapes","elegant, editorial, feminine in the fashion-magazine sense","patisseries, hotels, florists, perfume","small print: also very widely used",V),
("Poppins","one weight here",X,"Round, friendly geometric sans-serif","start-up, clean, neutral","health studios, apps, dentists","standing out",NV),
("PressStart2P","one weight",X,"Chunky 8-bit pixel letters","1980s arcade, video game","arcade bars, retro games shops","long lines: it is extremely wide",NV),
("Rye","one weight",X,"Wild West wood type with spurs and decoration","saloon, cowboy, circus","steakhouses, country music, barbecue, rodeos","anywhere west is not the point",NV),
("SpecialElite","one weight",X,"Worn typewriter letters with rough, inky edges","detective file, letter, vintage","speakeasies, coffee roasters, archives","clean modern brands",NV),
("StardosStencil","one weight here",X,"Serif letters cut with stencil bridges","crate, army, workshop","coffee sacks, surplus stores, breweries, shipping","fine detail",NV),
("UnifrakturMaguntia","one weight",X,"Authentic dense German blackletter","gothic, old newspaper, solemn","beer halls, newspaper mastheads, tattoo","readers in a hurry, all capitals",NV),
("VT323","one weight",X,"Thin glowing-terminal pixel letters","1980s computer screen","hacker spaces, retro computing","distance reading",V),
("ZillaSlab","one weight here",X,"Contemporary slab serif, open and even","sturdy but friendly, editorial","hardware shops, cafes, museums","glamour",NV),
("Neon","one weight","(lib/fonts/neon.ps) run","Capitals bent from glowing glass tube, with their own colour","night, bar, open late","the single word OPEN, bar names","prices and menus",CAPS),
("Marquee","one weight","(lib/fonts/marquee.ps) run","Capitals made of lit theatre bulbs","showbiz, fairground","theatres, fairs, one word","prices and menus",CAPS),
("Lapidary","one weight","(lib/fonts/lapidary.ps) run","Capitals chiselled into grey stone, with light and shade","monument, carved","masons, memorials, headstones","prices and menus",CAPS),
("Stitchwork","one weight","(lib/fonts/stitchwork.ps) run","Capitals sewn in cross-stitch","homely, craft, embroidered","haberdashers, tailors, quilt fairs","prices and menus",CAPS),
("Confetti","one weight","(lib/fonts/confetti.ps) run","Capitals built of scattered coloured paper","party, birthday","party shops, one word","prices and menus, legibility",CAPS),
("Circuitry","one weight","(lib/fonts/circuitry.ps) run","Capitals drawn as copper tracks and solder pads","electronics, maker","phone and computer repair","prices and menus",CAPS),
("Constellation","one weight","(lib/fonts/constellation.ps) run","Capitals of pale stars joined by fine lines, for a dark ground","night sky, delicate","planetariums, a word on a dark sheet","light grounds, where it is almost invisible; prices",CAPS),
("Diode7","one weight","(lib/fonts/diode7.ps) run","Dot-matrix letters like a scrolling LED sign","transport board, ticker","arcades, takeaway queue boards","elegance","Has $ & and punctuation."),
]
ids = [f[0] for f in F]; assert len(ids) == len(set(ids))
def load(n, src):
    n = {"AbrilFatface": "AbrilFatface-Regular"}.get(n, n) if src != X else (n if n in ("MedievalSharp",) else {"UnifrakturMaguntia": "UnifrakturMaguntia-Book"}.get(n, n + "-Regular"))
    return (src + " " if src.startswith("(") else "") + f"/{n} findfont 24 scalefont setfont", n
md = ["# The font shelf", "",
 "Every typeface PSCat 0.8.0 can set, by look and use. Written by `search/shelf.py`; do not edit by hand.",
 "Descriptions are Claude's, from looking at specimens. Missing characters were measured.", "",
 "Choose by what the shop is, then look at the real words set in it. Two families at most.",
 "`built in` needs nothing. `pack` must be installed first: ask. `library` needs its `run` line.", "",
 "| Face | Where | Look | Feels | Suits | Not for | Characters |", "|---|---|---|---|---|---|---|"]
js = [dict(type="collection", format="nosewise-collection/1", id="poster-fonts", title="PSCat typefaces for posters, described by look, mood and use")]
for n, w, src, look, mood, suits, avoid, chars in F:
    use, ps = load(n, src); where = "pack" if src == X else "library" if src.startswith("(") else src
    md.append(f"| `{ps}` ({w}) | {where} | {look} | {mood} | {suits} | {avoid} | {chars} |")
    js.append(dict(type="resource", id=f"font/{n}", kind="font", title=n, summary=look + ".", usage=[use] + ([src] if src == X else [])))
    js.append(dict(type="record", id=f"font/{n}#look", resource=f"font/{n}", role="section", title=f"{n}: look and use",
        text=f"{look}. Feels {mood}. Suits {suits}. Not for {avoid}. {chars}", names=sorted({n, ps})))
(ROOT / "plugin/skills/deslopify/references/fonts.md").write_text("\n".join(md) + "\n")
(ROOT / "search/fonts.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in js))
print(len(F), "faces")
