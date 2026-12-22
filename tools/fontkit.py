"""Shape local fonts into SVG paths so profile artwork has no font dependency."""

from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


FONT_DIR = Path(__file__).resolve().parent / "fonts"
_cache = {}


def _load(filename):
    if filename not in _cache:
        path = FONT_DIR / filename
        with path.open("rb") as handle:
            hb_font = hb.Font(hb.Face(handle.read()))
        tt = TTFont(path)
        _cache[filename] = (hb_font, tt, tt.getGlyphSet(), tt.getGlyphOrder())
    return _cache[filename]


def outline(filename, text, size, tracking=0.0):
    """Return (path_data, width, glyph_spans), with the baseline at y=0."""
    path_data, width, spans, _ = outline_with_bounds(filename, text, size, tracking)
    return path_data, width, spans


def outline_with_bounds(filename, text, size, tracking=0.0):
    """Return (path_data, width, glyph_spans, bounds), with the baseline at y=0."""
    hb_font, tt, glyph_set, order = _load(filename)
    missing = [char for char in text if char != " " and ord(char) not in tt.getBestCmap()]
    if missing:
        raise ValueError(f"{filename} has no glyph for {missing}")

    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(hb_font, buffer)

    scale = size / tt["head"].unitsPerEm
    pen = SVGPathPen(glyph_set, ntos=lambda value: f"{value:.2f}".rstrip("0").rstrip("."))
    bpen = BoundsPen(glyph_set)
    x = 0.0
    spans = []
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        dx = x + position.x_offset * scale
        transform = (scale, 0, 0, -scale, dx, -position.y_offset * scale)
        glyph = glyph_set[order[info.codepoint]]
        glyph.draw(TransformPen(pen, transform))
        glyph.draw(TransformPen(bpen, transform))
        spans.append((x, position.x_advance * scale))
        x += position.x_advance * scale + tracking * size
    return pen.getCommands(), x - tracking * size, spans, bpen.bounds
