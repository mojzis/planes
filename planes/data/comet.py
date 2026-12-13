"""Comet: the easy dart from the old prototype, the first plane to fold."""

from planes.fold import Model
from planes.models import T225, _arrow_finish, halves
from planes.spec import Spec, Stabilizers

K = 22  # wing fold, mm from the middle fold


def comet():
    """A plain sharp dart: two corner folds, two edge folds, deep body."""
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it "
        "again. This middle line is your guide for every fold.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle line. Now the "
        "top looks like a house roof.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    y = C / T225
    m.step(
        "Fold the slanted edges to the middle line again. The point gets long and "
        "sharp, like the head of a comet.",
        [((C, 0), (0, y), (3, 150)), ((C, 0), (W, y), (W - 3, 150))],
    )
    m.step(
        "Fold in half along the middle, the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    _arrow_finish(
        m,
        C,
        H,
        near,
        far,
        K,
        "Fold the wings down 2.2 cm from the middle fold, one to the front and one "
        "behind. Line the back edges up so both wings are the same.",
    )
    return {
        "m": m,
        "hinge": C + K,
        "near": near,
        "far": far,
        "w": W,
        "h": H,
        "tab": None,
    }


PLANE = Spec(
    slug="comet",
    order=5,
    title="COMET",
    sub="The easiest dart: five folds and it flies. Fold this one first.",
    badges=("First plane", "Easy", "No scissors"),
    tips="<b>Throw</b> it straight and firm, a little upwards, holding the body "
    "near the front. <b>Dives?</b> Bend the last 3 mm of the back of both wings up. "
    "<b>Climbs then drops?</b> Flatten those bends or throw softer. <b>Curves?</b> "
    "Make both wings and both wing tips the same. Mind faces: the point is sharp!",
    model=comet,
    stabilizers=Stabilizers(
        size=15,
        text="<b>Wing tips:</b> bend the outer 1.5 cm at the back of each wing "
        "straight up. They are the comet's tail and keep it flying straight.",
    ),
)
