"""The folded nose as a printed part sees it: its angle and how many layers it has."""

import math
from dataclasses import dataclass

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from .fold import Facet

PAPER_MM = 0.1  # one layer of 80 g/m² office paper


@dataclass(frozen=True)
class Nose:
    angle: float  # degrees between the keel and the top edge of the nose, side view
    layers: int  # paper layers through the nose, both halves together

    @property
    def thickness(self) -> float:
        return self.layers * PAPER_MM


def nose(facets: list[Facet], at: float = 20.0) -> Nose:
    """Measure the nose of a plane folded in half, `at` mm behind the tip.

    `facets` is the flat-folded state before the wings go down: the keel is the
    lowest x, the tip the lowest y.
    """
    polys = [Polygon(f.cur()) for f in facets]
    shape = unary_union(polys)
    keel, tip, _, _ = shape.bounds
    y = tip + at
    cut = shape.intersection(LineString([(keel - 1, y), (keel + 1000, y)]))
    height = cut.bounds[2] - keel
    probe = Point(keel + height / 4, y)
    layers = sum(p.contains(probe) for p in polys)
    return Nose(angle=math.degrees(math.atan2(height, at)), layers=layers)
