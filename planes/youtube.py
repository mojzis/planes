"""YouTube words for the folding videos: one `videos/<slug>/video.yaml` per video.

`uv run python -m planes.youtube` writes them; `dilna video publish-file videos/*/`
sends `_video/<slug>-night.mp4` with them (dílna adr 0031, planes decision 0007).
Titles are written by hand; the rest comes from the plane's data, like the page.

The site embeds each plane's video (`video_id`) behind a poster, the video's last
frame: `uv run python -m planes.youtube posters` writes them to `static/posters/`
from the rendered `_video/<slug>-night.mp4` (ffmpeg).
"""

import importlib
import pkgutil
import re
import subprocess
import sys
from pathlib import Path

import yaml

import planes.data

SITE = "https://mojzis.github.io/planes"
ROOT = Path(__file__).resolve().parent.parent
CHANNEL = "https://www.youtube.com/@foldandflyplanes"
POSTERS = ROOT / "static" / "posters"

# slug -> title. Only planes whose video shows something of its own: the Glider lab's
# A-C fold the same as the Albatross (the flaps are cut after folding), so they
# are left out.
TITLES = {
    "comet": "Easiest Paper Airplane for Beginners – Comet, Step by Step",
    "arrow": "Paper Airplane That Flies Far – The Arrow Dart, Easy Folding",
    "arrow-blunt": "Fast Paper Airplane, Safe Indoors – Arrow Blunt",
    "arrow-lock": "Tough Paper Airplane That Flies Straight and Far – Arrow Lock",
    "stingray": "Slow Floating Paper Glider – Stingray, Step by Step",
    "albatross": "Long-Gliding Paper Airplane with Trim Flaps – Albatross",
    "tube": "This Paper Tube Flies Better Than a Plane! – Tube Glider",
    "hawk": "Steady Gliding Paper Airplane with Winglets – Hawk",
    "canard": "Paper Airplane with Little Front Wings – Canard",
    "swallow": "Swooping Paper Airplane with a Forked Tail – Swallow",
    "ring-glider": "Paper Ring That Flies Like a Bracelet – Ring Glider",
    "boomerang": "Boomerang Paper Airplane That Comes Back to You!",
    "looper": "Stunt Paper Airplane That Flies a Loop – Easy Looper",
    "lab-a-base": "Paper Airplane Lab A: The Base Dart (Fold This First)",
    # published as Lab B, before B moved to 1.2 cm (decision 0010)
    "lab-f-giant-wings": "Paper Airplane Lab B: Big Wings – Does It Fly Better?",
    "lab-c-small-wings": "Paper Airplane Lab C: Small Wings – Faster or Worse?",
    "lab-d-heavy-nose": "Paper Airplane Lab D: Heavy Nose – What Changes?",
    "glider-d-v-wings": "Paper Glider Lab D: V-Shaped Wings – Steadier Flight?",
}
TAGS = [
    "paper airplane",
    "paper plane",
    "how to make a paper airplane",
    "paper airplane tutorial",
    "easy paper airplane",
    "origami plane",
    "paper glider",
    "kids craft",
]


class _Dumper(yaml.SafeDumper):
    """Multi-line strings as `|` blocks, so a description reads as it will show."""


_Dumper.add_representer(
    str,
    lambda d, v: d.represent_scalar(
        "tag:yaml.org,2002:str", v, style="|" if "\n" in v else None
    ),
)


def _plain(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def planes_by_slug() -> dict[str, tuple[object, object | None]]:
    """slug -> (plane, its series or None), for every plane and series plane."""
    found: dict[str, tuple[object, object | None]] = {}
    for info in pkgutil.iter_modules(planes.data.__path__):
        if info.name.startswith("_"):
            continue
        mod = importlib.import_module(f"planes.data.{info.name}")
        if plane := getattr(mod, "PLANE", None):
            found[plane.slug] = (plane, None)
        if series := getattr(mod, "SERIES", None):
            for sp in series.planes:
                found[sp.slug] = (sp, series)
    return found


def description(plane, series) -> str:
    steps = [s["text"] for s in plane.model()["m"].steps]
    steps.append(plane.open_text)
    lines = [plane.sub, ""]
    if series is not None:
        lines += [
            f"Part of the {series.title.title()}: fold the planes, change one thing, "
            f"and see what it does to the flight. What changed here: {plane.changed}",
            f"All the lab planes: {SITE}/{series.slug}/",
            "",
        ]
    lines += [f"Free printable steps: {SITE}/{plane.slug}/", "", "Steps:"]
    lines += [f"{n}. {text}" for n, text in enumerate(steps, 1)]
    tips = getattr(plane, "tips", "")
    if tips:
        lines += ["", "Flying tips: " + _plain(tips)]
    lines += ["", "#paperairplane #paperplane #origami"]
    return "\n".join(lines)


def write() -> list[Path]:
    known = planes_by_slug()
    written = []
    for slug, title in TITLES.items():
        plane, series = known[slug]
        spec = {
            "file": f"../../_video/{slug}-night.mp4",
            "publish": {
                "title": title,
                "description": description(plane, series),
                "tags": TAGS,
                "kids": False,
                "category": 26,  # Howto & Style
                "language": "en",
            },
        }
        path = ROOT / "videos" / slug / "video.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            yaml.dump(
                spec, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=1000
            )
        )
        written.append(path)
    return written


def video_id(slug: str, root: Path = ROOT) -> str | None:
    """The YouTube id of the plane's video: the newest live upload, not private."""
    path = root / "videos" / slug / "published.yaml"
    if not path.exists():
        return None
    sent = (yaml.safe_load(path.read_text()) or {}).get("en") or []
    live = [e for e in sent if not e.get("deleted") and e.get("privacy") != "private"]
    return live[-1]["id"] if live else None


def posters() -> list[Path]:
    """The last frame of each video, the finished plane, as the page's poster."""
    POSTERS.mkdir(parents=True, exist_ok=True)
    written = []
    for slug in TITLES:
        out = POSTERS / f"{slug}.jpg"
        video = ROOT / "_video" / f"{slug}-night.mp4"
        cmd = ["ffmpeg", "-v", "error", "-y", "-sseof", "-0.3", "-i", str(video)]
        cmd += ["-frames:v", "1", "-vf", "scale=960:-1", "-q:v", "4", str(out)]
        subprocess.run(cmd, check=True)  # noqa: S603
        written.append(out)
    return written


if __name__ == "__main__":
    for path in posters() if sys.argv[1:] == ["posters"] else write():
        sys.stdout.write(f"{path.relative_to(ROOT)}\n")
