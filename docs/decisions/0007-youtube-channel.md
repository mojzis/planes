# 0007 The folding videos go to the Fold & Fly Planes channel, through dílna

Date: 2026-12-13
Status: accepted

## Context

The user wanted the folding videos on YouTube soon, "even though slightly imperfect", on
a new channel, all at once, published with dílna's tooling.

## Decision

- Channel: **Fold & Fly Planes**, [@foldandflyplanes](https://www.youtube.com/@foldandflyplanes),
  a brand account under the user's Google account. Its description links the site.
- Audience: **not made for kids**. The user weighed it: "made for kids" turns off
  comments, end screens and personalised recommendations; folding animations with no
  characters or kids' voices are a mixed audience (kids, parents, teachers), so the
  channel and videos are worded for families.
- Words: `videos/<slug>/video.yaml`, written by `uv run python -m planes.youtube` from the
  plane data (sub, steps, tips, page link); titles by hand in `planes/youtube.py`.
- Sending: `CECIL_YOUTUBE=~/.config/cecil/youtube-planes dilna video publish-file
  videos/<slug>/ ...` (dílna adr 0031). What was sent is in `videos/<slug>/published.yaml`.
- First release: 18 videos, silent, night palette. Left out: `arrow-peach` (old palette)
  and the Glider lab's A-C, which fold exactly like the Albatross (their flaps are cut
  after folding, so the videos are the same file).
- All upload private in one run (YouTube allows 100 uploads a day), get a look, then
  all go public together.
- The link is `mojzis.github.io/planes` for now; a re-run of publish-file updates the
  descriptions without a new upload if the site moves (e.g. `planes.susino.cz`).

## Later

Sound (music, fold sounds, narration per 0003), vertical Shorts, the Glider lab videos
showing the flaps, a channel banner and picture.
