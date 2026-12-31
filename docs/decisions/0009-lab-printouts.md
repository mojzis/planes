# 0009 Lab printouts for rubber band launches

Date: 2026-12-31 (landing lines and notch changed twice the same day)
Status: accepted

## Context

The user and the boys fly the Arrow lab planes with a rubber band. They go fast and
roll, and the boys want to pull hard. The user asked for better lab printouts: print
only the planes, show where a folded edge should land, stop fold numbers hiding each
other, a short label instead of the long footer, stabilizers, and a mark for the
rubber band notch so every plane gets it in the same place. The lab comes first;
other planes may follow.

## Decision

- **Just the planes:** each series gets `<slug>/<file>-line-sheets.pdf` with only its
  line sheets (`Series.sheets_pdf`), linked on the series page.
- **Landing marks** (`Spec.targets`, on for the Arrow lab): a thin black line, 4 cm
  long from its end nearest the middle, where the edge moved by a valley fold lands,
  with a hollow badge of that fold's number past its outer end. For the dart's fold 2
  that is the side edge of the sheet, landing on a line across the sheet. Marks on the
  middle crease and on the sheet's edge are left out. Tried first: wide orange bands,
  first along creases (crowded the middle), then along the whole landing line (too
  thick to line the paper up with, and looked like another fold). Mountain folds land
  out of sight.
- **No hidden numbers:** every badge on a line sheet takes the spot nearest the middle
  of its line that keeps 8.5 mm from the others (step 1 and step 4 share the middle
  crease).
- **Short label:** a series plane's sheet says only `LAB A` (`Series.short` + letter).
- **Stabilizers on every Arrow lab plane:** 1.5 cm, with their bend line on the sheet
  wherever it lies on the printed side (`Stabilizers.sheet_from="auto"`). Plane D's
  pointed tips are covered by a flap, so its line is printed on the flap's inside,
  solid and thicker, to show through (like the notch dot; untested). The score card's
  stabilizer experiment became "No stabilizers".
- **Rubber band notch** (`Spec.notch`): an optional step and a black dot on each side,
  7.5 cm behind the nose, just above the bottom of the body. That is where the boys
  cut it on Lab A (under fold 2's number on the sheet). The spot is under a flap
  printed side in, so the dot is meant to show through the paper. Untested.
- **Label** `LAB A` sits on the left wing near the back, on the printed side
  (`build.wing_spot`), moved up the wing when a number, mark or cut is in the way.
