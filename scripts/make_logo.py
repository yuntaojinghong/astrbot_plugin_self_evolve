"""生成「自进化」的图标。

用法::

    python scripts/make_logo.py

产出（写入仓库）：

- ``logo.svg``            矢量源文件
- ``logo.png``            512×512，插件市场与面板品牌位用
- ``docs/logo.png``       256×256，说明站用
- ``docs/favicon.png``    128×128，GitHub Pages 站点图标

设计：三根逐级升高的圆角竖条，每根自带「上亮下沉」的冷蓝渐变，底部对齐、
带冷光；背后一条细细的上升曲线在最高一根顶端收成箭头。像学习曲线，
也像信号格——每一次反馈让下一格更高、更亮。配色与面板一致：冷蓝 #4C8DF6。
"""

from __future__ import annotations

import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DOCS = os.path.join(REPO, "docs")

GRID = 256
TILE_RADIUS = 57

ACCENT = (76, 141, 246)         # #4C8DF6
LIGHT = (176, 214, 255)         # 竖条顶部亮色
ARROW = (217, 233, 255)         # 上升曲线

# (x, 高度, 不透明度)
BARS = (
    (52.0, 58.0, 0.55),
    (111.0, 100.0, 0.80),
    (170.0, 150.0, 1.00),
)
BAR_W = 34.0
BAR_BOTTOM = 196.0
BAR_RADIUS = 17.0

# 上升曲线：起点、控制点、终点；终点处收一个箭头
CURVE_START = (46.0, 178.0)
CURVE_CTRL = (128.0, 146.0)
CURVE_END = (212.0, 46.0)
ARROW_LEN = 20.0
ARROW_SPREAD = 34.0


def _curve_arrow_svg() -> str:
    ex, ey = CURVE_END
    # 曲线在终点的切线方向（贝塞尔导数）
    tx, ty = ex - CURVE_CTRL[0], ey - CURVE_CTRL[1]
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    # 两条箭头翼：把反方向向量旋转 ±spread°
    wings = []
    for sign in (1, -1):
        ang = math.atan2(-ty, -tx) + sign * math.radians(ARROW_SPREAD)
        wings.append((ex + ARROW_LEN * math.cos(ang), ey + ARROW_LEN * math.sin(ang)))
    return (
        f'M{CURVE_START[0]:.1f} {CURVE_START[1]:.1f} '
        f'Q{CURVE_CTRL[0]:.1f} {CURVE_CTRL[1]:.1f} {ex:.1f} {ey:.1f} '
        f'M{wings[0][0]:.1f} {wings[0][1]:.1f} L{ex:.1f} {ey:.1f} L{wings[1][0]:.1f} {wings[1][1]:.1f}'
    )


def _svg_bars() -> str:
    out = []
    for i, (x, h, op) in enumerate(BARS):
        out.append(
            f'  <rect x="{x:.0f}" y="{BAR_BOTTOM - h:.0f}" width="{BAR_W:.0f}" height="{h:.0f}" '
            f'rx="{BAR_RADIUS:.0f}" fill="url(#e-bar)" fill-opacity="{op:.2f}"/>'
        )
    return "\n".join(out)


def _svg_arrow() -> str:
    ex, ey = CURVE_END
    tx, ty = ex - CURVE_CTRL[0], ey - CURVE_CTRL[1]
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    wings = []
    for sign in (1, -1):
        ang = math.atan2(-ty, -tx) + sign * math.radians(ARROW_SPREAD)
        wings.append((ex + ARROW_LEN * math.cos(ang), ey + ARROW_LEN * math.sin(ang)))
    return (
        f'  <path d="M{CURVE_START[0]:.1f} {CURVE_START[1]:.1f} '
        f'Q{CURVE_CTRL[0]:.1f} {CURVE_CTRL[1]:.1f} {ex:.1f} {ey:.1f}" '
        f'fill="none" stroke="{_hex(ARROW)}" stroke-opacity=".85" stroke-width="5" stroke-linecap="round" filter="url(#e-glow)"/>\n'
        f'  <path d="M{CURVE_START[0]:.1f} {CURVE_START[1]:.1f} '
        f'Q{CURVE_CTRL[0]:.1f} {CURVE_CTRL[1]:.1f} {ex:.1f} {ey:.1f} '
        f'M{wings[0][0]:.1f} {wings[0][1]:.1f} L{ex:.1f} {ey:.1f} L{wings[1][0]:.1f} {wings[1][1]:.1f}" '
        f'fill="none" stroke="{_hex(ARROW)}" stroke-opacity=".9" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def _hex(c: tuple[int, int, int]) -> str:
    return "#%02X%02X%02X" % c


SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-label="自进化">
  <defs>
    <linearGradient id="e-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0D1A31"/>
      <stop offset=".55" stop-color="#0B1220"/>
      <stop offset="1" stop-color="#080B12"/>
    </linearGradient>
    <radialGradient id="e-halo" cx=".72" cy=".22" r=".72">
      <stop offset="0" stop-color="#4C8DF6" stop-opacity=".46"/>
      <stop offset=".6" stop-color="#4C8DF6" stop-opacity=".10"/>
      <stop offset="1" stop-color="#4C8DF6" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="e-bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#BBD9FF"/>
      <stop offset=".45" stop-color="#6FA8FA"/>
      <stop offset="1" stop-color="#3D7FF0"/>
    </linearGradient>
    <filter id="e-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>
    <filter id="e-glow-s" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="3"/>
    </filter>
  </defs>
  <rect x="1" y="1" width="254" height="254" rx="{TILE_RADIUS - 1}" fill="url(#e-bg)"/>
  <rect x="1" y="1" width="254" height="254" rx="{TILE_RADIUS - 1}" fill="url(#e-halo)"/>
  <g filter="url(#e-glow)" fill="#4C8DF6" opacity=".55">
    <rect x="52" y="138" width="34" height="58" rx="17"/>
    <rect x="111" y="96" width="34" height="100" rx="17"/>
    <rect x="170" y="46" width="34" height="150" rx="17"/>
  </g>
{_svg_bars()}
{_svg_arrow()}
  <rect x="175" y="52" width="7" height="18" rx="3.5" fill="#FFFFFF" opacity=".55" filter="url(#e-glow-s)"/>
  <rect x="1" y="1" width="254" height="254" rx="{TILE_RADIUS - 1}" fill="none" stroke="#FFFFFF" stroke-opacity=".11" stroke-width="2"/>
</svg>
"""


# --------------------------------------------------------------------------
# 位图渲染
# --------------------------------------------------------------------------

def _lin_gradient(size: int, angle_deg: float, stops: list[tuple[float, tuple[int, int, int]]]) -> Image.Image:
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    a = math.radians(angle_deg)
    dx, dy = math.sin(a), -math.cos(a)
    t = (xx - size / 2) * dx + (yy - size / 2) * dy
    t = (t - t.min()) / max(float(t.max() - t.min()), 1e-6)
    out = np.zeros((size, size, 4), np.float32)
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        f = np.clip((t - p0) / max(p1 - p0, 1e-6), 0, 1)[..., None]
        seg = ((t >= p0) & (t <= p1))[..., None]
        col = np.array(c0, np.float32) * (1 - f) + np.array(c1, np.float32) * f
        out[..., :3] = np.where(seg, col, out[..., :3])
    out[..., 3] = 255
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def _radial(size: int, fx: float, fy: float, fr: float, color: tuple[int, int, int], alpha: float) -> Image.Image:
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    d = np.sqrt((xx - fx * size) ** 2 + (yy - fy * size) ** 2) / (fr * size)
    a = np.clip(1 - d, 0, 1) ** 2 * alpha
    out = np.zeros((size, size, 4), np.float32)
    out[..., 0], out[..., 1], out[..., 2] = color
    out[..., 3] = a * 255
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def _tint(mask: Image.Image, color: tuple[int, int, int], strength: float = 1.0) -> Image.Image:
    a = mask.point(lambda v: min(255, int(v * strength)))
    layer = Image.new("RGBA", mask.size, color + (0,))
    layer.putalpha(a)
    return layer


def _bar_rect(x: float, h: float, k: float) -> list[float]:
    return [x * k, (BAR_BOTTOM - h) * k, (x + BAR_W) * k, BAR_BOTTOM * k]


def render(size: int) -> Image.Image:
    ss = 4
    s = size * ss
    k = s / GRID

    tile = _lin_gradient(s, 135, [(0.0, (13, 26, 49)), (0.55, (11, 18, 32)), (1.0, (8, 11, 18))])
    tile = Image.alpha_composite(tile, _radial(s, 0.72, 0.22, 0.72, ACCENT, 0.46))
    tile = Image.alpha_composite(tile, _radial(s, 0.10, 0.95, 0.55, ACCENT, 0.16))
    tile_mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(tile_mask).rounded_rectangle([0, 0, s - 1, s - 1], radius=TILE_RADIUS * k, fill=255)
    tile.putalpha(tile_mask)

    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img = Image.alpha_composite(img, tile)

    # 竖条冷光（放在条后面）
    bar_mask_all = Image.new("L", (s, s), 0)
    bmd = ImageDraw.Draw(bar_mask_all)
    for x, h, _op in BARS:
        bmd.rounded_rectangle(_bar_rect(x, h, k), radius=BAR_RADIUS * k, fill=255)
    glow = bar_mask_all.filter(ImageFilter.GaussianBlur(14 * k))
    img = Image.alpha_composite(img, _tint(glow, ACCENT, 0.55))

    # 三根竖条：上亮下沉的竖向渐变
    grad = _lin_gradient(s, 0, [(0.0, (187, 217, 255)), (0.45, (111, 168, 250)), (1.0, (61, 127, 240))])
    for x, h, op in BARS:
        m = Image.new("L", (s, s), 0)
        ImageDraw.Draw(m).rounded_rectangle(_bar_rect(x, h, k), radius=BAR_RADIUS * k, fill=255)
        bar = Image.composite(grad, Image.new("RGBA", (s, s), (0, 0, 0, 0)), m)
        if op < 1.0:
            a = bar.split()[3].point(lambda v, o=op: int(v * o))
            bar.putalpha(a)
        img = Image.alpha_composite(img, bar)

    # 上升曲线 + 箭头
    arrow_layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arrow_layer)
    pts = []
    for i in range(25):
        t = i / 24
        u = 1 - t
        x = u * u * CURVE_START[0] + 2 * u * t * CURVE_CTRL[0] + t * t * CURVE_END[0]
        y = u * u * CURVE_START[1] + 2 * u * t * CURVE_CTRL[1] + t * t * CURVE_END[1]
        pts.append((x * k, y * k))
    w = max(2, round(6 * k))
    ad.line(pts, fill=ARROW + (230,), width=w, joint="curve")
    for p in (pts[0], pts[-1]):
        ad.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=ARROW + (230,))
    ex, ey = CURVE_END
    tx, ty = ex - CURVE_CTRL[0], ey - CURVE_CTRL[1]
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    for sign in (1, -1):
        ang = math.atan2(-ty, -tx) + sign * math.radians(ARROW_SPREAD)
        wx, wy = (ex + ARROW_LEN * math.cos(ang)) * k, (ey + ARROW_LEN * math.sin(ang)) * k
        ad.line([(wx, wy), (ex * k, ey * k)], fill=ARROW + (230,), width=w)
        ad.ellipse([wx - w / 2, wy - w / 2, wx + w / 2, wy + w / 2], fill=ARROW + (230,))
    arrow_glow = arrow_layer.filter(ImageFilter.GaussianBlur(7 * k))
    img = Image.alpha_composite(img, arrow_glow)
    img = Image.alpha_composite(img, arrow_layer)

    # 最高一根上的竖向高光
    hl = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.rounded_rectangle(
        [(175) * k, (52) * k, (182) * k, (70) * k],
        radius=3.5 * k,
        fill=(255, 255, 255, 150),
    )
    img = Image.alpha_composite(img, hl.filter(ImageFilter.GaussianBlur(1.2 * k)))

    rim = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(rim).rounded_rectangle(
        [k, k, s - 1 - k, s - 1 - k],
        radius=(TILE_RADIUS - 1) * k,
        outline=(255, 255, 255, 28),
        width=max(1, round(2 * k)),
    )
    img = Image.alpha_composite(img, rim)
    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    svg_path = os.path.join(REPO, "logo.svg")
    with open(svg_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SVG)
    print(f"logo.svg  -> {svg_path}")

    logo = render(512)
    logo_path = os.path.join(REPO, "logo.png")
    logo.save(logo_path, "PNG")
    print(f"logo.png  -> {logo_path}")

    os.makedirs(DOCS, exist_ok=True)
    site_logo = render(256)
    site_logo_path = os.path.join(DOCS, "logo.png")
    site_logo.save(site_logo_path, "PNG")
    print(f"docs/logo -> {site_logo_path}")

    favicon = render(128)
    favicon_path = os.path.join(DOCS, "favicon.png")
    favicon.save(favicon_path, "PNG")
    print(f"favicon   -> {favicon_path}")


if __name__ == "__main__":
    main()
