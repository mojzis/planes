# 0014 A steady rubber band launcher on its own page

Date: 2027-01-01 (pull angle and launch tilt added the same day)
Status: accepted

## Context

The user and their sons launch the Arrow lab from a box on a chair: the band comes up
over the front edge and pulls from one point, the plane is held by hand, and every
flight is different, so planes can't be compared. The user asked for something closer
to a crossbow: two band ends instead of one. The son asked how a band coming from the
sides can work with a groove for the keel.

## Decision

- **Its own page, `launcher/`,** linked from the parts page. The notch close-up stays
  on the parts page; the pencil launcher moves to the new page as the quick version.
- **Crossbow shape:** a narrow track (3 cm), the band tied across a front plate with its
  ends 20 cm apart, 2 cm in front of the track and 4 mm lower than its top.
- **Rails, not a groove:** two 2 mm card strips with a 5 mm gap guide only the bottom of
  the keel. The band sits at the top of the notch (4.5 mm up), so its halves pass about
  1.8 mm over the rails and 3.2 mm over the track's side edges (`clearances()`).
- When the band goes straight it is 4 mm below the keel, so it drops out of the
  slanting slot and the plane flies over it. The rails end at the track's front end.
- The band pulls 4.1° down at the science mark and 2.9° at maximum (ends 4 mm low),
  turning steeply down (23°) only at the end, which unhooks it. Ends may rise to 2 mm
  below the track top (3.1° and 2.2°), never to the notch or above the track top.
- The track points up: a book under its front end, about 5° to start (4 cm under a
  45 cm track), 10° at most, the same for every plane compared.
- Pull marks at 10 cm ("science") and 15 cm ("maximum").
- Plan B, described only: a slider between the rails pushed by the band.
- Badged "Not built yet" until the user has built and tried it.

## Rejected

- A deep groove the keel sinks into: the band would have to cross its walls.
- Rails 3-4 mm high: with the band at 4.5 mm that leaves almost no room.
- A wide track: the band halves would drop below its top before leaving it.
