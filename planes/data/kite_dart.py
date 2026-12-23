from planes.spec import Spec, origami

from ._kite_dart import kite_dart

PLANE = Spec(
    slug="kite-dart",
    order=110,
    title="KITE DART",
    sub="The classic origami-paper dart, folded on the diagonal of a 15 cm square, "
    "with a blunt, heavy nose.",
    badges=("Origami paper 15 cm", "Easy", "No scissors", "Not test-flown yet"),
    tips="<b>Throw</b> it level with a gentle, straight push: it is light, so a hard "
    "throw only makes it flip. <b>Dives?</b> Bend the last 2 mm of the back of both "
    "wings up a little. <b>Climbs and stalls?</b> Flatten them again. <b>Turns?</b> "
    "Make both wings the same and the body straight. Origami paper is thin, so "
    "crease every fold hard with a fingernail.",
    model=lambda: kite_dart(150, 15, 25),
    paper=origami(15),
    sheet_turn=45,
    flat_height=230,
    dihedral=4,
)
