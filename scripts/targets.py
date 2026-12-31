"""The 8 stock UI font files we replace. Verified against firmware: docs/FIRMWARE.md."""

FONT_DIR = "usr/local/Trolltech/QtEmbedded-4.6.2-arm/lib/fonts"

# Source style -> (usWeightClass, italic) that the source file must have.
# Kobo's Bold slots get Medium: the full Bold looked too heavy on device.
STYLES = {
    "Regular": (400, False),
    "Italic": (400, True),
    "Medium": (500, False),
    "MediumItalic": (500, True),
}

# (filename, family, subfamily, weight, source style)
TARGETS = [
    ("RakutenSansUIApp-Regular.ttf", "Rakuten Sans", "Regular", 400, "Regular"),
    ("RakutenSansUIApp-Bold.ttf", "Rakuten Sans", "Bold", 700, "Medium"),
    ("RakutenSansUIApp-Italic.ttf", "Rakuten Sans", "Italic", 400, "Italic"),
    ("RakutenSansUIApp-BoldItalic.ttf", "Rakuten Sans", "Bold Italic", 700, "MediumItalic"),
    ("RakutenSerifApp-Regular.ttf", "Rakuten Serif", "Regular", 400, "Regular"),
    ("RakutenSerifApp-Bold.ttf", "Rakuten Serif", "Bold", 700, "Medium"),
    ("RakutenSerifApp-Italic.ttf", "Rakuten Serif", "Italic", 400, "Italic"),
    ("RakutenSerifApp-BoldItalic.ttf", "Rakuten Serif", "Bold Italic", 700, "MediumItalic"),
]
