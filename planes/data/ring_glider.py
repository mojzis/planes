"""Ring glider: a short, stiff ring with a heavy rolled nose band, the Tube's cousin.

The sheet is folded in half first, so the ring has two walls: it is stiffer and
stays round. The band is rolled from the open edges, which locks the two walls
together; the clean folded edge is at the back.
"""

from planes import iso
from planes.build import Panel, view
from planes.fold import Model
from planes.sheets import TUBE_THROW, TUBE_TUCK
from planes.spec import Spec

W, H = 297.0, 210.0
HALF = H / 2
ROLL = 15.0  # each roll of the band, mm
TUCK = 40.0  # how far one end slides into the other, mm


def ring_glider():
    """Fold in half, then roll the open edges down three times into a band."""
    m = Model(W, H)
    m.step(
        "Turn the sheet sideways (landscape). Fold the bottom half behind, so the "
        "bottom edge meets the top edge. Crease hard: now you have a long strip "
        "with two layers.",
        [((-5, HALF), (W + 5, HALF), (W / 2, 190), None, "mountain")],
    )
    m.step(
        "Fold the top edge (the open edges) down 1.5 cm. Both layers go together.",
        [((-5, ROLL), (W + 5, ROLL), (W / 2, 5))],
    )
    m.step(
        "Fold the folded edge down again, the same 1.5 cm.",
        [((-5, 2 * ROLL), (W + 5, 2 * ROLL), (W / 2, ROLL + 5))],
    )
    m.step(
        "And once more. Now there is a thick, heavy band along the top: that is "
        "the nose of the ring.",
        [((-5, 3 * ROLL), (W + 5, 3 * ROLL), (W / 2, 2 * ROLL + 5))],
    )
    return {"m": m, "w": W, "h": H, "ring": TUCK}


def _finish(d):
    """Bend the strip into a ring, band inside, and tuck one end into the other."""

    def ring3d(frac):
        return iso.tube3d(d["m"].facets, d["w"], overlap=d["ring"], frac=frac)

    panels = [
        Panel(
            5,
            "Gently bend the strip into a ring, with the band on the inside. Run it "
            "over the edge of a table first if it is stiff.",
            None,
            view(ring3d(0.6), 25, 18, h=240, outline=False),
        ),
        Panel(
            6,
            "Slide one end of the band about 4 cm into the other end so the ring "
            "holds. Make it nice and round, like a bracelet.",
            TUBE_TUCK.replace("3 cm", "4 cm").replace("the tube", "the ring"),
            view(ring3d(1.0), 25, 18, h=190, outline=False),
        ),
        Panel(
            None,
            "<b>Throw it band first</b>: hold the back of the ring from below and "
            "push it off forward with a little spin.",
            TUBE_THROW,
        ),
    ]
    return panels, view(ring3d(1.0), 25, 18, 600, 330, outline=False)


PLANE = Spec(
    slug="ring-glider",
    order=75,
    title="RING GLIDER",
    sub="A short, stiff ring with a heavy nose. It spins through the air like a "
    "flying bracelet.",
    badges=("Weird & fun", "Easy", "No scissors"),
    tips="<b>Throw</b> it level and firmly, band first, with a little spin. Hold it "
    "underneath at the back edge. <b>Wobbles?</b> Make the ring rounder and push "
    "the ends together until the overlap is even. <b>Dives?</b> Throw it a bit "
    "softer and higher. <b>Comes apart?</b> Slide the ends further in, or ask for a "
    "small piece of tape. Try: race it against the Tube. Which one goes further?",
    model=ring_glider,
    flat_height=200,
    sheet_note="Fold on lines 1, 2, 3, 4 in order.",
    finish=_finish,
)
