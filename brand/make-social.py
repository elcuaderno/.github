"""Makes the social preview of each repository, social/<name>.png, and Google Play's feature graphic, social/play-feature.png. `just brand` runs it."""

import base64
import io
import subprocess
import tempfile
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image

root = Path(__file__).resolve().parent
projects = [
    (
        "daftar-linux",
        "Daftar for Linux",
        "Your Markdown vault in Git, in Rust with GTK 4",
        "a85200",
    ),
    (
        "daftar-mac",
        "Daftar for macOS",
        "Your Markdown vault in Git, in Swift with SwiftUI",
        "386898",
    ),
    (
        "daftar-android",
        "Daftar for Android",
        "Your Markdown vault in Git, offline on your phone",
        "32745f",
    ),
    (
        "homebrew-tap",
        "Homebrew tap",
        "Daftar and daftar-cli, one command away",
        "896015",
    ),
    (
        "website",
        "Daftar",
        "Your Markdown vault in Git, native on Linux, macOS and Android",
        "6555ac",
    ),
    ("bocetos", "Bocetos", "Design proposals for Daftar", "a04460"),
    ("org", "El Cuaderno", "The home of Daftar", "534840"),
]
font = TTFont(root / "fonts/literata-600.woff2")
font.flavor = None
data = io.BytesIO()
font.save(data)
face = hb.Font(hb.Face(data.getvalue()))
glyphs = font.getGlyphSet()


def lettering(line, y, size, color, width=775, left=80):
    buf = hb.Buffer()
    buf.add_str(line)
    buf.guess_segment_properties()
    hb.shape(face, buf)
    scale = min(
        size / face.face.upem, width / sum(p.x_advance for p in buf.glyph_positions)
    )
    x = 0
    paths = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        assert info.codepoint, line
        pen = SVGPathPen(glyphs)
        glyphs[font.getGlyphName(info.codepoint)].draw(pen)
        if pen.getCommands():
            paths.append(
                f'<path transform="translate({x + pos.x_offset} {pos.y_offset})" d="{pen.getCommands()}"/>'
            )
        x += pos.x_advance
    return (
        f'<g fill="#{color}" transform="translate({left} {y}) scale({scale} {-scale})">'
        + "".join(paths)
        + "</g>"
    )


tile = (
    Image.open(root / "icon.png")
    .resize((720, 720), Image.Resampling.LANCZOS)
)
data = io.BytesIO()
tile.save(data, "PNG")
encoded = base64.b64encode(data.getvalue()).decode()


def draw(svg, name, size):
    png = root / f"social/{name}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as file:
        file.write(svg)
        file.flush()
        subprocess.run(["rsvg-convert", "-o", png, file.name], check=True)
    with Image.open(png) as card:
        assert card.size == size


for name, title, description, accent in projects:
    url = "github.com/elcuaderno"
    if name == "website":
        url = "elcuaderno.github.io"
    elif name != "org":
        url += "/" + name
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="640" viewBox="0 0 1280 640">
<title>{title}</title><desc>{description} · {url}</desc>
<rect width="1280" height="640" fill="#faf9f5"/>
<path fill="#{accent}" d="M80 0h104v145l-52-23-52 23Z"/>
{lettering(title, 298, 116, accent)}
{lettering(description, 401, 39, "2a2a28", 1120)}
<path stroke="#d8d5cc" stroke-width="2" d="M80 463H1200"/>
{lettering(url, 540, 31, "6a6a62")}
<clipPath id="tile"><rect x="916" y="66" width="284" height="284" rx="68"/></clipPath>
<image clip-path="url(#tile)" x="916" y="66" width="284" height="284" xlink:href="data:image/png;base64,{encoded}"/>
</svg>"""
    draw(svg, name, (1280, 640))

# Google Play may cut the edges, so everything stays 64 pixels inside them.
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1024" height="500" viewBox="0 0 1024 500">
<rect width="1024" height="500" fill="#faf9f5"/>
<path fill="#32745f" d="M64 0h84v117l-42-19-42 19Z"/>
{lettering("Daftar", 268, 128, "32745f", 500, 64)}
{lettering("Your Markdown vault in Git,", 346, 38, "2a2a28", 500, 64)}
{lettering("offline on your phone", 398, 38, "2a2a28", 500, 64)}
<clipPath id="tile"><rect x="616" y="78" width="344" height="344" rx="82"/></clipPath>
<image clip-path="url(#tile)" x="616" y="78" width="344" height="344" xlink:href="data:image/png;base64,{encoded}"/>
</svg>"""
draw(svg, "play-feature", (1024, 500))
