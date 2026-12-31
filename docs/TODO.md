# TODO.md

Open questions and issues, by severity:

- **Breaking** — blocks a build step or can produce a wrong tgz.
- **Warning** — build works, but a result is unverified or may be wrong.
- **Improvement** — nice to have.

Resolve by writing the answer under the item and marking `[x]`.

## Breaking

_None._

## Warning

- [ ] **W1. Clara BW firmware version mapping is assumed.**
  Libra H2O confirmed by user: 4.38.23697 (kobo7). Clara BW assumed kobo12
  → 4.45.23697. Confirm: Settings → Device information → firmware version.
  > Libra H2O: 4.38.23697 ✔ / Clara BW: …

- [ ] **W2. Device test (manual).** After first install, record:
  - menus / library titles show Vietnamese correctly (no boxes)
  - UI text is not bold
  - device model + firmware version
  > Clara BW: Vietnamese OK. Full Bold looked too heavy on the home screen;
  > Medium in the Bold slots looked OK. Pending: confirm the final build.
- [ ] **W3. Why stock bold looks lighter is unknown.** Our full Bold
  measured as dark as stock Bold, and removing Avenir/Georgia didn't help.
  Medium is the chosen fix. Untested idea: stock fonts are QTD-wrapped and
  ours are plain TTF; a QTD-wrapped build was made but never tried.

## Improvement

- [ ] **I1. Match stock metrics.** Stock Rakuten fonts set USE_TYPO_METRICS
  (fsSelection 0x80). If the new font's line height clips or shifts the UI,
  copy vertical metrics from stock. Only if the device test shows problems.
- [ ] **I2. Test EPUB** — tiny EPUB with a Vietnamese title, author and TOC,
  to check the UI quickly on device.
- [ ] **I3. Render preview** — PNG of a Vietnamese sample line per output.
- [ ] **I4. Firmware check script** — turn the `FIRMWARE.md` commands into
  `scripts/inspect_firmware.py`, to re-run after future firmware updates.
- [ ] **I6. Dictionary** — separate install, out of scope.
- [ ] **I7. `kobo-drive.zip` release extra** — reading fonts in `fonts/` and
  sleep images in `.kobo/screensaver/`, laid out like the Kobo USB drive.
  No tgz needed; nickel reads both paths (`strings libnickel.so.1.0.0 |
  grep -E '/mnt/onboard/fonts|\.kobo/screensaver'`, Libra H2O + Clara BW).
  After the UI font build ships.
- [ ] **I8. Custom bookmark (dog-ear) icon** — separate project, later.
  The icon is not a file on the device: it's a Qt resource compiled into
  libnickel (`strings libnickel.so.1.0.0 | grep dogear` →
  `:/images/dogear/dogear.png`, `:/images/book/AnnotationsList_icon_dogear.png`,
  both firmwares). Changing it means patching libnickel per firmware version
  (kobopatch-style), which this project's rules exclude.

## Resolved

- [x] Source font → Noto Sans Regular/Italic/Medium/MediumItalic + OFL.txt
  in `sources/`, from the Google Fonts manifest.
- [x] Bold slots → Noto Medium (labeled Bold). Chosen after device tests:
  Regular looked normal but removes all bold, SemiBold too heavy, Medium OK.
- [x] One source or separate serif? → One source (Noto Sans). Noto Serif
  for Rakuten Serif was tried and rejected: looked ugly on device.
- [x] Target devices? → Libra H2O (4.38.23697) + Clara BW 2024.
- [x] Ship Avenir/Georgia? → No (changed). Only Rakuten Sans/Serif matter;
  the build ships just those 8 files.
- [x] Source name vs. license text → fine. Source is a Google Fonts (OFL)
  font; drop its name from the name table, ship the license file, name the
  real font in README.
- [x] Build approach → one `build.py`, Python 3 only, fonttools bundled as a
  wheel in `vendor/` (no venv, pip, internet or OS scripts).
- [x] Distribution → GitHub Actions builds and publishes a Release.
- [x] Plain TTF or wrapped like stock? → Plain TTF. Assumption based on the
  user's earlier build and the reference payload, both plain TTF, which
  changed the UI on device.
- [x] Filenames and family names vs. stock firmware → verified, see
  `FIRMWARE.md`. `RakutenSansUIApp-BoldItali.ttf` was a typo; the real file
  is `RakutenSansUIApp-BoldItalic.ttf`. Avenir regular/italic are Medium/500.
