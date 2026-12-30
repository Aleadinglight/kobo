# Vietnamese system UI font for Kobo

Replaces the Kobo's **system UI fonts** with fonts that cover every
Vietnamese letter:

| Kobo font | Replaced with |
|---|---|
| Rakuten Sans | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) ([license](sources/sans/OFL.txt)) |
| Rakuten Serif | [Noto Serif](https://fonts.google.com/noto/specimen/Noto+Serif) ([license](sources/serif/OFL.txt)) |

The system UI fonts are the ones the Kobo uses for its own screens: library,
book titles and authors, menus, settings, table of contents, reading
progress.

It does **not** change the **book font** (the text inside a book). That's a
separate reading font you choose yourself; see [Custom book fonts](#custom-book-fonts).

Tested on **Kobo Libra H2O** (firmware 4.38.23697) and **Kobo Clara BW**
(firmware 4.45).

## Installation

1. Download `KoboRoot.tgz` from the latest
   [Release](https://github.com/Aleadinglight/kobo/releases/latest).
2. Copy it into the hidden `.kobo` folder on the Kobo drive
   (`KOBOeReader/.kobo/KoboRoot.tgz`).
3. Eject. The Kobo updates and restarts.

Step-by-step with Mac/Windows tips and troubleshooting:
**[docs/INSTALL.md](docs/INSTALL.md)**.

## Custom book fonts

This project doesn't change the book font. To add your own book font:

1. Download a Vietnamese-capable font, e.g.
   [Literata](https://fonts.google.com/specimen/Literata) or
   [Noto Serif](https://fonts.google.com/noto/specimen/Noto+Serif) from
   Google Fonts. Use the static `.ttf` files.
2. Copy them into the `fonts` folder at the top of the Kobo drive (next to
   `.kobo`; create it if it's missing).
3. Eject.

## Use your own font

1. Clone this repository.
2. Replace the files in `sources/sans/` (for Rakuten Sans) and/or
   `sources/serif/` (for Rakuten Serif) with your font's four static `.ttf`
   files: **Regular, Italic, Medium, Medium Italic**, plus its license. A
   Google Fonts zip ("Download family") dropped in the folder also works.
3. Build (needs only Python 3.9+):

   ```sh
   python3 build.py        # Windows: py build.py
   ```

4. Copy `build/KoboRoot.tgz` to the Kobo as in [Installation](#installation).

If your font isn't suitable, the build stops and says why.

## FAQ

**What does the build do?**

1. Picks Regular, Italic, Medium and Medium Italic from `sources/sans/` and
   `sources/serif/`, and checks them (correct weights and styles, full
   Vietnamese coverage).
2. Makes 8 fonts, one per Kobo system UI font file, and in each one:
   - renames the font's **internal name** to the Kobo's (e.g. *Noto Sans
     Medium* → *Rakuten Sans Bold*). The Kobo finds fonts by this name.
   - saves it under the Kobo's **exact filename** (e.g.
     `RakutenSansUIApp-Bold.ttf`), so it overwrites the original.
3. Checks the 8 results again, including that each one has the right
   source letters.
4. Packs them into `KoboRoot.tgz`, set to unpack into the Kobo's system font
   folder.

**Why Medium instead of Bold?**

The Kobo uses its Bold font in some places, such as the home screen. With
Noto's full Bold that text looked too heavy on the device, so the Bold slots
use Noto's Medium weight instead.

**Which built-in book fonts already support Vietnamese?**

See [docs/FIRMWARE.md](docs/FIRMWARE.md#built-in-reading-fonts-vietnamese-coverage).
On Clara BW: Bitter, Noto Sans, Texturina, Vollkorn. On Libra H2O: none, so
add your own.

**Where are the technical details and project status?**

[docs/FIRMWARE.md](docs/FIRMWARE.md) (what the Kobo firmware contains),
[docs/PLAN.md](docs/PLAN.md) and [docs/TODO.md](docs/TODO.md).
