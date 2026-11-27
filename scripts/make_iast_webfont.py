# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.68.0", "brotli"]
# ///
"""Generate the Panini IAST subset from Monaspace Xenon Var 1.400.

Pass the upright Xenon variable WOFF2 or TTF from the Monaspace v1.400 release.
Requires hb-shape (HarfBuzz). Run `uv run scripts/make_iast_webfont.py SOURCE`.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess  # ruff: ignore[suspicious-subprocess-import] -- runs hb-shape on the input font
import unicodedata
from pathlib import Path
from tempfile import TemporaryDirectory

from fontTools.misc.roundTools import otRound
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.TupleVariation import TupleVariation
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.varLib.models import VariationModel, normalizeValue

FONT_DIR = Path(__file__).resolve().parents[1] / "src" / "panini" / "site" / "fonts"
VOWELS = "aāiīuūṛṝḷḹeo"
IAST = "āīūṛṝḷḹṅñṭḍṇśṣṃṁḥ"


def add_composites(font: TTFont, characters: str, shaper: str) -> None:
    """Capture the base and mark positions at the named weights as TrueType composites."""
    axis = next(axis for axis in font["fvar"].axes if axis.axisTag == "wght")
    bounds = (axis.minValue, axis.defaultValue, axis.maxValue)
    weights = sorted(
        {i.coordinates["wght"] for i in font["fvar"].instances} | set(bounds)
    )
    locations = [{"wght": normalizeValue(weight, bounds)} for weight in weights]
    model = VariationModel(locations)

    shapes = []
    with TemporaryDirectory() as directory:
        source = Path(directory) / "source.ttf"
        font.flavor = None
        font.save(source)
        for weight in weights:
            result = subprocess.run(  # ruff: ignore[subprocess-without-shell-equals-true]
                [
                    shaper,
                    str(source),
                    "--text-file=-",
                    "--features=-calt",
                    f"--variations=wght={weight}",
                    "--output-format=json",
                ],
                input="\n".join(characters) + "\n",
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=True,
            )
            shapes.append([json.loads(line) for line in result.stdout.splitlines()])

    glyphs = font.getGlyphSet()
    default = weights.index(axis.defaultValue)
    for char, instances in zip(characters, zip(*shapes, strict=True), strict=True):
        components = [part["g"] for part in instances[default]]
        advance = sum(part["ax"] for part in instances[default])
        positions = []
        for shape in instances:
            x = 0
            offsets = []
            for part in shape:
                offsets.append((x + part["dx"], part["dy"]))
                x += part["ax"]
            if [part["g"] for part in shape] != components or x != advance:
                msg = f"Incompatible composite at variable weights for {char!r}"
                raise ValueError(msg)
            positions.append(GlyphCoordinates(offsets))

        pen = TTGlyphPen(glyphs)
        for component, (x, y) in zip(components, positions[default], strict=True):
            pen.addComponent(component, (1, 0, 0, 1, x, y))
        name = f"uni{ord(char):04X}"
        glyph = pen.glyph()
        glyph.recalcBounds(font["glyf"])
        font["glyf"][name] = glyph
        font["hmtx"][name] = (advance, glyph.xMin)

        deltas = model.getDeltas(positions)
        font["gvar"].variations[name] = [
            # The last four points are the glyph's metric phantom points.
            TupleVariation(
                support, [(otRound(x), otRound(y)) for x, y in delta] + [(0, 0)] * 4
            )
            for support, delta in zip(model.supports[1:], deltas[1:], strict=True)
            if any(x or y for x, y in delta)
        ]
        for table in font["cmap"].tables:
            if table.isUnicode() and table.format in (4, 12):
                table.cmap[ord(char)] = name
    font.setGlyphOrder(font["glyf"].glyphOrder)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    shaper = shutil.which("hb-shape")
    if shaper is None:
        parser.error("hb-shape (HarfBuzz) is required")

    with TTFont(args.source, recalcTimestamp=False) as font:
        nasals = "".join(
            unicodedata.normalize("NFC", vowel + "\u0303")
            for vowel in VOWELS + VOWELS.upper()
        )
        letters = IAST + IAST.upper() + nasals
        cmap = font.getBestCmap()
        missing = "".join(sorted({char for char in letters if ord(char) not in cmap}))
        if missing:
            add_composites(font, missing, shaper)

        options = Options()
        options.layout_features = ["*"]
        options.name_IDs = ["*"]
        subsetter = Subsetter(options=options)
        subsetter.populate(
            unicodes=[*range(0x20, 0x7F), 0xA0, *range(0x300, 0x370)], text=letters
        )
        subsetter.subset(font)
        # The site's IAST face is upright and uses the default width at every weight.
        instantiateVariableFont(font, {"wdth": 100, "slnt": 0}, inplace=True)

        for record in font["name"].names:
            # Preserve the upstream attribution and give this derivative its own name.
            if record.nameID not in (0, 7, 13, 14):
                record.string = (
                    record.toUnicode()
                    .replace("MonaspaceXenonVar", "PaniniIAST")
                    .replace("Monaspace Xenon Var", "Panini IAST")
                )
        license_text = (FONT_DIR / "OFL-Monaspace.txt").read_text(encoding="utf-8")
        font["name"].setName(license_text, 13, 3, 1, 0x409)
        font.flavor = "woff2"
        font.save(FONT_DIR / "PaniniIAST.woff2")


if __name__ == "__main__":
    main()
