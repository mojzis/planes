from planes.launcher import (
    BOARD,
    HOW_BAND_AND_RAILS,
    RAIL_H,
    SLOT,
    clearances,
    front_view,
    side_view,
    top_view,
)


def test_band_clears_the_rails_and_drops_below_the_keel():
    c = clearances()
    assert c["rails"] > 1  # over the rails by at least 1 mm
    assert c["track edge"] > 0  # off the track before it drops below its top
    assert c["keel at the end"] == BOARD
    assert RAIL_H < SLOT


def test_pictures_name_what_the_text_talks_about():
    pictures = {
        "top": (top_view(), (">notch", ">rails")),
        "front": (front_view(), ("band passes over the rail",)),
        "side": (side_view(), ("below the keel",)),
    }
    missing = [w for svg, words in pictures.values() for w in words if w not in svg]
    assert missing == []


def test_text_says_why_the_rails_are_low():
    assert any("lower than the notch" in s for s in HOW_BAND_AND_RAILS)
