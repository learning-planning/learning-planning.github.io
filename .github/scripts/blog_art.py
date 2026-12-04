"""サイト用のオリジナル・イラストを作る道具（現在は「色と形」の使い方ページの howto.png のみ）。公開サイトの生成（build.py）とは別に、手元で実行する。
※ ブログ記事の画像は、2026年12月から Unsplash の無料写真に切り替えた（content/blog/PLAN.md 参照）。下の記事用の場面は、以前のイラストの記録として残している。

使い方:  python3 .github/scripts/blog_art.py [slug ...]
  → assets/img/blog/<slug>.png（1200×630。記事の上の画像・一覧のサムネイル・SNSで共有したときの画像に使う）
必要なもの: Python の playwright（Chromium）と Pillow。

画像の決まり（新しい記事を足すときも同じ）
- サイトの4色（橙 #EB5F0A／紅 #8B0000／緑 #37790A／紫 #660AAA）＋墨 #1d1915、背景は生成り #FFF8F1
- 円・三角・四角・半円の「色と形」で、記事の中身を象徴的に描く。文字はなるべく入れない
- 一覧のサムネイルは中央を4:3で切り抜くので、大事なものは横 180〜1020 の範囲に置く
- 写真・他人の作品・ロゴ・実在の子どもの作品の再現は使わない（著作権・肖像のため）
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "img" / "blog"
W, H = 1200, 630
O, R, G, P = "#EB5F0A", "#8B0000", "#37790A", "#660AAA"
INK, CREAM, SAND, PAPER = "#1d1915", "#FFF8F1", "#F5E6D4", "#FFFFFF"
Y, BL, SKY, SKIN = "#F2C230", "#2F6DB5", "#DCEAF5", "#F3D2B3"

DEFS = f'''<defs>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#5a3a20" flood-opacity=".18"/></filter>
<filter id="blur"><feGaussianBlur stdDeviation="16"/></filter>
</defs>'''


def bg(extra=""):
    return (f'<rect width="{W}" height="{H}" fill="{CREAM}"/>'
            f'<circle cx="1080" cy="90" r="190" fill="{SAND}" opacity=".75"/>'
            f'<circle cx="110" cy="560" r="170" fill="{SAND}" opacity=".6"/>'
            '<g fill="#E6CDB2">' + "".join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x, y in
                                          [(150, 110), (176, 136), (1040, 520), (1066, 546), (1092, 520)]) + '</g>' + extra)


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{bg()}{body}</svg>'


def pencil(x, y, length, angle, color, w=28):
    body = length - 64
    return (f'<g transform="translate({x} {y}) rotate({angle})" stroke="{INK}" stroke-width="3" stroke-linejoin="round">'
            f'<rect x="-40" y="0" width="26" height="{w}" rx="9" fill="#E79A9A"/>'
            f'<rect x="-18" y="0" width="22" height="{w}" fill="#CFC6BA"/>'
            f'<rect x="0" y="0" width="{body}" height="{w}" fill="{color}"/>'
            f'<path d="M{body} 0 L{length} {w / 2} L{body} {w}Z" fill="#F1D3A8"/>'
            f'<path d="M{length - 20} {w / 2 - 5.6} L{length} {w / 2} L{length - 20} {w / 2 + 5.6}Z" fill="{color}"/>'
            f'<path d="M6 {w / 2} H{body - 8}" stroke="#000" stroke-opacity=".18" stroke-width="3"/></g>')


def person(x, ground, height, color, head=SKIN):
    """顔のない、やさしい人のシルエット（頭＋肩）。"""
    r = height * 0.17
    top = ground - height
    bw = height * 0.34
    return (f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">'
            f'<path d="M{x - bw} {ground} V{top + 2.6 * r + bw * .55} A{bw} {bw * .9} 0 0 1 {x + bw} {top + 2.6 * r + bw * .55} V{ground}Z" fill="{color}"/>'
            f'<circle cx="{x}" cy="{top + r}" r="{r}" fill="{head}"/></g>')


def shapes_set(cx, cy, s=1.0, blend=True, op=".92"):
    """円・三角・四角・半円のセット（サイトのロゴ的な配置）。"""
    m = ' style="mix-blend-mode:multiply"' if blend else ""
    return (f'<g transform="translate({cx} {cy}) scale({s})"{m}>'
            f'<circle cx="-48" cy="-30" r="52" fill="{O}" opacity="{op}"/>'
            f'<path d="M40 -92 104 22H-24Z" fill="{G}" opacity="{op}"/>'
            f'<rect x="-92" y="18" width="78" height="78" rx="3" transform="rotate(-12 -53 57)" fill="{R}" opacity="{op}"/>'
            f'<path d="M-4 96a54 54 0 0 1 108 0Z" fill="{P}" opacity="{op}"/></g>')


def sparks(cx, cy, r, n=6, color=O, w=5, length=22, start=-90, spread=360):
    import math
    out = []
    for i in range(n):
        a = math.radians(start + spread * i / (n if spread == 360 else max(n - 1, 1)))
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + (r + length) * math.cos(a), cy + (r + length) * math.sin(a)
        out.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"/>')
    return f'<g stroke="{color}" stroke-width="{w}" stroke-linecap="round">{"".join(out)}</g>'


HEAD = ("M112 446C112 386 84 352 74 300C58 220 84 128 164 92C236 60 326 76 366 138C386 168 390 194 387 220"
        "L414 270C418 278 412 284 402 285L396 288C400 300 398 310 394 316C398 324 396 334 386 338"
        "C384 360 366 370 336 368C316 368 306 380 306 400L306 446")


# ------------------------------------------------------------------ scenes
def color_and_shape_learning():
    # 画用紙に描かれた4つの形と、色えんぴつ
    return svg(
        f'<g filter="url(#sh)"><rect x="330" y="92" width="540" height="420" rx="16" fill="{PAPER}" transform="rotate(-4 600 302)"/></g>'
        f'<g transform="rotate(-4 600 302)">{shapes_set(590, 300, 1.45)}</g>'
        + pencil(735, 500, 330, -24, O) + pencil(770, 548, 330, -16, G) + pencil(280, 520, 300, -158, P)
        + sparks(905, 150, 30, 3, O, 5, 20, -60, 90))


def idea_image_project():
    # いろいろな人のアイデアのメモが集まって、ひとつの電球（アイデア）になる
    bulb = "M500 348 A140 140 0 1 1 700 348 Q678 380 676 418 L524 418 Q522 380 500 348Z"
    notes = [(212, 150, -9, "#FFE58A", "c", O), (238, 372, 7, "#DCEBC8", "t", G), (878, 140, 8, "#E6D8F2", "h", P), (856, 372, -6, "#FFD3B8", "s", R)]
    nh = []
    for x, y, a, fill, k, col in notes:
        icon = {"c": f'<circle cx="55" cy="55" r="26" fill="{col}"/>', "t": f'<path d="M55 26 84 80H26Z" fill="{col}"/>',
                "h": f'<path d="M24 74a31 31 0 0 1 62 0Z" fill="{col}"/>', "s": f'<rect x="31" y="31" width="48" height="48" rx="2" fill="{col}" transform="rotate(10 55 55)"/>'}[k]
        nh.append(f'<g transform="translate({x} {y}) rotate({a} 55 55)" filter="url(#sh)"><rect width="110" height="110" rx="6" fill="{fill}"/>{icon}</g>')
    return svg(
        "".join(nh)
        + '<g stroke="#D9C2A8" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" fill="none">'
        '<path d="M322 210 Q420 200 470 230"/><path d="M350 420 Q430 410 500 360"/><path d="M878 200 Q790 190 735 225"/><path d="M856 425 Q780 420 700 362"/></g>'
        f'<clipPath id="bulb"><path d="{bulb}"/></clipPath>'
        f'<path d="{bulb}" fill="#FFFDF7"/>'
        f'<g clip-path="url(#bulb)">{shapes_set(600, 262, 1.25)}</g>'
        f'<path d="{bulb}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        f'<g stroke="{INK}" stroke-width="5" fill="#CFC6BA"><rect x="530" y="418" width="140" height="26" rx="8"/><rect x="536" y="444" width="128" height="24" rx="8"/>'
        f'<path d="M560 468 H640 Q636 494 600 496 Q564 494 560 468Z" fill="{INK}"/></g>'
        + sparks(600, 250, 168, 7, Y, 7, 26, -160, 140))


def image_expression_for_all_ages():
    # 子どもから大人まで、それぞれの「色と形」の作品
    ground = 560
    cards = [
        (212, 168, 150, -4, f'<path d="M75 128 C20 92 14 52 38 36 C56 24 72 34 75 50 C78 34 94 24 112 36 C136 52 130 92 75 128Z" fill="{O}"/><path d="M75 128 C46 110 30 88 30 68" stroke="{R}" stroke-width="8" fill="none" stroke-linecap="round"/>'),
        (470, 120, 220, 2, shapes_set(110, 112, 0.95)),
        (780, 150, 190, 4, f'<circle cx="95" cy="70" r="44" fill="{Y}"/><path d="M0 130 Q48 96 95 124 T190 112 V190 H0Z" fill="{G}" opacity=".9"/><path d="M0 160 Q60 130 120 156 T190 150 V190 H0Z" fill="{P}" opacity=".85"/>'),
    ]
    out = []
    for x, y, s, a, inner in cards:
        out.append(f'<g transform="translate({x} {y}) rotate({a} {s / 2} {s / 2})" filter="url(#sh)"><rect width="{s}" height="{s}" rx="10" fill="{PAPER}" stroke="#E3CFB8" stroke-width="3"/>'
                   f'<svg x="10" y="10" width="{s - 20}" height="{s - 20}" viewBox="0 0 {s - 20} {s - 20}" overflow="hidden">{inner}</svg></g>')
    return svg(
        "".join(out)
        + f'<path d="M150 {ground} H1050" stroke="#D9C2A8" stroke-width="4" stroke-linecap="round"/>'
        + person(287, ground, 150, O) + person(580, ground, 230, G) + person(875, ground, 200, P, "#EBD3BD"))


def think_with_your_hands():
    # ぼんやりしたイメージが、手を動かすうちにくっきりした形になる
    vague = (f'<g filter="url(#blur)" opacity=".55"><circle cx="300" cy="250" r="70" fill="{O}"/><circle cx="380" cy="300" r="62" fill="{P}"/>'
             f'<circle cx="290" cy="340" r="55" fill="{G}"/></g>'
             f'<path d="M218 250 C200 170 300 140 352 178 C392 150 470 176 462 240 C510 270 486 360 420 368 C400 420 300 420 268 386 C200 392 176 300 218 250Z" fill="none" stroke="#B9A48E" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>')
    line = f'<path d="M430 360 C480 420 540 300 590 350 S660 450 700 380" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    crisp = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
             f'<circle cx="760" cy="230" r="70" fill="{O}"/><path d="M880 150 958 290H802Z" fill="{G}"/>'
             f'<rect x="730" y="320" width="96" height="96" rx="3" transform="rotate(-10 778 368)" fill="{R}"/>'
             f'<path d="M860 420a62 62 0 0 1 124 0Z" fill="{P}"/></g>')
    return svg(vague + line + crisp + pencil(454, 552, 300, -35, Y) + sparks(760, 230, 86, 4, O, 5, 18, -150, 120))


def what_is_iro_to_katachi():
    # 頭の中のイメージ：色（気持ち）と形（知識や経験）。色えんぴつのカップと、ことばの吹き出し
    cup = (f'<g stroke="{INK}" stroke-width="4" stroke-linejoin="round">'
           + "".join(f'<g transform="translate({x} {y}) rotate({a})"><rect x="-13" y="-150" width="26" height="150" fill="{c}"/><path d="M-13 -150 L0 -186 L13 -150Z" fill="#F1D3A8"/><path d="M-4.6 -174 L0 -186 L4.6 -174Z" fill="{c}"/></g>'
                     for x, y, a, c in [(232, 470, -10, O), (262, 466, -3, R), (292, 466, 4, G), (322, 470, 11, P)])
           + f'<path d="M200 430 H354 L340 560 H214Z" fill="{SAND}"/></g>')
    head = (f'<clipPath id="hd"><path d="{HEAD}"/></clipPath>'
            f'<g transform="translate(404 70) scale(1.12)"><path d="{HEAD}" fill="#FFFDF7"/>'
            f'<g clip-path="url(#hd)"><g filter="url(#blur)" opacity=".7"><circle cx="150" cy="160" r="70" fill="{O}"/><circle cx="120" cy="270" r="66" fill="{P}"/><circle cx="210" cy="230" r="50" fill="{Y}"/></g>'
            f'<g style="mix-blend-mode:multiply"><path d="M286 110 344 214H228Z" fill="{G}" opacity=".92"/><rect x="250" y="232" width="62" height="62" rx="3" transform="rotate(-12 281 263)" fill="{R}" opacity=".92"/>'
            f'<path d="M200 330a48 48 0 0 1 96 0Z" fill="{P}" opacity=".92"/></g></g>'
            f'<path d="{HEAD}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>')
    bubble = (f'<g transform="translate(884 168)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"><path d="M28 0 H102 Q130 0 130 30 V74 Q130 104 102 104 H48 L20 130 L26 104 Q0 104 0 74 V30 Q0 0 28 0Z" fill="#fff"/></g>'
              f'<g fill="{INK}"><circle cx="922" cy="222" r="8"/><circle cx="949" cy="222" r="8"/><circle cx="976" cy="222" r="8"/></g>')
    return svg(cup + head + bubble)


def meiji_chocolate():
    # 「明治」がチョコレートに？――板チョコと、凸凹のある角ばった文字の作品
    segs = "".join(f'<g transform="translate({16 + c * 102} {16 + r * 92})"><rect width="92" height="82" rx="6" fill="#7A4A2E"/>'
                   f'<path d="M6 76 L14 68 H78 L86 76" fill="none" stroke="#4E2A18" stroke-width="5" stroke-linejoin="round"/>'
                   f'<path d="M6 6 L14 14 H78 L86 6" fill="none" stroke="#9C6A48" stroke-width="5" stroke-linejoin="round"/></g>'
                   for r in range(2) for c in range(3) if not (r == 0 and c == 2))
    choco = (f'<g transform="translate(200 210) rotate(-9 170 110)" filter="url(#sh)"><path d="M0 12 Q0 0 12 0 H220 L238 0 V100 H338 V188 Q338 200 326 200 H12 Q0 200 0 188Z" fill="#5C3520"/>{segs}</g>'
             f'<g fill="#5C3520"><rect x="566" y="214" width="20" height="18" rx="3" transform="rotate(20 576 223)"/><rect x="600" y="248" width="13" height="12" rx="2" transform="rotate(-15 606 254)"/></g>')
    blk = "#7A4A2E"
    glyphs = (f'<g fill="{blk}"><rect x="40" y="60" width="54" height="150" rx="4"/><rect x="104" y="60" width="64" height="40" rx="4"/><rect x="104" y="112" width="64" height="40" rx="4"/><rect x="104" y="164" width="64" height="46" rx="4"/>'
              f'<rect x="194" y="54" width="44" height="80" rx="4"/><rect x="246" y="54" width="44" height="80" rx="4"/><rect x="194" y="144" width="96" height="66" rx="4"/></g>'
              '<g stroke="#9C6A48" stroke-width="4" fill="none" stroke-linecap="round"><path d="M48 70 H86 M112 70 H160 M112 122 H160 M112 174 H160 M202 64 H230 M254 64 H282 M202 154 H282"/></g>')
    paper = f'<g transform="translate(630 168) rotate(6 165 150)" filter="url(#sh)"><rect width="330" height="300" rx="12" fill="{PAPER}"/>{glyphs}</g>'
    bubble = (f'<g transform="translate(860 70)"><path d="M0 50 Q0 0 70 0 Q140 0 140 50 Q140 100 70 100 Q56 100 44 96 L14 120 L24 88 Q0 76 0 50Z" fill="{O}" stroke="{INK}" stroke-width="4"/>'
              f'<text x="70" y="70" text-anchor="middle" font-family="Noto Sans CJK JP, sans-serif" font-weight="900" font-size="58" fill="#fff">!?</text></g>')
    return svg(choco + paper + bubble + pencil(560, 560, 290, -8, O))


def azuchi_momoyama_riddle():
    # 時代を描いた作品は“謎解き”。天守のシルエットと、虫めがね
    castle = (f'<g fill="{P}" opacity=".92">'
              '<path d="M640 560 L668 456 H912 L940 560Z" fill="#8B0000"/>'
              '<rect x="680" y="392" width="220" height="64"/><path d="M640 400 Q670 388 690 360 H890 Q910 388 940 400Z"/>'
              '<rect x="712" y="318" width="156" height="44"/><path d="M682 324 Q708 312 722 290 H858 Q872 312 898 324Z"/>'
              '<rect x="742" y="250" width="96" height="42"/><path d="M716 256 Q740 244 752 224 H828 Q840 244 864 256Z"/>'
              '<rect x="764" y="196" width="52" height="30"/><path d="M746 200 Q764 190 772 172 H808 Q816 190 834 200Z"/></g>'
              f'<g fill="{CREAM}" opacity=".85">' + "".join(f'<rect x="{x}" y="{y}" width="14" height="18" rx="2"/>' for x, y in
                                                         [(706, 414), (744, 414), (822, 414), (860, 414), (744, 334), (820, 334), (782, 264), (783, 202)]) + '</g>')
    lens_in = (f'<circle cx="392" cy="290" r="112" fill="#FFFDF7"/>'
               f'<g clip-path="url(#lens)"><rect x="300" y="196" width="120" height="120" rx="6" fill="{Y}" transform="rotate(-8 360 256)"/>'
               f'<path d="M300 330 Q360 300 420 340 T520 330" stroke="{R}" stroke-width="16" fill="none" stroke-dasharray="1 30" stroke-linecap="round"/>'
               f'<path d="M420 210 L450 250 L436 256 L470 300" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<circle cx="452" cy="352" r="40" fill="{R}" opacity=".9"/></g>')
    glass = (f'<clipPath id="lens"><circle cx="392" cy="290" r="112"/></clipPath>{lens_in}'
             f'<circle cx="392" cy="290" r="118" fill="none" stroke="{INK}" stroke-width="16"/>'
             f'<path d="M478 376 L566 464" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>'
             f'<path d="M336 222 Q356 204 384 200" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>')
    q = (f'<g font-family="Noto Sans CJK JP, sans-serif" font-weight="900">'
         f'<text x="226" y="196" font-size="96" fill="{INK}" transform="rotate(-12 226 196)">?</text>'
         f'<text x="556" y="214" font-size="76" fill="{O}" transform="rotate(10 556 214)">?</text>'
         f'<text x="930" y="236" font-size="84" fill="{G}" transform="rotate(8 930 236)">?</text></g>')
    return svg(castle + glass + q)


def lessons_become_routine():
    # 同じ形がならぶ“パターン化した授業”から、一枚だけ飛び出す色と形
    tiles = []
    for r in range(3):
        for c in range(4):
            x, y = 232 + c * 190, 104 + r * 146
            if (r, c) == (1, 2):
                tiles.append(f'<rect x="{x}" y="{y}" width="166" height="122" rx="14" fill="none" stroke="#D9C2A8" stroke-width="4" stroke-dasharray="4 10"/>')
                continue
            tiles.append(f'<g><rect x="{x}" y="{y}" width="166" height="122" rx="14" fill="#EFE3D4"/>'
                         f'<g stroke="#CDB8A0" stroke-width="8" stroke-linecap="round"><path d="M{x + 24} {y + 36} H{x + 142}"/><path d="M{x + 24} {y + 62} H{x + 120}"/><path d="M{x + 24} {y + 88} H{x + 132}"/></g></g>')
    pop = (f'<g transform="translate(626 214) rotate(-10 92 74)" filter="url(#sh)"><rect width="184" height="148" rx="16" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
           f'<g style="mix-blend-mode:multiply"><circle cx="62" cy="62" r="34" fill="{O}"/><path d="M116 26 152 92H80Z" fill="{G}"/><rect x="40" y="84" width="46" height="46" rx="2" fill="{R}" transform="rotate(-12 63 107)"/><path d="M98 122a32 32 0 0 1 64 0Z" fill="{P}"/></g></g>')
    return svg("".join(tiles) + pop + sparks(718, 288, 122, 7, O, 6, 24, -170, 170))


def five_keywords():
    # 学びを“地球の断面”で考える：空気・海・陸地・岩盤の層と、5つのしるし
    x0, x1, y0, y1 = 210, 990, 118, 540
    clip = f'<clipPath id="slab"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="26"/></clipPath>'
    layers = (f'<g clip-path="url(#slab)"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{SKY}"/>'
              f'<g fill="#fff"><ellipse cx="330" cy="190" rx="60" ry="22"/><ellipse cx="370" cy="176" rx="40" ry="22"/><ellipse cx="820" cy="170" rx="70" ry="20"/></g>'
              f'<path d="M{x0} 320 Q300 300 380 320 T540 318 T640 322 V560 H{x0}Z" fill="{BL}"/>'
              f'<path d="M600 330 Q680 250 780 280 Q880 240 {x1} 290 V560 H600Z" fill="{G}"/>'
              f'<path d="M{x0} 420 Q400 400 600 420 T{x1} 410 V560 H{x0}Z" fill="#8A4B33"/>'
              f'<g stroke="#5E2F1F" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M300 470 L340 450 L380 480"/><path d="M520 500 L560 470 L610 490"/><path d="M780 460 L820 490 L870 470"/></g></g>'
              f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="26" fill="none" stroke="{INK}" stroke-width="5"/>')
    pins = ""
    for x, y, k, c in [(300, 250, "c", O), (470, 372, "t", G), (720, 330, "s", R), (900, 230, "h", P), (620, 470, "c", Y)]:
        shape = {"c": f'<circle cx="0" cy="0" r="20" fill="{c}"/>', "t": f'<path d="M0 -22 22 16H-22Z" fill="{c}"/>',
                 "s": f'<rect x="-18" y="-18" width="36" height="36" rx="2" fill="{c}" transform="rotate(-10)"/>', "h": f'<path d="M-22 12a22 22 0 0 1 44 0Z" fill="{c}"/>'}[k]
        pins += f'<g transform="translate({x} {y})"><circle r="34" fill="#fff" stroke="{INK}" stroke-width="4"/>{shape}</g>'
    return svg(clip + layers + pins)


def drawing_the_word_speech():
    # 英語の「speech」を色で描く：虹色の吹き出しと、話し手・聞き手
    bubble = "M360 120 H720 Q770 120 770 170 V300 Q770 350 720 350 H430 L340 410 L372 350 H360 Q310 350 310 300 V170 Q310 120 360 120Z"
    stripes = "".join(f'<rect x="300" y="{120 + i * 40}" width="480" height="40" fill="{c}"/>' for i, c in enumerate([R, O, Y, G, BL, P]))
    small = (f'<clipPath id="sb"><path d="M780 340 H900 Q930 340 930 370 V420 Q930 450 900 450 H880 L900 486 L846 450 H780 Q750 450 750 420 V370 Q750 340 780 340Z"/></clipPath>'
             f'<g clip-path="url(#sb)"><rect x="740" y="330" width="200" height="170" fill="{INK}"/><path d="M740 330 H940 L740 470Z" fill="{O}"/></g>'
             f'<path d="M780 340 H900 Q930 340 930 370 V420 Q930 450 900 450 H880 L900 486 L846 450 H780 Q750 450 750 420 V370 Q750 340 780 340Z" fill="none" stroke="{INK}" stroke-width="4"/>')
    return svg(
        f'<clipPath id="bb"><path d="{bubble}"/></clipPath><g clip-path="url(#bb)">{stripes}</g>'
        f'<path d="{bubble}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        + f'<g transform="translate(-40 0)">{small}</g>' + person(270, 560, 230, O) + person(930, 560, 200, G))


def what_understanding_means():
    # 「わかった！」は、自分（左のピース）と言葉（右のピース）がつながること
    s, y0 = 200, 208
    xl, xr = 400, 600
    left = f"M{xl} {y0} H{xl + s} V{y0 + 66} A34 34 0 1 1 {xl + s} {y0 + 134} V{y0 + s} H{xl}Z"
    right = f"M{xr} {y0} H{xr + s} V{y0 + s} H{xr}Z"
    self_icon = f'<g transform="translate({xl + 30} {y0 + 22}) scale(.38)"><path d="{HEAD}" fill="#fff"/></g>'
    words = f'<g stroke="#fff" stroke-width="12" stroke-linecap="round"><path d="M{xr + 60} {y0 + 64} H{xr + 160}"/><path d="M{xr + 60} {y0 + 100} H{xr + 140}"/><path d="M{xr + 60} {y0 + 136} H{xr + 168}"/></g>'
    return svg(
        f'<g filter="url(#sh)"><path d="{right}" fill="{P}"/></g>{words}'
        f'<g filter="url(#sh)"><path d="{left}" fill="{O}"/></g>{self_icon}'
        f'<path d="{left}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linejoin="round"/>'
        + sparks(xr, y0 + 100, 128, 3, Y, 8, 30, -125, 70) + sparks(xr, y0 + 100, 128, 3, Y, 8, 30, 55, 70)
        + f'<g style="mix-blend-mode:multiply" opacity=".9"><path d="M262 420 304 494H220Z" fill="{G}"/><rect x="900" y="160" width="56" height="56" rx="2" fill="{R}" transform="rotate(12 928 188)"/></g>')


def howto():
    # 「色と形」の使い方：問いを出す → 描く → ことばで説明する → 見せ合う
    cw, gap, x0, y0, ch = 230, 42, 85, 150, 330
    cols = [O, G, R, P]
    cards, arrows = [], []
    heart = "M0 34 C-40 6 -44 -24 -24 -36 C-10 -44 -2 -36 0 -26 C2 -36 10 -44 24 -36 C44 -24 40 6 0 34Z"
    inner = [
        f'<g transform="translate(115 170) scale(2.1)"><path d="{heart}" fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-dasharray="4 5" stroke-linejoin="round"/></g>'
        f'<text x="115" y="300" text-anchor="middle" font-family="Noto Sans CJK JP, sans-serif" font-weight="900" font-size="54" fill="{O}">?</text>',
        f'<rect x="28" y="70" width="174" height="200" rx="10" fill="#fff" stroke="#E3CFB8" stroke-width="3"/>{shapes_set(112, 168, 0.72)}'
        + pencil(70, 300, 170, -28, Y, 18),
        f'<path d="M30 92 H200 Q214 92 214 106 V214 Q214 228 200 228 H96 L64 260 L70 228 H30 Q16 228 16 214 V106 Q16 92 30 92Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
        f'<g stroke="{R}" stroke-width="10" stroke-linecap="round"><path d="M48 132 H182"/><path d="M48 162 H160"/><path d="M48 192 H172"/></g>',
        f'<rect x="20" y="78" width="88" height="88" rx="8" fill="#fff" stroke="#E3CFB8" stroke-width="3"/><circle cx="64" cy="122" r="28" fill="{O}"/>'
        f'<rect x="122" y="78" width="88" height="88" rx="8" fill="#fff" stroke="#E3CFB8" stroke-width="3"/><circle cx="166" cy="122" r="28" fill="{P}"/>'
        f'<path d="M100 196 Q115 182 130 196" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        + person(64, 318, 112, G) + person(166, 318, 112, R),
    ]
    for i in range(4):
        x = x0 + i * (cw + gap)
        cards.append(f'<g transform="translate({x} {y0})"><g filter="url(#sh)"><rect width="{cw}" height="{ch}" rx="22" fill="{PAPER}"/></g>'
                     f'<svg width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" overflow="hidden">{inner[i]}</svg>'
                     f'<circle cx="0" cy="0" r="30" fill="{cols[i]}" stroke="{CREAM}" stroke-width="5"/>'
                     f'<text x="0" y="12" text-anchor="middle" font-family="Noto Sans CJK JP, sans-serif" font-weight="900" font-size="32" fill="#fff">{i + 1}</text></g>')
        if i < 3:
            ax = x + cw + gap / 2
            arrows.append(f'<path d="M{ax - 8} {y0 + ch / 2 - 14} L{ax + 6} {y0 + ch / 2} L{ax - 8} {y0 + ch / 2 + 14}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg("".join(cards) + "".join(arrows))


SCENES = {
    "color-and-shape-learning": color_and_shape_learning,
    "idea-image-project": idea_image_project,
    "image-expression-for-all-ages": image_expression_for_all_ages,
    "think-with-your-hands": think_with_your_hands,
    "what-is-iro-to-katachi": what_is_iro_to_katachi,
    "meiji-chocolate": meiji_chocolate,
    "azuchi-momoyama-riddle": azuchi_momoyama_riddle,
    "lessons-become-routine": lessons_become_routine,
    "five-keywords": five_keywords,
    "drawing-the-word-speech": drawing_the_word_speech,
    "what-understanding-means": what_understanding_means,
    "howto": howto,
}


def render(slugs):
    from io import BytesIO
    from PIL import Image
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for slug in slugs:
            pg.set_content(f'<html><body style="margin:0">{SCENES[slug]()}</body></html>')
            pg.wait_for_timeout(150)
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": W, "height": H})
            Image.open(BytesIO(png)).convert("RGB").save(OUT / f"{slug}.png", optimize=True)
            print("wrote", OUT / f"{slug}.png")
        b.close()


if __name__ == "__main__":
    render(sys.argv[1:] or list(SCENES))
