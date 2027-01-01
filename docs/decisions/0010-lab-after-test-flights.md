# 0010 Arrow lab after the test flights

Date: 2027-01-01
Status: accepted

## Context

After folding and flying the lab with a rubber band, the user asked for: a target
line for the stabilizers, a mark for the notch, a nose that doesn't fold up with a
stronger band, a plane between A and B (B's body, 0.8 cm, is hard to fold), nice
names on the sheets, and a page with the names of the parts and how to prepare the
rubber band hook.

## Decision

- **B at 1.2 cm, old B becomes F** (the user's pick): B "BIG WINGS" is `dart(12)`;
  the 0.8 cm plane moved to the end as F "GIANT WINGS", for experts. Six planes.
- **Stabilizer landing line**: a thin black line twice the stabilizer's size in from
  the wing tip, where the tip's edge lands when the stabilizer is folded flat first
  (thicker when it is printed inside a flap, as on D). No number.
- **Notch dot** (replaced 2027-01-01 by a mark on the keel, decision 0012) bigger (3 mm). The outside of the body at the notch is always the
  back of a flap, on every lab plane, so no mark can be printed where it shows; the
  dot stays printed inside to show through, and the step says to hold the plane
  against a window.
- **Strong nose** (darts A, B, C, F): an optional step that turns the point back
  inside between the halves, folded 5 cm back, so the notch 7.5 cm behind the nose
  cuts through the tucked point. Its line is printed on the sheet (the nose "sign");
  the later steps and the finished picture show the plane without it. D and E are
  left to separate work on their folds. Not test-flown.
- **Nice names**: each lab plane has a bird `nick` printed big where the label was,
  with `LAB A` small beside it: A SWIFT, B GULL, C FALCON, D PELICAN, E CONDOR,
  F STORK.
- **Parts page** (`parts/`, `planes/parts.py`): Lab A from above and from the side,
  labelled (pictures from the fold model), a table of parts and fold words with the
  Czech word, how to make the notch, and a pencil-and-band launcher. Linked from the
  home page and the lab page.
- **B's video moves to F**: the published video shows the 0.8 cm plane, so
  `videos/lab-b-big-wings/` and its poster became `lab-f-giant-wings`. Its YouTube
  title still says "Lab B"; B (1.2 cm) has no video until a new one is made.
