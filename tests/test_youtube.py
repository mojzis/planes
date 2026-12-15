from pathlib import Path

import yaml

from planes.youtube import TITLES, video_id


def _published(root: Path, entries: list[dict]) -> Path:
    path = root / "videos" / "kite" / "published.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump({"en": entries}))
    return root


def test_video_id_is_the_newest_upload_still_up(tmp_path):
    root = _published(
        tmp_path,
        [
            {"id": "old", "privacy": "public"},
            {"id": "new", "privacy": "public"},
            {"id": "gone", "privacy": "public", "deleted": "2026-12-14T10:00:00+01:00"},
            {"id": "draft", "privacy": "private"},
        ],
    )
    assert video_id("kite", root) == "new"


def test_video_id_is_none_without_a_live_upload(tmp_path):
    assert video_id("kite", tmp_path) is None
    root = _published(tmp_path, [{"id": "draft", "privacy": "private"}])
    assert video_id("kite", root) is None


def test_every_titled_video_is_published():
    assert all(video_id(slug) for slug in TITLES)
