from planes.spec import Spec, origami

from ._kite_dart import kite_dart

PLANE = Spec(
    slug="kite-dart-mini",
    order=111,
    title="MINI KITE DART",
    sub="The Kite Dart from a small 10 cm square: a pocket dart for flying "
    "across the table.",
    badges=("Origami paper 10 cm", "Easy-medium", "No scissors", "Not test-flown yet"),
    tips="<b>Throw</b> it softly and level, like a paper dart for a doll. Small "
    "planes forgive less, so make every fold exact and both wings the same. "
    "<b>Dives?</b> Bend the last 1 or 2 mm of the back of both wings up. <b>Flips "
    "over?</b> Throw it slower.",
    model=lambda: kite_dart(100, 10, 17),
    paper=origami(10),
    sheet_turn=45,
    flat_height=230,
    dihedral=4,
)
