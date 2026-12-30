# CLAUDE.md

Builds `KoboRoot.tgz`: a patch that replaces the Kobo **system UI fonts**
Rakuten Sans and Rakuten Serif (the fonts of the Kobo's own screens: titles,
menus, progress, TOC) with Vietnamese-capable fonts. Only these two families
matter. In user docs say "system UI font" vs "book font",
not "interface".

Out of scope: book text (use normal sideloaded fonts), UI translation,
dictionaries, patching libnickel or its stylesheets.

Working files: `docs/PLAN.md` (phases + progress), `docs/TODO.md` (open questions,
Breaking / Warning / Improvement), `docs/FIRMWARE.md` (what stock firmware
contains, with commands). Keep them current.

## Targets

- Devices: Kobo Libra H2O (fw 4.38.23697) and Clara BW 2024 (fw 4.45). Their
  Rakuten UI fonts are byte-identical. Details and commands:
  `docs/FIRMWARE.md`.
- Legacy Avenir/Georgia are **not** patched (dropped after the bold-UI
  tests; see Known limits).
- Font directory on device: `/usr/local/Trolltech/QtEmbedded-4.6.2-arm/lib/fonts/`
  (nickel uses Qt 4.6.2 embedded).
- Stock fonts there are wrapped (`QTD` + length + zlib). We ship plain TTF,
  which nickel also loads (assumption from earlier plain-TTF builds that
  changed the UI).

## How the patch works

Qt picks fonts by the **internal family name (name ID 1)**, not the filename.
So each output must:

1. carry the stock family/subfamily name in its name table, and
2. be saved under the exact stock filename, so it overwrites the stock file.

Renaming a file alone does nothing. A filename typo adds a file instead of
overwriting, and the stock font silently wins.

Install: copy `KoboRoot.tgz` into `.kobo/` on the device, eject. The device
applies it on reboot and deletes it.

"Kobo Nickel" in the reading-font picker is a book font, unrelated to the
nickel process. We don't touch reading fonts.

## Source fonts

- `sources/sans/` → Rakuten Sans: Noto Sans v2.015 static Regular, Italic,
  Medium, MediumItalic `.ttf` + `OFL.txt`.
- `sources/serif/` → Rakuten Serif: Noto Serif, the same 4 styles + `OFL.txt`.
- Both fetched from the Google Fonts manifest. A Google Fonts family zip
  dropped in a folder works too: the build picks those 4 normal-width statics
  and ignores variable, other weights and other widths (`scripts/fonts.py`).
- Code must not hardcode the source's name; read it from the font files.
- README names the real fonts and links their licenses, even though the
  internal names are rewritten.

## Target files

Defined once in `scripts/targets.py`; must match this table. Verified
against firmware (see `docs/FIRMWARE.md`). Weight = stock `usWeightClass`.

| Filename | Family | Subfamily | Weight | Source |
|---|---|---|---|---|
| RakutenSansUIApp-Regular.ttf | Rakuten Sans | Regular | 400 | sans Regular |
| RakutenSansUIApp-Bold.ttf | Rakuten Sans | Bold | 700 | sans Medium |
| RakutenSansUIApp-Italic.ttf | Rakuten Sans | Italic | 400 | sans Italic |
| RakutenSansUIApp-BoldItalic.ttf | Rakuten Sans | Bold Italic | 700 | sans MediumItalic |
| RakutenSerifApp-Regular.ttf | Rakuten Serif | Regular | 400 | serif Regular |
| RakutenSerifApp-Bold.ttf | Rakuten Serif | Bold | 700 | serif Medium |
| RakutenSerifApp-Italic.ttf | Rakuten Serif | Italic | 400 | serif Italic |
| RakutenSerifApp-BoldItalic.ttf | Rakuten Serif | Bold Italic | 700 | serif MediumItalic |

Bold slots get **Medium** outlines but are labeled Bold (weight 700, bold
flags on) so the Kobo still uses them as its Bold. Full Bold looked too heavy
on the device (user test on Clara BW).

Filenames must match the firmware exactly. A wrong name adds a file instead
of overwriting, and the stock font silently wins. Only change a filename or
name based on a firmware listing, never by guessing.

## Verification (gates the build)

One script, two passes. Any failure stops the build.

**Sources (before rebrand), per folder:**
- `usWeightClass`: 400 Regular/Italic, 500 Medium/MediumItalic
- Bold flag off on all four (Medium is not a bold style)
- 4 distinct file hashes
- Italic bit set on italics, clear on uprights
- Static: no `fvar` (variable fonts fail silently on Kobo; Google Fonts'
  default download is variable)
- TrueType `glyf` outlines, no CFF
- Vietnamese precomposed coverage, including `đ` and `₫`

**Outputs (after rebrand):**
- Exactly the filenames in the target table
- Weight matches the table; italic flag per style; bold flags on exactly
  the Bold slots
- Outlines match the intended source style (compares glyph data): catches
  a wrong source in a slot, e.g. Regular in a Bold slot or sans in serif
- Family/subfamily match the table
- Source font names appear nowhere in the name table
- Vietnamese coverage survived

## Build

One command, same on every OS: `python3 build.py` (Windows: `py build.py`).
Only prerequisite: Python 3.9+. No venv, no pip, no internet, no
OS-specific scripts.

- fonttools is bundled as `vendor/fonttools-4.60.2-py3-none-any.whl`
  (official pure-Python wheel, sha256 matches PyPI, MIT). 4.60.2 is the
  newest that supports Python 3.9, which is what macOS's command-line tools
  ship. `build.py` puts it on `sys.path` and imports from it directly.
- Pipeline: for `sources/sans/` and `sources/serif/`: pick the 4 styles →
  verify sources → rebrand to the 8 targets → verify outputs → write
  `build/KoboRoot.tgz` with Python's `tarfile`.
- The tgz: exactly the 8 files under `usr/local/Trolltech/QtEmbedded-4.6.2-arm/lib/fonts/`,
  USTAR, owner root, mode 0644, **no directory entries** (extracting over `/`
  must not touch existing directories). Read back after writing.
- Reproducible: fixed mtimes, no font timestamp recalculation. Same hash on
  Python 3.9–3.13.
- Output: clear ✅ with the tgz path, or ❌ with a plain-language reason.
- GitHub Actions (one Linux job) runs the same `build.py` on PRs and on
  push to `main`; on `main` it replaces the single GitHub Release (tag
  `latest`) with the new `KoboRoot.tgz`,
  with `docs/INSTALL.md` (short: download, copy into `.kobo`, eject,
  troubleshooting) as the notes. One install doc only. Most users just download it.

## Known limits

- Firmware updates restore stock fonts → re-copy the same tgz.
- If firmware renames UI families again (as with Avenir → Rakuten Sans),
  re-check the firmware as in `docs/FIRMWARE.md`, update `targets.py`, rebuild.
- Bold UI (resolved by using Medium): the home screen uses the Rakuten Sans
  Bold file (test: Regular outlines in Bold slots → home screen normal).
  Our full Bold measured as dark as stock Bold, and dropping Avenir/Georgia
  didn't change it, so the exact reason stock looks lighter is unknown;
  Medium was the user's pick after on-device tests.
- `KoboRoot.tgz` can only add or overwrite files. Avenir/Georgia installed by
  older builds stay on the device; they were tested and are not the cause of
  the bold UI.

## Rules

1. Don't claim something is verified without the command that showed it;
   otherwise mark it an assumption.
2. Never loosen a check to get a build through. Fix the input, or log it in
   `docs/TODO.md`.
3. Unclear decisions go in `docs/TODO.md`, not in guesses. Don't build past a
   Breaking item that blocks the step.
4. Commit sources, scripts, the vendored wheel and docs. Don't commit
   `build/`; releases carry the tgz. Keep only what the product needs.
5. Standard library + the vendored fonttools only. Never add a dependency
   that needs installing.
6. Focus on shipping. Only raise issues that would break the build or the
   result on the device; skip out-of-scope or hypothetical concerns.
7. Talk to the user before doing things: explain the next step briefly and
   wait for an OK before building, testing or changing anything. Keep
   replies short and plain.
