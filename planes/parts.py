"""The "parts of a plane" page: Lab A from the top and from the side, labelled.

Both pictures come from the fold model (the base dart); only the labels are added.
"""

from typing import Any

from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from .build import NOTCH_BACK
from .fold import Facet, comp
from .models import dart
from .render import draw_facets, state_svg, wing_views
from .sheets import line_el

INK, GREEN, RED = "#212529", "#2f9e44", "#e03131"
BAND, TAPE = "#d9480f", "#fff3bf"
FLAP = (15, 35, 15)  # the Arrow lab's steering flaps: slits from the body, depth


def _label(at, to, text, *, anchor="start", size=12.0) -> str:
    """A leader line from a point on the plane (``at``) to its name (at ``to``)."""
    (x, y), (tx, ty) = at, to
    dx = {"start": 2, "end": -2}.get(anchor, 0)
    return (
        f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{INK}" '
        'stroke-width="0.7"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{INK}"/>'
        f'<text x="{tx + dx:.1f}" '
        f'y="{ty + 3:.1f}" font-size="{size}" font-weight="700" fill="{INK}" '
        f'text-anchor="{anchor}" font-family="Inter">{text}</text>'
    )


def _model() -> tuple[dict[str, Any], list[Facet]]:
    d = dart(16)
    return d, d["m"].steps[-1]["before"]


def _fin() -> list[Facet]:
    """The tail fin of Lab A, tucked: the facets its optional step moves."""
    m = dart(16, tail_fin=True)["m"]
    step = next(s for s in m.steps if s["text"].startswith("Optional tail fin"))
    return [f for f in step["after"] if "fin" in f.tags]


def _turn(facets) -> list[Facet]:
    turn = (0, -1, 1, 0, 0, 0)  # (x, y) -> (y, -x): the keel at the bottom
    return [Facet(f.poly, comp(turn, f.M), f.z, f.tags) for f in facets]


def top_view() -> str:
    """The opened plane from above, nose up: nose, wings, stabilizers, back edges."""
    d, st = _model()
    hg, h = d["hinge"], d["h"]
    tip = max(v[0] for f in st for v in f.cur())
    span = tip - hg
    stab = span - 15
    x0, x1, depth = FLAP
    marks = "".join(
        f'<line x1="{hg + sg * stab:.1f}" y1="{h - 60:.1f}" x2="{hg + sg * stab:.1f}" '
        f'y2="{h:.1f}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="1,2.5" '
        'stroke-linecap="round"/>'
        + line_el((hg + sg * x0, h), (hg + sg * x0, h - depth), "cut", 1.4)
        + line_el((hg + sg * x1, h), (hg + sg * x1, h - depth), "cut", 1.4)
        + line_el((hg + sg * x0, h - depth), (hg + sg * x1, h - depth), "bend", 1.4)
        for sg in (-1, 1)
    )
    marks += (  # the tail fin stands up along the middle: a thin line from above
        f'<line x1="{hg:.1f}" y1="{h - 30:.1f}" x2="{hg:.1f}" y2="{h - 2:.1f}" '
        f'stroke="{INK}" stroke-width="2.4"/>'
    )
    body = unary_union([Polygon(f.cur()).buffer(0) for f in st])
    front = body.intersection(box(hg, -1, hg + span, h + 1)).bounds[1]
    labels = (
        _label((hg, front + 1), (hg + 30, front - 20), "nose")
        + _label((hg + span * 0.45, 215), (hg + span + 14, 190), "wing")
        + _label((hg - span * 0.45, 215), (hg - span - 14, 190), "wing", anchor="end")
        + _label((hg + stab + 7, h - 25), (hg + span + 14, h - 40), "stabilizer")
        + _label(
            (hg + (x0 + x1) / 2, h - depth / 2),
            (hg + span + 14, h + 6),
            "steering flap",
        )
        + _label(
            (hg - stab + 6, h), (hg - stab - 10, h + 18), "back edge", anchor="end"
        )
        + _label((hg, 150), (hg - span - 14, 120), "body (below)", anchor="end")
        + _label((hg, h - 20), (hg - span - 14, h - 45), "tail fin", anchor="end")
        + _label((hg, h - 2), (hg + 24, h + 24), "tail")
    )
    return wing_views(
        st, hg, d["near"], d["far"], 640, 520, pad=60, overlay=marks + labels
    )["top"]


def side_view() -> str:
    """The folded body from the side, nose to the left: keel, wing fold, notch."""
    d, st = _model()
    side = _turn([f for f in st if d["near"](f)])
    c, hg, h = d["w"] / 2, d["hinge"], d["h"]
    fin = unary_union([Polygon(f.cur()).buffer(0.01) for f in _turn(_fin())])
    fin_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in fin.exterior.coords)
    tip = min(fin.exterior.coords, key=lambda v: v[1])
    nose = min(v[1] for f in st for v in f.cur())
    nx = nose + NOTCH_BACK
    marks = (
        f'<line x1="0" y1="{-hg:.1f}" x2="{h:.1f}" y2="{-hg:.1f}" stroke="#1971c2" '
        'stroke-width="1.2" stroke-dasharray="5,3"/>'
        f'<line x1="{nx - 4:.1f}" y1="{-c:.1f}" x2="{nx + 4:.1f}" y2="{-c:.1f}" '
        f'stroke="{INK}" stroke-width="3"/>'
        f'<path d="M{nx + 3:.1f},{-c + 0.5:.1f} L{nx - 4:.1f},{-c - 9:.1f}" '
        f'stroke="{RED}" stroke-width="2" stroke-linecap="round"/>'
        f'<polygon points="{fin_pts}" fill="none" stroke="{INK}" stroke-width="0.9" '
        'stroke-dasharray="3,2"/>'
    )
    size = 6.5
    labels = (
        _label((nose + 1, -c - 1), (nose + 8, -c + 16), "nose", size=size)
        + _label((nx, -c), (nx + 14, -c + 16), "notch", size=size)
        + _label((200, -c), (210, -c + 16), "keel (the middle fold)", size=size)
        + _label((45, -hg), (30, -hg - 22), "wing fold", size=size)
        + _label((150, -c - 8), (150, -hg - 30), "body", anchor="middle", size=size)
        + f'<text x="{h - 45:.1f}" y="{-hg - 6:.1f}" font-size="{size}" '
        f'font-weight="700" fill="{INK}" text-anchor="end" font-family="Inter">'
        "wing (folded up)</text>"
        + _label(
            (tip[0] - 2, tip[1] + 3),
            (h - 2, -hg - 30),
            "tail fin (inside)",
            anchor="end",
            size=size,
        )
    )
    return state_svg(side, "back", 640, 300, pad=40, overlay=marks + labels)


def notch_view() -> str:
    """A close-up of the notch from the side, nose to the left: the tape, the slot
    slanting up towards the nose, and the band hooked at its top."""
    d, st = _model()
    side = _turn([f for f in st if d["near"](f)])
    c = d["w"] / 2
    nose = min(v[1] for f in st for v in f.cur())
    nx, k = nose + NOTCH_BACK, -c  # the notch, the keel
    top = (nx - 4, k - 9)  # the top of the slot, where the band sits
    x0, y0, vw, vh = nx - 46, k - 26, 104, 50
    band = (
        f'<path d="M{top[0]:.1f},{top[1] - 0.6:.1f} L{x0:.1f},{k + 12:.1f} '
        f'M{top[0]:.1f},{top[1] + 0.6:.1f} L{x0:.1f},{k + 14.5:.1f}" '
        f'stroke="{BAND}" stroke-width="0.9" fill="none"/>'
        f'<circle cx="{top[0]:.1f}" cy="{top[1]:.1f}" r="1" fill="{BAND}"/>'
    )
    tape = (
        f'<rect x="{nx - 9:.1f}" y="{k - 12:.1f}" width="18" height="12" '
        f'fill="{TAPE}" fill-opacity="0.75" stroke="#e0c341" stroke-width="0.3"/>'
    )
    slot = (
        f'<line x1="{nx - 5:.1f}" y1="{k:.1f}" x2="{nx + 6:.1f}" y2="{k:.1f}" '
        f'stroke="{INK}" stroke-width="1.4"/>'
        f'<path d="M{nx + 3:.1f},{k + 0.3:.1f} L{top[0]:.1f},{top[1]:.1f}" '
        f'stroke="{RED}" stroke-width="1.1" stroke-linecap="round"/>'
    )
    pull = (
        f'<path d="M{nx + 8:.1f},{k + 15:.1f} L{nx + 30:.1f},{k + 15:.1f}" '
        f'stroke="{INK}" stroke-width="0.6"/>'
        f'<polygon points="{nx + 32:.1f},{k + 15:.1f} {nx + 29:.1f},{k + 13.5:.1f} '
        f'{nx + 29:.1f},{k + 16.5:.1f}" fill="{INK}"/>'
    )

    def lab(at, to, text, anchor="start"):
        (x, y), (tx, ty) = at, to
        return (
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" '
            f'stroke="{INK}" stroke-width="0.25"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="0.6" fill="{INK}"/>'
            f'<text x="{tx + (1 if anchor == "start" else -1):.1f}" y="{ty + 1:.1f}" '
            f'font-size="2.8" font-weight="700" fill="{INK}" text-anchor="{anchor}" '
            f'font-family="Inter">{text}</text>'
        )

    labels = (
        lab((nx + 0.5, k - 4.5), (nx + 12, k - 14), "slot: 5 mm, slanting to the nose")
        + lab(top, (nx + 6, k - 21), "the band sits at the top of the slot")
        + lab((nx - 8, k - 10), (nx - 22, k - 17), "tape", "end")
        + lab((nx + 5, k + 0.7), (nx + 10, k + 6), "black mark on the keel")
        + lab((x0 + 14, k + 8.6), (x0 + 18, k + 19), "band to the launcher")
        + f'<text x="{nx + 19:.1f}" y="{k + 12.5:.1f}" font-size="2.8" '
        f'font-weight="700" fill="{INK}" text-anchor="middle" font-family="Inter">'
        "pull the plane back</text>"
        + f'<text x="{x0 + 2:.1f}" y="{y0 + 5:.1f}" font-size="2.8" '
        f'font-weight="700" fill="{INK}" font-family="Inter">← nose</text>'
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="{x0:.1f} {y0:.1f} {vw} {vh}">'
        f"{draw_facets(side, 'back', view='back', sw=0.3)}{tape}{slot}{band}{pull}"
        f"{labels}</svg>"
    )


PARTS = (
    (
        "Nose",
        "The front. Paper (or a clip) in the nose keeps the plane pointing "
        "forward. Too much and it dives.",
    ),
    (
        "Strong nose",
        "The nose point turned back inside between the two halves. Recommended: "
        "the nose survives crashes into walls and floors instead of crumpling, and "
        "a strong rubber band can't fold it up. It hardly changes how the plane "
        "flies: the balance point moves back only 2 mm or less.",
    ),
    (
        "Wings",
        "Hold the plane up in the air. Big wings float longer but fly "
        "slower; small wings are fast but drop sooner.",
    ),
    (
        "Body",
        "The narrow part under the wings that you hold. It keeps the plane "
        "going straight, like the keel of a boat.",
    ),
    ("Keel", "The bottom edge of the body: the middle fold of the sheet."),
    (
        "Wing fold",
        "Where the wing starts. It decides how deep the body is "
        "and how big the wings are (the Arrow lab changes just this).",
    ),
    (
        "Stabilizers",
        "The wing tips bent straight up. They stop the "
        "plane swerving and spinning, most of all when it flies fast.",
    ),
    (
        "Tail fin",
        "The little triangle sticking up between the wings at the back: the back "
        "corner of the body pushed up inside. Like the feathers on an arrow it helps "
        "the plane fly straight, though the body under the wings already does most "
        "of that, and it is small (about 1 cm). Bend its back edge a little to one "
        "side and it steers like a rudder. It holds the halves together only at the "
        "very back.",
    ),
    (
        "Back edges (elevators)",
        "The back of the wings. Bend them up a little "
        "and the nose lifts; bend them down and it dives.",
    ),
    (
        "Steering flaps",
        "Two small flaps cut into the back edge, one on each wing. Both up: the "
        "nose lifts. Left flap up and right flap down (seen from behind): the plane "
        "turns left. The other way round: it turns right.",
    ),
    (
        "Rudder",
        "A flap at the back of a fin that turns the plane. Bend the back 1 cm of "
        "both stabilizers a little to the same side: the plane turns that way.",
    ),
    (
        "V-shape (dihedral)",
        "Wing tips a little higher than the body. A shallow V makes the plane "
        "steadier.",
    ),
    ("Notch", "A short slot in the body where the rubber band hooks in."),
    ("Tail", "The back end of the plane."),
)

FOLDS = (
    ("Valley fold", "Fold towards you: the crease sinks like a valley. Blue dashes."),
    (
        "Mountain fold",
        "Fold away from you, behind: the crease sticks up "
        "like a mountain ridge. Red dash-dot.",
    ),
    ("Crease", "The line a fold leaves. Run a fingernail along it to make it sharp."),
    ("Flap", "A part of the paper folded over another part."),
    (
        "Tuck (reverse fold)",
        "Crease a fold, unfold it, open the halves a little and push the corner in "
        "between them so it turns inside out. The strong nose and the tail fin are "
        "tucks.",
    ),
    (
        "Landing line",
        "A thin black line on the sheet: the edge you fold should land right on it.",
    ),
)

NOTCH_STEPS = (
    "Fold the plane first. Find the black mark on the keel, the bottom edge of the "
    "body, 7.5 cm behind the nose: it shows where the edges of the flaps meet. On D, "
    "E and G the nose triangle covers the keel there, so their mark is further back, "
    "just behind the triangle's point, and the notch goes in front of it (the step "
    "on each plane says how far).",
    "Put a piece of tape around the bottom of the body over the mark, both sides. It "
    "stops the slot tearing.",
    "With a grown-up, cut a 5 mm slot up into the body at the mark, slanting towards "
    "the nose. The band sits at the top of the slot and slips out when it goes slack.",
    "Pulling hard, and the nose folds up? Fold the <b>strong nose</b> (recommended "
    "on every lab plane, it also survives crashes): the point tucks inside and holds "
    "the halves together. On A, B, C and F the slot cuts through it too.",
)

LAUNCHER_STEPS = (
    "Take a pencil or a short ruler and a rubber band. Loop the band over one end and "
    "tape it down, so it sticks out like a hook.",
    "Hold the stick in one hand, pointing forward. With the other hand, hook the band "
    "into the notch and hold the plane by the tail.",
    "Pull the tail back, always the same length (mark it on the stick for a fair "
    "test). Aim a little up, never at people or animals, and let go.",
    "No stick? Hook the band over your thumb and first finger spread like a V.",
)
