# Photo sourcing — status

The photo research and all tooling are done; the actual downloads could not be
executed because this Claude session's network policy only allows GitHub and
package registries (every other host, including Wikimedia and the businesses'
sites, is blocked at the egress proxy). Everything is staged so the remaining
work is one command on a machine with normal internet.

## What's done

- **`photos/MANIFEST.json`** — one entry per slot (all 68), each with a vetted
  source: 11 exact Wikimedia Commons file titles (Monticello, Montpelier,
  Highland, Humpback Rocks, Downtown Mall, Jefferson Theater, JPJ, Paramount,
  Ting Pavilion, Rivanna River, McCormick Observatory), 56 verified official
  business/organization pages for hero-image (og:image) extraction, and 1
  slot with no decent public photo (`bluehole` — Blue Hole has no official
  site and nothing on Commons; leave for manual drag-in). Manifest notes flag
  address discrepancies the research surfaced (e.g. Maru is at 412 E Main St,
  Zocalo at 201 E Main St, Purvelo possibly at 1000 W Main St, Al Carbon's
  W Main location may be gone) and portrait images that will be center-cropped.
- **`download_photos.py`** — downloads every manifest entry (Commons via the
  stable `Special:FilePath` redirect; websites via og:image/twitter:image
  extraction), validates width (warns < 900px), recompresses to JPEG ≤ 300 KB
  (needs `pip install pillow`, optional), and regenerates `photos/CREDITS.md`
  with source URL + license per file, flagging business marketing images.
  Failures are reported and their slots left untouched, per the handoff README.
- **`wire_photos.py`** — replaces each `<image-slot>` that has a downloaded
  photo with the exact `<img>` markup the handoff README specifies (wrapper
  untouched, placeholder text as alt). Idempotent; keeps a one-time
  `Charlottesville Guide.orig.html` backup. Verified end-to-end with test
  images in headless Chromium: photos render 3:2/cover/rounded, unfilled
  slots keep their gray placeholders, no console errors.

## To finish (on your machine)

```bash
cd design_handoff_cville_photos
python3 -m pip install pillow          # optional but recommended (compression)
python3 download_photos.py             # fetches into photos/, writes CREDITS.md
python3 wire_photos.py                 # edits Charlottesville Guide.dc.html
python3 -m http.server                 # then open the page and eyeball it
```

Then do the README's checks: no broken images over HTTP, and print preview
(the page needs internet when opened — it loads React and Google Fonts from
CDNs). Re-run both scripts after fixing any failed slots (drop a replacement
`photos/<slot>.jpg` in by hand and re-run `wire_photos.py`); already-present
files are never re-downloaded.

Spot-check the website-sourced photos in particular: an og:image is usually
the site's hero shot, but a few will be logos or generic banners — delete the
bad ones, drop in a better image by hand, and re-run `wire_photos.py`.
`photos/CREDITS.md` marks every business-site image as marketing material for
you to keep or replace, since those are copyrighted (fine for a personal,
non-commercial guide, but it's your call).
