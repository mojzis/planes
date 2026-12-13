"""Swallow: a dart with a blunt nose and a forked tail cut out of the back."""

from planes.fold import Model
from planes.models import T225, halves
from planes.spec import CUT_NOTE, Spec

NOTCH_TIP = 90.0  # mm from the back, on the middle fold: where the V cut starts
NOTCH_WIDTH = 70.0  # mm from the middle fold, on the back edge: where it ends
KEEL = 16.0  # mm: the wing fold, from the middle fold


def swallow():
    W, H = 210.0, 297.0
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Fold the sheet in half the long way, edge to edge. Crease well and open it "
        "again.",
        [((C, -5), (C, H + 5), (20, 150))],
        unfold=True,
    )
    m.step(
        "Fold both top corners down so their edges lie on the middle crease.",
        [((C, 0), (0, C), (5, 5)), ((C, 0), (W, C), (W - 5, 5))],
    )
    y = C / T225
    m.step(
        "Fold the slanted edges to the middle crease again. Now it looks like a long "
        "pointy house.",
        [((C, 0), (0, y), (3, 150)), ((C, 0), (W, y), (W - 3, 150))],
    )
    m.step(
        "Fold the sharp point back behind by 2 cm. A blunt nose is safer and a bit "
        "heavier, which the Swallow needs.",
        [((-5, 20), (W + 5, 20), (C, 5), None, "mountain")],
    )
    m.step(
        "Fold in half along the middle, the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    tip, end = (C, H - NOTCH_TIP), (C + NOTCH_WIDTH, H)
    m.cut(
        f"With a grown-up, cut a V out of the back through all layers: from the "
        f"middle fold {NOTCH_TIP / 10:g} cm from the back, to the back edge "
        f"{NOTCH_WIDTH / 10:g} cm from the fold. That's the forked tail.",
        [
            (C - 10, tip[1]),
            tip,
            end,
            (end[0], H + 10),
            (C - 10, H + 10),
        ],
        [(tip, end)],
    )
    k = KEEL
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
    slug="swallow",
    order=65,
    title="SWALLOW",
    sub="A swift dart with a blunt nose and a forked tail, like a swallow's.",
    badges=("Fast & swoopy", "Easy-medium", "Scissors for 1 cut"),
    tips="<b>Throw</b> it firmly and level, like a dart. <b>Dives?</b> Bend the two "
    "tail points up a little. <b>Swoops up and stalls?</b> Flatten the tail points. "
    "<b>Turns left?</b> Bend the right tail point up a bit more, and the other way "
    "round. Try: "
    "throw it from high up and watch it swoop like a real swallow.",
    model=swallow,
    open_text="Open the wings flat or in a very shallow V. Pinch the body together "
    "under the wings. Look from above: the tail has two points, like a swallow.",
    finish_view=(130, 45),
    sheet_note=CUT_NOTE,
)
