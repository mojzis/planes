# Architecture

## Overview

`planes/` turns fold steps into pictures; the repo root is a [deedum](https://github.com/mojzis/deedum)
site (config in `[tool.deedum]` of `pyproject.toml`) whose App makes one page per plane and prints the PDFs after the build.

## Components

- `planes/fold.py`: flat-fold simulator. A `Model` holds convex facets with affine
  maps; `step()` folds along lines and keeps a snapshot before and after each step; `cut()` cuts
  through every layer and takes a convex region away (the Swallow's tail).
- `planes/models.py`: the planes as fold steps (Arrow family, Albatross, Tube), and
  `diamond()`, a square turned corner-up for planes folded on the diagonal.
- `planes/render.py`: 2D step diagrams (fold lines, arrows) and top views of the
  opened wings.
- `planes/iso.py`: 3D views. Each stack of layers is reduced to its exposed surfaces,
  mapped to 3D (a half-done fold per step, the finished plane, the tube), culled and
  painted far to near.
- `planes/sheets.py`: print CSS, the line legend, and the line sheet: creases that
  lie on the top, front-facing layer when they are folded.
  Optional landing marks (where a folded edge lands, also for stabilizers: decisions
  0009, 0010), a notch mark across the middle fold (it shows on the keel) and a short label for series planes (a nice name with
  `LAB A` small beside it), on the wing where its top layer is printed side up; where
  the wing is a flap showing its blank side (Lab D, G) it is printed mirrored on the
  flap's inside, to read through the paper (decision 0012).
- `planes/data/`: one file per plane (`PLANE = Spec(...)`) or series of planes
  (`SERIES = Series(...)`, e.g. the Arrow lab): words, fold model, stabilizers, flaps, elevators.
  `order` sets the catalogue order. Files starting with `_` hold shared bits.
- `planes/spec.py`: the fields a plane or series file can set, including the
  `Paper` it is folded from (A4, or `origami(cm)` squares: decision 0008).
- `planes/build.py`: `Spec` → `Plane`: panels (text, flat SVG, 3D SVG), the "open the
  wings", stabilizer and flap steps, finished picture, line sheet. A plane that is not
  a wing plane (the Tube) passes its own `finish`.
- `planes/catalogue.py`: finds the files in `planes/data/` and builds each plane once.
- `planes/printing.py`: HTML for the two PDFs and the social previews, and
  `write_build_files` (Playwright,
  headless Chromium).
- `planes/video.py`: folding videos. Every frame comes from the fold model
  (`iso.step_view` at 0° to 180°, a fixed camera per view). A model that returns
  `ring` (the overlap in mm) ends with the strip bent into a ring (`iso.tube3d`). The frames are rendered
  with rsvg-convert and joined with ffmpeg into `_video/<slug>-<palette>.mp4`.
- `planes/youtube.py`: the YouTube words (`videos/<slug>/video.yaml`), the uploaded
  id (`video_id`, from `published.yaml`) and the posters in `static/posters/` (the
  video's last frame, `python -m planes.youtube posters`). A plane page with a video
  shows the poster and loads the `youtube-nocookie.com` player only on a click.
- `planes/parts.py`: the "parts of a plane" page: Lab A from above and from the
  side with labels, the parts and fold words (English only), a notch close-up and
  notch steps.
- `planes/launcher.py`: the rubber band launcher page: the quick pencil launcher and
  the steady track (low rails, band ends lower than the track) drawn to scale from
  above, the front and the side, with Lab A's outline from the fold model.
  `clearances()` checks the band passes over the rails (decision 0014).
- `planes/nose.py`: measures a folded nose (angle, layers) for printed parts.
- `cad/`: printed parts as build123d scripts (optional `cad` group); STL and STEP in
  `cad/out/`. See [cad/README.md](../cad/README.md).
- `site_app.py`: deedum `App`: catalogue page, plane pages, a page per series, the
  parts and launcher pages, PDFs in
  `after_build`. Templates in `templates/`, CSS in `static/`.

## Flows

`poe site` → deedum loads `site_app.PlanesApp` → `planes()` builds every model once →
pages render from `templates/` → `after_build` prints `<slug>/<slug>-steps.pdf` and
`<slug>/<slug>-lines.pdf` and a 1200x630 `social.png` (the 3D view, used as og:image) into `_site/` → `deedum check` lints links and heads.
