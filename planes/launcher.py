"""The rubber band launcher page: the track, its low rails and the band, drawn to scale.

Sizes are in mm. The plane in every picture is Lab A's outline from the fold model
(the base dart), with the notch ``NOTCH_BACK`` behind its nose; only the launcher is
drawn by hand. Nothing here has been built yet: the numbers come from the geometry
below, not from test launches.

How the band and the groove fit together: the band touches the plane only at the top
of the notch, ``SLOT`` above the keel. From there its two halves run out sideways and
a little down, so they pass over rails lower than that. The band's ends sit ``BOARD``
below the top of the track, in front of its end, so when the band goes straight it
is lower than the keel and the plane flies over it.
"""

from collections.abc import Callable

from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from .build import NOTCH_BACK
from .parts import _model, _turn

INK, BAND, RAIL, WOOD = "#212529", "#d9480f", "#1971c2", "#e9d8b4"
PAPER, MUTED = "#ffffff", "#868e96"

TRACK_L, TRACK_W, BOARD = 450, 30, 4  # the track: a wooden ruler or a slat
RAIL_W, RAIL_H, GAP = 6, 2, 5  # the rails: thin card strips, a keel-wide gap
SLOT = 4.5  # how high the band sits: the top of the 5 mm slanting slot
ANCHOR = 100  # each band end this far out to the side (20 cm apart)
AHEAD = 20  # and this far in front of the end of the track
PLATE = (40, 240)  # the front plate the band ends are fixed to: depth, width
MARKS = (("science", 100), ("maximum", 150))  # where the notch goes before a launch
PULL = MARKS[1][1]  # the pictures show the plane at the maximum mark


def leg_height(lateral: float) -> float:
    """Height of a band half above the track top where it is ``lateral`` mm out
    from the middle: a straight line from the notch down to its end, so it does not
    depend on how far the plane is pulled back."""
    return SLOT - (SLOT + BOARD) * lateral / ANCHOR


def clearances() -> dict[str, float]:
    """How far the band passes above the rails and the track's side edges (mm)."""
    rail_edge = GAP / 2 + RAIL_W
    return {
        "rails": leg_height(rail_edge) - RAIL_H,
        "track edge": leg_height(TRACK_W / 2),
        "keel at the end": BOARD,
    }


def _outlines() -> tuple[Polygon, Polygon, float]:
    """Lab A from above (wings open, nose at x=0 pointing to -x) and its body from
    the side (keel at y=0, nose at x=0), plus the wing span."""
    d, st = _model()
    hg = d["hinge"]
    c = d["w"] / 2
    flat = unary_union([Polygon(f.cur()).buffer(0) for f in st])
    wing = flat.intersection(box(hg, -1, d["w"] + 1, d["h"] + 1))
    half = [(y, x - hg) for x, y in wing.exterior.coords]
    nose = min(y for y, _ in half)
    top = unary_union(
        [Polygon([(y - nose, s * w) for y, w in half]).buffer(0.01) for s in (1, -1)]
    )
    side = _turn([f for f in st if d["near"](f)])
    sil = unary_union([Polygon(f.cur()).buffer(0.01) for f in side])
    body = sil.intersection(box(-1, -hg, d["h"] + 1, -c))
    bx = min(x for x, _ in body.exterior.coords)
    body = Polygon([(x - bx, -(y + c)) for x, y in body.exterior.coords])
    span = max(w for _, w in half)
    return top, body, span


def _poly(p: Polygon, fx, **attrs: str) -> str:
    pts = " ".join(
        f"{a:.1f},{b:.1f}" for a, b in (fx(x, y) for x, y in p.exterior.coords)
    )
    extra = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return f'<polygon points="{pts}" {extra}/>'


def _text(x, y, s, *, size=9.0, anchor="start") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{INK}" text-anchor="{anchor}" font-family="Inter">{s}</text>'
    )


def _note(x, y, s, *, anchor="start") -> str:
    """A small grey note: a scale, a caption inside a picture."""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="8" fill="{MUTED}" '
        f'text-anchor="{anchor}" font-family="Inter">{s}</text>'
    )


def _lead(at, to, s, *, size=9.0, anchor="start") -> str:
    (x, y), (tx, ty) = at, to
    dx = {"start": 2, "end": -2}.get(anchor, 0)
    return (
        f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{INK}" '
        f'stroke-width="{size / 14:.2f}"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size / 6:.2f}" fill="{INK}"/>'
        + _text(tx + dx, ty + size / 3, s, size=size, anchor=anchor)
    )


def _svg(view: tuple[float, float, float, float], body: str) -> str:
    x, y, w, h = view
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} '
        f'{h:.1f}">{body}</svg>'
    )


def top_view() -> str:
    """From above, nose to the right: the track, the rails, the plate at the front,
    the band in a V from its two ends to the notch, the plane over it."""
    top, _, _ = _outlines()
    nx = -PULL  # the notch; the end of the track is x=0
    nose = nx + NOTCH_BACK
    back = -TRACK_L
    pd, pw = PLATE
    g = GAP / 2
    parts = [
        f'<rect x="{-pd / 2:.1f}" y="{-pw / 2:.1f}" width="{pd:.1f}" '
        f'height="{pw:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.8" rx="2"/>',
        f'<rect x="{back:.1f}" y="{-TRACK_W / 2:.1f}" width="{TRACK_L:.1f}" '
        f'height="{TRACK_W:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.8"/>',
    ]
    for s in (1, -1):
        y0 = g if s > 0 else -g - RAIL_W
        parts.append(
            f'<rect x="{back + 30:.1f}" y="{y0:.1f}" width="{TRACK_L - 30:.1f}" '
            f'height="{RAIL_W:.1f}" fill="{RAIL}" fill-opacity="0.35" stroke="{RAIL}" '
            'stroke-width="0.6"/>'
        )
    for name, m in MARKS:
        parts.append(
            f'<line x1="{-m:.1f}" y1="{-TRACK_W / 2:.1f}" x2="{-m:.1f}" '
            f'y2="{TRACK_W / 2:.1f}" stroke="{INK}" stroke-width="1.2"/>'
        )
        parts.append(_text(-m, TRACK_W / 2 + 11, name, size=8, anchor="middle"))
    ends = [(AHEAD, s * ANCHOR) for s in (1, -1)]
    parts.append(
        f'<line x1="{ends[0][0]:.1f}" y1="{ends[0][1]:.1f}" x2="{ends[1][0]:.1f}" '
        f'y2="{ends[1][1]:.1f}" stroke="{BAND}" stroke-width="1.2" '
        'stroke-dasharray="4,3" opacity="0.7"/>'
    )
    for ex, ey in ends:
        parts.append(
            f'<line x1="{nx:.1f}" y1="0" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{BAND}" stroke-width="2"/>'
            f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.5" fill="{INK}"/>'
        )
    parts.append(
        _poly(
            top,
            lambda x, y: (nose - x, y),
            fill=PAPER,
            fill_opacity="0.55",
            stroke=INK,
            stroke_width="1",
        )
    )
    parts.append(f'<circle cx="{nx:.1f}" cy="0" r="3" fill="{BAND}"/>')
    parts += [
        _lead((nx, 0), (nx - 40, -118), "notch"),
        _lead((-380, -g - RAIL_W / 2), (-400, -60), "rails"),
        _lead((-300, TRACK_W / 2 - 2), (-320, 60), "track"),
        _lead((AHEAD, ANCHOR), (AHEAD + 25, ANCHOR + 14), "band end"),
        _lead((pd / 2 - 4, -60), (pd / 2 + 20, -80), "front plate"),
        _lead((AHEAD, 40), (AHEAD + 25, 40), "band when straight"),
        _lead((nose - 120, -60), (nose - 60, -125), "plane (from above)"),
    ]
    return _svg((back - 10, -150, TRACK_L + 160, 300), "".join(parts))


def side_view() -> str:
    """From the side, nose to the right, heights four times bigger than lengths: the
    band runs from the top of the notch down to its end, which is in front of the
    track and lower than its top."""
    _, body, _ = _outlines()
    nx = -PULL
    nose = nx + NOTCH_BACK
    pd, _ = PLATE
    v = 4  # heights are drawn this many times bigger

    def pt(x: float, y: float) -> tuple[float, float]:
        return x, y * v

    def rect(x, y, w, h, **a: str) -> str:
        extra = " ".join(f'{n.replace("_", "-")}="{val}"' for n, val in a.items())
        return (
            f'<rect x="{x:.1f}" y="{y * v:.1f}" width="{w:.1f}" height="{h * v:.1f}" '
            f"{extra}/>"
        )

    def seg(a, b, color, w) -> str:
        (x0, y0), (x1, y1) = pt(*a), pt(*b)
        return (
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
            f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
        )

    notch_top = (nx + 2, -SLOT)
    parts = [
        rect(-420, BOARD, 390, 12, fill="#f1f3f5", stroke=MUTED, stroke_width="0.6"),
        _note(-225, (BOARD + 8) * v, "table or box", anchor="middle"),
        rect(-pd / 2, BOARD, pd, 1.5, fill=WOOD, stroke=INK, stroke_width="0.6"),
        rect(-420, 0, 420, BOARD, fill=WOOD, stroke=INK, stroke_width="0.6"),
        rect(
            -420,
            -RAIL_H,
            420,
            RAIL_H,
            fill=RAIL,
            fill_opacity="0.35",
            stroke=RAIL,
            stroke_width="0.5",
        ),
        _poly(
            body,
            lambda x, y: (nose - x, -y * v),
            fill=PAPER,
            fill_opacity="0.85",
            stroke=INK,
            stroke_width="0.9",
        ),
        seg((nx - 3, 0), notch_top, "#e03131", 1.4),
        seg(notch_top, (AHEAD, BOARD), BAND, 1.8),
        seg((AHEAD - 12, BOARD), (AHEAD + 40, BOARD), BAND, 1.2).replace(
            "/>", ' stroke-dasharray="3,3" opacity="0.7"/>'
        ),
        f'<circle cx="{AHEAD:.1f}" cy="{BOARD * v:.1f}" r="3" fill="{INK}"/>',
    ]
    parts += [
        _lead(
            pt(*notch_top), (nx - 20, -78), "band at the top of the notch", anchor="end"
        ),
        _lead((-330, -RAIL_H * v / 2), (-350, -40), "rails, 2 mm", anchor="end"),
        _lead((-380, BOARD * v / 2), (-395, 52), "track, 4 mm"),
        _lead((AHEAD, BOARD * v), (AHEAD + 6, 46), "band end, 4 mm lower"),
        _lead((-pd / 2 + 6, (BOARD + 0.8) * v), (-70, 68), "front plate", anchor="end"),
        _lead((AHEAD + 30, BOARD * v), (AHEAD + 40, -20), "band when straight:"),
        _text(AHEAD + 42, -8, "below the keel", size=9),
        _text(nose - 40, -70, "plane →", size=9),
        _note(-420, -88, "heights drawn 4 times bigger"),
    ]
    return _svg((-430, -100, 580, 185), "".join(parts))


def front_view() -> str:
    """From the front: the keel between the rails, the wings above, and the band's
    two halves running from the notch out over the rails to its ends. Top: the whole
    width. Bottom: the middle, eight times bigger."""
    _, body, span = _outlines()
    cut = body.intersection(box(NOTCH_BACK - 0.5, -50, NOTCH_BACK + 0.5, 50))
    depth = cut.bounds[3]
    g = GAP / 2

    def scene(
        k: float, ox: float, oy: float
    ) -> tuple[str, Callable[..., tuple[float, float]]]:
        def p(x, y):
            return ox + x * k, oy + y * k

        def rect(x, y, w, h, **a):
            (x0, y0), (x1, y1) = p(x, y), p(x + w, y + h)
            extra = " ".join(f'{n.replace("_", "-")}="{val}"' for n, val in a.items())
            return (
                f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" '
                f'height="{y1 - y0:.1f}" {extra}/>'
            )

        lift = 0.06  # the wings rise a little towards the tips (a shallow V)
        half = [
            (0, 0),
            (1.2, -depth),
            (span, -depth - span * lift),
            (span + 1, -depth - span * lift - 15),
        ]
        out = [
            rect(
                -PLATE[1] / 2,
                BOARD,
                PLATE[1],
                1.5,
                fill=WOOD,
                stroke=INK,
                stroke_width="0.6",
            ),
            rect(
                -TRACK_W / 2,
                0,
                TRACK_W,
                BOARD,
                fill=WOOD,
                stroke=INK,
                stroke_width="0.6",
            ),
        ]
        for x0 in (g, -g - RAIL_W):
            out.append(
                rect(
                    x0,
                    -RAIL_H,
                    RAIL_W,
                    RAIL_H,
                    fill=RAIL,
                    fill_opacity="0.35",
                    stroke=RAIL,
                    stroke_width="0.6",
                )
            )
        for s in (1, -1):
            pts = " ".join(
                f"{a:.1f},{b:.1f}" for a, b in (p(s * x, y) for x, y in half)
            )
            out.append(
                f'<polyline points="{pts}" fill="none" stroke="{INK}" '
                'stroke-width="1.6" stroke-linejoin="round"/>'
            )
        for s in (1, -1):
            (ax, ay), (bx, by) = p(0, -SLOT), p(s * ANCHOR, BOARD)
            out.append(
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
                f'stroke="{BAND}" stroke-width="2"/>'
            )
            out.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3.5" fill="{INK}"/>')
        cx, cy = p(0, -SLOT)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{BAND}"/>')
        return "".join(out), p

    whole, p1 = scene(2.0, 240, 100)
    whole += (
        _lead(p1(ANCHOR, BOARD), p1(ANCHOR - 15, BOARD + 9), "band end", anchor="end")
        + _lead(
            p1(-span * 0.55, -depth - span * 0.55 * 0.06),
            p1(-span * 0.5, -40),
            "wing",
            anchor="end",
        )
        + _lead(p1(0, -4), p1(14, -22), "keel and notch")
        + _lead(p1(-110, BOARD + 0.7), p1(-100, BOARD + 9), "front plate")
        + f'<rect x="{240 - 56:.1f}" y="{100 - 30:.1f}" width="112" height="46" '
        f'fill="none" stroke="{MUTED}" stroke-width="0.8" stroke-dasharray="3,2"/>'
    )
    top = 135
    zoom, p2 = scene(8.0, 240, top + 16 * 8)
    zoom += (
        _lead(p2(0, -SLOT), p2(-7, -12.5), "band in the notch, 4.5 mm up", anchor="end")
        + _lead(p2(g + RAIL_W / 2, -RAIL_H / 2), p2(14, 6), "rail, 2 mm")
        + _lead(p2(0, -0.5), p2(-4, 6), "keel in the gap", anchor="end")
        + _lead(p2(9.5, -leg_height(9.5)), p2(12, -12.5), "band passes over the rail")
        + _lead(p2(-TRACK_W / 2 + 2, BOARD - 1), p2(-20, 7), "track", anchor="end")
    )
    frame = (
        f'<rect x="8" y="{top:.1f}" width="464" height="205" fill="none" '
        f'stroke="{MUTED}" stroke-width="0.8" rx="6"/>'
        + _note(16, top + 14, "the middle, 8 times bigger")
        + f'<clipPath id="lz"><rect x="8" y="{top:.1f}" width="464" height="205" '
        'rx="6"/></clipPath>'
    )
    return _svg(
        (0, 0, 480, top + 212), whole + frame + f'<g clip-path="url(#lz)">{zoom}</g>'
    )


QUICK = (
    "Take a pencil or a short ruler and a rubber band. Loop the band over one end and "
    "tape it down, so it sticks out like a hook.",
    "Hold the stick in one hand, pointing forward. With the other hand, hook the band "
    "into the notch and hold the plane by the tail.",
    "Pull the tail back, always the same length (mark it on the stick). Aim a little "
    "up, never at people or animals, and let go.",
    "No stick? Hook the band over your thumb and first finger spread like a V.",
)

WHY = (
    "The quick launcher pulls the plane from one point, and that point moves with "
    "your hand: up, down or to the side, and the plane follows. Each flight starts a "
    "little differently, so two planes can't be compared.",
    "The steady launcher works like a crossbow: the band pulls from two ends, one on "
    "each side, so it always pulls towards the middle. The keel runs between two low "
    "rails, so the plane can only leave straight. Marks on the track set how far you "
    "pull, so the push is the same every time.",
)

HOW_BAND_AND_RAILS = (
    "<b>The band touches the plane at one spot only:</b> the top of the notch, "
    "about 4.5 mm above the keel. From there its two halves run out to the sides and "
    "a little down.",
    "<b>So the rails must be lower than the notch.</b> They are 2 mm high and guide "
    "only the bottom edge of the keel, and the band passes just over them (front "
    "view). Tall rails, like a groove the keel sinks into, would be in the band's way.",
    "<b>The band even helps:</b> it pulls a little down as well as forward, which "
    "keeps the keel in the gap between the rails.",
    "<b>At the end the band has to get out of the way.</b> Its ends are in front of "
    "the track and 4 mm lower than its top. When the band goes straight it is lower "
    "than the keel: it drops out of the slanting slot, and the plane flies on over it "
    "(side view).",
    "<b>Why not raise the ends?</b> The pull points only 3 to 4 degrees down while "
    "the plane is pulled back, gentle enough to keep the keel on the track without "
    "dragging. Only in the last few centimetres does it turn steeply down, and that "
    "is what pulls the band out of the notch. Ends as high as the notch or higher "
    "would lift the nose and keep the band hooked. If the plane seems pressed down, "
    "raise the ends to 2 mm below the track top, but never above it, or the band "
    "catches the keel at the end.",
)

BUILD = (
    "<b>Track:</b> a straight wooden ruler or slat, about 3 cm wide, 45 cm long and "
    "4 mm thick. Cover the top with smooth packing tape.",
    "<b>Rails:</b> two strips of cereal-box card, 6 mm wide and 40 cm long, three "
    "layers glued together (about 2 mm high, no more). Tape them along the middle of "
    "the track with a 5 mm gap between them, so the keel slides between them without "
    "rubbing. They stop exactly at the front end of the track. Round off their back "
    "ends and wrap them in packing tape so they are smooth.",
    "<b>Front plate:</b> stiff cardboard, about 24 by 4 cm. Tape it across the "
    "underside of the track's front end, so that 2 cm sticks out in front.",
    "<b>Band:</b> tie a long rubber band (or two looped together) across the front "
    "corners of the plate, 20 cm apart, through two small slits. It should be just "
    "straight, not slack.",
    '<b>Marks:</b> draw two lines across the track, 10 cm ("science") and 15 cm '
    '("maximum") behind its front end.',
    "<b>Angle:</b> point the track a little up: put a book about 4 cm thick under "
    "its front end (about 5 degrees), with the front plate sticking out past the "
    "book's edge so the band can drop. If the plane climbs and stalls, use a thinner "
    "book; if it dives, a thicker one (8 cm is about 10 degrees). Once it flies well, "
    "keep the same book for every plane you compare.",
)

LAUNCH = (
    "Sit the plane on the track with its keel between the rails, hook the band into "
    "the notch and pull the plane back by the tail until the notch is at a mark.",
    "Let go without pushing or twisting: open your fingers. A clothes peg holding the "
    "tail, squeezed open, is even steadier.",
    "Look at the plane before each launch. A crash bends the nose or a wing, and then "
    "it is a different plane.",
    "Test the launcher first: launch one plane five times from the science mark and "
    "mark where it lands. When the five land close together, compare planes.",
)

SLIDER = (
    "If the band catches on the rails, or a plane's body is too shallow for the "
    "notch: let the band pull a small cardboard slider that runs between the rails "
    "and pushes the plane from behind. A block at the front end stops the slider, and "
    "the plane flies on, like a plane leaving an aircraft carrier. It needs more "
    "building, and the slider adds friction, so try the plain version first."
)
