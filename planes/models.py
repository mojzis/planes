import math

from .fold import Facet, Model

T225 = math.tan(math.radians(22.5))


def halves(C):
    near = lambda f: sum(v[0] for v in f.poly) / len(f.poly) > C
    far = lambda f: sum(v[0] for v in f.poly) / len(f.poly) < C
    return near, far


def arrow(beak=True, big_wings=False, lock=0, strong_nose=False, tail_fin=False):
    """The heavy-nose Arrow. ``strong_nose`` and ``tail_fin``: optional lab steps, as on
    ``dart`` (the nose tucked only ``ARROW_NOSE`` mm: it is already thick). ``big_wings``: the last slanted fold runs from the nose
    point to the bottom corner instead of to the middle line (Lab E). ``lock``: the
    top triangle goes down this many mm lower, so the point peeks out below the
    corners and is folded up over them as a lock flap (Lab G)."""
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it again.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle crease.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    Y = C + lock  # the nose point
    if lock:
        m.step(
            f"Fold the whole top triangle down, {lock / 10:g} cm below where the corners ended.",
            [((-5, Y), (W + 5, Y), (C, 20))],
        )
        m.step(
            "Fold the two new top corners to the middle. They meet a little above the point, so the point peeks out.",
            [((C, Y), (0, Y + C), (3, Y + 3)), ((C, Y), (W, Y + C), (W - 3, Y + 3))],
        )
        yl = 2 * C + lock  # where the corners meet
        tipf = lambda f: (
            max(v[1] for v in f.cur()) > yl + 0.01
            and min(v[1] for v in f.cur()) >= Y - 0.01
            and abs(sum(v[0] for v in f.cur()) / len(f.poly) - C) < 40
        )
        m.step(
            "Fold the little point up over the corners. This lock holds them shut in flight.",
            [((-5, yl), (W + 5, yl), (C, yl + lock - 2), tipf)],
        )
    else:
        m.step(
            "Fold the whole top triangle down. The fold goes where the corners ended.",
            [((-5, C), (W + 5, C), (C, 20))],
        )
        m.step(
            "Fold the two new top corners to the middle again. They meet over the point.",
            [((C, C), (0, 2 * C), (3, C + 3)), ((C, C), (W, 2 * C), (W - 3, C + 3))],
        )
    if big_wings:
        m.step(
            "Fold the slanted edges in once more, on a line from the nose point to the bottom corner. The wings stay big.",
            [((C, C), (0, H), (2, 2 * C + 2)), ((C, C), (W, H), (W - 2, 2 * C + 2))],
        )
    else:
        xb = C - (H - Y) * T225
        m.step(
            "Fold the slanted edges to the middle line once more. Now the nose is thick and heavy: that's the trick for distance.",
            [((C, Y), (xb, H), (4, Y + 125)), ((C, Y), (W - xb, H), (W - 4, Y + 125))],
        )
    m.step(
        "Fold in half along the middle, all the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    k = 16
    if not beak:
        if strong_nose:
            _strong_nose(m, C, W, Y, ARROW_NOSE)
        if tail_fin:
            _tail_fin(m, C, H, k)
        _arrow_finish(m, C, H, near, far, k)
        # the top triangle wraps the keel, blank side out, down to its point
        return dict(
            m=m, hinge=C + k, near=near, far=far, w=W, h=H, tab=None, keel_from=Y + C
        )
    m.step(
        "Optional beak: fold the back bottom corner up (2.5 cm along the bottom edge), crease hard and unfold. Open the halves a little and push the corner up inside between them along the creases. It sticks up as a little fin.",
        [((C, H - 25), (C + 14, H), (C + 1, H - 1), None, "valley", "beak")],
    )
    for f in m.facets:
        if "beak" in f.tags:
            f.z = -1000 + f.z * 0.001  # tucked between the halves
    m.steps[-1]["after"] = m.snapshot()
    nb = lambda f: near(f) and "beak" not in f.tags
    fb = lambda f: far(f) and "beak" not in f.tags
    m.step(
        "Fold the wings down 1.6 cm from the middle fold, one to the front and one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + k, -5), (C + k, H + 5), (200, 285), nb, "valley"),
            ((C + k, -5), (C + k, H + 5), (200, 285), fb, "mountain"),
        ],
    )
    return dict(
        m=m, hinge=C + k, near=nb, far=fb, w=W, h=H, tab=lambda f: "beak" in f.tags
    )


def albatross():
    W, H = 297.0, 210.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Turn the sheet sideways (landscape). Fold it in half left to right, crease and open again.",
        [((C, -5), (C, H + 5), (40, 120))],
        unfold=True,
    )
    m.step(
        "Fold the top edge down 2.5 cm (about a thumb's width). Crease hard.",
        [((-5, 25), (W + 5, 25), (C, 8))],
    )
    m.step(
        "Fold the folded edge down again, the same 2.5 cm.",
        [((-5, 50), (W + 5, 50), (C, 33))],
    )
    m.step(
        "And once more. The thick front edge makes it glide steadily.",
        [((-5, 75), (W + 5, 75), (C, 58))],
    )
    m.step(
        "Fold in half along the middle crease, the thick edge outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 150), None, "mountain")],
    )
    k = 15
    m.step(
        "Fold the wings down 1.5 cm from the middle fold, one to the front and one behind.",
        [
            ((C + k, -5), (C + k, H + 5), (280, 150), near, "valley"),
            ((C + k, -5), (C + k, H + 5), (280, 150), far, "mountain"),
        ],
    )
    return dict(m=m, hinge=C + k, near=near, far=far, w=W, h=H)


def tube():
    W, H = 297.0, 210.0
    C = W / 2
    m = Model(W, H)
    m.step(
        "Turn the sheet sideways (landscape). Fold the top edge down 7 cm, a third of the sheet.",
        [((-5, 70), (W + 5, 70), (C, 15))],
    )
    m.step(
        "Fold the folded edge down to cover half of the flap (3.5 cm).",
        [((-5, 105), (W + 5, 105), (C, 85))],
    )
    m.step(
        "Fold it down once more (about 2 cm). You now have a thick band along the top.",
        [((-5, 122.5), (W + 5, 122.5), (C, 113))],
    )
    return dict(m=m, w=W, h=H, ring=30)  # the video rolls it, 3 cm overlap


def _arrow_finish(m, C, H, near, far, k=16, wing_text=None):
    m.step(
        wing_text
        or f"Fold the wings down {k / 10:g} cm from the middle fold, one to the front and one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + k, -5), (C + k, H + 5), (200, 285), near, "valley"),
            ((C + k, -5), (C + k, H + 5), (200, 285), far, "mountain"),
        ],
    )
    return k


def arrow_lock(k=16):
    """Blunt nose held by a little lock flap (Nakamura-style lock)."""
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it again.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle crease.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    m.step(
        "Fold the whole top triangle down. The fold goes where the corners ended.",
        [((-5, C), (W + 5, C), (C, 20))],
    )
    ym = 180.0
    mx, my = C / 2, (C + ym) / 2
    dx, dy = C, ym - C
    p1 = (mx - dy, my + dx)
    p2 = (mx + dy, my - dx)
    m.step(
        "Fold the top corners to the middle so they meet 3 cm above the point. The little point peeks out below.",
        [
            (p2, p1, (2, C + 2)),
            ((W - p2[0], p2[1]), (W - p1[0], p1[1]), (W - 2, C + 2)),
        ],
    )
    yl = 190.0
    tipf = lambda f: (
        max(v[1] for v in f.cur()) > yl + 0.01
        and min(v[1] for v in f.cur()) >= C - 0.01
        and abs(sum(v[0] for v in f.cur()) / len(f.poly) - C) < 40
    )
    m.step(
        "Fold the little point up over the corners. This locks them, and the nose stays blunt and strong.",
        [((-5, yl), (W + 5, yl), (C, 205), tipf)],
    )
    m.step(
        "Fold in half along the middle, the lock outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    k = _arrow_finish(
        m,
        C,
        H,
        near,
        far,
        k,
        None
        if k == 16
        else f"Fold the wings down {k / 10:.1f} cm from the middle fold, one to the front and one behind. Keep the fold parallel to the middle fold.".replace(
            ".0 cm", " cm"
        ),
    )
    return dict(m=m, hinge=C + k, near=near, far=far, w=W, h=H, tab=None)


def arrow_blunt():
    """The heavy Arrow, with its sharp point folded back."""
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it again.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle crease.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    m.step(
        "Fold the whole top triangle down. The fold goes where the corners ended.",
        [((-5, C), (W + 5, C), (C, 20))],
    )
    m.step(
        "Fold the two new top corners to the middle again. They meet over the point.",
        [((C, C), (0, 2 * C), (3, C + 3)), ((C, C), (W, 2 * C), (W - 3, C + 3))],
    )
    xb = C - (H - C) * T225
    m.step(
        "Fold the slanted edges to the middle line once more.",
        [((C, C), (xb, H), (4, 230)), ((C, C), (W - xb, H), (W - 4, 230))],
    )
    m.step(
        "Fold the sharp point back behind by 1.5 cm. A blunt nose is safer, stronger, and still flies far.",
        [((-5, C + 15), (W + 5, C + 15), (C, C + 5), None, "mountain")],
    )
    m.step(
        "Fold in half along the middle, all the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    k = _arrow_finish(m, C, H, near, far)
    return dict(m=m, hinge=C + k, near=near, far=far, w=W, h=H, tab=None)


STRONG_NOSE = 50  # mm the dart's nose is turned back inside: past the notch
ARROW_NOSE = 20  # the same on the heavy-nose Arrow planes: their nose is already thick
TAIL_FIN = 40  # mm along the keel where the tail fin's fold line starts


def dart(k=16, strong_nose=False, tail_fin=False, lock=0):
    """Plain dart: the base plane of the Arrow lab; k is the wing fold in mm.

    ``lock``: after the second folds the point is folded down this many mm, in front,
    over the edges that meet in the middle. Folding in half wraps it round the keel,
    so it holds those flaps shut (the dart's lock flap, Lab H). Keep it under
    ``k / tan 22.5`` so the wing fold doesn't cut through it.

    ``strong_nose`` adds an optional step: the nose point turned back inside between
    the halves (a reverse fold), so the rubber band notch 7.5 cm back cuts through
    the tucked point too. ``tail_fin``: the back corner of the keel pushed up inside.
    Their lines are printed on the sheet; the later steps show the plane without
    them."""
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it again.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle crease.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    y = C / T225
    m.step(
        "Fold the slanted edges to the middle line again.",
        [((C, 0), (0, y), (3, 150)), ((C, 0), (W, y), (W - 3, 150))],
    )
    if lock:
        m.step(
            f"Fold the point down {lock / 10:g} cm, over the edges that meet in the "
            "middle. This lock holds them shut in flight.",
            [((-5, lock), (W + 5, lock), (C, 3))],
        )
    m.step(
        "Fold in half along the middle, the "
        + ("lock" if lock else "folds")
        + " outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    if strong_nose:
        _strong_nose(m, C, W, lock, STRONG_NOSE)
    if tail_fin:
        _tail_fin(m, C, H, k)
    _arrow_finish(m, C, H, near, far, k)
    return dict(m=m, hinge=C + k, near=near, far=far, w=W, h=H, tab=None)


def _strong_nose(m, C, W, tip, depth):
    """The optional tucked nose: the point (at ``tip``) folded back ``depth`` mm,
    tucked between the halves, then undone in the model so the following steps stay
    the plain plane."""
    y = tip + depth
    far = " The rubber band notch then cuts through the tucked point too."
    near = " It ties the two halves together at the front."
    _optional_tuck(
        m,
        "Optional strong nose: recommended. It keeps the nose from crumpling when "
        "the plane hits a wall or the floor, and a strong rubber band can't fold it "
        f"up. Fold the nose back on the line ({depth / 10:g} cm), crease hard and "
        "unfold. Open the halves a little and push the point in between them, so it "
        "turns back inside." + (far if depth >= STRONG_NOSE else near) + " Skip it "
        "only to compare a plane with and without it.",
        [((C - 5, y), (W + 5, y), (C + 3, tip + 3), None, "valley", "nose")],
    )


def _tail_fin(m, C, H, k):
    """The optional tail fin: the back corner of the keel pushed up inside between
    the halves (an inside reverse fold), its tip standing up between the wings. The
    fold line runs from the keel ``TAIL_FIN`` mm before the tail to the back edge
    just under the wing fold (``k`` mm from the keel)."""
    a = min(14.0, k - 2)
    _optional_tuck(
        m,
        "Optional tail fin: fold the back corner of the body up on the line, crease "
        "hard and unfold. Open the halves a little and push the corner up inside "
        "between them along the creases. Its tip sticks up between the wings at the "
        "back, a little triangle that helps the plane fly straight.",
        [((C, H - TAIL_FIN), (C + a, H), (C + 1, H - 1), None, "valley", "fin")],
    )


def _optional_tuck(m, text, folds):
    """An optional fold tucked between the halves: shown in its own step, its line
    printed on the sheet, then undone so the next steps show the plain plane."""
    plain = m.snapshot()
    m.step(text, folds)
    tag = folds[0][5]
    for f in m.facets:
        if tag in f.tags:
            f.z = -0.5 + f.z * 0.001  # tucked between the halves
    m.steps[-1]["after"] = m.snapshot()
    m.steps[-1]["sheet"] = True  # its line is printed, though the step is optional
    m.facets = plain


def diamond(side):
    """A square sheet of ``side`` mm turned so a corner points up.

    The model's box is the diagonal both ways; the middle crease is ``x = w / 2``,
    as on the A4 planes, so the wing steps work the same.
    """
    d = side * math.sqrt(2)
    m = Model(d, d)
    c = d / 2
    m.facets = [Facet([(c, 0), (d, c), (c, d), (0, c)])]
    return m
