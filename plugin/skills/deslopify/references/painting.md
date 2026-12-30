# An image model as the painter

Optional. Use it when the idea needs light, weather or real paint. Most posters do not.
PSCat's guide has measured examples:
https://github.com/PSCatLabs/pscat/blob/main/docs/guides/pscat-with-image-models.md

**It may paint the place, the weather or the mood. It may never paint the thing for sale**,
and it never writes a word. Food comes from the owner's camera or from flat drawing.

## Draw, paint, set

1. **Have the idea first**, by the usual test. A painting is not an idea. In six
   blind reviews paint always beat the same drawing without it, and always lost to a better idea.
2. **Draw it flat** in `layout.ps`, at 1024 x 1536 px, in the poster's own coordinates. Leave calm
   areas for type. The model keeps your shapes, crude ones included, so draw them as you want them.
3. **Set the words and send the flat version to a critic first** (`critic.md`), with the layout standing
   in for the painting. The model copies your faults faithfully. Our first layout had thorny bark and a
   lantern that read as a birdhouse, and the poster took three paintings. One critic of the flat
   version missed the birdhouse, so use two.
4. **Ask for a repaint, not a picture.** Name each shape that must stay put. Say which areas stay
   quiet. Name the medium. Rule out the defaults: no golden haze, no brown, no glow, no text, no
   people, no food, no frame.
5. **Paint once**, then keep the file:
   `python3 DS/scripts/paint.py codex prompt.txt layout.png painting.jpg`
6. **Look.** Did anything move? Has it added something? If a trunk moved, move the words. Repaint
   only for a fault you can name, and say in the notes how many times you did.
7. **Set the words** in `poster.ps` over the JPEG, using the layout's coordinates. The picture must
   run past the trim on every side. The contrast check measures the painted pixels.
   1024 px across 11 in is about 89 to the inch: enlarge it twice (Lanczos) so edges are smooth, and
   tell the printer. `poster-standalone.ps` still needs `painting.jpg` beside it.
8. Put who painted it in `photo_credit` in `content.json`, and tell the owner.

## Which model

| `paint.py` | Model | Cost | Sends the layout to |
|---|---|---|---|
| `codex` | OpenAI's, through the Codex tool | part of a ChatGPT plan, with limits | OpenAI |
| `flux` | FLUX.1 schnell, with `mflux` on an Apple Mac | free, after a download of about 10 GB | nobody |
| `fal` | FLUX.2 pro at fal.ai, needs `FAL_KEY` | about $0.08 | fal.ai |
| `gemini` | Gemini 3.1 Flash Image, needs `GOOGLE_API_KEY` | about $0.07 | Google |

- **Ask before a download and before spending.** `fal` and `gemini` stop unless given `--spend`.
- `flux`, `fal` and `gemini` have not made a real painting for this project yet. Their stops are
  tested, their pictures are not.
- FLUX.1 dev and Kontext have a non-commercial licence for the model. Read it before using them.
- Never send an owner's photograph to a hosted model without asking them.
