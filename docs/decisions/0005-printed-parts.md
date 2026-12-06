# 0005 Printed parts as build123d scripts

Date: 2026-12-06
Status: accepted

## Context

The user asked for a light 3D printed "skeleton" for the planes, starting with a nose
cap, and left the file format open ("not sure what is the right format, but try").

## Decision

- Each printed part is a build123d (Python) script in `cad/`. It takes its sizes from
  the fold model (`planes/nose.py`), so a part follows the plane when the plane changes.
- The script writes STL (for the slicer) and STEP (for CAD programs) into `cad/out/`.
  The outputs are committed so they can be downloaded without running anything.
- build123d is an optional `cad` dependency group. CI and the site don't install it.
- First part: the Arrow nose cap, with two fit tests for the pocket width.

## Consequences

- Python and the fold model stay the single source, as for the pictures.
- Running the script needs `uv run --group cad`, a large download (OpenCascade).
- No printed part is on the site yet.
