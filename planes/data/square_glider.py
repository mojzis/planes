"""Square Glider: the Albatross's little cousin, from a 15 cm square of origami paper.

A rolled front edge gives the weight in front; the square stays wide (wings almost
as long as the plane), so it floats rather than darts.
"""

from planes.fold import Model
from planes.models import halves
from planes.spec import Spec, Stabilizers, origami

S = 150.0  # the square, mm
ROLL = 10.0  # each roll of the front edge, mm
K = 12  # wing fold, mm from the middle fold
TIP = 15  # stabilizer, mm in from the wing tip


def square_glider():
    """Roll the front edge three times, fold in half, fold the wings."""
    W = H = S
    C = W / 2
    m = Model(W, H)
    near, far = halves(C)
    m.step(
        "Coloured side down. Fold it in half left to right, crease and open again.",
        [((C, -5), (C, H + 5), (30, C))],
        unfold=True,
    )
    m.step(
        f"Fold the top edge down {ROLL / 10:g} cm. Crease hard.",
        [((-5, ROLL), (W + 5, ROLL), (C, 4))],
    )
    m.step(
        f"Fold the folded edge down again, the same {ROLL / 10:g} cm.",
        [((-5, 2 * ROLL), (W + 5, 2 * ROLL), (C, ROLL + 4))],
    )
    m.step(
        "And once more. The thick front edge is the weight that makes it glide.",
        [((-5, 3 * ROLL), (W + 5, 3 * ROLL), (C, 2 * ROLL + 4))],
    )
    m.step(
        "Fold in half along the middle crease, the thick edge outside (fold the "
        "left half behind).",
        [((C, -5), (C, H + 5), (30, 100), None, "mountain")],
    )
    m.step(
        f"Fold the wings down {K / 10:g} cm from the middle fold, one to the front "
        "and one behind.",
        [
            ((C + K, -5), (C + K, H + 5), (140, 100), near, "valley"),
            ((C + K, -5), (C + K, H + 5), (140, 100), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + K, "near": near, "far": far, "w": W, "h": H}


PLANE = Spec(
    slug="square-glider",
    order=112,
    title="SQUARE GLIDER",
    sub="A wide, slow glider from a 15 cm square of origami paper, with a rolled "
    "front edge and little wing-tip stabilizers.",
    badges=("Origami paper 15 cm", "Easy", "No scissors", "Not test-flown yet"),
    tips="<b>Throw</b> it very gently and level: let it go rather than throw it. "
    "<b>Dives?</b> Bend the last 2 or 3 mm of the back of both wings up. <b>Swoops up "
    "and drops?</b> Flatten them, or roll the front edge once more. <b>Turns?</b> "
    "Make both stabilizers the same. Origami paper is soft, so crease the rolls "
    "hard with a fingernail.",
    model=square_glider,
    open_text="Open the wings flat.",
    dihedral=4,
    flat_height=200,
    stabilizers=Stabilizers(
        size=TIP,
        text=f"<b>Stabilizers:</b> bend the last {TIP / 10:g} cm of each wing tip "
        "straight up.",
        own_panel=False,
        sheet_from=3 * ROLL,
    ),
    paper=origami(15),
    finish_view=(125, 30),
)
