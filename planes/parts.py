"""The "parts of a plane" page: Lab A from the top and from the side, labelled.

Both pictures come from the fold model (the base dart); only the labels are added.
"""

from typing import Any

from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from .build import NOTCH_BACK
from .fold import Facet, comp
from .models import dart
from .render import state_svg, wing_views

INK, GREEN, RED = "#212529", "#2f9e44", "#e03131"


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


def top_view() -> str:
    """The opened plane from above, nose up: nose, wings, stabilizers, back edges."""
    d, st = _model()
    hg, h = d["hinge"], d["h"]
    tip = max(v[0] for f in st for v in f.cur())
    span = tip - hg
    stab = span - 15
    marks = "".join(
        f'<line x1="{hg + sg * stab:.1f}" y1="{h - 60:.1f}" x2="{hg + sg * stab:.1f}" '
        f'y2="{h:.1f}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="1,2.5" '
        'stroke-linecap="round"/>'
        for sg in (-1, 1)
    )
    body = unary_union([Polygon(f.cur()).buffer(0) for f in st])
    front = body.intersection(box(hg, -1, hg + span, h + 1)).bounds[1]
    labels = (
        _label((hg, front + 1), (hg + 30, front - 20), "nose")
        + _label((hg + span * 0.45, 215), (hg + span + 14, 190), "wing")
        + _label((hg - span * 0.45, 215), (hg - span - 14, 190), "wing", anchor="end")
        + _label((hg + stab + 7, h - 25), (hg + span + 14, h - 40), "stabilizer (fin)")
        + _label(
            (hg - stab / 2, h), (hg - stab / 2 - 20, h + 18), "back edge", anchor="end"
        )
        + _label((hg, 150), (hg - span - 14, 120), "body (below)", anchor="end")
        + _label((hg, h - 2), (hg + 24, h + 18), "tail")
    )
    return wing_views(
        st, hg, d["near"], d["far"], 640, 520, pad=60, overlay=marks + labels
    )["top"]


def side_view() -> str:
    """The folded body from the side, nose to the left: keel, wing fold, notch."""
    d, st = _model()
    turn = (0, -1, 1, 0, 0, 0)  # (x, y) -> (y, -x): the keel at the bottom
    side = [Facet(f.poly, comp(turn, f.M), f.z, f.tags) for f in st if d["near"](f)]
    c, hg, h = d["w"] / 2, d["hinge"], d["h"]
    nose = min(v[1] for f in st for v in f.cur())
    nx = nose + NOTCH_BACK
    marks = (
        f'<line x1="0" y1="{-hg:.1f}" x2="{h:.1f}" y2="{-hg:.1f}" stroke="#1971c2" '
        'stroke-width="1.2" stroke-dasharray="5,3"/>'
        f'<circle cx="{nx:.1f}" cy="{-c - 4:.1f}" r="3" fill="{INK}"/>'
        f'<path d="M{nx + 3:.1f},{-c + 0.5:.1f} L{nx - 4:.1f},{-c - 9:.1f}" '
        f'stroke="{RED}" stroke-width="2" stroke-linecap="round"/>'
    )
    size = 6.5
    labels = (
        _label((nose + 1, -c - 1), (nose + 8, -c + 16), "nose", size=size)
        + _label((nx, -c - 4), (nx + 14, -c + 16), "notch", size=size)
        + _label((200, -c), (210, -c + 16), "keel (the middle fold)", size=size)
        + _label((45, -hg), (30, -hg - 22), "wing fold", size=size)
        + _label((150, -c - 8), (150, -hg - 30), "body", anchor="middle", size=size)
        + f'<text x="{h - 4:.1f}" y="{-hg - 6:.1f}" font-size="{size}" '
        f'font-weight="700" fill="{INK}" text-anchor="end" font-family="Inter">'
        "wing (folded up)</text>"
    )
    return state_svg(side, "back", 640, 300, pad=40, overlay=marks + labels)


PARTS = (
    (
        "Nose",
        "špička",
        "The front. Paper (or a clip) in the nose keeps the plane pointing "
        "forward. Too much and it dives.",
    ),
    (
        "Wings",
        "křídla",
        "Hold the plane up in the air. Big wings float longer but fly "
        "slower; small wings are fast but drop sooner.",
    ),
    (
        "Body",
        "trup",
        "The narrow part under the wings that you hold. It keeps the plane "
        "going straight, like the keel of a boat.",
    ),
    ("Keel", "kýl", "The bottom edge of the body: the middle fold of the sheet."),
    (
        "Wing fold",
        "ohyb křídla",
        "Where the wing starts. It decides how deep the body is "
        "and how big the wings are (the Arrow lab changes just this).",
    ),
    (
        "Stabilizers (fins)",
        "směrovky",
        "The wing tips bent straight up. They stop the "
        "plane swerving and spinning, most of all when it flies fast.",
    ),
    (
        "Back edges (elevators)",
        "výškovky",
        "The back of the wings. Bend them up a little "
        "and the nose lifts; bend them down and it dives.",
    ),
    (
        "Rudder",
        "kormidlo",
        "A flap at the back of a fin that turns the plane. Bend the back 1 cm of "
        "both stabilizers a little to the same side: the plane turns that way.",
    ),
    (
        "V-shape (dihedral)",
        "vzepětí",
        "Wing tips a little higher than the body. A shallow "
        "V makes the plane steadier.",
    ),
    ("Notch", "zářez", "A short slot in the body where the rubber band hooks in."),
    ("Tail", "ocas", "The back end of the plane."),
)

FOLDS = (
    (
        "Valley fold",
        "údolní sklad",
        "Fold towards you: the crease sinks like a valley. Blue dashes.",
    ),
    (
        "Mountain fold",
        "horský sklad",
        "Fold away from you, behind: the crease sticks up "
        "like a mountain ridge. Red dash-dot.",
    ),
    (
        "Crease",
        "přehyb",
        "The line a fold leaves. Run a fingernail along it to make it sharp.",
    ),
    ("Flap", "chlopeň", "A part of the paper folded over another part."),
    (
        "Landing line",
        "cílová čára",
        "A thin black line on the sheet: the edge you fold should land right on it.",
    ),
)

NOTCH_STEPS = (
    "Fold the plane first. Find the black dot near the bottom of the body, 7.5 cm "
    "behind the nose. It is printed inside, so hold the plane up against a window if "
    "you can't see it.",
    "Put a piece of tape around the bottom of the body over the dot, both sides. It "
    "stops the slot tearing.",
    "With a grown-up, cut a 5 mm slot up into the body at the dot, slanting towards "
    "the nose. The band sits at the top of the slot and slips out when it goes slack.",
    "Pulling hard, and the nose folds up? Fold the <b>strong nose</b> (the optional "
    "step on planes A, B, C and F): the point tucks inside, and the slot cuts through "
    "it too.",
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
