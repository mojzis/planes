from planes.parts import FOLDS, PARTS, notch_view, side_view, top_view


def test_parts_pictures_name_the_parts_the_sheets_talk_about():
    top, side = top_view(), side_view()
    for word in ("nose", "wing", "stabilizer", "steering flap", "tail fin", "tail"):
        assert f">{word}" in top
    for word in ("keel", "notch", "wing fold", "body", "tail fin"):
        assert f">{word}" in side


def test_notch_close_up_shows_the_slot_the_tape_and_the_band():
    pic = notch_view()
    for word in ("slot", "tape", "band sits at the top", "nose"):
        assert word in pic


def test_every_part_has_a_job_in_english_only():
    assert all(len(what) > 20 for _n, what in PARTS + FOLDS)
    names = [n for n, _w in PARTS]
    assert {"Stabilizers", "Tail fin", "Steering flaps", "Strong nose"} <= set(names)
