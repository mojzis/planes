from planes.parts import FOLDS, PARTS, side_view, top_view


def test_parts_pictures_name_the_parts_the_sheets_talk_about():
    top, side = top_view(), side_view()
    for word in ("nose", "wing", "stabilizer", "back edge", "tail"):
        assert f">{word}" in top
    for word in ("keel", "notch", "wing fold", "body"):
        assert f">{word}" in side


def test_every_part_has_a_czech_name_and_a_job():
    assert all(cz and len(what) > 20 for _n, cz, what in PARTS + FOLDS)
    assert "Stabilizers (fins)" in [n for n, _cz, _w in PARTS]
