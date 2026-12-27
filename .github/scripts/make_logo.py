"""研究所のロゴを作る（2026年12月5日）。
マーク：研究所の「色と形」で使う4つの形（円・三角・四角・半円）を12色の輪に並べ、内側に色相環の弧を6つ。
すべて基本図形から描いたオリジナル（ほかの画像・素材は使っていない）。
文字：Poppins Bold / Medium（SIL Open Font License 1.1。ロゴへの使用可）を、輪郭（パス）に変換して埋め込む。

使い方（手元で実行。PNG の書き出しに Playwright と Chrome を使う）:
    python3 .github/scripts/make_logo.py
出力：assets/img/logo/ の SVG・PNG、static/favicon.ico・static/apple-touch-icon.png
"""
import math, pathlib, asyncio, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "logo"
FONT_DIR = pathlib.Path("/usr/share/fonts/truetype/google-fonts")
HUES = ["#E9483F", "#F2762A", "#F6A623", "#F2C91C", "#A9C93A", "#3EAE5A",
        "#1DA9A0", "#22B4DF", "#2F7FE0", "#5160D8", "#8A4FD1", "#D3489A"]
KINDS = ["c", "t", "s", "h"]   # 円・三角・四角・半円
INK, LIGHT = "#23262B", "#F3E9DD"
# ホーム画面のアイコンの背景（サイトのフッター・トップの見出しのタイルと同じ茶色 --dark。2026年12月27日、ご依頼：
# iPhone の「ホーム画面に追加」でアイコンの背景が白だったのを茶色に）
DARK = "#2a221c"


def shape(kind, s, color):
    if kind == "c":
        return f'<circle r="{s*0.47:.2f}" fill="{color}"/>'
    if kind == "s":
        a = s * 0.80
        return f'<rect x="{-a/2:.2f}" y="{-a/2:.2f}" width="{a:.2f}" height="{a:.2f}" rx="{a*0.2:.2f}" fill="{color}"/>'
    if kind == "t":
        h, w = s * 0.98, s * 0.86
        return (f'<path d="M0,{-h*0.58:.2f} L{w/2:.2f},{h*0.42:.2f} L{-w/2:.2f},{h*0.42:.2f}Z" fill="{color}" '
                f'stroke="{color}" stroke-width="{s*0.12:.2f}" stroke-linejoin="round"/>')
    r = s * 0.56
    return f'<path d="M{-r:.2f},{r*0.30:.2f} A{r:.2f},{r:.2f} 0 0 1 {r:.2f},{r*0.30:.2f} Z" fill="{color}"/>'


def mark_body(simple=False):
    """100×100 の座標でマークを描く。simple=True は小さいアイコン用（内側の輪を太く大きく、外側の形なし）。"""
    parts = []
    outer_r, el, inner_r, inner_w, gap = 37.5, 13.6, 22.0, 8.4, 11
    if simple:
        inner_r, inner_w, gap = 33.0, 22.0, 9
    else:
        for i in range(12):
            ang = i * 30 - 90
            x = 50 + outer_r * math.cos(math.radians(ang)); y = 50 + outer_r * math.sin(math.radians(ang))
            parts.append(f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang + 90:.1f})">{shape(KINDS[i % 4], el, HUES[i])}</g>')
    for k in range(6):
        a0 = k * 60 - 75 + gap / 2; a1 = a0 + 60 - gap
        x0, y0 = 50 + inner_r * math.cos(math.radians(a0)), 50 + inner_r * math.sin(math.radians(a0))
        x1, y1 = 50 + inner_r * math.cos(math.radians(a1)), 50 + inner_r * math.sin(math.radians(a1))
        parts.append(f'<path d="M{x0:.2f},{y0:.2f} A{inner_r},{inner_r} 0 0 1 {x1:.2f},{y1:.2f}" fill="none" '
                     f'stroke="{HUES[(k * 2 + 1) % 12]}" stroke-width="{inner_w}" stroke-linecap="round"/>')
    return "".join(parts)


def text_path(text, font_file, size, x, y, tracking=0.0, color=INK):
    """文字列を輪郭のパスにする（字間 tracking は em 単位）。戻り値：(svg, 幅)"""
    f = TTFont(FONT_DIR / font_file)
    gs, cmap, hmtx, upm = f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    sc = size / upm
    pen = SVGPathPen(gs)
    cx = 0.0
    for ch in text:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x + cx, y)))
        cx += hmtx[g][0] * sc + tracking * size
    return f'<path d="{pen.getCommands()}" fill="{color}"/>', cx - tracking * size


def full_svg(color):
    t1, w1 = text_path("Learning", "Poppins-Bold.ttf", 31, 117, 41, -0.01, color)
    t2, w2 = text_path("Planning", "Poppins-Bold.ttf", 31, 117, 73, -0.01, color)
    t3, w3 = text_path("INSTITUTE", "Poppins-Medium.ttf", 9.6, 118, 93, 0.34, color)
    w = 117 + max(w1, w2, w3) + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} 100" role="img" aria-label="Learning Planning Institute">'
            f'{mark_body()}{t1}{t2}{t3}</svg>'), w


def mark_svg(simple=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" '
            f'aria-label="Learning Planning Institute">{mark_body(simple)}</svg>')


async def render(svgs):
    """SVG を PNG に（背景透明）。svgs: [(svg文字列, 幅px, 高さpx, 出力パス, 背景色 or None[, 余白の割合])]
    背景色があるときの余白は、指定がなければ 9%（Android の maskable アイコンは丸く切り抜かれるので 20%）。"""
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page()
        for item in svgs:
            svg, w, h, out, bg = item[:5]
            ratio = item[5] if len(item) > 5 else 0.09
            await pg.set_viewport_size({"width": w, "height": h})
            pad = round(min(w, h) * ratio) if bg else 0
            html = (f'<html><body style="margin:0;background:{bg or "transparent"};width:{w}px;height:{h}px;display:grid;place-items:center">'
                    f'<div style="width:{w - 2*pad}px;height:{h - 2*pad}px">{svg.replace("<svg ", "<svg width=\'100%\' height=\'100%\' ", 1)}</div></body></html>')
            await pg.set_content(html)
            await pg.screenshot(path=str(out), omit_background=not bg)
        await b.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*"):
        old.unlink()
    mark, small = mark_svg(), mark_svg(simple=True)
    full, fw = full_svg(INK)
    full_l, _ = full_svg(LIGHT)
    (OUT / "mark.svg").write_text(mark, encoding="utf-8")
    (OUT / "mark-simple.svg").write_text(small, encoding="utf-8")
    (OUT / "logo-full.svg").write_text(full, encoding="utf-8")
    (OUT / "logo-full-light.svg").write_text(full_l, encoding="utf-8")
    fh = 400; fwpx = round(fw / 100 * fh)
    asyncio.run(render([
        (mark, 512, 512, OUT / "icon-512.png", None),
        (mark, 192, 192, OUT / "icon-192.png", None),
        (mark, 48, 48, OUT / "favicon-48.png", None),
        (small, 32, 32, OUT / "favicon-32.png", None),
        (small, 16, 16, OUT / "favicon-16.png", None),
        (mark, 180, 180, OUT / "apple-touch-icon.png", DARK),          # iPhone・iPad のホーム画面（茶色の背景）
        (mark, 512, 512, OUT / "icon-maskable-512.png", DARK, 0.2),     # Android のホーム画面（丸く切り抜かれる）
        (mark, 192, 192, OUT / "icon-maskable-192.png", DARK, 0.2),
        (full, fwpx, fh, OUT / "logo-full.png", None),
        (full_l, fwpx, fh, OUT / "logo-full-light.png", None),
    ]))
    from PIL import Image
    ico = [Image.open(OUT / n).convert("RGBA") for n in ("favicon-16.png", "favicon-32.png", "favicon-48.png")]
    ico[2].save(ROOT / "static" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ico[:2])
    # ホーム画面のアイコンをサイトの一番上（/apple-touch-icon.png）にも置く（<link> を見ずにこの場所を探しに来るアプリのため）
    (ROOT / "static" / "apple-touch-icon.png").write_bytes((OUT / "apple-touch-icon.png").read_bytes())
    print("logo files:", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
