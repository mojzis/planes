# 0008 Planes for square origami paper

Date: 2026-12-23
Status: accepted

## Context

The user got origami paper (10 x 10 and 15 x 15 cm) and asked for planes folded from
it ("Pls add some"). The A4 folds don't carry over: a square is shorter for its width.
Nobody here can test-fly, so the first designs follow well-known square-paper shapes
instead of new ones.

## Decision

- A plane says what it is folded from: `Spec.paper` (`A4` default, `origami(cm)`).
  It sets the "Start with ..." of step 1, the note under the downloads, the PDF
  footer and the page intro.
- A square folded on the diagonal starts as a diamond (`models.diamond`), so the
  middle crease is still `x = w / 2` and the wing steps work as on A4. On the
  diagonal a 15 cm square is 21 cm long, about as long as A4 is wide.
- The line sheet of a square plane draws the square's edge (grey, not a cut line),
  turned by `Spec.sheet_turn` and centred on the A4 page, for anyone with no
  origami paper.
- First three planes, all marked "Not test-flown yet" until the user flies them:
  - **Kite Dart** (15 cm): the classic kite-base dart, point folded behind and
    trapped inside the body. One kite fold only: a second one left a needle with
    almost no wing.
  - **Mini Kite Dart** (10 cm): the same folds, sizes scaled.
  - **Square Glider** (15 cm): the Albatross's rolled front edge on a square, with
    small stabilizers.
- They are added in one PR with the shared change, against decision 0006's "features
  first": one session did both, so nothing could conflict.

## Consequences

- Flight tips are guesses from known paper-plane rules. Once flown, drop the badge
  and fix the tips (or the folds) from what happened.
- The 10 cm ring glider or a helicopter were left for later.
