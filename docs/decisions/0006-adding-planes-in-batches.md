# 0006 Adding planes in batches

Date: 2026-12-13
Status: accepted

## Context

Eight planes were built at once, one agent and one PR each, all off the same main.
Landing them took a whole session:

- Every PR edited the `ORDER` and scissors lists in `tests/test_catalogue.py` and the
  README planes table, so every merge after the first conflicted there.
- Two agents (Swallow, Canard) each added their own `Model.cut()` with its own
  renderer changes; the Canard had to be rebuilt on the Swallow's.
- Hawk and Glider lab both made the video open the wings to the plane's own angle;
  Hawk and Looper both rewrote the same video loop.
- `uv.lock` was stale on main (#17), so each worktree's `uv sync` dirtied it.
- Two bugs showed only in the pictures, not the tests: Comet's 1.5 cm tip fold barely
  showed, and the Looper's elevator lines were drawn as a dot.

## Decision

1. **Features first, planes second.** Before fanning out, one pass reads the planes to
   add and lists the model and renderer features they need (a cut, elevators, a
   stabilizer angle, a rolled ring, flaps in 3D). Those land first as small PRs. The
   plane agents then only add a file in `planes/data/`.
2. **A plane agent does not edit shared code** (`fold.py`, `iso.py`, `render.py`,
   `sheets.py`, `video.py`, `build.py`, `spec.py`). If it finds it needs a feature,
   it stops and says so; the feature goes in as its own PR first.
3. **One integrator.** Plane agents push branches; one session rebases and merges them
   in order, re-running `poe check` and `poe site` and looking at each plane's page and
   PDFs after every merge.
4. **The lock is checked.** CI runs `uv lock --check` and `uv sync --locked` (#21).
5. **Fewer central lists.** The README table stays hand-written, in `order`. The tests
   should take the plane list from `planes/data/` and check it is sorted by `order`,
   instead of a hand-kept `ORDER` list (to do).

## Consequences

- A batch of planes becomes two rounds of PRs (features, then planes), but the plane
  PRs no longer conflict except in the README table.
- Looking at the output stays part of merging, not only of building.
