# How the four posters were reviewed

Reviewers saw numbered or lettered images and `critic.md`, and nothing about the project.
The slop originals were always mixed in as a control. Images from each round are in
`examples/*/rounds/`.

| Round | Reviewers | Taqueria | Pho | Coffee | Barber |
|---|---|---|---|---|---|
| 1 | Codex | ship | revise | ship | ranked **below its own slop** |
| 1 | Claude | revise | revise | revise | revise, ranked first |
| 2 | Codex | | revise | ship | revise (new idea: three poles) |
| 3 | Claude | revise | revise | ship | ship |
| 3 | Claude, second model | revise | revise | revise | ship |
| 4 | Claude | revise | ship | revise | ship |
| 5 | Claude | ship | ship | ship | |

After round 4 its three remaining FIX items (two spots touching the taqueria's price, the
dove too near the trim, an uneven gap under the coffee lantern's roof) were made, along with
two of its smaller notes on the pho bowl. Round 5 saw those versions and passed them, with TASTE
notes only. No reviewer in any round would have shipped a slop original.

The full reviews are in `reviews/`, except round 1's Claude review, whose text was not kept.
Rounds 3 to 5 are Claude only, because Codex had reached its usage limit. No human designer
has reviewed any of this, and no print shop has printed it.

What we learned, now in the skill:

- Reviewers disagree about rank. They have not disagreed about which posters look machine-made.
- Passing every script says nothing about good. The first barber passed.
- When a reviewer finds no idea, start again. The second barber took less work than fixing the first.
- An empty review is not a pass. Codex hit its usage limit in round 3, left empty files and
  exited as if it had succeeded.
- The maker repeats a layout without noticing. A reviewer who sees the whole set notices.
- Round 4 caught a dove 0.28 in from the trim. It was not there in round 3: enlarging the dove
  after that round caused it. The fix for one round can cause the next round's fault, so every
  change goes back to a new reviewer.

## The painted coffee poster

`coffee-painted/` was reviewed three times by two models, Codex and Claude, each time in a pile
of four: the painted poster, the same poster on the unpainted layout, our drawn lantern poster,
and the slop original. The painted poster changed between rounds; the lantern poster did not.

| Round | Reviewers | Lantern, drawn | Birches, painted | Birches, flat | Slop original |
|---|---|---|---|---|---|
| 1 | Codex, Claude | 1st, ship | 2nd, revise | 3rd, revise | 4th, restart |
| 2 | Codex, Claude | 1st, ship | 2nd, revise | 3rd, revise | 4th, restart |
| 3 | Codex, Claude | 1st, ship | 2nd, revise | 3rd, revise | 4th, restart |

All six agree. These are six reviews by two models of one shop's posters, not six people.
Between rounds 1 and 2, Codex also reviewed the new flat layout alone beside the slop.

**Still open after three rounds**, so by our own rule it is not finished: the item names are too
small and too condensed (both), there is idle blue around them (both), and the lantern hangs on
the trunk when it should hang in the open (Claude only; an earlier round had asked us to move it off the cider).

The reviews are in `reviews/painted*.md`, each with its key. `rounds/` has the first two versions.

## The cold test

An agent that had never seen the project was given the skill folder and the coffee slop, and
told not to look at our version. It went through steps 1 to 4 and drew
`coffee-cold/poster.png`: the sheet is the corner of the building, with the lantern hung on
its edge. The round 5 reviewer saw it beside ours
and ranked it first of everything. But the skill mentions a lantern among its examples,
so it is not clean proof that the idea step works on a new business. It is proof that two
people using the skill do not get the same poster.

It also reported 21 problems. The worst was real: two prices could be swapped and the gates
still passed. That one, the standalone file that cropped the page, and the unhelpful errors
from a failed render are fixed, and swapped prices are now in the tests.
