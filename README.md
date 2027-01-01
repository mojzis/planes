# Paper planes

Original paper planes for kids who just started folding: not hard, a little
extravagant. Each plane has a web page with step-by-step pictures (a flat diagram and
a 3D view per step) and two A4 PDFs:

- **Steps**: the same pictures, numbered, with flying tips.
- **Line sheet**: print it, fold on the lines (blue valley, red mountain), cut the
  black ones. Only the creases on the top layer are printed; folds through several
  layers are on the steps sheet.

No printer? The steps give every size in cm, so a plain A4 sheet works. The
origami-paper planes start from a 15 or 10 cm square instead.

Site: <https://mojzis.github.io/planes/>

## The planes

| Plane | What | Scissors |
| --- | --- | --- |
| Comet | the easiest dart, a first plane, wing tips bent up | no |
| Arrow | heavy-nosed dart for distance, optional fin | no |
| Arrow Lock | blunt nose held by a lock flap | no |
| Arrow Blunt | Arrow with the point folded back | no |
| Stingray | wide, slow glider with trim flaps | 4 small cuts |
| Hawk | dart with a tucked beak, big wing tips angled out | no |
| Albatross | landscape glider with a rolled front edge | 4 small cuts |
| Canard | little front wings ahead of a big main wing | 1 notch |
| Tube | a rolled band, thrown with a spin | no |
| Swallow | dart with a blunt nose and a cut-out forked tail | 1 cut |
| Ring Glider | a short, stiff two-layer ring with a heavy nose band | no |
| Boomerang | uneven dart that curves back towards you | no |
| Stunt Looper | heavy nose, back edges bent up: flies loops | no |
| Kite Dart | 15 cm origami square, the classic kite-base dart (not test-flown yet) | no |
| Mini Kite Dart | the Kite Dart from a 10 cm square (not test-flown yet) | no |
| Square Glider | 15 cm origami square, rolled front edge (not test-flown yet) | no |

Two series of planes that each change one thing, with a score card: the **Arrow lab**
(wing size, nose weight, a big-wing heavy nose, a locked nose, a locked wide plane) and the **Glider lab** (Albatross with no flaps, big flaps,
wings in a V). A **parts of a plane** page names every part, says what it does, and
shows how to make a rubber band notch (with a close-up). A **rubber band launcher**
page has a quick pencil launcher and a steady track with low rails for fair tests (not
built yet). Every Arrow lab
plane has optional steps for a strong nose (except H: its nose is too wide to tuck), a tail fin
and steering flaps.

## How it works

The pictures come from a small flat-fold simulator: the sheet is split into convex
facets, and each fold reflects the facets on one side of a line. The same model draws
the step diagrams, the 3D views and the line sheet, so they always match the real
folds. See [docs/architecture.md](docs/architecture.md).

## Build

```sh
uv sync
uv run playwright install chromium   # once: the PDFs are printed with Chromium
uv run poe site                      # site + PDFs into _site/, then lint
uv run poe serve                     # live preview, without PDFs
uv run poe check                     # lint, types, tests
```

GitHub Actions builds and publishes the site on every push to `main`.
