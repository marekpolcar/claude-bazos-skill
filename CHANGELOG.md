# Changelog

## Unreleased

- `bazos.py balik <folder> <folder>... [--cena N]`: bundle arithmetic in code
  instead of the skill text. Prints each folder's `Cena:`, the sum and the lot
  price (80 %, rounded down to 50 Kč); with `--cena` the sold bundle's split in
  proportion to the prices, remainder on the largest share. Both skills call it.
- `bazos.py prodano --od <YYYY-MM-DD>`: count days-to-sell from the first
  listing date. `Publikováno:` only holds the latest listing, so a reposted ad
  was undercounted.
- skill `bazos-sprava-inzeratu`: sold-outcome steps for an ad whose live id is
  in no folder (unrecorded repost), for a bundle sale, and for reading the
  listing date and view count before the delete.

## 1.0.0 (2026-07-06)

- first public release.
- skill `bazos-priprava-inzeratu`: photos or an item name in, a priced
  `prodej/<x>/` folder out: identification, photo cleanup (EXIF/GPS strip,
  orientation fix, downscale, JPEG conversion), cited price research,
  drafted `inzerat.md`.
- skill `bazos-sprava-inzeratu`: publishes, edits and deletes those folders
  through a real browser (Playwright): preview-confirm before every write,
  live category resolution, sold-outcome write-back with days-to-sell,
  interception-harness test suite.
- runtime state lives in `~/.bazos-inzerce/`, never in the repo.
