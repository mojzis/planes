"""What a plane file says: the words, the fold model and a few finishing choices.

A plane is one file in ``planes/data/`` that sets ``PLANE = Spec(...)``; a series of
planes (like the Arrow lab) sets ``SERIES = Series(...)``. Everything else (steps
pages, 3D views, line sheet, PDFs, web page) is generated from it by
``planes.build``.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal

Model = Callable[[], dict[str, Any]]


@dataclass(frozen=True)
class Paper:
    """The sheet a plane is folded from.

    ``name`` starts step 1 ("Start with ..."), ``short`` ends the page intro, ``note``
    sits under the downloads. With ``outline`` the line sheet draws the edge of the
    sheet, to cut out of an A4 print.
    """

    name: str
    short: str
    note: str
    outline: bool = False


A4 = Paper(
    "a plain A4 sheet",
    "one A4 sheet",
    "No printer? The steps work with any plain A4 sheet: the sizes are in cm.",
)


TIMES = "\N{MULTIPLICATION SIGN}"


def origami(cm: int) -> Paper:
    """A square of origami paper, ``cm`` on each side."""
    return Paper(
        f"a {cm} {TIMES} {cm} cm square of origami paper",
        f"one {cm} cm origami square",
        f"Fold it from {cm} {TIMES} {cm} cm origami paper. No origami paper? Print the "
        "line sheet and cut out the square.",
        outline=True,
    )


LAYERS_NOTE = "Some later folds go through layers: follow the steps pages."
CUT_NOTE = "Cut the black lines with a grown-up."


@dataclass(frozen=True)
class Stabilizers:
    """Wing tips bent up at the back.

    ``size`` is how far in from the wing tip they are bent, in mm; ``angle`` how
    steep they stand, in degrees from flat (80: straight up, 45: angled out). With
    ``own_panel`` they get a step of their own (with two 3D views); otherwise their
    text joins the "open the wings" step. ``sheet_from`` is the y (mm) where their
    bend line starts on the line sheet and the top views; ``None`` leaves it off;
    ``"auto"`` draws it wherever it lies on the top layer, printed side up.
    """

    size: float
    text: str
    own_panel: bool = True
    sheet_from: float | Literal["auto"] | None = None
    angle: float = 80


@dataclass(frozen=True)
class Flaps:
    """Two trim flaps cut into the back of each wing: slits at ``x0`` and ``x1`` mm
    from the body, ``depth`` mm long. ``optional``: an extra step, like the strong
    nose (the steering flaps of the Arrow lab)."""

    x0: float
    x1: float
    depth: float
    text: str
    optional: bool = False


@dataclass(frozen=True)
class Elevators:
    """The back edge of each wing bent up (no cuts): the last ``size`` mm, by
    ``angle`` degrees. Gets a step of its own."""

    size: float
    text: str
    angle: float = 45


@dataclass(frozen=True)
class Spec:
    """One plane. ``model`` returns the fold model (see ``planes.models``).

    Wing planes (the model returns a ``hinge``) get the "open the wings" step,
    stabilizers and flaps from the fields below. Any other plane passes ``finish``:
    a function of the model that returns its closing panels and finished picture.
    """

    slug: str
    title: str
    sub: str
    badges: tuple[str, ...]
    tips: str
    model: Model
    order: int = 100
    open_text: str = (
        "Open the wings so they are flat or in a very shallow V. Pinch the body "
        "together under the wings."
    )
    dihedral: float = 6
    stabilizers: Stabilizers | None = None
    flaps: Flaps | None = None
    elevators: Elevators | None = None
    finish_view: tuple[float, float] = (120, 32)
    sheet_note: str = LAYERS_NOTE
    flat_height: float = 210
    finish: Callable[[dict[str, Any]], tuple[list[Any], str]] | None = None
    box: str | None = None  # extra HTML box under the title (series planes)
    series: str | None = None  # slug of the series the plane belongs to
    paper: Paper = A4
    sheet_turn: float = 0  # degrees the line sheet turns the model (a diamond: 45)
    targets: bool = False  # landing bands on the line sheet (where an edge lands)
    notch: str | None = None  # text of a rubber band notch step; dots on the sheet
    sheet_label: str | None = None  # short name on the sheet ("SWIFT" or "LAB A")
    sheet_tag: str | None = None  # smaller text beside the label ("LAB A")


@dataclass(frozen=True)
class SeriesPlane:
    """One plane of a series: what is different about it.

    ``dihedral`` (``None``: the series' own), ``flaps``, ``open_text`` and ``badges``
    (added after the series' badges) let a plane differ in more than its folds.
    """

    slug: str
    letter: str
    title: str
    sub: str
    changed: str
    guess: str
    model: Model
    nick: str = ""  # a short nice name printed big on the line sheet ("SWIFT")
    open_text: str = "Open the wings flat."
    dihedral: float | None = None
    flaps: Flaps | None = None
    badges: tuple[str, ...] = ()


@dataclass(frozen=True)
class Series:
    """Planes that differ in one thing each, with an intro and a score card.

    The series gets a page at ``<slug>/``, a PDF with everything
    (``<slug>/<file>.pdf``) and a score card (``<slug>/<file>-score-card.pdf``).
    """

    slug: str
    file: str
    title: str
    intro: str
    howto: str
    found: str
    teaser: str
    teaser_title: str
    description: str
    tips: str
    experiments: tuple[str, ...]
    planes: tuple[SeriesPlane, ...]
    order: int = 100
    badges: tuple[str, ...] = ("Change one thing", "No scissors")
    dihedral: float = 4
    stabilizers: Stabilizers | None = None  # the same on every plane
    flaps: Flaps | None = None  # on every plane that has none of its own
    finish_view: tuple[float, float] = (120, 32)
    short: str = ""  # the series in the line sheet's corner, e.g. "LAB"; "": title
    targets: bool = False
    notch: str | None = None

    @property
    def name(self) -> str:
        """The title in normal case."""
        return self.title.capitalize()

    @property
    def pdf(self) -> str:
        """Site path of the whole-series PDF."""
        return f"{self.slug}/{self.file}.pdf"

    @property
    def sheets_pdf(self) -> str:
        """Site path of the PDF with only the line sheets: just the planes."""
        return f"{self.slug}/{self.file}-line-sheets.pdf"

    @property
    def score_pdf(self) -> str:
        """Site path of the score card PDF."""
        return f"{self.slug}/{self.file}-score-card.pdf"

    def specs(self) -> list[Spec]:
        """A ``Spec`` for each plane of the series."""
        return [
            Spec(
                slug=p.slug,
                title=f"{self.title} {p.letter}: {p.title}",
                sub=p.sub,
                badges=(f"Plane {p.letter}", *self.badges, *p.badges),
                tips=self.tips,
                model=p.model,
                open_text=f"{p.open_text} Write <b>{p.letter}</b> on both "
                "wings so you know which plane is which.",
                dihedral=self.dihedral if p.dihedral is None else p.dihedral,
                stabilizers=self.stabilizers,
                flaps=p.flaps or self.flaps,
                finish_view=self.finish_view,
                sheet_note=CUT_NOTE if p.flaps else LAYERS_NOTE,
                box=f"<div><b>What changed:</b> {p.changed}</div>"
                f"<div><b>Guess first:</b> {p.guess}</div>",
                series=self.slug,
                targets=self.targets,
                notch=self.notch,
                sheet_label=p.nick or f"{self.short or self.title} {p.letter}",
                sheet_tag=f"{self.short or self.title} {p.letter}" if p.nick else None,
            )
            for p in self.planes
        ]
