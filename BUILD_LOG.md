# Build log — Sum up 3 December's world news in one image

- Bounty: https://make.fun/bounty/news-image-20261203
- Prize: $100, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each)
- Deadline: Sat 5 Dec 2026, 00:00 UTC = 07:00 Asia/Saigon, 5 Dec 2026
- Built: 3 Dec 2026, ~21:52–22:00 Asia/Saigon (night of 3 Dec, after the kitten bounty failed to submit)
- Builder: Muse subagent session for Tung (@ngmahtug)
- Account: Make.fun @ngmahtug (Tung Nguyen, tungviperls@gmail.com), wallet 5yLb1MxmnnAQNUgxELGMNKtrVcaSsEbmFwwQ4LczGCwE
- GitHub (now allowed): tungviperls-rgb

## Why this bounty

Live list re-verified on https://make.fun/ at 21:52 Asia/Saigon, 3 Dec 2026.
Candidates checked: racing game ($100, ends 04/12 03:00), tiny spreadsheet
($150, ends 04/12 05:00), nonogram solver ($150, ends 04/12 19:00), news
image ($100, ends 05/12 07:00). Token Radar ($1,325) deliberately NOT
picked — big prize does not mean easy. The news-image bounty was picked
as easiest: same one-image format as the kitten build (program writes
one image, ≤1 MiB, ≤1024×1024), 50 places paid instead of
winner-take-all, and the longest deadline of the short-deadline set
(~33 hours left at build time).

## News verification (3 Dec 2026, multiple sources)

Searched world news for 3 Dec 2026 and cross-checked across
Just Security "Early Edition: December 3, 2026", Meskerem Morning Brief
3 Dec 2026, NNN morning bulletin 3 Dec 2026, UBStandard world news,
Qatar Tribune. Stories used in the image:

1. Russia-Ukraine: Russian strikes kill at least 25 across Ukraine;
   Kyiv shopping centre in Obolon hit, 4 killed; German embassy in
   Kyiv damaged; US Secretary of State Rubio warns the war could
   spread into NATO territory.
2. Strait of Hormuz: IRGC Navy says an oil tanker exploded and caught
   fire after hitting a sea mine while leaving the Strait of Hormuz.
3. Washington: US Senate unanimously passes the Epstein Files
   Transparency Act II, a day after the House passed it 419–4; bill
   goes to President Trump.
4. Nepal: 3,915 people missing since August's floods officially
   declared dead (death toll 5,366).

## Image build

- One media-generation call produced a 1600×1600 2×2 photorealistic
  news collage: Kyiv smoke + emergency vehicles; burning oil tanker;
  US Capitol at dusk; flooded Himalayan valley with rescue boats.
  No text was baked in by the generator (avoids misspelled text).
- `entry.png` composed with PIL: resized, date pill
  "DECEMBER 3, 2026" added top-centre, short caption bars added at
  the bottom of each panel (all spelled correctly, verified visually):
  "KYIV — 25 KILLED IN STRIKES", "HORMUZ — TANKER HITS MINE",
  "WASHINGTON — EPSTEIN FILES ACT PASSED",
  "NEPAL — 3,915 DECLARED DEAD".
- Size gate: the 1024×1024 PNG was 1,337,446 bytes — over the
  1,048,576-byte limit. Tested 1000/960/928/896/864/856 px; 856×856
  was the largest true-PNG size that fits: 1,034,798 bytes.
- Final image visually re-checked after resize: all four panels
  distinct and correct, all captions legible, no deformities.

## Program

- `main.py` — Python 3.13, standard library only. Copies the bundled
  `entry.png` byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output`), chmod 0644. No network, no randomness, no
  clock, so two runs write identical bytes (brief requires this).
- `media-generation-news-collage-*.webp` in this folder is the raw
  generated collage (build intermediate). It is NOT in the source
  bundle and must NOT be uploaded to the repo as part of the entry;
  the entry image is `entry.png` only.

## Verification (run before packaging)

- `main.py` run twice with different output dirs, exit 0 both times;
  both outputs identical to each other and to `entry.png` (same
  SHA-256), mode 0644.
- `entry.png`: valid PNG, 856×856, 1,034,798 bytes ≤ 1,048,576.
- Final image visually checked after resize (see above).

## Files in this folder

- `main.py`, `entry.png`, `README.md`, `LICENSE` (MIT) — the entry
- `source_bundle.tar.gz` — bundle of exactly those four files
- `BUILD_LOG.md`, `SUBMIT_NOTES.md` — this log and submission notes
- `media-generation-news-collage-*.webp` (+ `.json`) — raw collage intermediate, not part of the entry
