import math
import re
from itertools import combinations

import pytest

from planes.build import build
from planes.catalogue import plane, planes, series, series_planes
from planes.models import dart
from planes.printing import (
    PER_PAGE,
    all_sheets_document,
    card_document,
    card_path,
    panel_html,
    score_card_page,
    series_document,
    series_sheets_document,
    sheet_document,
    steps_document,
)
from planes.sheets import GREEN, TARGET, landing_targets
from planes.spec import Flaps, Spec, Stabilizers

ORDER = [
    "comet",
    "arrow",
    "arrow-lock",
    "arrow-blunt",
    "stingray",
    "hawk",
    "albatross",
    "canard",
    "tube",
    "swallow",
    "ring-glider",
    "boomerang",
    "looper",
    "kite-dart",
    "kite-dart-mini",
    "square-glider",
]
LAB = [
    "lab-a-base",
    "lab-b-big-wings",
    "lab-c-small-wings",
    "lab-d-heavy-nose",
    "lab-e-big-wing-arrow",
    "lab-f-giant-wings",
    "lab-g-locked-nose",
    "lab-h-locked-wide",
]
GLIDER = [
    "glider-a-base",
    "glider-b-no-flaps",
    "glider-c-big-flaps",
    "glider-d-v-wings",
]


def lab():
    return series()[0]


@pytest.mark.parametrize("slug", ORDER + LAB + GLIDER)
def test_steps_are_numbered_in_order(slug):
    numbers = [p.n for p in plane(slug).panels if p.n is not None]
    assert numbers == list(range(1, len(numbers) + 1))


@pytest.mark.parametrize("slug", ORDER)
def test_line_sheet_has_creases_and_a_footer(slug):
    sheet = plane(slug).line_sheet
    assert sheet.count("<line ") >= 3
    assert f"{plane(slug).title}: fold with this side up." in sheet


@pytest.mark.parametrize(
    ("slug", "label"),
    [
        ("lab-a-base", 'SWIFT<tspan font-size="3.4" dx="2" font-weight="700">LAB A<'),
        ("glider-c-big-flaps", ">GLIDER LAB C</text>"),
    ],
)
def test_series_line_sheets_only_name_the_plane(slug, label):
    sheet = plane(slug).line_sheet
    assert label in sheet
    assert "fold with this side up" not in sheet


@pytest.mark.parametrize("slug", ORDER + LAB + GLIDER)
def test_line_sheet_numbers_never_cover_each_other(slug):
    spots = re.findall(
        r'<circle cx="([\d.]+)" cy="([\d.]+)" r="3.4"', plane(slug).line_sheet
    )
    pts = [(float(x), float(y)) for x, y in spots]
    assert min((math.dist(a, b) for a, b in combinations(pts, 2)), default=99) > 6.8


@pytest.mark.parametrize("slug", LAB)
def test_lab_sheets_show_where_the_edges_land(slug):
    sheet = plane(slug).line_sheet
    assert sheet.count(f'stroke="{TARGET}" stroke-width="0.3"') >= 2
    # the notch: one bar across the middle fold, so it shows on the keel
    assert len(re.findall(r'x1="9\d\.\d\d" y1="[\d.]+" x2="11\d\.\d\d"', sheet)) == 1


def test_corner_folds_land_the_side_edge_across_the_sheet():
    lab_a = build(lab().specs()[0])
    assert lab_a.targets
    bands = landing_targets(dart(16)["m"])
    fold2 = [(a, b) for n, a, b in bands if n == 2]
    assert len(fold2) == 2  # one band per side, across the sheet at 10.5 cm
    assert all(a[1] == pytest.approx(105) == b[1] for a, b in fold2)
    assert not [a for _, a, b in bands if a[0] == pytest.approx(105) == b[0]]


def _keel_mark(slug):
    bar = (
        r'x1="(9\d\.\d\d)" y1="([\d.]+)" x2="(11\d\.\d\d)" y2="[\d.]+" stroke="#212529"'
    )
    x1, y, x2 = re.findall(bar, plane(slug).line_sheet)[0]
    return (float(x1) + float(x2)) / 2, float(y)


def test_the_notch_mark_is_on_the_keel_7_5_cm_behind_the_nose_of_a_dart():
    assert _keel_mark("lab-a-base") == pytest.approx((105, 75))


def test_heavy_nose_planes_mark_the_keel_behind_the_triangle_that_covers_it():
    assert _keel_mark("lab-d-heavy-nose")[1] == pytest.approx(215)  # notch at 180
    assert _keel_mark("lab-g-locked-nose")[1] == pytest.approx(230)  # notch at 195
    step = next(p for p in plane("lab-d-heavy-nose").panels if "notch:" in p.text)
    assert "3.5 cm in front of the mark" in step.text


def test_lab_planes_get_stabilizers_and_an_optional_notch_step():
    panels = [x for p in series_planes(lab()) for x in p.panels]
    assert sum("<b>Stabilizers:</b>" in x.text for x in panels) == 8
    assert [x.optional for x in panels if "notch:" in x.text] == [True] * 8
    assert "tip</text>" in plane("lab-a-base").line_sheet
    heavy = plane("lab-d-heavy-nose").line_sheet  # under a flap: solid lines
    # 2 stabilizer lines and 2 steering flap bends, printed inside the flaps
    assert heavy.count(f'stroke="{GREEN}" stroke-width="1.21"') == 4


def test_origami_planes_start_from_their_square():
    dart = plane("kite-dart")
    assert dart.panels[0].text.startswith(
        "Start with a 15 \N{MULTIPLICATION SIGN} 15 cm"
    )
    assert plane("kite-dart-mini").panels[0].text.startswith("Start with a 10 ")
    assert plane("arrow").panels[0].text.startswith("Start with a plain A4 sheet.")
    assert round(dart.width) == 212  # the diagonal of the square


def test_origami_line_sheets_outline_the_square():
    assert "rotate(45)" in plane("kite-dart").line_sheet
    assert "Cut out the square first." in plane("square-glider").line_sheet
    assert "Cut out the square" not in plane("arrow").line_sheet


def test_landscape_sheets_are_rotated_onto_the_page():
    assert "rotate(90)" in plane("albatross").line_sheet
    assert "rotate(90)" not in plane("arrow").line_sheet


def test_only_scissor_planes_have_cut_lines():
    cuts = {p.slug for p in planes() if 'stroke="#212529"' in p.line_sheet}
    assert (
        cuts
        == {p.slug for p in planes() if p.scissors}
        == {"stingray", "albatross", "canard", "swallow"}
    )


def test_arrow_beak_is_optional_and_left_off_the_line_sheet():
    arrow = plane("arrow")
    assert [p.n for p in arrow.panels if p.optional] == [7]
    assert "opt-tag" in panel_html(arrow.panels[6])
    assert ">7</text>" not in arrow.line_sheet


def test_unknown_plane_names_the_known_ones():
    with pytest.raises(KeyError, match="arrow-lock"):
        plane("concorde")


def test_steps_document_splits_panels_into_pages():
    stingray = plane("stingray")
    doc = steps_document(stingray)
    pages = -(-(len(stingray.panels) + 1) // PER_PAGE)
    assert doc.count('class="page inst"') == pages
    assert doc.count(f"/ {pages}</span>") == pages
    assert stingray.tips in doc


def test_sheet_document_is_one_page():
    assert sheet_document(plane("tube")).count('class="page') == 1


def test_all_sheets_document_has_one_page_per_plane():
    doc = all_sheets_document(planes())
    assert doc.count('class="page lines"') == len(ORDER)


def test_social_card_shows_the_title_and_each_picture():
    doc = card_document("Stingray", ["<svg>a</svg>", "<svg>b</svg>"])
    assert "<h1>Stingray</h1>" in doc
    assert doc.count("<svg>") == 2


def test_home_card_sits_at_the_site_root():
    assert [card_path(""), card_path("tube")] == ["social.png", "tube/social.png"]


def test_plane_files_are_found_in_order():
    assert [p.slug for p in planes()] == ORDER
    assert [s.slug for s in series()] == ["lab", "glider-lab"]
    assert [p.slug for p in series_planes(lab())] == LAB


def test_series_planes_get_the_series_box_and_badges():
    a = plane("lab-a-base")
    assert a.title == "ARROW LAB A: BASE DART"
    assert a.series == "lab"
    assert a.badges[0] == "Plane A"
    assert "What changed:" in (a.box or "")


def test_series_planes_print_their_name_so_nothing_is_written_by_hand():
    a = plane("lab-a-base")
    texts = [p.text for p in a.panels]
    wings = next(i for i, t in enumerate(texts) if t.startswith("Fold the wings"))
    assert "1.6 cm" in texts[wings]
    assert texts[wings + 1].startswith("Open the wings")
    assert not any("Write <b>" in t for t in texts)
    assert "SWIFT" in a.line_sheet


def test_stabilizers_get_their_own_step_or_join_the_open_step():
    assert plane("arrow").panels[-1].text.startswith("<b>Stabilizers:</b>")
    assert "<b>Stabilizers:</b>" in plane("albatross").panels[-2].text


def test_elevators_get_their_own_step_and_bend_lines():
    p = plane("looper")
    assert p.panels[-1].text.startswith("<b>Elevators:</b>")
    assert p.line_sheet.count(">up</text>") == 2


def test_series_document_has_intro_every_plane_and_score_card():
    planes_ = series_planes(lab())
    doc = series_document(lab())
    assert doc.count('class="page lines"') == len(planes_)
    assert doc.count("SCORE CARD") == 1
    for p in planes_:
        assert p.title in doc


def test_just_the_planes_is_only_the_line_sheets():
    doc = series_sheets_document(lab())
    assert doc.count('class="page lines"') == 8
    assert doc.count('class="page') == 8
    assert lab().sheets_pdf == "lab/arrow-lab-line-sheets.pdf"


def test_score_card_lists_each_plane():
    card = score_card_page(lab())
    assert "1. The eight planes" in card
    for letter in "ABCDEFG":
        assert f"<b>{letter}</b>" in card


def test_a_new_plane_needs_only_a_spec():
    p = build(
        Spec(
            slug="test-dart",
            title="TEST DART",
            sub="A test.",
            badges=("Test",),
            tips="Throw it.",
            model=lambda: dart(20),
            stabilizers=Stabilizers(10, "Bend the tips up.", sheet_from=250),
            flaps=Flaps(20, 40, 15, "Cut two slits."),
        )
    )
    assert [x.n for x in p.panels] == [1, 2, 3, 4, 5, 6, 7, 8]
    assert p.scissors
    assert 'stroke="#212529"' in p.line_sheet


def glider_lab():
    return {p.slug: p for p in series_planes(series()[1])}


def test_glider_lab_planes_with_flaps_need_scissors():
    planes_ = glider_lab()
    assert list(planes_) == GLIDER
    assert [p.scissors for p in planes_.values()] == [True, False, True, True]
    assert "No scissors" in planes_["glider-b-no-flaps"].badges


def test_glider_lab_open_step_says_how_the_wings_sit():
    open_steps = {s: p.panels[6].text for s, p in glider_lab().items()}
    assert "lift them into a V" in open_steps["glider-d-v-wings"]
    assert all("<b>Stabilizers:</b>" in t for t in open_steps.values())


def test_lab_stabilizers_get_a_landing_line_twice_their_size_in():
    sheet = plane("lab-a-base").line_sheet
    xs = {
        round(float(x))
        for x in re.findall(
            r'<line x1="([\d.]+)" y1="[\d.]+" x2="\1"[^>]*stroke="#212529"', sheet
        )
    }
    assert {30, 180} <= xs  # the tip folded flat lands 2 x 1.5 cm in


def test_darts_get_an_optional_strong_nose_printed_on_the_sheet():
    a = plane("lab-a-base")
    nose = [p for p in a.panels if "<b>Strong nose:</b>" in p.text]
    assert len(nose) == 1 and nose[0].optional
    assert "</b> recommended. It keeps the nose from crumpling" in nose[0].text
    assert ">5</text>" in a.line_sheet  # its number is on the sheet
    heavy = [p for p in plane("lab-g-locked-nose").panels if "Strong nose" in p.text]
    assert len(heavy) == 1 and "(2 cm)" in heavy[0].text  # a thick nose: tucked less


def test_lab_planes_get_an_optional_tail_fin_and_steering_flaps():
    for p in series_planes(lab()):
        fin = [x for x in p.panels if x.text.startswith("<b>Tail fin:</b>")]
        flaps = [x for x in p.panels if x.text.startswith("<b>Steering flaps:</b>")]
        assert len(fin) == 1 and fin[0].optional, p.slug
        assert len(flaps) == 1 and flaps[0].optional, p.slug
        assert "cut</text>" in p.line_sheet, p.slug


def test_lab_d_and_g_print_their_name_inside_the_wing_flap_mirrored():
    for slug in ("lab-d-heavy-nose", "lab-g-locked-nose"):
        assert 'transform="matrix(' in plane(slug).line_sheet
    assert 'transform="matrix(' not in plane("lab-a-base").line_sheet


def _wing_text(slug):
    return next(
        p.text for p in plane(slug).panels if p.text.startswith("Fold the wings")
    )


def test_b_folds_its_wings_at_1_2_cm_and_f_at_0_8_cm():
    assert "down 1.2 cm" in _wing_text("lab-b-big-wings")
    assert "down 0.8 cm" in _wing_text("lab-f-giant-wings")


def test_lab_h_has_gs_lock_and_bs_wings():
    texts = [x.text for x in plane("lab-h-locked-wide").panels]
    assert any("point up over the corners" in t for t in texts)  # G's lock
    assert not any("slanted edges to the middle line once more" in t for t in texts)
    assert not any("Strong nose" in t for t in texts)  # a 90° nose: no room to tuck
    assert "down 1.2 cm" in _wing_text("lab-h-locked-wide")  # B's wings


def test_lab_g_locks_the_peeking_point_over_the_corners():
    texts = [x.text for x in plane("lab-g-locked-nose").panels]
    assert any("1.5 cm below" in t for t in texts)
    assert any("point up over the corners" in t for t in texts)
    d = plane("lab-d-heavy-nose").panels
    assert len(texts) == len(d) + 1  # one more step: the lock
