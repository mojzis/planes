"""Printable nose cap for the Arrow: STL (to slice) and STEP (to edit) in cad/out/.

    uv run --group cad python cad/nose_cap.py

The pocket is the Arrow's folded nose, measured from the fold model: a wedge with the
keel along the bottom and the top edge at the nose angle, as thick as its layers.
Lengths in mm. X runs back from the paper tip, Z up from the keel, Y across.
"""

import math
from dataclasses import dataclass
from pathlib import Path

from build123d import (
    Axis,
    BuildPart,
    BuildSketch,
    Mode,
    Plane,
    Polygon,
    export_step,
    export_stl,
    extrude,
    fillet,
)

from planes.models import arrow
from planes.nose import nose

OUT = Path(__file__).parent / "out"
PLA = 1.24  # g/cm³


@dataclass(frozen=True)
class Cap:
    name: str
    slot: float  # pocket width: the folded nose plus a little air
    length: float = 25.0  # how far the cap reaches back along the keel
    wall: float = 0.8  # two lines of a 0.4 mm nozzle
    tip: float = 4.0  # solid, blunt nose in front of the paper tip
    front: float = 3.0  # height of the blunt front above the keel
    air: float = 0.5  # gap in front of the paper tip, which is never quite sharp


def build(cap: Cap, angle: float):
    t = math.tan(math.radians(angle))
    w, top = cap.wall, cap.wall / math.cos(math.radians(angle))
    xf = (cap.front - top) / t  # where the sloped top meets the blunt front
    outer = [
        (-cap.tip, -w),
        (cap.length, -w),
        (cap.length, cap.length * t + top),
        (xf, cap.front),
        (-cap.tip, cap.front),
    ]
    back = cap.length + 1  # the pocket runs out through the back
    pocket = [(-cap.air, 0), (back, 0), (back, (back + cap.air) * t)]
    half = cap.slot / 2
    with BuildPart() as part:
        with BuildSketch(Plane.XZ):
            Polygon(*outer, align=None)
        extrude(amount=half + w, both=True)
        front = part.edges().filter_by(Axis.Y).sort_by(Axis.X)[:2]
        fillet(front, radius=min(cap.tip, cap.front + w) / 2 - 0.1)
        nose_edges = part.edges().filter_by(Axis.X, reverse=True).group_by(Axis.X)[0]
        fillet(nose_edges, radius=w - 0.05)
        with BuildSketch(Plane.XZ):
            Polygon(*pocket, align=None)
        extrude(amount=half, both=True, mode=Mode.SUBTRACT)
    return part.part


def main() -> None:
    m = arrow(beak=False)["m"]
    n = nose(m.steps[-1]["before"])
    print(f"Arrow nose: {n.angle:.1f}°, {n.layers} layers ≈ {n.thickness:.1f} mm")  # noqa: T201
    OUT.mkdir(exist_ok=True)
    caps = [
        Cap("arrow-nose-cap", slot=2.8),
        Cap("arrow-nose-cap-heavy", slot=2.8, tip=9.0, front=5.0),
        Cap("arrow-nose-cap-fit-2.4", slot=2.4, length=15.0),
        Cap("arrow-nose-cap-fit-3.2", slot=3.2, length=15.0),
    ]
    for cap in caps:
        solid = build(cap, n.angle)
        export_stl(solid, str(OUT / f"{cap.name}.stl"))
        export_step(solid, str(OUT / f"{cap.name}.step"))
        bb = solid.bounding_box()
        print(  # noqa: T201
            f"{cap.name}: {solid.volume * PLA / 1000:.2f} g PLA, "
            f"{bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm"
        )


if __name__ == "__main__":
    main()
