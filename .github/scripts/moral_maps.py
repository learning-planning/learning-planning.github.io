"""道徳教材マップ（/moral-maps/・/en/moral-maps/）。2026年12月27日、ご依頼で「研究業績」とは別のコンテンツにした。

道徳の読み物教材ごとに、ウェブで公開されている指導案・実践報告・研究資料を集め、ことばのつながりを地図にする。
- 入口のページ（教材の一覧・マップの見方・どの教材にも共通のキーワードの選び方・資料の扱い）と、教材ごとのマップのページ。
- 教材を足すときは、教材ごとのモジュール（例：tejina_map.py）を作り、下の MATERIALS に1行足す。
- 1つ目の教材「手品師」は、はじめ /tejina-map.html（研究業績の下）に置いていた。旧URLは新しいページへ転送する（REDIRECTS）。
- 見出しのロゴの中央の形は緑の円。同日のご依頼でメニュー（ヘッダー・トップのページ案内）にも入れた（content.py の UI の nav）。
"""

HUB = {"ja": "/moral-maps/", "en": "/en/moral-maps/"}
MARK = ("c", "var(--c3)", "#37790A")
NAME = {"ja": "道徳教材マップ", "en": "Moral Story Maps"}
# 旧URL → 新URL（?p= などの続きもそのまま渡す）
REDIRECTS = {"/tejina-map.html": "/moral-maps/tejina.html", "/en/tejina-map.html": "/en/moral-maps/tejina.html"}


def _materials():
    import tejina_map
    return [tejina_map]


TX = {
    "ja": dict(
        en="Moral Story Maps", h1="道徳教材マップ",
        title="道徳教材マップ｜道徳の読み物教材ごとの指導案・研究資料のつながり｜一般社団法人ラーニング・プランニング研究所",
        desc="道徳の読み物教材ごとに、全国の教育委員会・学校・大学などが公開している指導案・実践報告・研究資料を集め、発問・活動・価値のとらえ方などのことばのつながりを地図にしています。",
        lead="道徳の読み物教材ごとに、全国の教育委員会・教育センター・学校・大学などがインターネットで公開している指導案・実践報告・研究資料を集め、そのつながりを地図にしました。教材は順に増やしていきます。",
        pick_h="教材から選ぶ", btn="マップを見る", stats=["件の資料", "のキーワード", "年から"],
        how_h="マップの見方",
        how=["点は資料です。点の中の数字は資料の番号。点を押すたびに、その資料とほかの資料をつなぐキーワードがひとつ見つかります。",
             "キーワードを押すと、そのことばでつながる資料と、そのことばの「中心文献」（★）が出ます。",
             "「ことばを入れる」で好きなことばを入れると、そのことばが出てくる資料とつながり、CiNii Research で見つけた研究が右どなりの「別の宇宙」に出ます。",
             "資料を選んで「さらに読む文献」を押すと、その資料を中心にした宇宙で、関連する研究を「同じ分野」と「分野をまたぐ」に分けて見られます。",
             "マップの上の「期間」で、すべての年の資料を見るか、年代を区切って（たとえば2018年以降、1990年から2010年まで）見るかを選べます。"],
        rule_h="キーワードの選び方（どの教材にも共通）",
        rule=["つながりに使うのは、資料によって使ったり使わなかったりする「分かれ目のことば」です。どの教材にも当てはまる5つの観点で分けています：授業の考え方／授業の方法（発問・場面）／学習活動・道具／価値のとらえ方／教材研究・研究の論点。",
              "次の「前提のことば」は、つながりには使いません（読み取りには残し、「ことばを入れる」では探せます）：資料を集めた条件（教材名・話の筋）、内容項目、制度・様式のことば（道徳科・学習指導要領・指導案の評価の欄など）、学習指導要領の目標の文言（多面的・多角的）、その教材の定番（読み取れた資料の7割以上に出てくることば）。",
              "中心文献は、引用の数や発行元の格ではなく、資料のことばから選びます。題名しか読めなかった資料は、中心文献にもおすすめにもしません。"],
        data_h="資料の扱いについて",
        data=["資料の本文は載せていません。題名・発行元・元の資料へのリンクと、研究所が読み取った特徴・要点だけを載せています。",
              "集めるのは、教育委員会・教育センター・学校・大学・教科書会社・研究会などが公開している資料と、論文です。論文は、道徳の時間が特設された1958年以降のすべてを対象に、CiNii Research と J-STAGE を教材名で検索して集めます（本文で教材に触れている論文は、道徳教育の論文とわかるものだけ）。Wikipedia・note・個人のブログ・SNS などは入れていません。",
              "読み取りには AI を使っており、誤りがありえます。授業や研究に使うときは、元の資料で確かめてください。"],
        home_p="道徳の読み物教材ごとに、全国で公開されている指導案や研究資料を集め、ことばのつながりを地図にしています。",
        home_btn="道徳教材マップへ"),
    "en": dict(
        en="Moral Story Maps", h1="Moral Story Maps",
        title="Moral Story Maps: how lesson plans on Japanese moral education stories connect | Learning Planning Institute",
        desc="For each reading used in Japanese moral education, we gather lesson plans, practice reports and studies published online across Japan and map how they connect through shared words about questions, activities and ways of reading the value.",
        lead="Japanese moral education is taught with short stories. For each story, we gather the lesson plans, practice reports and studies that boards of education, schools and universities across Japan have put online, and map how they connect. More stories will be added over time.",
        pick_h="Choose a story", btn="Open the map", stats=["documents", "keywords", "from"],
        how_h="How to read a map",
        how=["Each dot is a document; the number in it is the document’s number. Each time you tap a dot, one keyword that links it to other documents is found.",
             "Tap a keyword to see the documents it links and its own key document (★).",
             "With “Type a word”, any word you enter links to the documents that use it, and studies found on CiNii Research appear in the parallel universe to the right.",
             "Select a document and tap “More to read” to move to a universe centered on it, where related studies are split into “same field” and “across fields.”",
             "Use “Years” above the map to see documents from all years, or only from a period you choose (for example, 2018 onward, or 1990 to 2010)."],
        rule_h="How keywords are chosen (the same for every story)",
        rule=["Links use “dividing words”: words that some documents use and others do not. They are sorted into five lenses that fit any story: the view of the lesson; lesson methods (questions and scenes); activities and tools; ways of reading the value; and issues in research on the story.",
              "“Shared premises” are not used for links (they stay in the readings and can still be searched with “Type a word”): the conditions we gathered by (the story’s title and plot), the content item, words from the system and lesson-plan forms (the moral education subject, the Course of Study, the assessment section), the wording of the Course of Study’s aims, and the story’s standard features (words found in 70% or more of the documents we could read).",
              "Key documents are chosen from the words of the documents, not from citation counts or the publisher’s standing. Documents we could read only by title are never key documents or recommendations."],
        data_h="About the documents",
        data=["We do not reproduce any document. We show only its title, publisher and a link to the original, with the features and points we read from it.",
              "We gather documents published by boards of education, education centers, schools, universities, textbook publishers and study groups, plus papers: for every year since 1958, when moral education became a weekly lesson, we search CiNii Research and J-STAGE for the story’s title (papers that only mention it in their text are included when they are clearly about moral education). Wikipedia, note, personal blogs and social media are left out.",
              "The readings were made with AI and may contain errors. Please check the original before using it in teaching or research. Documents are in Japanese; titles here are our translations."],
        home_p="For each story used in Japanese moral education, we map how the lesson plans and studies published online across Japan connect.",
        home_btn="Go to Moral Story Maps"),
}


def _mini(card):
    """教材のカードに描く小さな図（飾り）：輪に並んだ資料の点と、まん中のキーワード。"""
    import math
    ring, kws = card["ring"], card["kws"]
    n = len(ring)
    cx, cy, rx, ry = 170, 95, 140, 72
    pts = [(cx + rx * math.cos(-math.pi / 2 + i * 2 * math.pi / n), cy + ry * math.sin(-math.pi / 2 + i * 2 * math.pi / n), c) for i, c in enumerate(ring)]
    kp = [(cx + (i - (len(kws) - 1) / 2) * 44, cy + (12 if i % 2 else -12), c) for i, c in enumerate(kws)]
    ls = "".join(f'<line x1="{kp[i % len(kp)][0]:.0f}" y1="{kp[i % len(kp)][1]:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="{kp[i % len(kp)][2]}" stroke-opacity=".45" stroke-width="1.3"/>'
                 for i, (x, y, _c) in enumerate(pts) if i % 2 == 0)
    ns = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.5" fill="#1d1714" stroke="{c}" stroke-width="2.4"/>' for x, y, c in pts)
    ks = "".join(f'<rect x="{x - 18:.0f}" y="{y - 7:.0f}" width="36" height="14" rx="7" fill="{c}" fill-opacity=".25" stroke="{c}"/>' for x, y, c in kp)
    return f'<svg class="rs-mini" viewBox="0 0 340 190" aria-hidden="true">{ls}{ks}{ns}</svg>'


def _card(lang, H, mod, t):
    ja = lang == "ja"
    j = H.jp if ja else H.esc
    c = mod.card(lang)
    st = t["stats"]
    stats = (f'<span class="mm-st"><b>{c["n"]}</b>{st[0]} ・ <b>{c["kw"]}</b>{st[1]} ・ <b>{c["y0"]}</b>{st[2]}</span>' if ja else
             f'<span class="mm-st"><b>{c["n"]}</b> {st[0]} · <b>{c["kw"]}</b> {st[1]} · {st[2]} <b>{c["y0"]}</b></span>')
    return (f'<a class="rs-mapcard mm-card" href="{c["path"]}">{_mini(c)}<span class="rs-mc-t"><span class="en">{H.esc(c["en"])}</span>'
            f'<b>{j(c["h"])}</b><span>{j(c["p"])}</span>{stats}</span><span class="pill light">{H.esc(t["btn"])} →</span></a>')


def _hub(lang, H, C):
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    crumbs = [("ホーム", "/"), (t["h1"], HUB[lang])] if ja else [("Home", "/en/"), (t["h1"], HUB[lang])]
    body = H.phero(lang, t["en"], j(t["h1"]), j(t["lead"]), *MARK, crumbs)
    cards = "".join(_card(lang, H, m, t) for m in _materials())
    lis = lambda xs: "".join(f"<li>{j(x)}</li>" for x in xs)
    body += f'''<section class="band"><div class="wrap">
<h2 class="mm-h">{j(t["pick_h"])}</h2>
<div class="mm-list">{cards}</div>
</div></section>
<section class="band white"><div class="wrap mm-info">
<div><h2>{j(t["how_h"])}</h2><ul>{lis(t["how"])}</ul></div>
<div><h2>{j(t["rule_h"])}</h2><ul>{lis(t["rule"])}</ul></div>
<div><h2>{j(t["data_h"])}</h2><ul>{lis(t["data"])}</ul></div>
</div></section>'''
    items = [{"@type": "ListItem", "position": i + 1, "url": C.SITE_URL + m.card(lang)["path"], "name": m.card(lang)["h"]} for i, m in enumerate(_materials())]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "url": C.SITE_URL + HUB[lang], "inLanguage": lang,
          "description": t["desc"], "mainEntity": {"@type": "ItemList", "itemListElement": items}}
    return dict(path=HUB[lang], alt=HUB["en" if ja else "ja"], title=t["title"], desc=t["desc"], body=body, crumbs=crumbs, ld=[H.ld_org(lang), ld])


def home_band(lang, H):
    """トップページの欄（ピックアップのあと）。"""
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    cards = "".join(_card(lang, H, m, t) for m in _materials())
    return f'''<section class="band white mm-home" aria-labelledby="mm-h"><div class="wrap">
<div class="sec-head"><span class="en">Moral Story Maps</span><h2 id="mm-h">{j(t["h1"])}</h2><p>{j(t["home_p"])}</p></div>
<div class="mm-list">{cards}</div>
<p class="btn-row mm-more"><a class="btn" href="{HUB[lang]}">{H.esc(t["home_btn"])} →</a></p>
</div></section>'''


def redirect_html(old, new, canonical):
    """旧URLから新しいページへ（?p= などの続きもそのまま渡す）。"""
    return (f'<!DOCTYPE html><html lang="{"en" if old.startswith("/en/") else "ja"}"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{canonical}"><meta name="robots" content="noindex">'
            f'<script>location.replace("{new}"+location.search+location.hash)</script>'
            f'<meta http-equiv="refresh" content="0; url={new}"></head><body><p><a href="{new}">{new}</a></p></body></html>')


def pages(lang, H, C):
    out = [_hub(lang, H, C)]
    for m in _materials():
        out += m.pages(lang, H, C)
    return out
