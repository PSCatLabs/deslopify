# deslopify

Four shops asked an AI for a poster. They all got the same one.

![The four redesigned posters](site/media/card.jpg)

**deslopify** is a skill for Claude Code and Codex. Give it an AI-slop poster, menu or sign.
It keeps the facts, throws away the rest, finds one idea that belongs to that business, and
draws it again as a [PSCat](https://github.com/PSCatLabs/pscat) PostScript program with a
print-ready vector PDF.

**[Before and after, why it happens, and films](https://pscatlabs.github.io/deslopify/)**

## Install

Claude Code:

```text
/plugin marketplace add PSCatLabs/deslopify
/plugin install deslopify@deslopify
```

Codex:

```sh
codex plugin marketplace add PSCatLabs/deslopify
codex plugin add deslopify@deslopify
```

You need [pscat 0.8.0 or later](https://github.com/PSCatLabs/pscat/releases) and Python 3 with
Pillow. Set `DESLOP_PSCAT` to use a pscat that is not on your `PATH`.

## Use

`/deslopify:deslopify restaurant-ad.png` in Claude Code, or "Deslopify restaurant-ad.png" in Codex.

1. **Facts.** Every name, price and hour goes in `content.json`. Nothing is guessed.
2. **Idea.** One picture only this shop could use.
3. **Program.** `poster.ps`, type and flat drawing.
4. **Gates.** `check.py` fails wrong, missing or swapped facts, invented words, small or faint type,
   text near the trim, and misspelled font names. It does not yet notice single letters
   that are missing or borrowed from another font (#1).
5. **Critics.** Reviewers who know nothing about the project judge it blind, next to the original.
6. **Owner.** A before-and-after, the PDF, and a list of questions.

The PDF is RGB with 1/8 inch bleed and no crop marks: the print shop converts and proofs it.

## In here

| Path | What |
|---|---|
| `plugin/skills/deslopify/` | The skill, its PostScript library and scripts |
| `examples/` | Four invented businesses: the slop, the facts, the program, the poster, and each review round. `coffee-cold/` is a second answer to the coffee brief, by an agent that had only the skill. `coffee-painted/` is a third, drawn by PSCat, painted by an image model and lettered by PSCat |
| `tests/test_gates.py` | Breaks the posters fifteen ways and checks that the gates notice |
| `site/` | The documentation, and the PostScript source of its films and diagram (`site/build.sh`) |

The businesses, addresses and phone numbers are fictional. The originals were made with an
image generator from a one-paragraph request each.

## Essays

[What AI slop is](https://pscatlabs.github.io/deslopify/essays/what-is-slop.html),
[why it happens](https://pscatlabs.github.io/deslopify/essays/why-it-happens.html),
[why this approach should work](https://pscatlabs.github.io/deslopify/essays/why-this-works.html) and
[let it paint, not letter](https://pscatlabs.github.io/deslopify/essays/let-it-paint.html), with references.

## What's next

Fifteen planned improvements, to the posters, the reviewers and the fonts, are in the
[issues](https://github.com/PSCatLabs/deslopify/issues). Each has a test that would close it.

## Licence

MIT or Apache-2.0, at your option. The web fonts in `site/fonts` are TeX Gyre, under the
GUST Font License.
