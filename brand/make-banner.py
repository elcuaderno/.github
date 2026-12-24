"""Makes the banner of the organisation, banner/light.png and banner/dark.png. `just brand` runs it."""

import base64
import io
import subprocess
import tempfile
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

root = Path(__file__).resolve().parent


def font(file, w=None):
    f = TTFont(file)
    if w:
        f = instantiateVariableFont(f, {"wght": w})
    f.flavor = None
    b = io.BytesIO()
    f.save(b)
    return f, hb.Font(hb.Face(b.getvalue()))


lit = font(root / "fonts/literata-600.woff2")
sans = font(root / "fonts/Vazirmatn.ttf", 470)


def line(s, x, y, size, c, F=sans):
    f, h = F
    b = hb.Buffer()
    b.add_str(s)
    b.guess_segment_properties()
    if s == "دفتر":
        b.language = "fa"
        b.direction = "rtl"
    hb.shape(h, b)
    g = f.getGlyphSet()
    pen = SVGPathPen(g)
    u = 0
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        assert i.codepoint
        g[f.getGlyphName(i.codepoint)].draw(
            TransformPen(pen, (1, 0, 0, 1, u + p.x_offset, p.y_offset))
        )
        u += p.x_advance
    k = size / f["head"].unitsPerEm
    return f'<path fill="{c}" transform="translate({x + 19} {y}) scale({k} {-k})" d="{pen.getCommands()}"/>'


im = (
    Image.open(root / "icon.png")
    .crop((114, 114, 1140, 1139))
    .resize((760, 760), Image.Resampling.LANCZOS)
)
a = io.BytesIO()
im.convert("RGB").save(a, "JPEG", quality=96, subsampling=0, optimize=True)
data = base64.b64encode(a.getvalue()).decode()
for j, t in enumerate(["light", "dark"]):
    bg, ink, mut, rule, orange = [
        ("#faf9f5", "#2a2a28", "#6a6a62", "#d8d5cc", "#a85200"),
        ("#2f2f2d", "#e2e2dd", "#c2c1ba", "#575750", "#e9b87d"),
    ][j]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1660" height="480" viewBox="0 0 1660 480">
<title>El Cuaderno</title><desc>The home of Daftar. دفتر · daftar · el cuaderno</desc>
<!-- Literata 600 and Vazirmatn 470, SIL OFL 1.1. Persian shaped with HarfBuzz, fa RTL. -->
<rect width="1660" height="480" rx="38" fill="{bg}"/>
<clipPath id="tile"><rect x="108" y="50" width="380" height="380" rx="108"/></clipPath>
<image x="108" y="50" width="380" height="380" clip-path="url(#tile)" xlink:href="data:image/jpeg;base64,{data}"/>
{line("El Cuaderno", 532, 184, 164, ink, lit)}
{line("The home of Daftar", 537, 277, 76, ink)}
<path d="M557 317H1537" stroke="{rule}" stroke-width="3"/>
{line("دفتر", 540, 395, 80, orange)}
{line("daftar", 718, 395, 68, orange)}
<circle cx="967" cy="374" r="6" fill="{mut}"/>
{line("el cuaderno", 989, 395, 68, mut)}
</svg>'''
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as file:
        file.write(svg)
        file.flush()
        subprocess.run(
            ["rsvg-convert", "-o", root / f"banner/{t}.png", file.name], check=True
        )
