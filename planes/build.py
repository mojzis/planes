"""Turn a plane file (``Spec``) into everything its page and PDFs show (``Plane``).

Every fold step gets a flat diagram and a 3D view of the fold half done. The wing
fold of a wing plane is shown on the folded plane instead, and an ``Optional`` step
(the beak) on the plane with its halves pressed together. Wing planes then get the
"open the wings" step, stabilizers and flaps from their ``Spec``.
"""

import html
import math
from dataclasses import dataclass
from typing import Any

from shapely.geometry import LineString, Point, Polygon

from . import iso, render
from .fold import Facet, ap, comp, inv
from .render import state_svg, wing_views
from .sheets import (
    label_half,
    landing_targets,
    line_el,
    line_sheet_svg,
    on_top,
    visible_creases,
)
from .spec import A4, Flaps, Paper, Spec

render.DECO_ID = "back"


@dataclass
class Panel:
    """One step: its number (None for the closing panel), text as HTML, pictures."""

    n: int | None
    text: str
    flat: str | None = None
    view3d: str | None = None
    optional: bool = False


@dataclass
class Plane:
    """Everything a plane's web page and PDFs show."""

    slug: str
    title: str
    sub: str
    badges: list[str]
    tips: str
    panels: list[Panel]
    line_sheet: str
    width: float
    height: float
    finished: str | None = None
    scissors: bool = False
    box: str | None = None  # extra box under the title, as HTML
    series: str | None = None
    paper: Paper = A4
    targets: bool = False  # the line sheet has landing bands
    notch: bool = False  # the line sheet has rubber band notch dots

    @property
    def name(self) -> str:
        """The title in normal case, for headings and links."""
        return self.title.title()


def view(surfs, yaw=-18, pitch=52, w=300, h=190, **kw) -> str:
    """A 3D view as SVG."""
    return iso.svg(surfs, yaw, pitch, w, h, **kw)


def _text(step, paper: Paper) -> str:
    txt = html.escape(step["text"])
    for name in ("beak", "strong nose", "tail fin"):
        txt = txt.replace(f"Optional {name}:", f"<b>{name.capitalize()}:</b>")
    return f"Start with {paper.name}. {txt}" if step["n"] == 1 else txt


def _optional(step) -> bool:
    return step["text"].startswith("Optional")


def _mirror_last(creases, model, w):
    """The last fold (and a tucked nose) is done on both halves; the line sheet
    shows both."""
    c = w / 2
    both = {len(model.steps)} | {s["n"] for s in model.steps if s.get("sheet")}
    return creases + [
        (n, k, (2 * c - a[0], a[1]), (2 * c - b[0], b[1]))
        for n, k, a, b in creases
        if n in both
    ]


class _Wings:
    """The folded wing plane of a model, drawn in 3D and from the top."""

    def __init__(self, d: dict[str, Any]) -> None:
        self.d = d
        self.c = d["w"] / 2

    def plane3d(self, st, **kw):
        d = self.d
        kw.setdefault("tab", d.get("tab"))
        return iso.plane3d(st, self.c, d["hinge"], d["near"], d["far"], **kw)

    def top(self, st, overlay=""):
        d = self.d
        views = wing_views(
            st, d["hinge"], d["near"], d["far"], 300, 210, pad=8, overlay=overlay
        )
        return views["top"]


def _near_top(d: dict[str, Any], st, seg, back_too=False, min_len=3.0) -> list:
    """Parts of a segment (folded-in-half coordinates) on the near half's top layer,
    printed side up (the side the line sheet is printed on), or either side up."""
    return on_top(
        [f for f in st if d["near"](f)],
        LineString(seg),
        min_len=min_len,
        back_too=back_too,
    )


NOTCH_BACK = 75


def wing_spot(d: dict[str, Any], st, need: float = 0) -> tuple[float, float] | None:
    """A place for the plane's name on the left wing, near the back, on the printed
    side: the middle of the widest stretch of the top layer 1 cm from the tail.
    ``None`` when that stretch is shorter than ``need`` mm (the name would go under
    a flap, as on Lab D and G)."""
    y = d["h"] - 10
    tip = max(v[0] for f in st for v in f.cur())
    parts = _near_top(d, st, [(d["hinge"] + 2, y), (tip, y)])
    if not parts:
        return None
    a, b, _, _ = max(parts, key=lambda t: math.dist(t[0], t[1]))
    if math.dist(a, b) < need:
        return None
    return d["w"] - (a[0] + b[0]) / 2, y + 2


def through_spot(d: dict[str, Any], st) -> tuple[float, ...] | None:
    """When the back of the wing is a flap showing its blank side (Lab D and G): an
    SVG matrix that prints the name on the flap's inside on the left wing, mirrored,
    so it reads right through the paper. It is laid out in folded coordinates in the
    middle of the wing, 4 cm from the tail, clear of the stabilizer and flap lines."""
    y = d["h"] - 40
    tip = max(v[0] for f in st for v in f.cur())
    parts = _near_top(d, st, [(d["hinge"] + 2, y), (tip, y)], back_too=True)
    if not parts:
        return None
    *_, ca, cb = max(parts, key=lambda t: math.dist(t[2], t[3]))
    xm = (ca[0] + cb[0]) / 2
    pt = Point(xm, y)
    top = max(
        (f for f in st if d["near"](f) and Polygon(f.cur()).buffer(0).contains(pt)),
        key=lambda f: f.z,
    )
    w = d["w"]
    mirror_text = (-1, 0, 0, 1, 2 * xm, 0)  # the glyphs turned over: read from behind
    to_left = (-1, 0, 0, 1, w, 0)  # the right half's spot on the left wing
    return comp(to_left, comp(inv(top.M), comp(mirror_text, (1, 0, 0, 1, xm, y + 2))))


def notch_spot(d: dict[str, Any], st) -> tuple[tuple, tuple]:
    """Where the rubber band notch goes: on the bottom of the body, ``NOTCH_BACK`` mm
    behind the nose (where the boys cut it on Lab A: under fold 2's number). Returns (sheet point, folded point) of a dot just above the
    bottom edge, on the outside layer there. That layer may show its back: the
    solid dot then shows through the paper. The far side gets the mirror image."""
    ys = [v[1] for f in st for v in f.cur()]
    nose = min(ys)
    y = nose + NOTCH_BACK
    x = d["w"] / 2 + min(4.0, (d["hinge"] - d["w"] / 2) / 2)
    pt = Point(x, y)
    top = max(
        (f for f in st if d["near"](f) and Polygon(f.cur()).buffer(0).contains(pt)),
        key=lambda f: f.z,
    )
    return ap(inv(top.M), (x, y)), (x, y)


def _notch_view(d: dict[str, Any], st) -> str:
    """The body from the side, nose to the left, with the dot and the slot."""
    turn = (0, -1, 1, 0, 0, 0)  # (x, y) -> (y, -x): the keel at the bottom
    side = [Facet(f.poly, comp(turn, f.M), f.z, f.tags) for f in st if d["near"](f)]
    x, y = notch_spot(d, st)[1]
    c = d["w"] / 2
    mark = (
        f'<circle cx="{y:.1f}" cy="{-x:.1f}" r="5" fill="#212529"/>'
        f'<path d="M{y + 5:.1f},{-c + 1:.1f} L{y - 6:.1f},{-c - 14:.1f}" '
        'stroke="#e03131" stroke-width="3" stroke-linecap="round"/>'
    )
    return state_svg(side, "back", 300, 150, overlay=mark)


def _step_panels(spec: Spec, d: dict[str, Any]) -> list[Panel]:
    m = d["m"]
    wings = _Wings(d) if "hinge" in d else None
    wn = len(m.steps)
    panels = []
    for s in m.steps:
        opt = _optional(s)
        if wings and opt and any("fin" in f.tags for f in s["after"]):
            # the fin standing up between the opened wings, seen from behind
            fin = wings.plane3d(
                s["after"], dihedral=spec.dihedral, tab=lambda f: "fin" in f.tags
            )
            v = view(fin, 30, 20)
        elif wings and opt:
            v = view(wings.plane3d(s["after"], dihedral=-89), 300, 25)
        elif wings and s["n"] == wn:
            v = view(wings.plane3d(s["before"], dihedral=-40), 120, 35)
        else:
            v = view(iso.step_view(s))
        flat = state_svg(s["before"], "back", 300, spec.flat_height, s["lines"])
        panels.append(Panel(s["n"], _text(s, spec.paper), flat, v, optional=opt))
    return panels


def _marks(spec: Spec, d: dict[str, Any]) -> tuple[str, list]:
    """Flaps and stabilizer bend lines: an overlay for the top view (folded plane
    coordinates) and extra line-sheet segments (sheet coordinates)."""
    hg, w, h = d["hinge"], d["w"], d["h"]
    overlay, extra = "", []
    if f := spec.flaps:
        for sg in (-1, 1):
            for x in (f.x0, f.x1):
                overlay += line_el(
                    (hg + sg * x, h), (hg + sg * x, h - f.depth), "cut", 1.4
                )
            overlay += line_el(
                (hg + sg * f.x0, h - f.depth),
                (hg + sg * f.x1, h - f.depth),
                "bend",
                1.4,
            )
        extra += _flap_lines(d, f)
    if e := spec.elevators:
        ye = h - e.size
        for sg in (-1, 1):  # each wing reaches w - hg out from the hinge
            overlay += line_el((hg, ye), (hg + sg * (w - hg), ye), "bend", 1.4)
        extra.extend(
            (0, "bend", a, b, "up")
            for a, b in (((0, ye), (w - hg, ye)), ((hg, ye), (w, ye)))
        )
    s = spec.stabilizers
    st = d["m"].steps[-1]["before"]
    if s and s.sheet_from == "auto":
        x = max(v[0] for f in st for v in f.cur()) - s.size
        for sg in (-1, 1):
            overlay += line_el(
                (hg + sg * (x - hg), 0), (hg + sg * (x - hg), h), "bend", 1.4
            )
        seg, kind = [(x, -5), (x, h + 30)], "bend"
        parts = _near_top(d, st, seg)
        if not parts:  # the tips are under a flap: print on its inside, solid
            parts, kind = _near_top(d, st, seg, back_too=True), "through"
        for a, b, _, _ in parts:
            extra.append((0, kind, a, b, "tip"))
            extra.append((0, kind, (w - a[0], a[1]), (w - b[0], b[1]), "tip"))
        extra += _stab_landing(d, st, x - s.size, parts, kind == "through")
    elif s and s.sheet_from is not None:
        for sg in (-1, 1):
            x = hg + sg * (w - hg - s.size)
            overlay += line_el((x, s.sheet_from), (x, h), "bend", 1.4)
        extra.extend(
            (0, "bend", (x, s.sheet_from), (x, h), "tip") for x in (w - s.size, s.size)
        )
    return overlay, extra


def _flap_lines(d: dict[str, Any], f: Flaps) -> list:
    """The flaps' slits and bend line on the sheet, where the top layer of the wing
    shows them; under a flap (D, E, G) on its inside, solid, to show through."""
    hg, w, h = d["hinge"], d["w"], d["h"]
    st = d["m"].steps[-1]["before"]
    segs = [
        ("cut", (hg + f.x0, h), (hg + f.x0, h - f.depth)),
        ("cut", (hg + f.x1, h), (hg + f.x1, h - f.depth)),
        ("bend", (hg + f.x0, h - f.depth), (hg + f.x1, h - f.depth)),
    ]
    out = []
    for kind, a, b in segs:
        seg = [(a[0], a[1] + 0.5) if kind == "cut" else a, b]
        parts, k = _near_top(d, st, seg, min_len=1), kind
        if not parts:
            parts = _near_top(d, st, seg, back_too=True, min_len=1)
            k = "cut-through" if kind == "cut" else "through"
        for sa, sb, _, _ in parts:
            out.append((0, k, sa, sb, None))
            out.append((0, k, (w - sa[0], sa[1]), (w - sb[0], sb[1]), None))
    cuts = [i for i, e in enumerate(out) if e[1].startswith("cut")]
    if cuts:  # one "cut" badge, on the longest slit: it has room for it
        i = max(cuts, key=lambda i: math.dist(out[i][2], out[i][3]))
        out[i] = (*out[i][:4], "cut")
    return out


def _stab_landing(d: dict[str, Any], st, xl: float, parts, through: bool) -> list:
    """Where the wing tip's edge lands if the stabilizer is folded flat over its bend
    line (``xl`` in folded coordinates), along the same stretch as the bend line:
    fold it flat onto this line, then stand it up."""
    if not parts:
        return []
    ys = [p[1] for *_, ca, cb in parts for p in (ca, cb)]
    seg = [(xl, min(ys)), (xl, max(ys))]
    kind = "land-through" if through else "land"
    w, out = d["w"], []
    for a, b, _, _ in _near_top(d, st, seg, back_too=through):
        out.append((0, kind, a, b, None))
        out.append((0, kind, (w - a[0], a[1]), (w - b[0], b[1]), None))
    return out


def _wing_finish(spec: Spec, d: dict[str, Any]) -> tuple[list[Panel], str, list]:
    """The steps after the folds: open the wings, stabilizers, flaps."""
    wings, m = _Wings(d), d["m"]
    st = m.steps[-1]["before"]
    n = len(m.steps)
    stab = spec.stabilizers
    wl = None
    if stab:
        wl = max(v[0] for f in st for v in f.cur()) - d["hinge"] - stab.size
    overlay, extra = _marks(spec, d)
    marked = wings.top(st, overlay) if overlay else None
    merged = bool(stab and not stab.own_panel)
    angle = stab.angle if stab else 80
    done = wings.plane3d(st, dihedral=spec.dihedral, winglet=wl, winglet_angle=angle)
    elev = spec.elevators
    final = (
        wings.plane3d(
            st,
            dihedral=spec.dihedral,
            winglet=wl,
            winglet_angle=angle,
            elevator=(d["h"] - elev.size, elev.angle),
        )
        if elev
        else done
    )
    panels = [
        Panel(
            n + 1,
            spec.open_text + (f" {stab.text}" if stab and merged else ""),
            (marked if merged and marked else wings.top(st)),
            view(
                done if merged else wings.plane3d(st, dihedral=spec.dihedral), 120, 35
            ),
        )
    ]
    if stab and not merged:
        panels.append(
            Panel(
                len(panels) + n + 1,
                stab.text,
                None,
                view(done, 120, 35, h=230) + view(done, 180, 8, h=150),
            )
        )
    if spec.flaps:
        panels.append(
            Panel(
                len(panels) + n + 1,
                spec.flaps.text,
                marked or wings.top(st),
                optional=spec.flaps.optional,
            )
        )
    if spec.notch:
        panels.append(
            Panel(len(panels) + n + 1, spec.notch, _notch_view(d, st), optional=True)
        )
    if elev:
        panels.append(
            Panel(
                len(panels) + n + 1,
                elev.text,
                marked,
                view(final, 150, 25, h=230),
            )
        )
    return panels, view(final, *spec.finish_view, 600, 330), extra


def _label_spot(spec: Spec, d: dict[str, Any]) -> tuple | None:
    """The name on a wing if it fits there on the printed side, else on the body."""
    if "hinge" not in d or not spec.sheet_label:
        return None
    st = d["m"].steps[-1]["before"]
    need = 2 * label_half(spec.sheet_label, spec.sheet_tag)
    return wing_spot(d, st, need) or through_spot(d, st)


def build(spec: Spec) -> Plane:
    """Everything the page and PDFs of ``spec`` show."""
    d = spec.model()
    m, w, h = d["m"], d["w"], d["h"]
    panels = _step_panels(spec, d)
    creases = visible_creases(m)
    if spec.finish:
        more, finished = spec.finish(d)
        extra: list = []
    else:
        more, finished, extra = _wing_finish(spec, d)
        creases = _mirror_last(creases, m, w)
    dots = []
    if spec.notch and "hinge" in d:
        sx, sy = notch_spot(d, m.steps[-1]["before"])[0]
        dots = [(sx, sy), (w - sx, sy)]
    skip = {s["n"] for s in m.steps if _optional(s) and not s.get("sheet")}
    creases = [cr for cr in creases if cr[0] not in skip]
    return Plane(
        slug=spec.slug,
        title=spec.title,
        sub=spec.sub,
        badges=list(spec.badges),
        tips=spec.tips,
        panels=panels + more,
        line_sheet=line_sheet_svg(
            spec.title,
            w,
            h,
            creases,
            extra,
            spec.sheet_note,
            outline=m.steps[0]["before"] if spec.paper.outline else None,
            turn=spec.sheet_turn,
            targets=landing_targets(m) if spec.targets else (),
            dots=dots,
            label=spec.sheet_label,
            tag=spec.sheet_tag,
            label_at=_label_spot(spec, d),
        ),
        width=w,
        height=h,
        finished=finished,
        scissors=spec.flaps is not None or any("waste" in s for s in m.steps),
        box=spec.box,
        series=spec.series,
        paper=spec.paper,
        targets=spec.targets,
        notch=bool(dots),
    )
