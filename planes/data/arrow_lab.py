from planes.models import arrow, dart
from planes.spec import Flaps, Series, SeriesPlane, Stabilizers

SERIES = Series(
    slug="lab",
    file="arrow-lab",
    order=10,
    title="ARROW LAB",
    intro="Eight paper planes that are almost the same. Each one changes "
    "<b>one thing</b>, so you can find out what makes a plane fly far.",
    description="Eight almost identical paper planes, each changing one thing: find "
    "out what makes a plane fly far.",
    teaser_title="Be a plane scientist",
    teaser="Eight almost identical planes, each changing one thing: wing size, nose "
    "weight. Guess, fly, compare, with a score card to fill in.",
    howto="<b>How to be a plane scientist</b><ol>"
    "<li>Fold plane A first, then the others. Write the letter on each.</li>"
    "<li>Before you throw, <b>guess</b>: which will fly farthest? Write it down.</li>"
    "<li>Throw each plane 3 times from the same spot, the same way. Count your steps "
    "to where it lands.</li>"
    "<li>Then try the experiments on the score card: change one thing, throw again, "
    "compare.</li>"
    "<li>Was your guess right? Why do you think so?</li></ol>",
    found="<b>What scientists found</b> (read it after testing!)<br>Bigger wings hold "
    "the plane up longer but slow it down. Small wings are fast but drop sooner. "
    "Weight in the nose keeps the plane pointing forward; too much makes it dive. "
    "Stabilizers (bent-up wing tips) stop it swerving. Bending the back edges up "
    "lifts the nose.",
    tips="<b>Fair test:</b> same thrower, same spot, same strength. Throw each plane 3 "
    "times and count steps to where it lands. With a rubber band: hook it in the "
    "notch and pull it back the same length every time. Then try the experiments on "
    "the score card.",
    short="LAB",
    targets=True,
    stabilizers=Stabilizers(
        size=15,
        text="<b>Stabilizers:</b> fold the outer 1.5 cm at the back of each wing "
        "on the green line, so the edge lands on the thin black line. Crease, then "
        "stand it straight up. Both the same! They stop the plane swerving and "
        "spinning when it flies fast.",
        sheet_from="auto",
    ),
    flaps=Flaps(
        15,
        35,
        15,
        "<b>Steering flaps:</b> with a grown-up, cut 2 slits 1.5 cm long, 2 cm "
        "apart, into the back edge of each wing, through all the layers (black "
        "lines). Bend the flaps on the green line. Both up a little: the nose lifts. "
        "To turn left, bend the left flap up and the right one down (seen from "
        "behind); to turn right, the other way round. Start with tiny bends.",
        optional=True,
    ),
    notch="<b>Rubber band notch:</b> find the black dot near the bottom of the "
    "body, 7.5 cm behind the nose (it shows through the paper). "
    "With a grown-up, cut a 5 mm slot up into the body there (red), slanting "
    "towards the nose. Put tape over the spot first so it doesn't tear. Can't see "
    "the dot? Hold the plane up against a window.",
    experiments=(
        "Paper clip on the nose",
        "No stabilizers: wing tips flat",
        "Back edges bent UP 3 mm",
        "Back edges bent DOWN 3 mm",
        "Wings in a V (tips a bit higher)",
        "Your own idea:",
    ),
    planes=(
        SeriesPlane(
            slug="lab-a-base",
            letter="A",
            title="BASE DART",
            sub="The plane we compare everything with. Fold it first.",
            changed="Nothing: this is the base. Wings folded 1.6 cm from the middle.",
            guess="How many steps far will it fly? Write your guess on the score card.",
            nick="SWIFT",
            model=lambda: dart(16, strong_nose=True, tail_fin=True),
        ),
        SeriesPlane(
            slug="lab-b-big-wings",
            letter="B",
            title="BIG WINGS",
            sub="Same as the base dart, but the wings are folded only 1.2 cm from the "
            "middle.",
            changed="Bigger wings, smaller body.",
            guess="Will big wings fly farther, or float longer, or wobble more?",
            nick="GULL",
            model=lambda: dart(12, strong_nose=True, tail_fin=True),
        ),
        SeriesPlane(
            slug="lab-c-small-wings",
            letter="C",
            title="SMALL WINGS",
            sub="Same as the base dart, but the wings are folded 3 cm from the middle.",
            changed="Smaller wings, deeper body.",
            guess="Will small wings go faster? Farther? Will it dive?",
            nick="FALCON",
            model=lambda: dart(30, strong_nose=True, tail_fin=True),
        ),
        SeriesPlane(
            slug="lab-d-heavy-nose",
            letter="D",
            title="HEAVY NOSE",
            sub="The front is folded down and in twice, so the nose has many layers "
            "of paper.",
            changed="Lots more paper in the nose (the wing shape changes a little "
            "too).",
            guess="Does a heavy nose fly farther, or does it dive?",
            nick="PELICAN",
            model=lambda: arrow(beak=False, strong_nose=True, tail_fin=True),
        ),
        SeriesPlane(
            slug="lab-e-big-wing-arrow",
            letter="E",
            title="BIG-WING ARROW",
            sub="Folded like plane D, but the last fold runs from the nose point to "
            "the bottom corner, so the wings stay big.",
            changed="Same heavy nose start as D, about 40% more wing.",
            guess="Compare it with D: do bigger wings make a heavy nose glide farther?",
            nick="CONDOR",
            model=lambda: arrow(
                beak=False, big_wings=True, strong_nose=True, tail_fin=True
            ),
            badges=("Not test-flown yet",),
        ),
        SeriesPlane(
            slug="lab-f-giant-wings",
            letter="F",
            title="GIANT WINGS",
            sub="Like B, but the wings are folded only 0.8 cm from the middle. The "
            "body is tiny, so it is the hardest one to fold: for experts.",
            changed="Even bigger wings, a very small body.",
            guess="Compare it with B: do even bigger wings help, or is it too wobbly?",
            nick="STORK",
            model=lambda: dart(8, strong_nose=True, tail_fin=True),
        ),
        SeriesPlane(
            slug="lab-g-locked-nose",
            letter="G",
            title="LOCKED NOSE",
            sub="Folded like plane D, but the top triangle goes 1.5 cm lower, so its "
            "point peeks out and locks the corner flaps.",
            changed="Same heavy nose as D, held shut by a lock flap. 1.5 cm shorter.",
            guess="Compare it with D: does the lock keep the nose in shape at launch?",
            nick="HERON",
            model=lambda: arrow(beak=False, lock=15, strong_nose=True, tail_fin=True),
            badges=("Not test-flown yet",),
        ),
        SeriesPlane(
            slug="lab-h-locked-dart",
            letter="H",
            title="LOCKED DART",
            sub="Folded like plane B, but the point is folded down 2.5 cm over the "
            "flaps, so it locks them at the front.",
            changed="Same big wings as B, held shut by a lock flap instead of the "
            "strong nose. 2.5 cm shorter.",
            guess="Compare it with B: does the lock keep the front together at launch?",
            nick="TERN",
            model=lambda: dart(12, lock=25, tail_fin=True),
            badges=("Not test-flown yet",),
        ),
    ),
)
