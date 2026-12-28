# /// script
# dependencies = ["fonttools"]
# ///

from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

TOOLS = Path(__file__).parent
ASSETS = TOOLS.parent / "assets"


def save_as_svg(text, font, file):
    font_file = TTFont(TOOLS / font)
    glyphs = font_file.getGlyphSet()
    glyph_names = font_file.getBestCmap()
    path = SVGPathPen(glyphs)
    size = BoundsPen(glyphs)
    x = 0
    for character in text:
        letter = glyphs[glyph_names[ord(character)]]
        upside_down = (1, 0, 0, -1, x, 0)
        letter.draw(TransformPen(path, upside_down))
        letter.draw(TransformPen(size, upside_down))
        x += letter.width
    left, top, right, bottom = size.bounds
    (ASSETS / file).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} {top} {right - left} {bottom - top}" fill="#fff0f8">\n'
        f'  <path d="{path.getCommands()}" />\n'
        "</svg>\n"
    )


save_as_svg("KENEDY", font="font__major_mono_display.ttf", file="logo__kenedy.svg")
save_as_svg("a developer", font="font__bruno_ace.ttf", file="logo__a_developer.svg")
