# Printed parts

Small 3D printed parts that clip onto a folded plane. Each part is a
[build123d](https://github.com/gumyr/build123d) script that measures the plane from the
fold model (`planes/nose.py`) and writes two files per part into `out/`:

- `.stl` to open in a slicer (PrusaSlicer, Bambu Studio, Cura) and print;
- `.step` to open in a CAD program (FreeCAD, Fusion) and change by hand.

```
uv run --group cad python cad/nose_cap.py
```

## Arrow nose cap

![Side and cross sections of the nose cap](nose-cap.png)

Slips over the folded nose of the Arrow (without the beak). It keeps the point from
crumpling, holds the two halves together at the front, and adds a little nose weight.
The pocket is the nose wedge from the fold model: 22.5° between the keel and the top
edge, 24 layers of paper (about 2.4 mm).

| File | Mass (PLA) | What for |
| --- | --- | --- |
| `arrow-nose-cap` | 0.56 g | The cap, 2.8 mm pocket, 25 mm long. |
| `arrow-nose-cap-heavy` | 0.83 g | Same pocket, bigger blunt front: more nose weight. |
| `arrow-nose-cap-fit-2.4` | 0.29 g | Short fit test, tighter pocket. |
| `arrow-nose-cap-fit-3.2` | 0.33 g | Short fit test, looser pocket. |

An A4 Arrow weighs about 5 g, so the cap adds 11 to 17%.

How to try it:

1. Print the two fit tests first. Pick the one that grips the nose without crushing
   it; if neither fits, change `slot` in `nose_cap.py` and run it again.
2. Print upright, standing on the open back, tip up. Add a brim: the footprint is only
   4.4 x 12 mm. 0.4 mm nozzle, 0.12 to 0.16 mm layers, no supports.
3. Fold the Arrow, push the cap on before folding the wings down, and throw. If it
   dives, bend the back edges of the wings up a little.

PLA is hard. The front is blunt and rounded, but don't throw it at faces. TPU prints
the same file and is softer.
