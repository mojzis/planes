# 0013 Lab H: B with a lock flap

Date: 2027-01-01
Status: accepted

## Context

The user asked to try G's lock on another plane, B, as a new plane. G's Nakamura lock
needs D's fold sequence: a top triangle folded down, corners that meet above the point,
a point that peeks out. B is a dart: corners to the middle, slanted edges to the middle
again, fold in half. It has no top triangle and no peeking point, so G's lock can't be
folded on it.

## What holds B's flaps (fold model)

- The second folds' raw edges meet in the middle, so after folding in half they lie
  on the keel, the outside layer of the body.
- Behind 2.9 cm the 1.2 cm wing fold goes through those flaps and clamps them.
  In front of that they are free: the nose is where a dart opens.

## Decision

- **A new plane, B unchanged:** Lab H "LOCKED DART", bird name TERN, is
  `dart(12, lock=25, tail_fin=True)`.
- The dart version of the lock: after the second folds the point is folded down
  2.5 cm, in front, over the edges that meet in the middle. Folding in half wraps it
  round the keel, where it is the outside layer over both flaps' raw edges for the
  first 2.5 cm. The same idea as Nakamura: the point folded over the flaps holds them.
- 2.5 cm, not more: the lock is 1.04 cm tall at the nose, clear of the 1.2 cm wing
  fold, and the notch (7.5 cm behind the new nose) keeps B's 8 layers. At 3 cm the
  wing fold starts to cut the lock and the notch drops to 6 layers.
- **No strong nose on H:** the 5 cm tuck would push the lock inside the body. The
  lock does its job (ties the front, blunt doubled nose). B with its strong nose
  against H is then "tucked nose against lock flap".
- H is 2.5 cm shorter than B, same wing (290 cm²). Badged "Not test-flown yet".
