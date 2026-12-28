"""YouTube チャンネルの紹介（2026年12月28日、ご依頼「ホームページに YouTube チャンネルの紹介コーナーを。YouTube のコンテンツも入れて」）。

- ページ：/videos.html・/en/videos.html（チャンネルの紹介と、分野ごとの動画）。トップページにも欄（home_band）。フッターのサイトマップからリンク。
- 動画の一覧：ビルドのときにチャンネルの RSS（公開中の新しい15本までが載る。限定公開・非公開は載らない）を読み、
  content/youtube.json（分野・日英のペア・英語版の題と説明・長さ・関連ページ、RSS が読めないときの控え）と合わせる。
  新しく公開した動画は、何もしなくても日本語版に出る（分野は題・説明のことばから決める）。英語の動画は英語版にも出る。
  日本語の長い動画を英語版に出すには、content/youtube.json に title_en・blurb_en を書く（note の記事の英訳と同じ考え方）。
- 再生：サムネイルを押すと、その場で YouTube のプライバシー強化モード（youtube-nocookie.com）のプレーヤーを読み込む（assets/main.js の [data-yt]）。
  押すまでは YouTube のプレーヤーは読み込まない（サムネイルの画像だけ i.ytimg.com から）。サイトポリシーに説明（policy()）。
"""
import json
import pathlib
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "content" / "youtube.json"
CHANNEL_ID = "UCNTMHJf-t5wpfDOxrtpLMdg"
HANDLE = "@image-visualize-project"
CHANNEL = "https://www.youtube.com/" + HANDLE
SUBSCRIBE = CHANNEL + "?sub_confirmation=1"
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL_ID
PATHS = {"ja": "/videos.html", "en": "/en/videos.html"}
MAPS = {"tejina": {"ja": "/moral-maps/tejina.html", "en": "/en/moral-maps/tejina.html"}}
JST = timezone(timedelta(hours=9))
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "media": "http://search.yahoo.com/mrss/"}

# 分野（チャンネルのバナーのタグと同じ3つ・同じ色）
THEMES = {
    "iro": dict(ja="「色と形」の紹介", en="Color & Shape", color="#EB5F0A",
                p_ja="頭の中のイメージを色と形で描き、ことばにしていく学び「色と形」を、授業の様子や子どもの作品で紹介します。",
                p_en="See Color & Shape in action: classroom footage and student work, showing how images become words."),
    "note": dict(ja="note の記事の解説", en="Essays from note", color="#16807A",
                 p_ja="理事の宮本浩紀が note に書いた、教育・哲学・AI・仕事・生きることについての記事を、動画で解説します。",
                 p_en="Hiroki Miyamoto talks through his essays on education, philosophy, AI, work and life, first written on note (in Japanese)."),
    "moral": dict(ja="道徳科の授業づくり", en="Moral education lessons", color="#660AAA",
                  p_ja="道徳の読み物教材と「色と形」を使った授業を紹介します。教材ごとの指導案・研究のつながりは「道徳教材マップ」で。",
                  p_en="Moral education lessons using Japanese reading materials and Color & Shape. For lesson plans and studies on each story, see Moral Story Maps."),
}

TX = {
    "ja": dict(title="YouTube チャンネル「イメージでアタマの中が見える化プロジェクト」｜「色と形」・note の解説・道徳科の授業づくりの動画｜一般社団法人ラーニング・プランニング研究所",
               desc="一般社団法人ラーニング・プランニング研究所の YouTube チャンネル「イメージでアタマの中が見える化プロジェクト」。思考ツール「色と形」の紹介、note の記事の解説、道徳科の授業づくりの動画を、このページでそのまま見られます。",
               en="YouTube", h1="YouTube チャンネル",
               lead="「色と形」の紹介、note の記事の解説、道徳科の授業づくり。研究所の理事 宮本浩紀が、動画でお届けしています。",
               chan="イメージでアタマの中が見える化プロジェクト",
               chan_p="「ことばにならない想いを、見えるかたちに。」思考ツール「色と形」と、教育・哲学・AI・仕事・生きることを、ショート動画と長い動画で。",
               open="チャンネルを見る", sub="チャンネル登録", all="動画の一覧へ", new="新着の動画", longs="動画", shorts="ショート",
               short="ショート", play="再生", en_ver="English version", map="この教材のつながりマップ",
               how="サムネイルを押すと、このページの中で再生します（YouTube のプライバシー強化モード）。YouTube で見るときは題名を押してください。",
               home_h="動画で見る「色と形」", home_p="授業の様子、子どもの作品、note の記事の解説。YouTube チャンネルで、ショート動画と長い動画を公開しています。",
               crumbs=[("ホーム", "/"), ("YouTube チャンネル", "/videos.html")], foot="YouTube チャンネル"),
    "en": dict(title="YouTube: The Image Visualization Project | Color & Shape, moral education lessons and essays | Learning Planning Institute",
               desc="Videos from the Learning Planning Institute’s YouTube channel, The Image Visualization Project: Color & Shape in Japanese classrooms, moral education lessons, and essays on education, philosophy and AI. Watch them right here.",
               en="YouTube", h1="Our YouTube channel",
               lead="Color & Shape in Japanese classrooms, moral education lessons, and essays on education and AI, presented by our director Hiroki Miyamoto.",
               chan="The Image Visualization Project",
               chan_p="Making what’s in your head visible. Shorts and longer videos on Color & Shape, and on education, philosophy, AI, work and life. Many Shorts are in English.",
               open="Visit the channel", sub="Subscribe", all="See all videos", new="Latest videos", longs="Videos", shorts="Shorts",
               short="Short", play="Play", en_ver="", map="Story map for this lesson",
               how="Press a thumbnail to play the video on this page (YouTube’s privacy-enhanced mode). Press the title to watch on YouTube.",
               home_h="Watch Color & Shape", home_p="Classroom footage, student work and short explainers. Shorts and longer videos on our YouTube channel.",
               crumbs=[("Home", "/en/"), ("YouTube", "/en/videos.html")], foot="YouTube channel"),
}

PLAY = '<span class="play"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4l14 8-14 8z"/></svg></span>'


# ---------------------------------------------------------------- 動画の一覧
def _snapshot():
    try:
        return json.loads(DATA.read_text(encoding="utf-8")).get("videos", [])
    except Exception as e:
        print("youtube: content/youtube.json unreadable:", e)
        return []


def _clean(title):
    return re.sub(r"(\s*#\S+)+\s*$", "", (title or "").strip())  # 題の最後の #shorts などは表示しない


def _theme_of(title, desc):
    t = (title or "") + " " + (desc or "")
    if re.search(r"道徳|moral", title or "", re.I):
        return "moral"
    if re.search(r"note\.com/mild_rue1780|noteの記事|note essay", t, re.I):
        return "note"
    return "iro"


def _first_line(desc, n=110):
    for line in (desc or "").splitlines():
        line = line.strip()
        if line and not line.startswith(("▶", "▼", "#", "http", "《", "◆", "※")):
            return line if len(line) <= n else line[:n - 1] + "…"
    return ""


def _feed():
    """チャンネルの RSS。読めなければ None。"""
    try:
        req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (site builder for the channel owner)"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
    except Exception as e:
        print("youtube RSS unavailable:", e)
        return None
    out = []
    for e in root.findall("a:entry", NS):
        vid = e.findtext("yt:videoId", namespaces=NS)
        if not vid:
            continue
        link = (e.find("a:link[@rel='alternate']", NS).get("href") if e.find("a:link[@rel='alternate']", NS) is not None else "")
        g = e.find("media:group", NS)
        desc = (g.findtext("media:description", default="", namespaces=NS) if g is not None else "") or ""
        out.append(dict(id=vid, title=_clean(e.findtext("a:title", default="", namespaces=NS)), published=e.findtext("a:published", default="", namespaces=NS),
                        kind="short" if "/shorts/" in link else "long", desc=desc))
    print(f"youtube RSS: {len(out)} videos")
    return out


_CACHE = None


def videos():
    """公開中の動画（新しい順）。RSS が読めたら RSS を正とし、content/youtube.json の情報を足す。"""
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    snap = {v["id"]: dict(v, title=_clean(v.get("title"))) for v in _snapshot()}
    feed = _feed()
    if not feed:
        res = list(snap.values())
    else:
        res, seen = [], set()
        for f in feed:
            base = snap.get(f["id"])
            if base is None:
                lang = "ja" if re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", f["title"]) else "en"
                base = dict(id=f["id"], kind=f["kind"], lang=lang, theme=_theme_of(f["title"], f["desc"]), blurb=_first_line(f["desc"]))
                print(f"youtube: not in content/youtube.json yet: {f['id']}\t{f['title']}（分野は {base['theme']} と判断）")
                if lang == "ja" and f["kind"] == "long":
                    print(f"youtube: no English title yet for {f['id']}\t{f['title']}")
            v = dict(base, title=f["title"] or base.get("title", ""), published=f["published"] or base.get("published", ""), kind=f["kind"])
            res.append(v)
            seen.add(f["id"])
        # RSS には新しい15本までしか載らない。それより古い動画は、控えから残す（RSS の期間内なのに載っていない動画は、非公開になったとみて出さない）
        oldest = min((f["published"] for f in feed if f["published"]), default="")
        for v in snap.values():
            if v["id"] not in seen and len(feed) >= 15 and v.get("published", "") < oldest:
                res.append(v)
    res.sort(key=lambda v: v.get("published", ""), reverse=True)
    _CACHE = res
    return res


def for_lang(lang):
    """そのページに出す動画。日本語版＝日本語の動画（英語の動画は、日本語のペアがないものだけ）。
    英語版＝英語の動画と、英訳（title_en）のある日本語の長い動画（英語のペアがあるものは英語のほうを出す）。"""
    vs = videos()
    ids = {v["id"] for v in vs}
    if lang == "ja":
        return [v for v in vs if v["lang"] == "ja" or not (v.get("pair") in ids)]
    return [v for v in vs if v["lang"] == "en" or (v.get("title_en") and not (v.get("pair") in ids))]


# ---------------------------------------------------------------- 表示
def watch_url(v):
    return ("https://www.youtube.com/shorts/" if v["kind"] == "short" else "https://www.youtube.com/watch?v=") + v["id"]


def _date(iso, lang):
    try:
        d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(JST).date()
    except Exception:
        return ""
    return f"{d.year}年{d.month}月{d.day}日" if lang == "ja" else f"{d.day} {d.strftime('%b')} {d.year}"


def _title(v, lang):
    return v.get("title_en") if lang == "en" and v["lang"] == "ja" and v.get("title_en") else v.get("title", "")


def _blurb(v, lang):
    return v.get("blurb_en") if lang == "en" and v["lang"] == "ja" else v.get("blurb", "")


def card(v, lang, H, heading="h3"):
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    title = _title(v, lang)
    th = THEMES.get(v.get("theme"), THEMES["iro"])
    badge = t["short"] if v["kind"] == "short" else (v.get("duration") or "")
    meta = [x for x in (_date(v.get("published", ""), lang), th[lang]) if x]
    if not ja and v["lang"] == "ja":
        meta.append("in Japanese")
    links = []
    if v.get("map") in MAPS:
        links.append(f'<a href="{MAPS[v["map"]][lang]}">{H.esc(t["map"])} →</a>')
    if ja and v.get("pair"):
        pv = next((x for x in videos() if x["id"] == v["pair"] and x["lang"] == "en"), None)
        if pv:
            links.append(f'<a href="{watch_url(pv)}" target="_blank" rel="noopener" lang="en">{t["en_ver"]} ↗</a>')
    if ja and v["lang"] == "en":
        meta.append("英語")
    blurb = _blurb(v, lang)
    badge_html = f'<span class="yt-badge">{H.esc(badge)}</span>' if badge else ""
    return (f'<article class="ytc ytc-{v["kind"]}" style="--k:{th["color"]}">'
            f'<div class="yt"><a class="yt-play" href="{watch_url(v)}" data-yt="{v["id"]}" target="_blank" rel="noopener" '
            f'aria-label="{H.esc(t["play"])}：{H.esc(title)}">'
            f'<img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">'
            f'{PLAY}{badge_html}</a></div>'
            f'<{heading} class="ytc-t"><a href="{watch_url(v)}" target="_blank" rel="noopener">{j(title)}</a></{heading}>'
            f'<p class="ytc-m">{H.esc(" · ".join(meta))}</p>'
            + (f'<p class="ytc-d">{j(blurb)}</p>' if blurb else "")
            + (f'<p class="ytc-l">{" ".join(links)}</p>' if links else "")
            + "</article>")


def _grid(vs, lang, H, kind):
    if not vs:
        return ""
    return f'<div class="yt-grid yt-{kind}s">' + "".join(card(v, lang, H) for v in vs) + "</div>"


def _channel_box(lang, H):
    t = TX[lang]
    j = H.jp if lang == "ja" else H.esc
    tags = "".join(f'<li style="--k:{th["color"]}">{H.esc(th[lang])}</li>' for th in THEMES.values())
    return (f'<div class="yt-chan"><span class="yt-chan-mark">{H.logo_mark("yt-mk", "84px")}</span>'
            f'<div><p class="yt-chan-n">{j(t["chan"])}</p><p class="yt-chan-h">{HANDLE}</p><ul class="yt-tags">{tags}</ul>'
            f'<p class="yt-chan-p">{j(t["chan_p"])}</p>'
            f'<p class="btn-row"><a class="btn" href="{CHANNEL}" target="_blank" rel="noopener">{H.esc(t["open"])} ↗</a>'
            f'<a class="btn btn-sub" href="{SUBSCRIBE}" target="_blank" rel="noopener">{H.esc(t["sub"])} ↗</a></p></div></div>')


def _iso_dur(d):
    try:
        parts = [int(x) for x in d.split(":")]
    except Exception:
        return None
    while len(parts) < 3:
        parts.insert(0, 0)
    h, m, s = parts
    return f"PT{h}H{m}M{s}S" if h else f"PT{m}M{s}S"


def _ld(lang, vs, C):
    items = []
    for i, v in enumerate(vs, 1):
        o = {"@type": "VideoObject", "name": _title(v, lang), "description": _blurb(v, lang) or _title(v, lang),
             "thumbnailUrl": [f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"], "uploadDate": v.get("published"),
             "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}", "url": watch_url(v), "inLanguage": v["lang"],
             "publisher": {"@id": C.SITE_URL + "/#org"}}
        if v.get("duration") and _iso_dur(v["duration"]):
            o["duration"] = _iso_dur(v["duration"])
        items.append({"@type": "ListItem", "position": i, "item": o})
    return {"@context": "https://schema.org", "@type": "ItemList", "name": TX[lang]["h1"], "itemListElement": items}


def page(lang, H, C):
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    vs = for_lang(lang)
    body = H.phero(lang, t["en"], t["h1"], j(t["lead"]), "t", "var(--c1)", "#EB5F0A", t["crumbs"])
    body += (f'<section class="band white"><div class="wrap">{_channel_box(lang, H)}'
             f'<p class="yt-how">{j(t["how"])}</p></div></section>')
    for k, th in THEMES.items():
        tv = [v for v in vs if v.get("theme") == k]
        if not tv:
            continue
        tv = [v for v in tv if v["kind"] == "long"] + [v for v in tv if v["kind"] == "short"]  # 長い動画を先に、ショートをその横に
        body += (f'<section class="band{" white" if list(THEMES).index(k) % 2 else ""} yt-theme" id="{k}" style="--k:{th["color"]}" aria-labelledby="yt-{k}"><div class="wrap">'
                 f'<div class="sec-head"><span class="en">{H.esc(th["en"])}</span><h2 id="yt-{k}">{j(th[lang])}</h2><p>{j(th["p_" + lang])}</p></div>'
                 f'<div class="yt-grid yt-row">' + "".join(card(v, lang, H) for v in tv) + "</div></div></section>")
    return dict(path=PATHS[lang], alt=PATHS["en" if ja else "ja"], title=t["title"], desc=t["desc"], body=body, crumbs=t["crumbs"],
                ld=[H.ld_org(lang), _ld(lang, vs, C)])


def pages(lang, H, C):
    return [page(lang, H, C)]


def home_band(lang, H):
    """トップページの欄：チャンネルの紹介と、新しいショート4本。"""
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    shorts = [v for v in for_lang(lang) if v["kind"] == "short"][:4]
    if not shorts:
        return ""
    return (f'<section class="band white yt-home" aria-labelledby="yt-h"><div class="wrap"><div class="yt-hw">'
            f'<div class="sec-head"><span class="en">YouTube</span><h2 id="yt-h">{j(t["home_h"])}</h2><p>{j(t["home_p"])}</p>'
            f'<p class="yt-chan-n sm">{j(t["chan"])}</p>'
            f'<p class="btn-row"><a class="btn" href="{PATHS[lang]}">{H.esc(t["all"])} →</a>'
            f'<a class="btn btn-sub" href="{SUBSCRIBE}" target="_blank" rel="noopener">{H.esc(t["sub"])} ↗</a></p></div>'
            f'<div class="yt-grid yt-shorts">' + "".join(card(v, lang, H) for v in shorts) + "</div></div></div></section>")


def policy(lang):
    """サイトポリシーの「YouTube の動画について」。"""
    if lang == "ja":
        return ('<h3>YouTube の動画について</h3>'
                '<p>本サイトの一部のページ（YouTube チャンネルのページ・トップページなど）では、本法人の YouTube チャンネルの動画を紹介しています。'
                '動画のサムネイル画像は YouTube（Google LLC）の画像サーバーから読み込みます。動画のプレーヤーは、サムネイルを押したときにだけ、'
                'YouTube のプライバシー強化モード（youtube-nocookie.com）で読み込みます。再生した動画の視聴については、Google のプライバシーポリシーが適用されます。</p>')
    return ('<h3>YouTube videos</h3>'
            '<p>Some pages on this site (such as the YouTube page and the home page) show videos from our YouTube channel. '
            'Thumbnail images are loaded from YouTube’s (Google LLC) image servers. The video player loads only when you press a thumbnail, '
            'using YouTube’s privacy-enhanced mode (youtube-nocookie.com). Google’s privacy policy applies to videos you play.</p>')
