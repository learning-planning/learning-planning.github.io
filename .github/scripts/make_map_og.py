"""道徳教材つながりマップの SNS 共有画像（1200×630）を作る。2026年12月27日。

    python3 .github/scripts/make_map_og.py

assets/img/og/ に、入口（moral-maps.png・moral-maps-en.png）と教材ごと（moral-maps-<教材>.png・-en.png）を書き出す。
絵は、マップのカードと同じ「輪に並んだ資料の点と、まん中のキーワード」（moral_maps._mini と同じ考え方）。
文字は Noto Sans／Serif CJK（作業環境のフォント。GitHub Actions には無いので、画像は作ってからコミットする）。
教材を足したとき・資料の件数が変わったときは、実行し直してコミットする。
"""
import math
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
OUT = ROOT / "assets" / "img" / "og"
S = 2  # 2倍で描いて縮める（線と円をなめらかに）
W, H = 1200, 630
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_M = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
STRIPE = ["#EB5F0A", "#8B0000", "#37790A", "#660AAA"]  # サイトの4色（og.png と同じ）


def font(path, size):
    return ImageFont.truetype(path, size * S, index=0)


def hexrgb(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def background():
    """暗い緑のタイル（マップのカードと同じ色合い）。"""
    g = Image.radial_gradient("L").resize((W * S * 2, H * S * 2))
    g = g.crop((int(W * S * 0.55), int(H * S * 0.6), int(W * S * 0.55) + W * S, int(H * S * 0.6) + H * S))
    a, b = Image.new("RGBA", (W * S, H * S), hexrgb("#1f3324")), Image.new("RGBA", (W * S, H * S), hexrgb("#0b120d"))
    return Image.composite(b, a, g)


def ring(im, cx, cy, rx, ry, colors, kws):
    """輪に並んだ資料の点と、まん中のキーワード（_mini と同じ）。"""
    d = ImageDraw.Draw(im, "RGBA")
    n = len(colors)
    pts = [(cx + rx * math.cos(-math.pi / 2 + i * 2 * math.pi / n), cy + ry * math.sin(-math.pi / 2 + i * 2 * math.pi / n), c) for i, c in enumerate(colors)]
    gap = rx * 0.34
    kp = [(cx + (i - (len(kws) - 1) / 2) * gap, cy + (ry * 0.17 if i % 2 else -ry * 0.17), c) for i, c in enumerate(kws)]
    for i, (x, y, _c) in enumerate(pts):
        kx, ky, kc = kp[i % len(kp)]
        d.line([(kx * S, ky * S), (x * S, y * S)], fill=hexrgb(kc, 110), width=int(2.2 * S))
    pw, ph = rx * 0.27, ry * 0.2
    for x, y, c in kp:
        d.rounded_rectangle([((x - pw / 2) * S, (y - ph / 2) * S), ((x + pw / 2) * S, (y + ph / 2) * S)], radius=ph / 2 * S,
                            fill=hexrgb(c, 70), outline=hexrgb(c), width=int(2 * S))
    r = max(7.0, min(13.0, 2 * math.pi * rx / n * 0.28))
    for x, y, c in pts:
        d.ellipse([((x - r) * S, (y - r) * S), ((x + r) * S, (y + r) * S)], fill=hexrgb("#1d1714"), outline=hexrgb(c), width=int(3.4 * S))


def stars(im, colors, kws):
    """中学校の教材：黒い背景に、発行元ごとの「星座」（moral_maps.constellation と同じ並び）。"""
    import moral_maps as MM
    d = ImageDraw.Draw(im, "RGBA")
    pts = [((40 + x * 520), (70 + y * 430), c) for (x, y), c in zip(MM.constellation(colors), colors)]
    for a, b in zip(pts, pts[1:]):
        if a[2] == b[2]:
            d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=hexrgb(a[2], 150), width=int(2.4 * S))
    for i, c in enumerate(kws):
        x, y = 300 + (i - (len(kws) - 1) / 2) * 52, 285 + (16 if i % 2 else -16)
        d.rounded_rectangle([((x - 21) * S, (y - 8) * S), ((x + 21) * S, (y + 8) * S)], radius=3 * S, outline=hexrgb(c), width=int(2.4 * S))
    for i, (x, y, c) in enumerate(pts):
        r = 13 if i % 4 == 0 else 9
        d.ellipse([((x - r) * S, (y - r) * S), ((x + r) * S, (y + r) * S)], fill=hexrgb(c))


def text(d, xy, s, f, fill, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def wrap(d, s, f, width):
    """幅に合わせて折り返す（日本語は1文字ずつ、英語は単語ごと）。"""
    words = s.split(" ") if " " in s and s.isascii() else list(s)
    sep = " " if " " in s and s.isascii() else ""
    lines, cur = [], ""
    for w in words:
        t = (cur + sep + w) if cur else w
        if d.textlength(t, font=f) > width * S and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def footer(im, lang):
    d = ImageDraw.Draw(im, "RGBA")
    logo = Image.open(ROOT / "assets/img/logo/logo-full-light.png").convert("RGBA")
    lh = 64
    logo = logo.resize((int(logo.width * lh / logo.height * S), lh * S), Image.LANCZOS)
    im.alpha_composite(logo, (int(56 * S), int((H - 30 - lh - 12) * S)))
    org = "一般社団法人ラーニング・プランニング研究所" if lang == "ja" else "learning-planning.github.io"
    text(d, (56 + logo.width / S + 18, H - 30 - lh / 2 - 12), org, font(SANS_M, 22), hexrgb("#ffffff", 210), "lm")
    sw = W / len(STRIPE)
    for i, c in enumerate(STRIPE):
        d.rectangle([(i * sw * S, (H - 12) * S), ((i + 1) * sw * S, H * S)], fill=hexrgb(c))


def chip(d, x, y, s, f, fill="#37790A", color="#ffffff"):
    w = d.textlength(s, font=f) / S
    d.rounded_rectangle([(x * S, y * S), ((x + w + 36) * S, (y + 44) * S)], radius=22 * S, fill=hexrgb(fill))
    text(d, (x + 18, y + 22), s, f, hexrgb(color), "lm")


def make(lang, name, colors, kws, chip_s, title, title_f, lines, level="es"):
    """lines: [(文字, フォント, 色)]"""
    if level == "jhs":
        im = Image.new("RGBA", (W * S, H * S), hexrgb("#05070b"))
        stars(im, colors, kws)
    else:
        im = background()
        ring(im, 300, 285, 230, 175, colors, kws)
    d = ImageDraw.Draw(im, "RGBA")
    x, y = 590, 70
    if chip_s:
        chip(d, x, y, chip_s, font(SANS, 22), *(("#F4F04A", "#05070b") if level == "jhs" else ()))
        y += 72
    for ln in [w for part in title.split("\n") for w in wrap(d, part, title_f, 560)]:
        dx = -title_f.size / S * 0.45 if ln.startswith("「") else 0  # 全角のかぎかっこの左の余白をつめる
        text(d, (x + dx, y), ln, title_f, hexrgb("#ffffff"))
        y += title_f.size / S * 1.25
    y += 10
    for s, f, c in lines:
        for ln in [w for part in s.split("\n") for w in wrap(d, part, f, 560)]:  # \n で改行の位置を決められる
            text(d, (x, y), ln, f, hexrgb(c))
            y += f.size / S * 1.45
        y += 6
    footer(im, lang)
    OUT.mkdir(parents=True, exist_ok=True)
    im.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT / name)
    print("wrote", OUT / name)


def main():
    import moral_maps as MM
    import tejina_map as T
    for lang in ("ja", "en"):
        c = T.card(lang)
        sfx = "" if lang == "ja" else "-en"
        if lang == "ja":
            make(lang, f"moral-maps-tejina{sfx}.png", c["ring"], c["kws"], "道徳教材つながりマップ", "「手品師」", font(SERIF, 76),
                 [("指導案・発問・研究", font(SANS, 38), "#ffffff"),
                  (f"{c['n']}件のつながり", font(SANS, 38), "#B8F08F"),
                  (f"教育委員会・学校・大学などの公開資料を\nキーワードでつないだ地図（{c['y0']}年〜）", font(SANS_M, 22), "#d9e8d0")])
            make(lang, f"moral-maps{sfx}.png", c["ring"], c["kws"], "", "道徳教材つながりマップ", font(SERIF, 70),
                 [("道徳の読み物教材ごとに、", font(SANS, 34), "#ffffff"),
                  ("指導案・発問・研究の\nつながりを地図に", font(SANS, 34), "#B8F08F"),
                  ("全国の教育委員会・学校・大学などの公開資料を\n発問・活動・価値のとらえ方などでつなぎます", font(SANS_M, 22), "#d9e8d0")])
        else:
            make(lang, f"moral-maps-tejina{sfx}.png", c["ring"], c["kws"], MM.NAME["en"], "“The Magician”", font(SERIF, 64),
                 [("(Tejinashi)", font(SANS_M, 26), "#d9e8d0"),
                  (f"{c['n']} lesson plans & studies, mapped", font(SANS, 30), "#B8F08F"),
                  ("Japanese moral education documents linked by shared keywords about questions, activities and values", font(SANS_M, 22), "#d9e8d0")])
            make(lang, f"moral-maps{sfx}.png", c["ring"], c["kws"], "", MM.NAME["en"], font(SERIF, 64),
                 [("How lesson plans and studies on each story in Japanese moral education connect", font(SANS, 28), "#B8F08F"),
                  ("Documents published by boards of education, schools and universities across Japan, linked by keywords", font(SANS_M, 22), "#d9e8d0")])

    import kabocha_map as K
    import nitsuu_map as N
    import uraniwa_map as U
    for mod, slug, ja_h, size, en_h, en_s, sub, lv, hi, lo in (
            (K, "kabocha", "「かぼちゃのつる」", 52, "“The Pumpkin Vine”", 48, "(Kabocha no Tsuru, Grade 1)", "es", "#B8F08F", "#d9e8d0"),
            (U, "uraniwa", "「裏庭での\nできごと」", 60, "“What Happened\nin the Backyard”", 48, "(Uraniwa de no Dekigoto, junior high)", "jhs", "#F4F04A", "#C8D2E6"),
            (N, "nitsuu", "「二通の手紙」", 66, "“Two Letters”", 64, "(Nitsū no Tegami, junior high)", "jhs", "#F4F04A", "#C8D2E6")):
        ext = ("jhs",) if lv == "jhs" else ()
        c = mod.card("ja")
        make("ja", f"moral-maps-{slug}.png", c["ring"], c["kws"], "道徳教材つながりマップ・" + ("中学校" if lv == "jhs" else "小学校"), ja_h, font(SERIF, size),
             [("指導案・発問・研究", font(SANS, 38), "#ffffff"), (f"{c['n']}件のつながり", font(SANS, 38), hi),
              (f"教育委員会・学校・大学などの公開資料を\nキーワードでつないだ地図（{c['y0']}年〜）", font(SANS_M, 22), lo)], *ext)
        c = mod.card("en")
        make("en", f"moral-maps-{slug}-en.png", c["ring"], c["kws"], MM.NAME["en"], en_h, font(SERIF, en_s),
             [(sub, font(SANS_M, 26), lo), (f"{c['n']} lesson plans & studies, mapped", font(SANS, 30), hi),
              ("Japanese moral education documents linked by shared keywords about questions, activities and values", font(SANS_M, 22), lo)], *ext)

    # 共通のしくみで作る教材（stories/）。題名の長さに合わせて文字の大きさを決める（長い題名は S["og"] で改行を入れられる）
    import story_map
    for mod in story_map.modules():
        S = mod.S
        jhs = S.level == "jhs"
        hi, lo, ext = ("#F4F04A", "#C8D2E6", ("jhs",)) if jhs else ("#B8F08F", "#d9e8d0", ())
        og_ja, og_en = getattr(S, "og", (f"「{S.ja}」", f"“{S.en}”"))
        wj, we = max(len(x) for x in og_ja.split("\n")), max(len(x) for x in og_en.split("\n"))
        c = mod.card("ja")
        make("ja", f"moral-maps-{S.slug}.png", c["ring"], c["kws"], "道徳教材つながりマップ・" + ("中学校" if jhs else "小学校"), og_ja, font(SERIF, min(76, 470 // wj)),
             [("指導案・発問・研究", font(SANS, 38), "#ffffff"), (f"{c['n']}件のつながり", font(SANS, 38), hi),
              (f"教育委員会・学校・大学などの公開資料を\nキーワードでつないだ地図（{c['y0']}年〜）", font(SANS_M, 22), lo)], *ext)
        c = mod.card("en")
        make("en", f"moral-maps-{S.slug}-en.png", c["ring"], c["kws"], MM.NAME["en"], og_en, font(SERIF, min(64, 1000 // we)),
             [(f"({S.ro}, {S.school_en})", font(SANS_M, 26), lo), (f"{c['n']} lesson plans & studies, mapped", font(SANS, 30), hi),
              ("Japanese moral education documents linked by shared keywords about questions, activities and values", font(SANS_M, 22), lo)], *ext)


if __name__ == "__main__":
    main()
