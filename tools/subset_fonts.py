"""Subset Ranade to the glyphs this site can actually show, so the display
face lands sooner on a phone connection.

    python tools/subset_fonts.py

Reads the full faces from source-fonts/ and writes the subsets the page
loads into public/fonts/. Kept: ASCII, Latin-1 Supplement (accented names)
and General Punctuation (the middots, dashes and curly quotes the copy
uses). Dropped: Latin Extended, Greek, maths and the ligature block, none of
which appear on the page. Anything outside the subset — a delegate typing a
name into the placard maker, say — falls back to Geist, which is fine.

Needs fontTools with brotli (pip install "fonttools[woff]").
"""

from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source-fonts"
OUT = ROOT / "public/fonts"

KEEP = [(0x20, 0x7E), (0xA0, 0xFF), (0x2000, 0x206F), (0x20B9, 0x20B9)]  # + rupee sign


def main():
    wanted = {c for lo, hi in KEEP for c in range(lo, hi + 1)}
    for src in sorted(SRC.glob("*.woff2")):
        font = TTFont(src)
        have = set(font.getBestCmap())
        options = Options()
        options.flavor = "woff2"
        options.layout_features = ["*"]  # keep kerning and the default ligatures
        options.name_IDs = ["*"]
        options.drop_tables += ["DSIG"]
        subsetter = Subsetter(options=options)
        subsetter.populate(unicodes=wanted & have)
        subsetter.subset(font)
        dest = OUT / src.name
        font.flavorData = None
        font.save(dest)
        before, after = src.stat().st_size, dest.stat().st_size
        print(f"{src.name}: {before / 1024:.1f} kB -> {after / 1024:.1f} kB ({len(wanted & have)} glyphs)")


if __name__ == "__main__":
    main()
