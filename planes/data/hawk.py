"""Hawk: a dart with a tucked beak and big winglets angled out, not straight up."""

from planes.fold import Model
from planes.models import T225, halves
from planes.spec import Spec, Stabilizers

K = 20  # wing fold, mm from the middle fold
TIP = 35  # winglet, mm in from the wing tip


def hawk():
    """The point folds down into a beak; the next folds lock it in."""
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
    m.step(
        "Fold the point down so its tip touches the bottom of the two corners, "
        "where they meet. That's the hawk's beak.",
        [((-5, C / 2), (W + 5, C / 2), (C, 5))],
    )
    y = C / T225
    m.step(
        "Fold the slanted sides in again so their edges lie on the middle crease. "
        "They go over the beak and hold it down.",
        [((C, 0), (0, y), (3, 150)), ((C, 0), (W, y), (W - 3, 150))],
    )
    m.step(
        "Fold in half along the middle, the folds outside (fold the left half behind).",
        [((C, -5), (C, H + 5), (60, 280), None, "mountain")],
    )
    m.step(
        f"Fold the wings down {K / 10:g} cm from the middle fold, one to the front "
        "and one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + K, -5), (C + K, H + 5), (200, 285), near, "valley"),
            ((C + K, -5), (C + K, H + 5), (200, 285), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + K, "near": near, "far": far, "w": W, "h": H}


PLANE = Spec(
    slug="hawk",
    order=45,
    title="HAWK",
    sub="A dart with a tucked-in beak and big wing tips that point up and out, "
    "like a hawk's feathers.",
    badges=("Steady glider", "Easy-medium", "No scissors"),
    tips="<b>Throw</b> it level with a gentle push, not too hard. The slanted tips "
    "keep it steady and stop it rolling over. <b>Dives?</b> Bend the last 3 mm of "
    "the back of both wings up. <b>Turns?</b> Make both tips the same: same size, "
    "same slant. <b>Try:</b> tips straight up, then flat, then halfway. Which flies "
    "best?",
    model=hawk,
    dihedral=4,
    finish_view=(145, 30),
    stabilizers=Stabilizers(
        size=TIP,
        text=f"<b>Hawk tips:</b> bend the outer {TIP / 10:g} cm of each wing up, "
        "but only halfway, so they point up and out. Both tips the same!",
        angle=45,
        sheet_from=220,
    ),
)
