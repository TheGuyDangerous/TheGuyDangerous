import base64
import json
import subprocess
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ASSETS = Path(__file__).parent / "assets"
LIME, LAVENDER, MINT, YELLOW, CORAL = "#c5f09c", "#c9d3f5", "#a4f7e3", "#ffdc40", "#ff9b6a"
NIGHT, PANEL, MUTED = "#151c1e", "#222c2e", "#93a3a2"
STAR = "M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25z"
FONT = "text{font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Helvetica,Arial,sans-serif}"
CALM = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"

font = TTFont(ASSETS / "BebasNeue-Regular.ttf")
glyphs, cmap, unit = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def caps_width(text, size, gap=0.6):
    return sum(glyphs[cmap[ord(c)]].width * size / unit + gap for c in text) - gap


def caps(text, x, y, size, fill, anchor="start", gap=0.6):
    k = size / unit
    x -= caps_width(text, size, gap) * {"start": 0, "middle": 0.5, "end": 1}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in text:
        glyph = glyphs[cmap[ord(c)]]
        glyph.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += glyph.width * k + gap
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def text(value, x, y, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(value)}</text>'


def pill(label, x, y, fill, ink, icon="", size=16):
    space = 20 if icon else 0
    width = caps_width(label, size) + 24 + space
    mark = f'<svg x="{x + 11}" y="{y + 6}" width="14" height="14" viewBox="0 0 16 16"><path fill="{YELLOW}" d="{icon}"/></svg>' if icon else ""
    return f'<rect x="{x}" y="{y}" width="{width:.1f}" height="26" rx="13" fill="{fill}"/>{mark}{caps(label, x + 12 + space, y + 13 + size * 0.35, size, ink)}', x + width + 8


def image(name, x, y, width, height, extra=""):
    data = base64.b64encode((ASSETS / name).read_bytes()).decode()
    kind = "jpeg" if name.endswith("jpg") else "png"
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" {extra} href="data:image/{kind};base64,{data}"/>'


def short(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def svg(width, height, label, body, fill=NIGHT, style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">
<style>{FONT}{style}{CALM}</style>
<clipPath id="c"><rect width="{width}" height="{height}" rx="18"/></clipPath>
<g clip-path="url(#c)"><rect width="{width}" height="{height}" fill="{fill}"/>{body}</g>
</svg>
'''


def rest(path):
    return json.loads(subprocess.check_output(["gh", "api", path]))


def graphql(query, **values):
    args = [part for key, value in values.items() for part in ("-f", f"{key}={value}")]
    return json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}", *args]))["data"]
