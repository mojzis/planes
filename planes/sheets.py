"""Print styling and the shared pieces of a plane's sheets: legend, line sheet, tube art."""

import math
from itertools import pairwise

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from .fold import Facet, ap, area, inv, refl, side, split

BLUE, RED, GREEN = "#1971c2", "#e03131", "#2f9e44"
TARGET = "#212529"  # where a folded edge lands: a short thin mark
MARK = 40  # mm of a landing mark, from its end nearest the middle

CSS = """
@page { size: A4; margin: 0 }
* { box-sizing: border-box }
body { margin: 0; font-family: Inter, 'DejaVu Sans', sans-serif; color: #212529 }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden;
  page-break-after: always }
.page:last-child { page-break-after: auto }
.inst { padding: 10mm 12mm 9mm }
h1 { font-weight: 900; font-size: 26pt; margin: 0; letter-spacing: -0.5px }
.sub { font-size: 11pt; color: #495057; margin: 1mm 0 4mm }
.badge { display: inline-block; background: #e9ecef; border-radius: 20px;
  padding: 1mm 3.5mm; font-size: 9pt; font-weight: 700; margin-right: 2mm }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm }
.panel { border: 0.4mm solid #dee2e6; border-radius: 3mm; padding: 2mm 2.5mm;
  position: relative; background: #fff }
.panel svg { width: 100%; height: auto; display: block }
.panel .iso { border-top: 0.3mm dashed #e9ecef; margin-top: 1mm }
.panel.opt { border-style: dashed; border-color: #adb5bd }
.opt-tag { display: inline-block; background: #e9ecef; border-radius: 2mm;
  padding: 0 1.5mm; font-size: 7.5pt; font-weight: 700; margin-right: 1mm }
.num { display: inline-flex; align-items: center; justify-content: center; width: 7mm;
  height: 7mm; border-radius: 50%; background: #1971c2; color: #fff; font-weight: 900;
  font-size: 11pt; margin-right: 1.5mm; flex: none }
.num.ok { background: #f59f00 }
.txt { display: flex; align-items: flex-start; font-size: 9pt; line-height: 1.25;
  min-height: 10mm }
.done { background: #fff9db; border-color: #ffd43b }
.big { grid-column: span 2 }
.legend { display: flex; flex-wrap: wrap; gap: 6mm; font-size: 8.5pt; color: #495057;
  margin: 3mm 0 0; align-items: center }
.exp { margin: -2mm 0 3mm; background: #e7f5ff; border-radius: 2.5mm; padding: 2mm 3mm;
  font-size: 9.5pt; line-height: 1.4 }
.labgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; margin-top: 4mm }
.labgrid.three { grid-template-columns: 1fr 1fr 1fr }
.labcard { border: 0.4mm solid #dee2e6; border-radius: 3mm; padding: 2mm 3mm; font-size: 10pt }
.labcard span { color: #495057; font-size: 9pt }
.labcard svg { width: 100%; height: auto }
table.score { width: 100%; border-collapse: collapse; font-size: 9.5pt; margin-bottom: 3mm }
table.score th, table.score td { border: 0.3mm solid #868e96; padding: 2mm; height: 11mm;
  text-align: left }
table.score th { background: #f1f3f5; height: auto }
h3 { font-size: 12pt; margin: 4mm 0 2mm }
.lines-box { height: 45mm; background: repeating-linear-gradient(#fff 0 9mm, #ced4da 9mm 9.3mm) }
.tips ol { margin: 1mm 0 0; padding-left: 5mm }
.tips { margin-top: 3mm; background: #f1f3f5; border-radius: 3mm; padding: 2.5mm 4mm;
  font-size: 9pt; line-height: 1.35 }
.foot { position: absolute; bottom: 4mm; left: 12mm; right: 12mm; font-size: 7.5pt;
  color: #adb5bd; display: flex; justify-content: space-between }
.lines svg { position: absolute; inset: 0; width: 210mm; height: 297mm }
"""


TARGET_KEY = (
    f'<span><svg width="36" height="10"><line x1="2" y1="5" x2="26" y2="5" '
    f'stroke="{TARGET}" stroke-width="1"/><circle cx="31" cy="5" r="4" fill="#fff" '
    f'stroke="{TARGET}"/></svg> line the edge up here when you fold that number (or a stabilizer)</span>'
)
NOTCH_KEY = (
    '<span><svg width="24" height="10"><line x1="2" y1="5" x2="22" y2="5" '
    'stroke="#212529" stroke-width="3"/></svg> notch mark on the keel (the middle '
    "fold)</span>"
)


KEEL_MARK = 6  # mm the notch mark reaches each side of the middle fold


def legend(targets: bool = False, notch: bool = False) -> str:
    """The key to the line styles and the grey back of the sheet; ``targets`` and
    ``notch`` add the landing bands and the notch dots of the line sheet."""
    more = (TARGET_KEY if targets else "") + (NOTCH_KEY if notch else "")
    return f"""<div class="legend">
<span><svg width="36" height="8"><line x1="0" y1="4" x2="36" y2="4" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6,3"/></svg> valley fold: towards you</span>
<span><svg width="36" height="8"><line x1="0" y1="4" x2="36" y2="4" stroke="{RED}" stroke-width="2" stroke-dasharray="6,2,1,2"/></svg> mountain fold: behind</span>
<span><svg width="36" height="8"><line x1="0" y1="4" x2="36" y2="4" stroke="#212529" stroke-width="2"/></svg> cut</span>
<span><svg width="36" height="8"><line x1="0" y1="4" x2="36" y2="4" stroke="{GREEN}" stroke-width="2" stroke-dasharray="1.5,2.5" stroke-linecap="round"/></svg> bend a little</span>
<span style="display:flex;align-items:center;gap:1mm"><span style="display:inline-block;width:5mm;height:3mm;background:#ced4da;border:1px solid #555"></span> back of the sheet</span>
{more}</div>"""


def defs(w: float, h: float) -> str:
    """The grey fill the step diagrams use for the back of the sheet."""
    return (
        '<svg width="0" height="0" style="position:absolute"><defs>'
        f'<g id="back"><rect x="-10" y="-10" width="{w + 20}" height="{h + 20}" '
        'fill="#ced4da"/></g></defs></svg>'
    )


def visible_creases(model):
    """Crease segments that lie on the top, front-facing layer at the moment of folding."""
    out = []
    for s in model.steps:
        for ln in s["lines"]:
            if ln["kind"] == "cut":
                out += _cut_lines(s["n"], ln)
                continue
            covered = Polygon()
            far_line = LineString(
                [_ext(ln["p"], ln["q"], -1000), _ext(ln["p"], ln["q"], 1000)]
            )
            for f in sorted(ln["state"], key=lambda f: -f.z):
                cur = Polygon(f.cur()).buffer(0)
                vis = cur.difference(covered)
                covered = covered.union(cur.buffer(0.05))
                base = f.M == (1, 0, 0, 1, 0, 0)
                if f.flipped or (vis.is_empty and not base):
                    continue
                if base:
                    vis = cur
                if ln["filt"] and not ln["filt"](f):
                    continue
                if not base and far_line.intersection(cur.buffer(-0.05)).length < 3:
                    continue  # the line only runs along a folded layer's edge
                seg = far_line.intersection(vis.buffer(0.01))
                mi = inv(f.M)
                for g in getattr(seg, "geoms", [seg]):
                    if g.geom_type != "LineString" or g.length < 3:
                        continue
                    a, b = next(iter(g.coords)), list(g.coords)[-1]
                    out.append((s["n"], ln["kind"], ap(mi, a), ap(mi, b)))
    return out


def _cut_lines(n, ln):
    """A cut goes through every layer: the segment on each of them, on the sheet."""
    seg, out = LineString([ln["p"], ln["q"]]), []
    for f in ln["state"]:
        part = seg.intersection(Polygon(f.cur()).buffer(0))
        mi = inv(f.M)
        for g in getattr(part, "geoms", [part]):
            if g.geom_type == "LineString" and g.length >= 1:
                a, b = g.coords[0], g.coords[-1]
                out.append((n, "cut", ap(mi, a), ap(mi, b)))
    return out


def _ext(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def _far(p, q):
    return LineString([_ext(p, q, -1000), _ext(p, q, 1000)])


def _pieces(geom):
    """Every straight two-point segment of a (multi)line geometry."""
    for g in getattr(geom, "geoms", [geom]):
        if g.geom_type == "LineString":
            cs = list(g.coords)
            yield from pairwise(cs)


def on_top(facets, geom, min_len=3.0, back_too=False):
    """The parts of ``geom`` (current coordinates) that lie on the top layer with its
    printed side up (``back_too``: either side up), as ``(sheet_a, sheet_b, cur_a,
    cur_b)`` segments."""
    covered, out = Polygon(), []
    for f in sorted(facets, key=lambda f: -f.z):
        cur = Polygon(f.cur()).buffer(0)
        vis = cur.difference(covered)
        covered = covered.union(cur.buffer(0.05))
        if (f.flipped and not back_too) or vis.is_empty:
            continue
        mi = inv(f.M)
        for a, b in _pieces(geom.intersection(vis.buffer(0.05))):
            if LineString([a, b]).length >= min_len:
                out.append((ap(mi, a), ap(mi, b), a, b))
    return out


def landing_targets(model):
    """Where the edge moved by each valley fold lands, on the sheet: ``(n, a, b)``.

    For the corner folds of a dart that is the side edge of the sheet, landing on a
    line across the sheet. Parts on the middle crease (where the folded edges meet)
    and on the edge of the sheet are left out: they only crowd the middle, and so are
    the optional tucks (nose, tail fin), folded on their own printed line.
    """
    w, h = model.w, model.h
    skip = (
        LineString([(w / 2, -1), (w / 2, h + 1)])
        .union(Polygon([(0, 0), (w, 0), (w, h), (0, h)]).exterior)
        .buffer(0.8)
    )
    out = []
    for s in model.steps:
        if s["unfold"] or s["text"].startswith("Optional"):
            continue
        for ln in s["lines"]:
            if ln["kind"] != "valley":
                continue
            p, q = ln["p"], ln["q"]
            r, smv = refl(p, q), side(p, q, ln["mv"])
            moved, stay = [], []
            for f in ln["state"]:
                if ln["filt"] and not ln["filt"](f):
                    stay.append(f)
                    continue
                pos, neg, _ = split(f.cur(), p, q)
                mvp, rest = (pos, neg) if smv > 0 else (neg, pos)
                if area(mvp) > 1e-6:
                    moved.append(Polygon([ap(r, v) for v in mvp]).buffer(0.01))
                if area(rest) > 1e-6:
                    mi = inv(f.M)
                    stay.append(Facet([ap(mi, v) for v in rest], f.M, f.z, f.tags))
            if not moved:
                continue
            edges = unary_union(moved).buffer(-0.01).boundary
            edges = edges.difference(_far(p, q).buffer(0.3))
            for a, b, _, _ in on_top(stay, edges):
                seg = LineString([a, b]).difference(skip)
                out += [(s["n"], c, d) for c, d in _pieces(seg) if math.dist(c, d) >= 8]
    return out


def line_el(a, b, kind: str, sw: float = 0.55) -> str:
    """One SVG line in the style of a fold, cut or bend."""
    st = {
        "valley": f'stroke="{BLUE}" stroke-dasharray="4,2"',
        "mountain": f'stroke="{RED}" stroke-dasharray="4,1.5,0.8,1.5"',
        "cut": 'stroke="#212529"',
        "cut-through": 'stroke="#212529"',  # a cut under a flap: bold, to show through
        "bend": f'stroke="{GREEN}" stroke-dasharray="0.6,1.6" stroke-linecap="round"',
        "through": f'stroke="{GREEN}"',  # a bend under a flap: solid, to show through
        "land": f'stroke="{TARGET}"',  # where a folded-over edge lands
        "land-through": f'stroke="{TARGET}"',  # the same under a flap
    }[kind]
    w = sw * {
        "cut": 1.5,
        "cut-through": 2.2,
        "bend": 1.5,
        "through": 2.2,
        "land": 0.55,
        "land-through": 1.4,
    }.get(kind, 1)
    return (
        f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" '
        f'{st} stroke-width="{w:.2f}"/>'
    )


def _badge(x, y, label, col=BLUE, hollow=False):
    fill, text = ("#fff", col) if hollow else (col, "#fff")
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{fill}" stroke="{col}" '
        f'stroke-width="{0.8 if hollow else 0}"/>'
        f'<text x="{x:.1f}" y="{y + 1.5:.1f}" font-size="4.2" font-weight="900" '
        f'fill="{text}" text-anchor="middle" font-family="Inter">{label}</text>'
    )


BADGE_GAP = 8.5  # mm between badge centres, so no number hides another
SPOTS = (0.5, 0.38, 0.62, 0.26, 0.74, 0.15, 0.85)


def _place(a, b, taken, dy=0.0):
    """A spot along ab, as near the middle as possible, clear of ``taken`` badges."""
    spots = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + dy) for t in SPOTS]
    for x, y in spots:
        if all((x - u) ** 2 + (y - v) ** 2 >= BADGE_GAP**2 for u, v in taken):
            taken.append((x, y))
            return x, y
    taken.append(spots[0])
    return spots[0]


def landing_mark(a, b, middle):
    """The first ``MARK`` mm of a landing line from its end nearest the middle
    (x = ``middle``), and a spot for its number just past the other end."""
    if abs(b[0] - middle) < abs(a[0] - middle):
        a, b = b, a
    length = math.dist(a, b)
    t = min(MARK / length, 1) if length else 1
    end = _ext(a, b, t)
    k = 5 / length if length else 0
    return a, end, _ext(a, b, t + k)


def target_el(a, b) -> str:
    """A landing mark: a thin solid line."""
    return (
        f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" '
        f'stroke="{TARGET}" stroke-width="0.3"/>'
    )


def _label_text(label, tag) -> str:
    """The label's text, with ``tag`` in small letters after it."""
    if not tag:
        return label
    return f'{label}<tspan font-size="3.4" dx="2" font-weight="700">{tag}</tspan>'


def label_half(label, tag=None) -> float:
    """Half the width of the printed name, in mm: about 4 mm a big letter."""
    return 2.2 * len(label) + 1.2 * len(tag or "")


def _wing_label(label, at, taken, marks, extra, tag=None) -> str:
    """The plane's name at ``at``, moved up the wing until clear of numbers, landing
    marks and cuts."""
    lx, ly = at
    clutter = unary_union(
        [Point(u, v).buffer(3.6) for u, v in taken]
        + [LineString([a, b]) for _n, a, b, _spot in marks]
        + [LineString([a, b]) for _n, _k, a, b, _lab in extra]
    )
    half = label_half(label, tag)
    while clutter.intersects(
        Polygon.from_bounds(lx - half, ly - 6, lx + half, ly + 2.5)
    ):
        ly -= 6
    return (
        f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="6" font-weight="900" '
        f'fill="#868e96" text-anchor="middle" font-family="Inter">'
        f"{_label_text(label, tag)}</text>"
    )


def _through_label(label, matrix, tag=None) -> str:
    """The name printed on the inside of a flap: ``matrix`` places and mirrors it so
    it reads right through the paper. Darker, to show through."""
    m = " ".join(f"{v:.4f}" for v in matrix)
    return (
        f'<text x="0" y="0" transform="matrix({m})" font-size="6" font-weight="900" '
        f'fill="#495057" text-anchor="middle" font-family="Inter">'
        f"{_label_text(label, tag)}</text>"
    )


def line_sheet_svg(
    title,
    w,
    h,
    creases,
    extra,
    note,
    outline=None,
    turn=0,
    targets=(),
    dots=(),
    label=None,
    label_at=None,
    tag=None,
) -> str:
    """A4 line sheet as SVG; landscape models are rotated to fill the portrait page.

    ``outline`` (the facets of the flat sheet) draws the edge of a sheet smaller than
    A4, turned by ``turn`` degrees and centred on the page, to cut out. ``targets``
    (``(n, a, b)``) are landing bands, numbered like their fold; ``dots`` are points
    on the middle fold that get a short black bar across it (the rubber band notch
    mark, which shows on the keel). ``label`` replaces the long footer with a short
    name (``SWIFT``, with ``tag`` such as ``LAB A`` small beside it), at ``label_at``
    (sheet coordinates: on a wing; six numbers: an SVG matrix that prints it
    mirrored inside a flap, to read through it) or at the bottom.
    """
    els, best, taken = [], {}, list(dots)  # numbers keep clear of the dots too
    marks = [(n, *landing_mark(a, b, w / 2)) for n, a, b in targets]
    els += [target_el(a, b) for _n, a, b, _spot in marks]
    taken += [spot for *_, spot in marks]
    for n, k, a, b in creases:
        els.append(line_el(a, b, k))
        length = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        if length > best.get(n, (0,))[0]:
            best[n] = (length, (a, b), k)
    for _n, k, a, b, lab in extra:
        els.append(line_el(a, b, k))
        if lab:
            col = "#212529" if k.startswith("cut") else GREEN
            els.append(_badge(*_place(a, b, taken, -5), lab, col))
    for n, (_, (a, b), k) in sorted(best.items(), key=lambda t: -t[1][0]):
        col = {"valley": BLUE, "cut": "#212529"}.get(k, RED)
        els.append(_badge(*_place(a, b, taken), n, col))
    for n, _a, _b, (x, y) in marks:
        els.append(_badge(x, y, n, TARGET, hollow=True))
    els += [  # across the middle fold: it shows on the keel, where the flaps meet
        f'<line x1="{x - KEEL_MARK:.2f}" y1="{y:.2f}" x2="{x + KEEL_MARK:.2f}" '
        f'y2="{y:.2f}" stroke="#212529" stroke-width="1.6"/>'
        for x, y in dots
    ]
    if label and label_at:
        els.append(
            _through_label(label, label_at, tag)
            if len(label_at) == 6
            else _wing_label(label, label_at, taken, marks, extra, tag)
        )
    body = "".join(els)
    if outline is not None:
        edge = "".join(
            '<polygon points="'
            + " ".join(f"{x:.2f},{y:.2f}" for x, y in f.poly)
            + '" fill="none" stroke="#adb5bd" stroke-width="0.4"/>'
            for f in outline
        )
        body = (
            f'<g transform="translate(105,140) rotate({turn:g}) '
            f'translate({-w / 2:.2f},{-h / 2:.2f})">{edge}{body}</g>'
        )
        note = "Cut out the square first."
    elif w > h:
        body = f'<g transform="translate(210,0) rotate(90)">{body}</g>'
        note = "Hold the page sideways, right-hand edge at the top. " + note
    if label and label_at:
        foot = ""
    elif label:
        foot = (
            '<text x="105" y="290" font-size="6" font-weight="900" fill="#868e96" '
            'text-anchor="middle" stroke="#fff" stroke-width="1.6" '
            f'paint-order="stroke" font-family="Inter">{_label_text(label, tag)}</text>'
        )
    else:
        foot = (
            '<text x="105" y="292" font-size="3.6" fill="#868e96" '
            f'text-anchor="middle" font-family="Inter">{title}: fold with this side '
            f"up. {note}</text>"
        )
    return (
        '<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg">'
        f"{body}{foot}</svg>"
    )


TUBE_TUCK = """<svg viewBox="0 0 300 240" xmlns="http://www.w3.org/2000/svg">
<text x="150" y="16" font-size="13" text-anchor="middle" font-family="Inter" fill="#495057">looking into the tube from the front</text>
<circle cx="150" cy="118" r="78" fill="#fff" stroke="#333" stroke-width="2.4"/>
<path d="M150,46 A72,72 0 1 1 112,57" fill="none" stroke="#868e96" stroke-width="9"/>
<path d="M188,57 A72,72 0 0 0 150,46" fill="none" stroke="#ced4da" stroke-width="5" stroke-dasharray="3,3"/>
<path d="M118,30 Q150,10 182,30" stroke="#d9480f" stroke-width="3" fill="none"/><polygon points="188,36 174,30 186,22" fill="#d9480f"/>
<text x="150" y="224" font-size="15" text-anchor="middle" font-family="Inter" fill="#495057">slide one end 3 cm into the other</text></svg>"""

TUBE_THROW = """<svg viewBox="0 0 300 240" xmlns="http://www.w3.org/2000/svg">
<g stroke="#333" stroke-width="2.4" fill="#fff">
<path d="M120,80 L220,80 C238,80 252,100 252,120 C252,140 238,160 220,160 L120,160"/>
<ellipse cx="120" cy="120" rx="22" ry="40"/><ellipse cx="120" cy="120" rx="15" ry="31" fill="#ced4da" stroke-width="1.6"/></g>
<path d="M60,120 L20,120" stroke="#d9480f" stroke-width="4"/><polygon points="12,120 28,110 28,130" fill="#d9480f"/>
<path d="M150,62 q30,-20 60,0" stroke="#2f9e44" stroke-width="3" fill="none"/><polygon points="212,62 199,57 205,70" fill="#2f9e44"/>
<text x="150" y="200" font-size="15" text-anchor="middle" font-family="Inter" fill="#495057">band first, push it off</text>
<text x="150" y="220" font-size="15" text-anchor="middle" font-family="Inter" fill="#495057">with a little spin</text></svg>"""
