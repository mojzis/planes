"""Canard: small front wings ahead of the big main wing, cut apart by one notch."""

from planes.fold import Model
from planes.models import halves
from planes.spec import CUT_NOTE, Spec, Stabilizers

W, H = 210.0, 297.0
C = W / 2
TIP = 25  # the point folded down, mm
K = 20  # wing fold from the middle fold, mm
# The notch, on the folded plane: its inner corner, and where its two cuts reach
# the edge (the slanted front edge, and the side edge).
D = (131.0, 150.0)
A = (165.0, 60.0)
B = (210.0, 197.0)


def _far(p, q, t=2.0):
    """The point t times as far from p as q is: takes a cut past the paper."""
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def canard():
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
    m.step(
        "Fold the point down 2.5 cm, over the flaps. The nose gets blunt and holds "
        "the flaps shut.",
        [((-5, TIP), (W + 5, TIP), (C, 5))],
    )
    m.step(
        "Fold the nose down once more, another 2.5 cm. A heavy nose keeps the "
        "Canard flying straight.",
        [((-5, 2 * TIP), (W + 5, 2 * TIP), (C, TIP + 5))],
    )
    m.step(
        "Fold in half along the middle, the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    a, b = _far(D, A), _far(D, B)
    m.cut(
        "With a grown-up, cut a notch out of the side, through all the layers. "
        "First cut: from the slanted edge 1 cm behind the nose to a point 10 cm "
        "behind the nose and 2.6 cm from the middle fold. Second cut: from that "
        "point to the side edge, 10 cm from the back. Little front wings in front of "
        "the notch, the main wing behind it.",
        [D, a, (b[0] + 10, a[1]), (b[0] + 10, b[1]), b],
        [(A, D), (D, B)],
    )
    m.step(
        "Fold the wings down 2 cm from the middle fold, one to the front and one "
        "behind. The little front wings fold with them.",
        [
            ((C + K, -5), (C + K, H + 5), (200, 285), near, "valley"),
            ((C + K, -5), (C + K, H + 5), (200, 285), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + K, "near": near, "far": far, "w": W, "h": H}


PLANE = Spec(
    slug="canard",
    order=55,
    title="CANARD",
    sub="Little front wings ahead of a big main wing. Canard is French for duck: "
    "neck first, wings behind.",
    badges=("Looks fast", "Medium", "Scissors for 1 notch"),
    tips="<b>Throw</b> it level and firm, like a dart. The little front wings lift "
    "the nose, the big wing carries the rest. <b>Dives?</b> Bend the back edge of "
    "the main wing up a little (3 mm). <b>Climbs and stalls?</b> Flatten it again. "
    "<b>Turns?</b> Check both notches are the same and both wing tips stand "
    "straight up.",
    model=canard,
    open_text="Open the wings flat: the little front wings and the main wing in "
    "one line.",
    dihedral=4,
    stabilizers=Stabilizers(
        size=20,
        text="<b>Stabilizers:</b> bend the last 2 cm of each main wing tip straight "
        "up.",
        own_panel=False,
        sheet_from=B[1],
    ),
    sheet_note=CUT_NOTE,
)
