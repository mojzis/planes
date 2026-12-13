from planes.models import albatross
from planes.spec import Flaps, Series, SeriesPlane

from .albatross import PLANE as ALBATROSS

FLAPS = Flaps(
    35,
    65,
    20,
    "With a grown-up, cut 2 slits 2 cm long, 3 cm apart, into the back of each "
    "wing. Bend the flaps up 3 mm, just a little.",
)

SERIES = Series(
    slug="glider-lab",
    file="glider-lab",
    order=15,
    title="GLIDER LAB",
    intro="Four Albatross gliders that are almost the same. Each one changes "
    "<b>one thing</b>: the trim flaps or how high the wings sit. Find out what makes "
    "a plane glide long and smooth.",
    description="Four almost identical Albatross gliders, each changing one thing "
    "(the trim flaps or the wing height): find out what makes a plane glide.",
    teaser_title="Be a glider scientist",
    teaser="Four Albatross gliders, each changing one thing: no flaps, big flaps, "
    "wings in a V. Guess, fly, compare, with a score card to fill in.",
    howto="<b>How to be a glider scientist</b><ol>"
    "<li>Fold plane A first, then B, C and D. Write the letter on each.</li>"
    "<li>Before you throw, <b>guess</b>: which will glide farthest? Which will "
    "fly the smoothest? Write it down.</li>"
    "<li>Launch each plane 3 times from the same spot, the same height, with the "
    "same gentle push. Count your steps to where it lands.</li>"
    "<li>Then try the experiments on the score card: change one thing, launch "
    "again, compare.</li>"
    "<li>Was your guess right? Why do you think so?</li></ol>",
    found="<b>What scientists found</b> (read it after testing!)<br>Flaps bent up "
    "lift the nose, so the glider flies slower and floats. Without flaps it "
    "usually dives sooner. Bigger flaps do the same as small ones, only stronger: "
    "a tiny bend is enough, too much makes it swoop up and drop (a stall). Flaps "
    "bent down push the nose down. One flap up and one down make it roll and turn. "
    "Wings in a V sit higher at the tips: the glider steadies itself and wobbles "
    "less, but it may glide a little less far.",
    tips="<b>Fair test:</b> same launcher, same spot, same height, same gentle "
    "push. Let it go rather than throw it. Launch each plane 3 times and count "
    "steps to where it lands. Bend the flaps of A, C and D exactly the same.",
    experiments=(
        "Flaps flat (not bent)",
        "Flaps bent DOWN 3 mm",
        "Flaps bent UP more (6 mm)",
        "One flap up, one flap down",
        "Wings drooping (tips lower)",
        "Your own idea:",
    ),
    badges=("Change one thing", "Glides"),
    stabilizers=ALBATROSS.stabilizers,
    finish_view=(125, 30),
    planes=(
        SeriesPlane(
            slug="glider-a-base",
            letter="A",
            title="BASE GLIDER",
            sub="The Albatross: the glider we compare everything with. Fold it first.",
            changed="Nothing: this is the base. Flaps 3 cm wide, bent up 3 mm. "
            "Wings almost flat.",
            guess="How many steps far will it glide? Write your guess on the score "
            "card.",
            model=albatross,
            flaps=FLAPS,
            badges=("Scissors for 4 small cuts",),
        ),
        SeriesPlane(
            slug="glider-b-no-flaps",
            letter="B",
            title="NO FLAPS",
            sub="Same as the base glider, but with no flaps: no cuts, the back edge "
            "stays straight.",
            changed="No trim flaps.",
            guess="Will it glide farther without flaps, or dive sooner?",
            model=albatross,
            open_text="Open the wings flat. Don't cut any flaps.",
            badges=("No scissors",),
        ),
        SeriesPlane(
            slug="glider-c-big-flaps",
            letter="C",
            title="BIG FLAPS",
            sub="Same as the base glider, but the flaps are twice as wide and a bit "
            "deeper.",
            changed="Bigger flaps: 6 cm wide and 3 cm deep, bent up the same 3 mm.",
            guess="Will big flaps make it float longer, or swoop up and drop?",
            model=albatross,
            flaps=Flaps(
                25,
                85,
                30,
                "With a grown-up, cut 2 slits 3 cm long, 6 cm apart, into the back "
                "of each wing. Bend the flaps up 3 mm, the same as on plane A.",
            ),
            badges=("Scissors for 4 small cuts",),
        ),
        SeriesPlane(
            slug="glider-d-v-wings",
            letter="D",
            title="V WINGS",
            sub="Same as the base glider, but the wings sit high: the tips are "
            "lifted into a V.",
            changed="Wings in a V: the tips sit about 3 cm higher than the body.",
            guess="Will a V make it fly steadier? Will it glide less far?",
            model=albatross,
            open_text="Open the wings, then lift them into a V: each wing tip about "
            "3 cm higher than the body.",
            dihedral=14,
            flaps=FLAPS,
            badges=("Scissors for 4 small cuts",),
        ),
    ),
)
