from planes.models import arrow, dart
from planes.spec import Series, SeriesPlane, Stabilizers

SERIES = Series(
    slug="lab",
    file="arrow-lab",
    order=10,
    title="ARROW LAB",
    intro="Five paper planes that are almost the same. Each one changes "
    "<b>one thing</b>, so you can find out what makes a plane fly far.",
    description="Five almost identical paper planes, each changing one thing: find "
    "out what makes a plane fly far.",
    teaser_title="Be a plane scientist",
    teaser="Five almost identical planes, each changing one thing: wing size, nose "
    "weight. Guess, fly, compare, with a score card to fill in.",
    howto="<b>How to be a plane scientist</b><ol>"
    "<li>Fold plane A first, then B, C, D and E. Write the letter on each.</li>"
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
        text="<b>Stabilizers:</b> bend the outer 1.5 cm at the back of each wing "
        "straight up, on the green line. Both the same! They stop the plane "
        "swerving and spinning when it flies fast.",
        sheet_from="auto",
    ),
    notch="<b>Rubber band notch:</b> find the black dot near the bottom of the "
    "body, 7.5 cm behind the nose (it shows through the paper). "
    "With a grown-up, cut a 5 mm slot up into the body there (red), slanting "
    "towards the nose. Put tape over the spot first so it doesn't tear.",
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
            model=lambda: dart(16),
        ),
        SeriesPlane(
            slug="lab-b-big-wings",
            letter="B",
            title="BIG WINGS",
            sub="Same as the base dart, but the wings are folded only 0.8 cm from the "
            "middle.",
            changed="Bigger wings, smaller body.",
            guess="Will big wings fly farther, or float longer, or wobble more?",
            model=lambda: dart(8),
        ),
        SeriesPlane(
            slug="lab-c-small-wings",
            letter="C",
            title="SMALL WINGS",
            sub="Same as the base dart, but the wings are folded 3 cm from the middle.",
            changed="Smaller wings, deeper body.",
            guess="Will small wings go faster? Farther? Will it dive?",
            model=lambda: dart(30),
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
            model=lambda: arrow(beak=False),
        ),
        SeriesPlane(
            slug="lab-e-big-wing-arrow",
            letter="E",
            title="BIG-WING ARROW",
            sub="Folded like plane D, but the last fold runs from the nose point to "
            "the bottom corner, so the wings stay big.",
            changed="Same heavy nose start as D, about 40% more wing.",
            guess="Compare it with D: do bigger wings make a heavy nose glide farther?",
            model=lambda: arrow(beak=False, big_wings=True),
            badges=("Not test-flown yet",),
        ),
    ),
)
