"""The Kite Dart: the classic square-paper dart, folded on the diagonal.

On the diagonal a 15 cm square is 21 cm long, as long as an A4 sheet is wide, so
it makes a proper dart. The point is folded behind and trapped inside the body:
a safer, heavier nose. Only one kite fold: a second one (as on the A4 darts) leaves
a needle with almost no wing.
"""

import math

from planes.models import diamond, halves


def kite_dart(side: float, k: float, tip: float):
    """``side``: the square, mm; ``k``: wing fold from the middle; ``tip``: the
    point folded back."""
    m = diamond(side)
    W = H = m.w
    C = W / 2
    near, far = halves(C)
    cm = lambda v: f"{v / 10:g} cm"  # noqa: E731
    m.step(
        "Turn it so a corner points up, coloured side down. Fold it in half from "
        "corner to corner, left to right. Crease well and open it again.",
        [((C, -5), (C, H + 5), (C * 0.4, C))],
        unfold=True,
    )
    t225 = math.tan(math.radians(22.5))  # an edge from the top lands on the middle
    m.step(
        "Fold both top edges in so they lie on the middle crease. It looks like "
        "a kite.",
        [
            ((C, 0), (C - 200 * t225, 200), (C * 0.3, C * 0.75)),
            ((C, 0), (C + 200 * t225, 200), (W - C * 0.3, C * 0.75)),
        ],
    )
    m.step(
        f"Fold the point behind, {cm(tip)} down. A blunt nose is safer, and the "
        "next fold traps the point inside the body, which makes the front heavier.",
        [((-5, tip), (W + 5, tip), (C, tip / 3), None, "mountain")],
    )
    m.step(
        "Fold in half along the middle, the kite flaps outside (fold the left half "
        "behind). The nose point is now inside.",
        [((C, -5), (C, H + 5), (C * 0.5, H * 0.6), None, "mountain")],
    )
    m.step(
        f"Fold the wings down {cm(k)} from the middle fold, one to the front and "
        "one behind. Keep the fold parallel to the middle fold.",
        [
            ((C + k, -5), (C + k, H + 5), (C + k + 40, H * 0.6), near, "valley"),
            ((C + k, -5), (C + k, H + 5), (C + k + 40, H * 0.6), far, "mountain"),
        ],
    )
    return {"m": m, "hinge": C + k, "near": near, "far": far, "w": W, "h": H}
