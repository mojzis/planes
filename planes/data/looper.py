"""Stunt Looper: a short, wide-winged dart with a heavy nose and the back edges of its
wings bent up, so it climbs and turns over in a loop."""

from planes.fold import Model
from planes.models import halves
from planes.spec import Elevators, Spec

W, H = 210.0, 297.0
C = W / 2
NOSE = 75.0  # the point is folded down here, 7.5 cm from the top
K = 20.0  # body depth: the wings are folded 2 cm from the middle


def looper():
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
        "Fold the point down so its tip touches the middle crease 15 cm from the top. "
        "The fold is 7.5 cm from the top.",
        [((-5, NOSE), (W + 5, NOSE), (C, 20))],
    )
    m.step(
        "Fold the two new top corners to the middle. They meet right on the tip of "
        "the point and hold it down. The nose is now short, wide and heavy.",
        [
            ((C, NOSE), (0, NOSE + C), (5, NOSE + 30)),
            ((C, NOSE), (W, NOSE + C), (W - 5, NOSE + 30)),
        ],
    )
    m.step(
        "Fold in half along the middle, all the folds outside (fold the left half "
        "behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    m.step(
        f"Fold the wings down {K / 10:g} cm from the middle fold, one to the front and "
        "one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + K, -5), (C + K, H + 5), (200, 285), near, "valley"),
            ((C + K, -5), (C + K, H + 5), (200, 285), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + K, "near": near, "far": far, "w": W, "h": H}


PLANE = Spec(
    slug="looper",
    order=95,
    title="STUNT LOOPER",
    sub="A short plane with a heavy nose and its back edges bent up: throw it up and "
    "it flies a loop.",
    badges=("Loops", "Easy", "No scissors"),
    tips="<b>Throw</b> it hard, straight ahead and a little upwards. It climbs, turns "
    "over on its back and comes round in a loop. Indoors, try a big room. "
    "<b>No loop, just a climb and a drop?</b> Throw harder, or bend the elevators "
    "up less. <b>Flies straight, no loop?</b> Bend the elevators up more, nearly "
    "straight up. <b>Loop falls to one side?</b> Make both elevators exactly the same "
    "and the wings flat and equal. <b>Still stalls?</b> Slide a paper clip onto the "
    "nose: a heavier nose makes rounder loops.",
    model=looper,
    open_text="Open the wings so they are flat. Pinch the body together under the "
    "wings.",
    dihedral=3,
    elevators=Elevators(
        size=20,
        text="<b>Elevators:</b> bend the last 2 cm of the back edge of each wing up, "
        "about halfway to straight up. Both the same! This is what makes it loop.",
    ),
)
