"""生成「自进化」的极简图标。

用法::

    python scripts/make_logo.py

产出（写入仓库）：

- ``logo.svg``            矢量源文件
- ``logo.png``            512×512，插件市场与面板品牌位用
- ``docs/logo.png``       256×256，说明站用
- ``docs/favicon.png``    128×128，GitHub Pages 站点图标

设计：三根逐级升高的圆角竖条，像学习曲线也像信号格——每一次反馈让
下一格更高一点。墨色圆角方砖上只用一种冷蓝（#4C8DF6），靠三级不透明度
区分先后；没有渐变、光晕与装饰线。配色与面板一致：底色 #0F1013。
"""

from __future__ import annotations

import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DOCS = os.path.join(REPO, "docs")

GRID = 256
TILE_RADIUS = 56
INK = (15, 16, 19)              # #0F1013
ACCENT = (76, 141, 246)         # #4C8DF6
BORDER = (255, 255, 255, 20)

# (x, 高度, 不透明度) 三根竖条；底边对齐在 y=188，宽 26、圆角 13
BARS = (
    (58, 52, 0.38),
    (115, 96, 0.66),
    (172, 140, 1.0),
)
BAR_W = 26
BAR_BOTTOM = 188
BAR_RADIUS = 13

SVG_BARS = "\n".join(
    f'  <rect x="{x}" y="{BAR_BOTTOM - h}" width="{BAR_W}" height="{h}" rx="{BAR_RADIUS}" '
    f'fill="#4C8DF6" fill-opacity="{op}"/>'
    for x, h, op in BARS
)

SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-label="自进化">
  <rect x="1" y="1" width="254" height="254" rx="{TILE_RADIUS - 1}" fill="#0F1013" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="2"/>
{SVG_BARS}
</svg>
"""


def render(size: int) -> Image.Image:
    ss = 4
    s = size * ss
    k = s / GRID

    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=TILE_RADIUS * k, fill=INK + (255,))
    inset = 1 * k
    d.rounded_rectangle(
        [inset, inset, s - 1 - inset, s - 1 - inset],
        radius=(TILE_RADIUS - 1) * k,
        outline=BORDER,
        width=max(1, round(2 * k)),
    )

    for x, h, op in BARS:
        box = [x * k, (BAR_BOTTOM - h) * k, (x + BAR_W) * k - 1, BAR_BOTTOM * k - 1]
        d.rounded_rectangle(
            box,
            radius=BAR_RADIUS * k,
            fill=ACCENT + (round(255 * op),),
        )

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
    logo.resize((256, 256), Image.LANCZOS).save(os.path.join(DOCS, "logo.png"), "PNG")
    print(f"docs/logo.png -> {os.path.join(DOCS, 'logo.png')}")
    render(128).save(os.path.join(DOCS, "favicon.png"), "PNG")
    print(f"favicon   -> {os.path.join(DOCS, 'favicon.png')}")

    # GitHub Pages：告诉 Jekyll 不要处理站点文件
    open(os.path.join(DOCS, ".nojekyll"), "w").close()


if __name__ == "__main__":
    main()
