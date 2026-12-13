"""Boomerang: a dart with one wing made smaller, so it flies in a big curve.

The fold model can't predict flight: the turn comes from known paper-plane rules
(a smaller, heavier wing drops and the plane turns towards it; a back edge bent up
on one wing turns it that way too). Needs test flights to tune.
"""

from planes.fold import Model
from planes.models import T225, halves
from planes.spec import Spec

CORNER = 40  # mm along each edge of the corner folded in on one wing


def boomerang(k=18):
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open "
        "it again.",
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
    m.step(
        f"The boomerang trick, on the right half only: fold the bottom right corner "
        f"up so it lies on top, a triangle {CORNER / 10:g} cm along each edge. Now one "
        "wing will be smaller than the other.",
        [((W - CORNER, H), (W, H - CORNER), (W - 3, H - 3))],
    )
    m.step(
        "Fold in half along the middle, the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    m.step(
        f"Fold the wings down {k / 10:g} cm from the middle fold, one to the front and "
        "one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + k, -5), (C + k, H + 5), (200, 285), near, "valley"),
            ((C + k, -5), (C + k, H + 5), (200, 285), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + k, "near": near, "far": far, "w": W, "h": H}


PLANE = Spec(
    slug="boomerang",
    order=85,
    title="BOOMERANG",
    sub="An uneven dart: one wing is smaller, so it flies in a big curve and "
    "comes back towards you.",
    badges=("Comes back", "Easy-medium", "No scissors"),
    tips="<b>Throw</b> gently, a little upwards and a little tilted, with the small "
    "wing lower. It turns towards the small wing, so stand in a big open space. "
    "<b>Doesn't come back?</b> Bend the last 1 cm of the back edge of the small "
    "wing up a little, then a bit more, until it curves all the way round. "
    "<b>Spins down?</b> Flatten that bend and throw softer. <b>Dives?</b> Bend the "
    "back edges of both wings up 3 mm. <b>Climbs and drops?</b> Flatten them. "
    "Every sheet is a bit different: test, bend, test again!",
    model=boomerang,
    open_text="Open the wings in a shallow V, both tips a little higher than the "
    "body. Pinch the body together under the wings. Look from behind: one wing is "
    "smaller, that's how it should be.",
    dihedral=8,
    finish_view=(160, 40),
)
