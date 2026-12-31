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


def save_as_svg(text, font_filename, svg_filename):
    font = TTFont(TOOLS / font_filename)
    glyphs = font.getGlyphSet()
    glyph_names = font.getBestCmap()
    path_pen = SVGPathPen(glyphs)
    bounds_pen = BoundsPen(glyphs)
    x = 0
    for character in text:
        glyph = glyphs[glyph_names[ord(character)]]
        flip_and_move = (1, 0, 0, -1, x, 0)
        glyph.draw(TransformPen(path_pen, flip_and_move))
        glyph.draw(TransformPen(bounds_pen, flip_and_move))
        x += glyph.width
    left, top, right, bottom = bounds_pen.bounds
    (ASSETS / svg_filename).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} {top} {right - left} {bottom - top}" fill="#fff0f8">\n'
        f'  <path d="{path_pen.getCommands()}" />\n'
        "</svg>\n"
    )


save_as_svg("KENEDY", font_filename="font__major_mono_display.ttf", svg_filename="logo__kenedy.svg")
save_as_svg("a developer", font_filename="font__bruno_ace.ttf", svg_filename="logo__a_developer.svg")
