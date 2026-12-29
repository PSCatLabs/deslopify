---
name: deslopify
description: Turn an AI-slop poster, menu, flyer or sign (glowing fake food, black-and-gold, brush banners, an icon beside every line) into a professional, print-ready design for that particular business, written as a PSCat PostScript program. Extracts the facts, finds one idea that belongs to the business, typesets it, checks it with scripts and has it reviewed blind by independent critics. Use when someone shares such an image and wants it fixed, redesigned, "deslopified" or "unsloppified", asks for a better poster for a restaurant, cafe, barber or other small business, or wants a critique of whether a poster looks AI-made.
---

# deslopify

Slop is what you get when nobody made a decision. This skill makes the decisions:
what the poster says, the one idea that says it, and what to leave out.

The output is a PostScript program that pscat renders to PNG and to a vector PDF
with bleed. Every price is a string in a file, so it can be corrected in seconds.

**What this does not do.** It does not redraw the photoreal food. That food was
never cooked in that kitchen, and a drawing or a stock photo of someone else's
tacos has the same fault. The picture is made of type, colour and flat drawing,
or it is the owner's own photograph. An image model may paint the place, the weather or
the mood behind the words, never the thing for sale: see
[references/painting.md](references/painting.md).

## You need

- `pscat` 0.8.0 or later, from https://github.com/PSCatLabs/pscat/releases (ask before
  installing it). `render.py` tests every copy it finds, says which one it used, and names
  one that is too old. `DESLOP_PSCAT=/path/to/pscat` chooses one.
- Python 3 with Pillow.
- `DS` below is this skill's directory (the one holding this file).

## The work, in order

### 1. Look, then write down the facts

Look at the image at full size. Make a job folder with `slop.png` in it and write
`content.json`:

```json
{ "business": "Taqueria La Paloma", "kind": "taqueria", "trim": [792, 1224],
  "message": "Taco Tuesday: $2.50 tacos",
  "facts": [
    { "id": "name",  "text": "Taqueria La Paloma", "status": "ok" },
    { "id": "offer", "text": "$2.50 street tacos all day",
      "set_as": ["$2.50", "street tacos all day"], "status": "ok" },
    { "id": "guac",  "text": "Guacamole $6", "set_as": ["Guacamole", "$6"], "status": "ok" },
    { "id": "phone", "text": "(555) 014-2290", "status": "confirm", "note": "last digit is smeared" } ],
  "dropped": ["photoreal tacos", "lantern, tile wall, serape", "pin, clock and phone icons"] }
```

- One fact per name, menu line, time, address, phone, offer. **An item and its price are one
  fact**, split with `set_as`: that is how the check knows which price belongs beside which
  item. `set_as` may split a fact, never reword it. Capitals do not matter.
- You may leave out filler ("is here!", a second exclamation mark). List it in `dropped`.
  Never leave out a condition: "with purchase" and "Tuesdays only" are facts.
- **Never guess.** Smeared, misspelled or contradictory text gets `"confirm"` and a
  note. So does anything the image model may have made up: dish descriptions, "est."
  dates, awards, slogans, accents the owner did not type. An invented ingredient on
  a menu is an allergy risk. Leave inventions off and list them in `dropped`.
- `message` is the one thing the poster is for. If you want two, choose.
- Ask the user what only the owner knows, if they are there to ask: real photos, a
  logo, brand colours, the size and where it hangs. Otherwise take 11 x 17 in
  (792 x 1224) and say so. If the original is square or landscape, it was probably made for
  a screen or a particular frame: ask, or keep its proportions.

Then name what is wrong with the original, using
[references/slop-tells.md](references/slop-tells.md). Those are the things you may not do.

### 2. Find the idea (do not open an editor yet)

Read [references/art-direction.md](references/art-direction.md). Write three
one-sentence ideas in `job/ideas.md`, with why two of them lost, and pick one. The test for an idea:

> **Cover the name. Could the shop next door use this poster?** If yes, it is a
> template. Go again.

The best ideas make the content into the picture: four fillings are four layers of
one taco; a lantern's four panes are the four lines of the menu; "& Sons" is one
tall barber pole and two short ones. Those are spent: if this job is a taqueria, a lantern
or a barber, find another. Look first in the name, the number of things on
the list, the one claim nobody else can make, and the shape of the product.

If you are doing several jobs, choose a different ground colour, typeface and
structure for each. Slop's worst fault is that every shop on the street gets the
same poster. A tasteful template repeated is the same fault.

### 3. Write the program

`poster.ps`, starting from [references/starter.ps](references/starter.ps). Its line
`(lib/deslop/poster.ps) run` is a marker, not a path: `render.py` puts this skill's
`lib/poster.ps` there, whose header documents every helper (`say`, `sayr`, `sayc`,
`sayi`, `fitsay`, `wrapsay`, `arcsay`, `face`, `ground`, `ink`, ...). Rules:

- State the idea in a comment at the top. If a mark on the page does not serve it, cut the mark.
- Set all text with the helpers. A bare `show` is invisible to the checks, so it fails them.
- Type is UTF-8 through `/New /Base face`: write Phở, 4–7pm and ’ as they are.
- Choose type from [references/fonts.md](references/fonts.md), which says how each face looks,
  what it suits and which characters it lacks. Use the standard 35 fonts, two families at most.
  Others need a font pack, so ask first.
- If the `nosewise` MCP tools or command are there, search PSCat's libraries by meaning before
  drawing something hard from scratch ("paint that bleeds at the edges"). Do not install it unasked.
- The helpers work under `rotate`, `scale` and `concat`, so type can slant or climb.
- The built-in bolds are loose or tight at headline size. Look, then track: `/DSTrackEm` (in
  ems) is what `fitsay` and `fitsize` use, `/Track` (in points) is what `say` uses.
- Colours that run to the edge must run `DSBleed` past it. `ground` does.

```sh
python3 DS/scripts/render.py job/poster.ps      # poster.png, poster-print.pdf, poster-standalone.ps
```

**Look at the PNG.** Fix what you can see before asking anyone else.

### 4. The gates (a script decides)

```sh
python3 DS/scripts/check.py job/content.json job/poster.ps
python3 DS/scripts/check.py --set a/poster.ps b/poster.ps c/poster.ps   # when there are several
```

Every fact present and nothing else, each price beside its own item, and:

| Gate | Limit on an 11 x 17 (sizes scale with the page) |
|---|---|
| Type | 18 pt or larger |
| Contrast, measured on the rendered pixels | 4.5:1, or 3:1 from 24 pt |
| Distance from the trim | 27 pt, unless the fact has `"bleeds": true` |
| Faces | 3, from 2 families, all real fonts |
| Program | runs, lints clean, no bare `show` |

It pairs prices with items by position, so still read every price against the original
yourself. A failure is fixed, never
argued with. Passing means the poster is *correct*. It says nothing about good.

### 5. The critics (someone else decides)

You made it, so you cannot judge it. Follow
[references/critic.md](references/critic.md) exactly:

1. Copy the redesign **and the slop original** to neutral names (`P.png`, `Q.png`).
   For a set, put them all in one pile.
2. Give the pile and the brief, nothing else, to a reviewer with fresh context. Use a
   different model from the one that drew the poster when you have one:
   - from Claude Code: `codex exec -s read-only -i P.png -i Q.png -o review.md - < brief.txt`,
     and a fresh subagent told to read the images;
   - from Codex: `claude -p` with the image paths, or a fresh `codex exec` if that is all there is.
   Two reviewers are better than one. Run them, and separate posters, in parallel.
3. **Check the control.** A reviewer who would SHIP the slop is thrown out.
4. **An empty review is not a pass.** `codex exec` can print a usage-limit error and leave an
   empty file. Read what came back; if there is no verdict, use another reviewer.
5. Fix every BLOCKER and FIX. Take a TASTE note only if you agree. If the critic says
   the idea is "none", or ranks the redesign under the original, go back to step 2: do
   not polish a poster that has no idea.
6. Run the gates again, then a **new** reviewer. Stop when a round has no BLOCKER and no
   FIX, or after three rounds unless the user wants more. After three, show the user what is still open. Do not
   call it finished.

Keep each round's image and review in `job/rounds/`.

### 6. Hand it over

```sh
python3 DS/scripts/compare.py job/slop.png job/poster.png job/before-after.png
```

Give the user the before/after, the print PDF, and in a few lines: the idea, what was
dropped and why, **every `confirm` item as a question for the owner**, and any critic's
point you did not take. Say that the PDF is RGB vector with 1/8 in bleed and no crop
marks or CMYK conversion, so the print shop should convert it and run a proof.

If the poster is going to the business, remember that a person paid for the one on the
wall. Lead with what the new one does for them. Never with "slop".
