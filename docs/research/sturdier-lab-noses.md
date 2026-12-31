# Bigger wings for Lab D, sturdier noses and locks for the lab

Date: 2026-12-31. Nothing here is test-flown: the numbers come from the fold model.
The scratch models stayed out of the repo; only Lab E made it into `planes/models.py`.

The boys launch the lab planes hard with a rubber band hooked in a notch 7.5 cm behind
the nose, 4 mm above the keel (the body is only 1.6 cm deep). So a lock must not cover
that spot, and a sturdy notch wants many layers there.

## A bigger-wing D

Lab D's fifth fold (slanted edges to the middle) halves its wings: 104 cm² against 269
for Lab A. Candidates, both wings together:

| Variant | Wing area | Span | Layers at notch | Look |
| --- | --- | --- | --- | --- |
| D today | 104 cm² | 12.7 cm | 16 | slim arrow |
| D, wings 0.8 cm from the middle | 130 | 14.3 | 16 | slim arrow |
| **5th fold from the nose point to the bottom corner** | **145** | 17.8 | 12 | arrow |
| same, wings 0.8 cm | 172 | 19.4 | 12 | arrow |
| skip the 5th fold | 234 | 17.8 | 12 | wide delta |
| skip the 5th fold, wings 0.8 cm | 263 | 19.4 | 12 | wide delta |

![Big-wing D candidates](img/lab-big-wing-d.png)

Picked for **Lab E** (`arrow(big_wings=True)`): the point-to-corner fold. It keeps D's
arrow look and its start, the fold has two clear landmarks (the nose point and the
bottom corner of the sheet), and it gives about 40% more wing. D against E is then "big
wings on a heavy nose", as A against B is on the dart. Skipping the fifth fold gives
more wing but is nearly the Arrow Lock without its lock, and the nose loses half its
layers.

## Sturdier noses and locks

| Trick | Plane | What it does | Notch |
| --- | --- | --- | --- |
| Locked point: fold the point down 3 cm before the second slanted folds | A, B, C | the slanted folds trap the point; blunt nose, 12 layers at the front instead of 8; plane 3 cm shorter | free, but sits in 6 layers instead of 8 |
| Reverse-folded nose: fold the tip back 2 cm, push it up inside between the halves | any | ties both body halves together at the front (the wing lock), blunt tip | free: the tucked tip ends 2 cm behind the new nose |
| Lock flap (Nakamura style) | D family | the tip folded up holds the corner flaps; this is the Arrow Lock | free, 12 layers |
| Tail lock: the Arrow's optional beak (back keel corner pushed up inside) | any | ties the halves at the back | free |
| Tape strip across the top of the body, 2 cm behind the nose | any | holds the wings together where the band pulls | free |

![Sturdy nose candidates](img/lab-sturdy-noses.png)

For the whole lab, the reverse-folded nose is the one trick that fits every plane
without changing what each plane tests: same wings, same nose weight order, the notch
untouched. The locked point changes the dart planes' nose and length, so A, B and C
would all need it to stay a fair comparison. To try first: fold the reverse nose on
one A and one D, fly them against plain ones.

## Open questions

- Does a 2 cm reverse fold make the nose dive with D's already heavy nose?
- Does E stay straight at rubber band speed with its stabilizers 1.5 cm?
- Does the notch hold better in D's 16 layers than in A's 8?
