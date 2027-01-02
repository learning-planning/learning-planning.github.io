"""道徳教材つながりマップ（/moral-maps/・/en/moral-maps/。2027/1/2 に「道徳教材マップ」から改名）。2026年12月27日、ご依頼で「研究業績」とは別のコンテンツにした。

道徳の読み物教材ごとに、ウェブで公開されている指導案・実践報告・研究資料を集め、ことばのつながりを地図にする。
- 入口のページ（教材の一覧・マップの見方・どの教材にも共通のキーワードの選び方・資料の扱い）と、教材ごとのマップのページ。
- 教材を足すときは、教材ごとのモジュール（例：tejina_map.py）を作り、下の MATERIALS に1行足す。
- 1つ目の教材「手品師」は、はじめ /tejina-map.html（研究業績の下）に置いていた。旧URLは新しいページへ転送する（REDIRECTS）。
- 見出しのロゴの中央の形は緑の円。同日のご依頼でメニュー（ヘッダー・トップのページ案内）にも入れた（content.py の UI の nav）。
"""
from collections import Counter


HUB = {"ja": "/moral-maps/", "en": "/en/moral-maps/"}
MARK = ("c", "var(--c3)", "#37790A")
NAME = {"ja": "道徳教材つながりマップ", "en": "Moral Story Maps"}
# 旧URL → 新URL（?p= などの続きもそのまま渡す）
REDIRECTS = {"/tejina-map.html": "/moral-maps/tejina.html", "/en/tejina-map.html": "/en/moral-maps/tejina.html"}


# 次にマップにしてほしい教材のリクエスト（2026年12月27日、ご依頼）。
# 法人の Google アカウントの無記名の Google フォーム「道徳教材マップ 次の教材リクエスト（ホームページ）」
# （メールアドレスを集めない・ログイン不要・日英併記）。回答はフォームの「回答」タブ。
# 締め切り（日本時間 REQ_UNTIL の終わり）を過ぎると、ページはフォームを隠して「締め切りました」を出す
# （ビルドのときと、ページを開いたときの JS＝main.js の [data-until] の両方）。フォーム自体の受付は、フォームの「回答」タブで止める。
# 次の募集をするときは、REQ_FROM・REQ_UNTIL を変える（フォームの説明の期間も直す）。
REQ_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfIx7M0DP3BWZFzN3cG-O-FdBsazxv4VEFfGt8mWMC3mv3bDA/viewform"
REQ_FROM, REQ_UNTIL = "2026-12-27", "2027-01-10"
REQ_ID = "request"
OG = {"ja": "/assets/img/og/moral-maps.png", "en": "/assets/img/og/moral-maps-en.png"}  # SNS で共有されたときの画像（make_map_og.py）


def date_text(iso, lang):
    """2026-12-27 → 2026年12月27日／27 December 2026"""
    import datetime
    d = datetime.date.fromisoformat(iso)
    return f"{d.year}年{d.month}月{d.day}日" if lang == "ja" else f"{d.day} {d.strftime('%B')} {d.year}"


def _req_until_iso():
    return REQ_UNTIL + "T23:59:59+09:00"


def req_open():
    """ビルドした時点で募集中か（日本時間）。"""
    import datetime
    jst = datetime.timezone(datetime.timedelta(hours=9))
    now = datetime.datetime.now(jst)
    return now <= datetime.datetime.fromisoformat(_req_until_iso())


def _req_dates(lang):
    import datetime
    a, b = (datetime.date.fromisoformat(x) for x in (REQ_FROM, REQ_UNTIL))
    wd = "月火水木金土日"
    if lang == "ja":
        f = lambda d: f"{d.year}年{d.month}月{d.day}日（{wd[d.weekday()]}）"
        return f(a), f(b), f"{b.month}月{b.day}日"
    f = lambda d: d.strftime("%-d %B %Y")
    return f(a), f(b), b.strftime("%-d %B")


REQ_TX = {
    "ja": dict(
        en="Request", h="次にマップにしてほしい教材のリクエスト",
        lead="いまあるマップのほかに、どの教材のつながりマップを見たいですか？　下のフォームから、教材名を教えてください。",
        items=["無記名です。お名前やメールアドレスはうかがいません。",
               "募集期間：{a}〜{b}（2週間）",
               "期間が終わったら集計し、多く寄せられた教材から順に、研究所がマップのページを作ります。集計の結果は、このページでお知らせします。",
               "1回の送信で1つの教材です。いくつもあるときは、くり返し送ってください。",
               "学年・教科書・選んだ理由は、わかる範囲で大丈夫です。"],
        tab="フォームを新しいタブで開く ↗", ftitle="次にマップにしてほしい教材のリクエスト（フォーム）",
        closed="募集は締め切りました。ご協力ありがとうございました。集計の結果と新しいマップは、このページでお知らせします。",
        chip="次にマップにしてほしい教材を募集中（{c}まで・無記名）", chip_go="リクエストする →"),
    "en": dict(
        en="Request", h="Request the next story map",
        lead="Which moral education story would you like to see mapped next? Tell us with the form below.",
        items=["The form is anonymous: we do not ask for your name or email address.",
               "Requests are open from {a} to {b} (two weeks, Japan time).",
               "When the period ends, we will count the requests and build maps for the most requested stories first. We will post the results on this page.",
               "One story per response. If you have more than one, please send the form again.",
               "Grade, textbook and your reason are optional. The form is in Japanese and English, and story titles can be in either."],
        tab="Open the form in a new tab ↗", ftitle="Request form for the next story map",
        closed="Requests are now closed. Thank you for taking part. We will post the results and the new maps on this page.",
        chip="Which story should we map next? Requests open until {c} (anonymous)", chip_go="Make a request →"),
}


def request_band(lang, H):
    """入口のページの「次にマップにしてほしい教材」の欄（フォームを埋め込む）。"""
    ja = lang == "ja"
    t = REQ_TX[lang]
    j = H.jp if ja else H.esc
    a, b, _c = _req_dates(lang)
    lis = "".join(f"<li>{j(x.format(a=a, b=b))}</li>" for x in t["items"])
    op = req_open()
    form = (f'<div class="mm-req-form"><div class="formwrap mm-form"><iframe src="{REQ_FORM}?embedded=true" title="{H.esc(t["ftitle"])}" loading="lazy">'
            f'{"読み込んでいます…" if ja else "Loading…"}</iframe></div>'
            f'<p class="note"><a href="{REQ_FORM}" target="_blank" rel="noopener">{H.esc(t["tab"])}</a></p></div>') if op else ""
    return f'''<section class="band white mm-req{"" if op else " closed"}" id="{REQ_ID}" data-until="{_req_until_iso()}" aria-labelledby="mm-req-h"><div class="wrap">
<div class="sec-head"><span class="en">{t["en"]}</span><h2 id="mm-req-h">{j(t["h"])}</h2><p class="mm-req-lead">{j(t["lead"])}</p></div>
<div class="mm-req-in"><ul class="mm-req-list">{lis}</ul>{form}</div>
<p class="mm-req-closed">{j(t["closed"])}</p>
</div></section>'''


def request_chip(lang, H):
    """教材のページ・トップの欄に出す、募集のお知らせ（募集中だけ。締め切りのあとは JS が隠す）。"""
    if not req_open():
        return ""
    ja = lang == "ja"
    t = REQ_TX[lang]
    j = H.jp if ja else H.esc
    _a, _b, c = _req_dates(lang)
    return (f'<p class="mm-chip" data-until="{_req_until_iso()}"><a href="{HUB[lang]}#{REQ_ID}"><b>{j(t["chip"].format(c=c))}</b>'
            f'<span>{H.esc(t["chip_go"])}</span></a></p>')


# 資料をしぼる（2026年12月28日、ご依頼）：マップの上の「資料の種類」の2つのまとまり。どの教材も、資料の種類（日本語の kind）でここに分ける。
# 「論文は要らない、指導案と授業の資料だけでマップを見たい」という人のため。雑誌記事は、授業の実践を紹介する教育雑誌の記事なので授業の資料に入れる。
KIND_GROUPS = {
    "lesson": dict(ja="指導案・授業の資料", en="Lesson plans & classroom materials",
                   kinds=("指導案", "実践報告", "指導資料集", "教師用指導書", "雑誌記事")),
    "study": dict(ja="論文・研究・解説", en="Papers, studies & commentary",
                  kinds=("研究論文", "研究報告書の要旨", "解説・コラム", "座談会", "書評")),
}


def kind_group(kind_ja):
    for g, v in KIND_GROUPS.items():
        if kind_ja in v["kinds"]:
            return g
    return "study"


def add_facets(docs, all_docs, groups, gof, lab, opts):
    """条件を重ねてさがす（2027/1/2 ご依頼）：期間・資料の種類・発行元に、キーワード（全部あてはまる資料だけ）と「文部科学省だけ」を重ねられるようにする。
    docs[].fq＝読み取った特徴 {code: 2 中心に扱う／1 触れている}（前提のことばもふくむ）、docs[].mx＝文部科学省の資料。動きは assets/research.js の pubBar()。"""
    raw = {d["id"]: d for d in all_docs}
    for x in docs:
        d = raw[x["id"]]
        x["fq"] = {k: v for k, v in d["f"].items() if k in gof}
        if d["org"].startswith("文部科学省"):
            x["mx"] = 1
    used = {k for x in docs for k in x["fq"]}
    opts["facets"] = [dict(id=g, label=v["label"], color=v["color"], items=[[c, lab(c)] for c in v["ids"] if c in used]) for g, v in groups.items()]


def kind_groups_opt(lang):
    return {g: dict(label=v[lang]) for g, v in KIND_GROUPS.items()}


# 学校段階ごとのデザイン（2027年1月2日、ご依頼）：小学校の教材は「手品師」の色と輪の並び、中学校の教材は「二通の手紙」の色と星座の並び。
# 中学校の型では、小学校の型で使った色（資料の点・キーワード・中心文献・入れたことば・線・空）をひとつも使わない。確かめるのは check_level_colors()。
# 教材のモジュールは LEVEL（"es"／"jhs"）を持つ（なければ小学校）。中学校の教材を足すときは nitsuu_map.py をもとにし、TYPES の色と opts の layout・theme をそろえる。
LEVELS = {
    "es": dict(ja="小学校の教材", en="Elementary school stories", grades=(1, 2, 3, 4, 5, 6), g_en=0),
    "jhs": dict(
        ja="中学校の教材", en="Junior high school stories", grades=(1, 2, 3), g_en=6,  # 英語では Grade 7〜9
        fields={"board": "#F4F04A", "school": "#FF3DC8", "fuzoku": "#FF2E63", "company": "#00C8FF", "univ": "#6A63FF", "group": "#00D68A"},
        groups={"view": "#E24BFF", "method": "#EFE000", "act": "#00C8FF", "value": "#00E58F", "study": "#C8D2E6"},
        theme=dict(star="#FFFFFF", user="#D5FF4A", same="#F4F04A", cross="#E24BFF", ext="#DDE3EE", warp="#00C8FF",
                   sky=["#0d1017", "#000000"], sky2=["#06222b", "#000507"], tint="rgba(226,236,255,", solid=True)),
}


def level_of(mod):
    return getattr(mod, "LEVEL", "es")


def _materials():
    import kabocha_map
    import nitsuu_map
    import tejina_map
    import uraniwa_map
    import story_map  # データと設定だけで作る教材（stories/）
    ms = [tejina_map, kabocha_map, uraniwa_map, nitsuu_map] + story_map.modules()
    return sorted(ms, key=lambda m: (list(LEVELS).index(level_of(m)), m.GRADES[0]))  # 小学校→中学校、学年の順


TX = {
    "ja": dict(
        en="Moral Story Maps", h1="道徳教材つながりマップ",
        title="道徳教材つながりマップ｜道徳の読み物教材ごとの指導案・研究資料のつながり｜一般社団法人ラーニング・プランニング研究所",
        desc="道徳の読み物教材ごとに、全国の教育委員会・学校・大学などが公開している指導案・実践報告・研究資料を集め、発問・活動・価値のとらえ方などのことばのつながりを地図にしています。",
        lead="道徳の読み物教材ごとに、全国の教育委員会・教育センター・学校・大学などがインターネットで公開している指導案・実践報告・研究資料を集め、そのつながりを地図にしました。教材は順に増やしていきます。",
        pick_h="マップを選ぶ", by_story="教材から選ぶ", by_item="内容項目から選ぶ", item_l="内容項目", item_all="すべて", item_none="この内容項目のマップは、まだありません。",
        item_n="内容項目を押すと、その内容項目の教材だけになります。小学校と中学校で名前のちがう内容項目もあります。教科書によって、同じ教材でも内容項目がちがうことがあります。",
        grade_l="学年で選ぶ", grade_n="学年を押すと、その学年の教材だけになります。うすい色の学年は、これから教材を足していきます。", btn="マップを見る", stats=["件の資料", "のキーワード", "年から"],
        how_h="マップの見方",
        how=["点は資料です。小学校の教材と中学校の教材で、点の色と並べ方を分けています。点の中の数字は資料の番号。点を押すたびに、その資料とほかの資料をつなぐキーワードがひとつ見つかります。",
             "キーワードを押すと、そのことばでつながる資料と、そのことばの「中心文献」（★）が出ます。",
             "「ことばを入れる」で好きなことばを入れると、そのことばが出てくる資料とつながり、CiNii Research で見つけた研究が右どなりの「別の宇宙」に出ます。",
             "資料を選んで「さらに読む文献」を押すと、その資料を中心にした宇宙で、関連する研究を「同じ分野」と「分野をまたぐ」に分けて見られます。",
             "マップの上の「期間」で、すべての年の資料を見るか、年代を区切って（たとえば2018年以降、1990年から2010年まで）見るかを選べます。",
             "マップの上の「条件を重ねてさがす」では、期間・資料の種類・発行元に、「役割演技」などのキーワードも重ねられます。いくつ選んでもよく、全部にあてはまる資料が一覧に出て、全体マップの中で光ります。「あてはまる資料だけ」に切りかえると、その資料だけでマップを作りなおします。",
             "そのうち資料の種類（指導案・授業の資料／論文・研究・解説）や発行元（点の色：教育委員会・学校・教科書会社・大学など）も選べます。たとえば「指導案・授業の資料」と「あてはまる資料だけ」を選べば、論文を除いた授業の資料だけのつながりが見られます。"],
        rule_h="キーワードの選び方（どの教材にも共通）",
        rule=["つながりに使うのは、資料によって使ったり使わなかったりする「分かれ目のことば」です。どの教材にも当てはまる5つの観点で分けています：授業の考え方／授業の方法（発問・場面）／学習活動・道具／価値のとらえ方／教材研究・研究の論点。",
              "次の「前提のことば」は、つながりには使いません（読み取りには残し、「ことばを入れる」では探せます）：資料を集めた条件（教材名・話の筋）、内容項目、制度・様式のことば（道徳科・学習指導要領・指導案の評価の欄など）、学習指導要領の目標の文言（多面的・多角的）、その教材の定番（読み取れた資料の7割以上に出てくることば）。",
              "中心文献は、引用の数や発行元の格ではなく、資料のことばから選びます。題名しか読めなかった資料は、中心文献にもおすすめにもしません。"],
        data_h="資料の扱いについて",
        data=["資料の本文は載せていません。題名・発行元・元の資料へのリンクと、研究所が読み取った特徴・要点だけを載せています。",
              "集めるのは、教育委員会・教育センター・学校・大学・教科書会社・研究会などが自分で公開していて、だれでもウェブで読める資料と、論文です（無断で転載されたものは入れません）。論文は、道徳の時間が特設された1958年以降のすべてを対象に、CiNii Research と J-STAGE を教材名で検索して集めます（本文で教材に触れている論文は、道徳教育の論文とわかるものだけ）。Wikipedia・note・個人のブログ・SNS などは入れていません。",
              "読み取りには AI を使っており、誤りがありえます。授業や研究に使うときは、元の資料で確かめてください。"],
        home_p="道徳の読み物教材ごとに、全国で公開されている指導案や研究資料を集め、ことばのつながりを地図にしています。",
        home_btn="道徳教材つながりマップへ"),
    "en": dict(
        en="Moral Story Maps", h1="Moral Story Maps",
        title="Moral Story Maps: how lesson plans on Japanese moral education stories connect | Learning Planning Institute",
        desc="For each reading used in Japanese moral education, we gather lesson plans, practice reports and studies published online across Japan and map how they connect through shared words about questions, activities and ways of reading the value.",
        lead="Japanese moral education is taught with short stories. For each story, we gather the lesson plans, practice reports and studies that boards of education, schools and universities across Japan have put online, and map how they connect. More stories will be added over time.",
        pick_h="Choose a map", by_story="By story", by_item="By content item", item_l="Content items", item_all="All", item_none="There are no maps for this content item yet.",
        item_n="Japan’s Course of Study sets “content items,” the values lessons deal with. Tap one to see only its stories. Some items have different names in elementary and junior high school, and textbooks sometimes place the same story under different items.",
        grade_l="Choose a grade", grade_n="Tap a grade to see only its stories. Stories for the pale grades will be added over time.", btn="Open the map", stats=["documents", "keywords", "from"],
        how_h="How to read a map",
        how=["Each dot is a document. Elementary and junior high school stories use different dot colors and layouts. The number in a dot is the document’s number. Each time you tap a dot, one keyword that links it to other documents is found.",
             "Tap a keyword to see the documents it links and its own key document (★).",
             "With “Type a word”, any word you enter links to the documents that use it, and studies found on CiNii Research appear in the parallel universe to the right.",
             "Select a document and tap “More to read” to move to a universe centered on it, where related studies are split into “same field” and “across fields.”",
             "Use “Years” above the map to see documents from all years, or only from a period you choose (for example, 2018 onward, or 1990 to 2010).",
             "“Combine conditions” above the map lets you add keywords such as “Role-play” to years, types and publishers. Choose as many as you like: documents that match them all are listed and light up on the whole map. Switch to “Matching documents only” to rebuild the map from those documents.",
             "There you can choose a type (lesson plans and classroom materials, or papers, studies and commentary) or publishers (the dot colors: boards of education, schools, publishers, universities and so on). Choosing “Lesson plans & classroom materials” with “Matching documents only” shows how the classroom materials connect without the papers."],
        rule_h="How keywords are chosen (the same for every story)",
        rule=["Links use “dividing words”: words that some documents use and others do not. They are sorted into five lenses that fit any story: the view of the lesson; lesson methods (questions and scenes); activities and tools; ways of reading the value; and issues in research on the story.",
              "“Shared premises” are not used for links (they stay in the readings and can still be searched with “Type a word”): the conditions we gathered by (the story’s title and plot), the content item, words from the system and lesson-plan forms (the moral education subject, the Course of Study, the assessment section), the wording of the Course of Study’s aims, and the story’s standard features (words found in 70% or more of the documents we could read).",
              "Key documents are chosen from the words of the documents, not from citation counts or the publisher’s standing. Documents we could read only by title are never key documents or recommendations."],
        data_h="About the documents",
        data=["We do not reproduce any document. We show only its title, publisher and a link to the original, with the features and points we read from it.",
              "We gather documents published by boards of education, education centers, schools, universities, textbook publishers and study groups have put online themselves and that anyone can read (no unauthorized copies), plus papers: for every year since 1958, when moral education became a weekly lesson, we search CiNii Research and J-STAGE for the story’s title (papers that only mention it in their text are included when they are clearly about moral education). Wikipedia, note, personal blogs and social media are left out.",
              "The readings were made with AI and may contain errors. Please check the original before using it in teaching or research. Documents are in Japanese; titles here are our translations."],
        home_p="For each story used in Japanese moral education, we map how the lesson plans and studies published online across Japan connect.",
        home_btn="Go to Moral Story Maps"),
}


def constellation(ring):
    """中学校の教材のカード・共有画像の点の位置（0〜1）。同じ色（発行元）のまとまりごとに弧をとり、半径を大・小・中とずらす（research.js の layout="constellation" と同じ考え方）。"""
    import math
    runs = []
    for c in ring:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    gap = 0.9
    total = sum(m + gap for _c, m in runs)
    out, pos = [], 0.0
    for _c, m in runs:
        for k in range(m):
            a = -math.pi * 0.75 + (pos + k + 0.5 + gap / 2) * 2 * math.pi / total
            r = (1.0, 0.66, 0.86, 0.6)[k % 4]
            out.append((0.5 + 0.44 * r * math.cos(a), 0.5 + 0.42 * r * math.sin(a)))
        pos += m + gap
    return out


def _mini(card):
    """教材のカードに描く小さな図（飾り）：輪に並んだ資料の点と、まん中のキーワード。"""
    import math
    ring, kws = card["ring"], card["kws"]
    n = len(ring)
    if card.get("level") == "jhs":  # 中学校：発行元ごとの「星座」（塗りの点と、点どうしを結ぶ線）
        pts = [(x * 340, y * 190, c) for (x, y), c in zip(constellation(ring), ring)]
        ls = "".join(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{a[2]}" stroke-opacity=".6" stroke-width="1.4"/>'
                     for a, b in zip(pts, pts[1:]) if a[2] == b[2])
        ns = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{6.4 if i % 4 == 0 else 4.4}" fill="{c}"/>' for i, (x, y, c) in enumerate(pts))
        ks = "".join(f'<rect x="{170 + (i - (len(kws) - 1) / 2) * 34 - 13:.0f}" y="{90 + (10 if i % 2 else -10):.0f}" width="26" height="9" rx="2" fill="none" stroke="{c}" stroke-width="1.5"/>'
                     for i, c in enumerate(kws))
        return f'<svg class="rs-mini" viewBox="0 0 340 190" aria-hidden="true">{ls}{ks}{ns}</svg>'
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
    return (f'<a class="rs-mapcard mm-card lv-{c.get("level", "es")}" href="{c["path"]}">{_mini(c)}<span class="rs-mc-t"><span class="en">{H.esc(c["en"])}</span>'
            f'<b>{j(c["h"])}</b><span>{j(c["p"])}</span>{stats}</span><span class="pill light">{H.esc(t["btn"])} →</span></a>')


def _grades_text(lv, gs, lang):
    """(5, 6) → 小5・6／Grades 5–6"""
    if lang == "ja":
        return ("小" if lv == "es" else "中") + "・".join(str(g) for g in gs)
    n = [g + LEVELS[lv]["g_en"] for g in gs]
    return f"Grade {n[0]}" if len(n) == 1 else f"Grades {n[0]}–{n[-1]}"


# 内容項目（学習指導要領の名前。入口の「内容項目から選ぶ」、2027/1/2 ご依頼）。4つの視点ごとに、学習指導要領の順。教材を足して新しい内容項目になったら、ここに足す
VIEWS = [
    ("A", "自分自身", "Oneself", [("正直、誠実", "Honesty and sincerity"), ("節度、節制", "Moderation and self-control"),
                              ("自主、自律、自由と責任", "Independence, self-discipline, freedom and responsibility")]),
    ("B", "人との関わり", "Relationships with others", [("親切、思いやり", "Kindness and consideration"), ("思いやり、感謝", "Consideration and gratitude"),
                                                 ("友情、信頼", "Friendship and trust"), ("相互理解、寛容", "Mutual understanding and tolerance")]),
    ("C", "集団や社会との関わり", "Relationships with groups and society", [("規則の尊重", "Respect for rules"), ("遵法精神、公徳心", "Respect for law and public morality"),
                                                                ("公正、公平、社会正義", "Fairness and social justice"), ("家族愛、家庭生活の充実", "Love of family and a full home life")]),
    ("D", "生命や自然、崇高なものとの関わり", "Relationships with life, nature and the sublime", [("感動、畏敬の念", "Being moved and awe"), ("よりよく生きる喜び", "The joy of living a better life")]),
]
ITEM_KEY = {ja: f"{v[0]}{i + 1}" for v in VIEWS for i, (ja, _en) in enumerate(v[3])}


def items_of(mod):
    """教材の内容項目（1つ目が主なもの）。教材のファイルの ITEMS か、stories の S["item_ja"]（ほかの教科書でちがうときは S["items_more"]）"""
    xs = getattr(mod, "ITEMS", None) or (mod.S.item_ja, *getattr(mod.S, "items_more", ()))
    for x in xs:
        assert x in ITEM_KEY, f"moral_maps.VIEWS に内容項目がない：{x}"
    return xs


def _ccard(lang, H, mod, t):
    """入口のページの小さなカード（2027/1/2 ご依頼：枠を小さくして、スクロールを減らす）。"""
    ja = lang == "ja"
    j = H.jp if ja else H.esc
    c = mod.card(lang)
    lv = level_of(mod)
    st = t["stats"]
    short = (c["p"].split("。")[0].split("（")[0] if ja else c["p"].split(". ")[0].split(" (")[0])  # 学年と作者のかっこは省く
    stats = f'<b>{c["n"]}</b>{st[0]} ・ <b>{c["y0"]}</b>{st[2]}' if ja else f'<b>{c["n"]}</b> {st[0]} · {st[2]} <b>{c["y0"]}</b>'
    its = items_of(mod)
    names = {a: b for v in VIEWS for a, b in v[3]}
    item = "／".join(its) if ja else " / ".join(names[x] for x in its)
    return (f'<li data-g="{" ".join(str(g) for g in mod.GRADES)}" data-i="{" ".join(ITEM_KEY[x] for x in its)}"><a class="mm-cc lv-{lv}" href="{c["path"]}">{_mini(c)}<span class="mm-cc-t">'
            f'<span class="mm-cc-h"><b>{j(c["h"])}</b><i>{H.esc(_grades_text(lv, mod.GRADES, lang))}</i></span>'
            f'<span class="mm-cc-i">{j(item)}</span><span class="mm-cc-p">{j(short)}</span><span class="mm-st">{stats}</span></span><span class="mm-cc-go" aria-hidden="true">→</span></a></li>')


def _pick(lang, H, t):
    """左に小学校、右に中学校。それぞれ学年のタブで教材をしぼる（2027/1/2 ご依頼。動きは assets/main.js の [data-mm-tabs]）。まだ教材のない学年は押せない。"""
    ja = lang == "ja"
    j = H.jp if ja else H.esc
    cols = ""
    for lv, v in LEVELS.items():
        ms = [m for m in _materials() if level_of(m) == lv]
        have = {g for m in ms for g in m.GRADES}
        tabs = f'<button type="button" aria-pressed="true" data-g="">{"すべて" if ja else "All"}</button>'
        for g in v["grades"]:
            lab = f"{g}年" if ja else str(g + v["g_en"])
            full = (v["ja"][:3] + f"{g}年") if ja else f'Grade {g + v["g_en"]}'
            tabs += (f'<button type="button" aria-pressed="false" data-g="{g}" aria-label="{full}">{lab}</button>' if g in have else
                     f'<button type="button" disabled aria-label="{full}{"（準備中）" if ja else " (coming later)"}">{lab}</button>')
        cols += (f'<div class="mm-col lv-{lv}" data-mm-tabs="{lv}"><h3 class="mm-lv" id="{lv}"><i class="lv-{lv}"></i>{j(v[lang])}</h3>'
                 f'<div class="mm-tabs" role="group" aria-label="{H.esc(t["grade_l"])}">{"" if ja else "<span>Grade</span>"}{tabs}</div>'
                 f'<ul class="mm-ccs">{"".join(_ccard(lang, H, m, t) for m in ms)}</ul><p class="mm-none" hidden>{j(t["item_none"])}</p></div>')
    cnt = Counter(ITEM_KEY[x] for m in _materials() for x in items_of(m))
    its = f'<button type="button" aria-pressed="true" data-i="">{H.esc(t["item_all"])}</button>'
    rows = ""
    for k, vja, ven, xs in VIEWS:
        bs = "".join(f'<button type="button" aria-pressed="false" data-i="{ITEM_KEY[a]}">{j(a if ja else b)}<small>{cnt[ITEM_KEY[a]]}</small></button>' for a, b in xs if cnt[ITEM_KEY[a]])
        if bs:
            rows += f'<div class="mm-vw" role="group" aria-label="{k} {H.esc(vja if ja else ven)}"><b><i>{k}</i>{j(vja if ja else ven)}</b><div>{bs}</div></div>'
    return (f'<div class="mm-pick" data-mm-pick><div class="mm-mode" role="group" aria-label="{H.esc(t["pick_h"])}">'
            f'<button type="button" aria-pressed="true" data-mode="grade">{H.esc(t["by_story"])}</button><button type="button" aria-pressed="false" data-mode="item">{H.esc(t["by_item"])}</button></div>'
            f'<p class="mm-pick-n" data-for="grade">{j(t["grade_n"])}</p>'
            f'<div class="mm-items" data-for="item" hidden><p class="mm-pick-n">{j(t["item_n"])}</p><div class="mm-vw all">{its}</div>{rows}</div>'
            f'<div class="mm-cols">{cols}</div></div>')


def _hub(lang, H, C):
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    crumbs = [("ホーム", "/"), (t["h1"], HUB[lang])] if ja else [("Home", "/en/"), (t["h1"], HUB[lang])]
    body = H.phero(lang, t["en"], j(t["h1"]), j(t["lead"]), *MARK, crumbs)
    lis = lambda xs: "".join(f"<li>{j(x)}</li>" for x in xs)
    body += f'''<section class="band"><div class="wrap">
<h2 class="mm-h">{j(t["pick_h"])}</h2>
{_pick(lang, H, t)}
</div></section>
{request_band(lang, H)}
<section class="band"><div class="wrap mm-info">
<div><h2>{j(t["how_h"])}</h2><ul>{lis(t["how"])}</ul></div>
<div><h2>{j(t["rule_h"])}</h2><ul>{lis(t["rule"])}</ul></div>
<div><h2>{j(t["data_h"])}</h2><ul>{lis(t["data"])}</ul></div>
</div></section>'''
    items = [{"@type": "ListItem", "position": i + 1, "url": C.SITE_URL + m.card(lang)["path"], "name": m.card(lang)["h"]} for i, m in enumerate(_materials())]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "url": C.SITE_URL + HUB[lang], "inLanguage": lang,
          "description": t["desc"], "mainEntity": {"@type": "ItemList", "itemListElement": items}}
    import datetime
    upd = max(m.UPDATED for m in _materials())
    return dict(path=HUB[lang], alt=HUB["en" if ja else "ja"], title=t["title"], desc=t["desc"], body=body, crumbs=crumbs, ld=[H.ld_org(lang), ld],
                image=OG[lang], lastmod=datetime.date.fromisoformat(upd))


def home_band(lang, H):
    """トップページの欄（ピックアップのあと）。"""
    ja = lang == "ja"
    t = TX[lang]
    j = H.jp if ja else H.esc
    return f'''<section class="band white mm-home" aria-labelledby="mm-h"><div class="wrap">
<div class="sec-head"><span class="en">Moral Story Maps</span><h2 id="mm-h">{j(t["h1"])}</h2><p>{j(t["home_p"])}</p></div>
{_pick(lang, H, t)}
{request_chip(lang, H)}
<p class="btn-row mm-more"><a class="btn" href="{HUB[lang]}">{H.esc(t["home_btn"])} →</a></p>
</div></section>'''


def redirect_html(old, new, canonical):
    """旧URLから新しいページへ（?p= などの続きもそのまま渡す）。"""
    return (f'<!DOCTYPE html><html lang="{"en" if old.startswith("/en/") else "ja"}"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{canonical}"><meta name="robots" content="noindex">'
            f'<script>location.replace("{new}"+location.search+location.hash)</script>'
            f'<meta http-equiv="refresh" content="0; url={new}"></head><body><p><a href="{new}">{new}</a></p></body></html>')


def files(lang):
    """ページのほかに書き出すファイル（教材ごとの資料の一覧の CSV など）。build.py が書く。"""
    out = []
    for m in _materials():
        if hasattr(m, "files"):
            out += m.files(lang)
    return out


def pages(lang, H, C):
    out = [_hub(lang, H, C)]
    for m in _materials():
        out += m.pages(lang, H, C)
    return out


def check_level_colors():
    """中学校の教材の色が、小学校の教材（手品師）の色と重ならないか（色の差 CIE76 の最小値）を返す。python3 -c "import moral_maps as M; print(M.check_level_colors())"。"""
    import re

    import tejina_data as TD
    import tejina_map as TM

    def lab(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        m = ((0.4124, 0.3576, 0.1805), (0.2126, 0.7152, 0.0722), (0.0193, 0.1192, 0.9505))
        x, y, z = (sum(a * b for a, b in zip(r, c)) / w for r, w in zip(m, (0.9505, 1, 1.089)))
        f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
        return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))
    es = [v[1] for v in TD.TYPES.values()] + [v["color"] for v in TM.GROUPS.values()] + ["#FFD36E", "#FFE08A", "#FFD27A", "#FF9ECF", "#8CC4FF", "#C9B8FF"]
    j = LEVELS["jhs"]
    jh = list(j["fields"].values()) + list(j["groups"].values()) + [v for v in j["theme"].values() if isinstance(v, str) and re.fullmatch("#[0-9A-Fa-f]{6}", v)]
    return sorted((round(sum((p - q) ** 2 for p, q in zip(lab(a), lab(b))) ** 0.5, 1), a, b) for a in jh for b in es)[:8]
