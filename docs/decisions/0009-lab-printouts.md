# 0009 Lab printouts for rubber band launches

Date: 2026-12-31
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
- **Landing bands** (`Spec.targets`, on for the Arrow lab): an orange highlighter band
  where the edge moved by a valley fold lands, with a hollow badge of that fold's
  number. Only the parts that run along a crease are drawn (the middle crease a corner
  goes to); the rest of a moved edge is noise. Mountain folds land out of sight.
- **No hidden numbers:** every badge on a line sheet takes the spot nearest the middle
  of its line that keeps 8.5 mm from the others (step 1 and step 4 share the middle
  crease).
- **Short label:** a series plane's sheet says only `LAB A` (`Series.short` + letter)
  in the bottom corner.
- **Stabilizers on every Arrow lab plane:** 1.5 cm, with their bend line on the sheet
  wherever it lies on the printed side (`Stabilizers.sheet_from="auto"`). Plane D's
  pointed tips are covered by flaps, so its sheet has no line. The score card's
  stabilizer experiment became "No stabilizers".
- **Rubber band notch** (`Spec.notch`): an optional step and a black dot on each side,
  a third of the way back from the nose, just above the bottom of the body. That spot
  is under a flap printed side in, so the dot is meant to show through the paper.
  Untested: if it doesn't show, mark it from the step picture.
