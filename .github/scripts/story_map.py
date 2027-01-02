"""教材のつながりマップを「データと設定」だけで作る共通のしくみ（2027年1月2日、教材一覧の13教材を足すときに作成）。

- 教材ごとのファイルは stories/<slug>.py（設定・ことば・資料。日本語と英語を同じ行に書く）。足したら ORDER に slug を書く。
- 集め方・読み取り方・キーワードの選び方・中心文献は「手品師」（tejina_map.py）と同じ方針。手品師・かぼちゃのつる・裏庭でのできごと・二通の手紙は、それぞれのファイルのまま（形をそろえて直すときは、そちらも見る）。
- 見た目は学校段階の型（moral_maps.LEVELS）：小学校は手品師と同じ色と輪の並び、中学校は星座の並び。中学校の型に小学校の色を使わない。
"""
import importlib
import json
from collections import Counter
from types import SimpleNamespace

import moral_maps as MM
import research as R
from story_words import BASE, GRADE_EN, GROUP_EN, GROUP_JA, KIND_EN, TB_EN, TYPE_EN, TYPE_JA

from stories._hold import HOLD  # いま開けない資料

ORDER = ["hashi", "niwa", "akaoni", "ehagaki", "hana", "ame", "okaasan", "lorenzo", "gin", "ao", "imouto", "tabi", "curtain"]


def _lv(level):
    """学校段階の型"""
    if level == "jhs":
        v = MM.LEVELS["jhs"]
        return dict(school="中学校", school_en="junior high school", year=2019, star=("白い", "white"), groups=v["groups"], fields=v["fields"],
                    opts=dict(layout="constellation", theme=v["theme"]), cls=" lv-jhs", below=" lv-jhs-below")
    import tejina_data
    import tejina_map as T
    return dict(school="小学校", school_en="elementary school", year=2018, star=("金色の", "gold"), groups={g: v["color"] for g, v in T.GROUPS.items()},
                fields={k: v[1] for k, v in tejina_data.TYPES.items()}, opts=dict(layout="ring"), cls="", below="")


def modules():
    return [make(importlib.import_module("stories." + s)) for s in ORDER]


_MADE = {}


def make(mod):
    if mod.S["slug"] not in _MADE:
        _MADE[mod.S["slug"]] = _make(mod)
    return _MADE[mod.S["slug"]]


def _make(mod):
    S = SimpleNamespace(**dict(dict(papers=False, names="", ndl="", ndl_en="", origin_note="", origin_note_en="", published="2027-01-02", updated=None), **mod.S))
    PATHS = {"ja": f"/moral-maps/{S.slug}.html", "en": f"/en/moral-maps/{S.slug}.html"}
    CSV = {"ja": f"/moral-maps/{S.slug}-documents.csv", "en": f"/en/moral-maps/{S.slug}-documents.csv"}
    OG = {"ja": f"/assets/img/og/moral-maps-{S.slug}.png", "en": f"/assets/img/og/moral-maps-{S.slug}-en.png"}
    PUBLISHED, UPDATED = S.published, S.updated or S.published  # 資料を足したり外したりしたら updated を変える
    LEVEL, GRADES = S.level, S.grades
    LV = _lv(LEVEL)
    VOC = {}  # この教材で使うことば：共通のことば（story_words.BASE）＋教材だけのことば
    for g in ("view", "method", "act", "value", "study"):
        for c, (cat, ja, en, alias) in {**BASE, **mod.WORDS}.items():
            if cat == g:
                VOC[c] = dict(cat=cat, ja=ja, en=en, alias=alias.split("、") if alias else [])
    DOCS = []
    for d in mod.DOCS:
        if f"{mod.S['slug']}:{d['id']}" in HOLD:
            continue
        f = {x[:-1]: int(x[-1]) for x in d["f"].split()}
        assert all(k in VOC and v in (1, 2) for k, v in f.items()), (S.slug, d["id"], [k for k in f if k not in VOC])
        org, org_en = d["org"].split("|")
        x = dict(dict(year=None, grade="", tb="", kind="指導案", q="", src="本文", author=""), **d, )
        DOCS.append(dict(x, f=f, org=org, org_en=org_en))
    assert len({d["id"] for d in DOCS}) == len(DOCS) == len({d["url"] for d in DOCS}), S.slug
    used = {k for d in DOCS for k in d["f"]}
    n_js = sum(d.get("hit") == "text" for d in DOCS)  # J-STAGE の本文検索から入れた数（S["found"] の {js}）
    S.found, S.found_en = S.found.replace("{js}", str(n_js)), S.found_en.replace("{js}", str(n_js))
    VOC = {c: v for c, v in VOC.items() if c in used}  # どの資料にも出てこないことばは出さない
    TYPES = {t: (TYPE_JA[t], LV["fields"][t]) for t in TYPE_JA if any(d["type"] == t for d in DOCS)}
    W2 = {2: 3, 1: 1}

    GROUPS = {g: dict(label=v[0], color=LV["groups"][g], desc=v[1].replace("{t}", S.ja).replace("{item}", S.item_ja), ids=[c for c in VOC if VOC[c]["cat"] == g]) for g, v in GROUP_JA.items()}
    GOF = {c: g for g, v in GROUPS.items() for c in v["ids"]}
    ALIAS = {c: v["alias"] for c, v in VOC.items()}

    # 前提のことば（つながりに使わない）
    READ = [d for d in DOCS if d["src"] != "題名" and not d.get("bulk")]  # 論文情報だけで足した論文は数えない
    DF_READ = Counter(k for d in READ for k in d["f"])
    TEIBAN = 0.7
    PREMISE_RULE = {"tamen": "目標の文言", "hyouka": "様式の欄"}
    PREMISE_DATA = {c: DF_READ[c] / len(READ) for c in GOF if DF_READ[c] / len(READ) >= TEIBAN}
    PREMISE = set(PREMISE_RULE) | set(PREMISE_DATA)
    LINK = {c for c in GOF if c not in PREMISE}

    _TX = {
        "ja": dict(
            h1="教材「@ja@」つながりマップ", en="Moral Story Map", crumbs=[("ホーム", "/"), ("道徳教材つながりマップ", MM.HUB["ja"]), ("「@ja@」", PATHS["ja"])],
            title="「@ja@」の指導案・発問・研究{n}件をつなぐマップ｜道徳教材つながりマップ｜一般社団法人ラーニング・プランニング研究所",
            desc=("@school@の道徳の教材「@ja@」の指導案・発問・板書・学習活動から研究論文まで、全国の教育委員会・学校・大学・教科書会社などが公開する{n}件を集め、"
                  "授業の考え方・発問・活動・価値のとらえ方などのキーワードでつないだマップ（{y0}年〜）。"),
            lead=["全国の教育委員会・教育センター・学校・大学・教科書会社などがインターネットで公開している、@school@の道徳の教材「@ja@」の指導案・実践報告・研究資料を集めて、そのつながりを描きました。",
                  "資料の点を押すたびに、その資料とほかの資料をつなぐキーワードがひとつ見つかります。点の中の数字は資料の番号です。"],
            nums=["件の資料", "種類の発行元", "のキーワード", "年から"],
            canvas="「@ja@」の資料とキーワードのつながりを描いたマップ。下の「集めた資料の一覧」からも操作できます。",
            star_h="まず読みたい「中心文献」",
            star_p=("ここに出るのは、特徴的なことばでほかの多くの資料とつながる「多くとつながる文献」（@star@ ★、同じ種類からは2件まで）です。"
                    "キーワードを押すと、そのことばの中心文献（そのことばを中心的に扱う資料のうち、そのことばでつながる資料の「重心」にいちばん近い資料）も ★ で光り、パネルの上に出ます。"
                    "題名だけの資料は中心文献にしません。「さらに読む文献」で、その資料を中心にした宇宙に移り、CiNii Research で関連する研究を探します。"),
            list_h="集めた資料の一覧（{n}件）", list_note="題名を押すと元の資料が開きます。「マップで見る」で、マップの上のその資料を選べます。題名の前の番号は、マップの点の中の数字や、パネルの一覧の番号と同じです。",
            onmap="マップで見る", year_unknown="年不明", read="読み取り",
            srcw={"本文": "本文", "抜粋": "抜粋", "題名": "題名のみ"}, textw="（本文で「@ja@」に言及）",
            ext_h="別の宇宙で見つかった研究",
            ext_lead="入れたことばと@ext@で CiNii Research を検索して見つけた、このマップにまだ入っていない論文と図書です（J-STAGE の学会誌、大学のリポジトリの紀要、国立国会図書館の雑誌記事索引などをまとめて探せます。Wikipedia・note・個人のブログなどは出しません）。中身は読み取っていないので、つながりは引いていません。",
            kw_h="キーワードから探す", kw_note="押すと、そのキーワードでつながる資料がマップに出ます。数字は、そのキーワードが読み取れた資料の数です。",
            log_h="見つけたつながり", log_empty="まだありません。マップで資料の点を押すか、ことばを入れてください。",
            find_h="読み取りから見えること", method_h="作り方と注意", back="道徳教材つながりマップへ", rotate="スマホを横向きにすると、マップを大きく見られます。",
            noscript="このマップを見るには JavaScript を有効にしてください。資料の一覧は下にあります。", modes="マップの使い方"),
        "en": dict(
            h1="“@en@” lesson-plan map", en="Moral Story Map", crumbs=[("Home", "/en/"), ("Moral Story Maps", MM.HUB["en"]), ("“@en@”", PATHS["en"])],
            title="“@en@” (@ro@): {n} moral education lesson plans and studies mapped | Moral Story Maps | Learning Planning Institute",
            desc=("Lesson plans, key questions and studies on “@en@” (@ro@), a Japanese @school_en@ moral education story: {n} documents published online by boards of education, "
                  "schools, universities and publishers across Japan, linked by keywords about the lesson, questions, activities and ways of reading the value ({y0}–)."),
            lead=["“@en@” (@ro@) @intro_en@ "
                  "We gathered lesson plans, practice reports and studies on it that boards of education, schools, universities and publishers have put online, and drew how they connect.",
                  "Each time you tap a document, one keyword that links it to others is found. The number in each dot is the document’s number. Documents are in Japanese; titles here are our translations."],
            nums=["documents", "kinds of publisher", "keywords", "from"],
            canvas="A map of documents on “@en@” and the keywords that link them. You can also use the list of documents below.",
            star_h="Start with the key documents",
            star_p=("Listed here are the most-connected documents (@star_en@ ★, at most two of each kind), which share distinctive words with many others. "
                    "When you open a keyword, its own key document also lights up with ★ and appears at the top of the panel: among the documents that treat the keyword as a main topic, the one closest to the centroid of all the documents it links. "
                    "Documents we could read only by title are never key documents. Use “More to read” to move to a universe centered on a document and search CiNii Research for related studies."),
            list_h="All documents ({n})", list_note="Tap a title to open the original (in Japanese). “See on the map” selects it on the map. The number before each title matches the number in its dot and in the panel lists.",
            onmap="See on the map", year_unknown="year unknown", read="Read from",
            srcw={"本文": "full text", "抜粋": "excerpt", "題名": "title only"}, textw=" (mentions the story in its text)",
            ext_h="Found in the parallel universe",
            ext_lead="Papers and books found on CiNii Research with your words and @ext_en@ that are not on this map yet (it covers J-STAGE journals, university repositories and the National Diet Library’s article index; Wikipedia, note and personal blogs are left out). Their contents have not been read, so no links are drawn.",
            kw_h="Start from a keyword", kw_note="Tap a keyword to see the documents it links on the map. The number is how many documents it was found in.",
            log_h="Links found", log_empty="Nothing yet. Tap a document on the map, or type a word.",
            find_h="What the readings show", method_h="How the map was made, and cautions", back="Back to Moral Story Maps", rotate="Turn your phone sideways to see the map larger.",
            noscript="Please turn on JavaScript to use the map. The list of documents is below.", modes="How to use the map"),
    }

    _UI_JA = {
        "xf_orig": "もとの資料の分野：{d}。",
        "hint": "資料の点を押すと、つながりのキーワードが見つかります", "pairs": "件の資料がつながりました",
        "done": "この資料から見つかるつながりは、ぜんぶ見つかりました。", "linked": "つながっている資料", "detail": "",
        "appears": "このキーワードがある資料", "papers_unit": "件", "logfmt": "「{k}」で {n}件の資料がつながりました（{p}）",
        "hint_word": "ことばを入れると、そのことばに関わる資料とつながります", "ph": "@ph@",
        "word_tip": "「自動で拾う」に切りかえると、この資料からつながりのキーワードが見つかります。", "word_papers": "このことばに関わる資料",
        "word_hit": "関わる", "word_none": "集めた資料には見つかりませんでした。", "word_none_toast": "「{k}」は、集めた資料には見つかりませんでした",
        "word_how": "資料の題名・発行元・要点と、読み取った特徴（キーワード）から探しています。資料の本文すべてではありません。",
        "logword": "あなたのことば「{k}」は {n}件の資料に関わります（{p}）", "lognone": "あなたのことば「{k}」は、集めた資料には見つかりませんでした",
        "more_n": "ほか {n}件", "tab_words": "このグループのことば（読み取れた資料の数）",
        "cmp_and": "えらんだことばが全部出てくる資料", "cmp_or": "一部が出てくる資料", "cmp_none": "全部が出てくる資料はありません。",
        "pdf_list": "資料の一覧（題名・作成者・リンク）", "pdf_note": "資料の特徴は、本文・抜粋・題名から読み取った目安です。マップの外の文献は CiNii Research で見つけたもので、中身は読み取っていません。",
        "star_hub_about": "ほかの多くの資料と、特徴的なことばでつながっている資料です。授業づくり・教材研究のつながりの中心にある資料の候補です。",
        "star_badge_hub": "★ 多くとつながる文献：つながりの中心にある資料", "star_badge": "★ 中心文献：まず読みたい資料",
        "kstar_why": "このことばが本文や要旨から読み取れた{a}件の「重心」（いっしょに出てくるほかのことばの平均）にいちばん近く、このことばを{c}資料です（よくいっしょに出てくることば{n}語のうち{m}語を扱っています）",
        "kstar_note": "このことばでつながる資料の、いちばん典型的な扱い方が見られる資料です。重なりの割合で比べるので、長い資料ほど有利にはなりません。まず読む候補です。",
        "kstar_title": "このことばの中心文献",
        "star_r1": "特徴的なことばの重なりでつながる強さ：{N}件中 {r}位（{n}件とつながる）",
        "star_note": "引用の数や発行元の格は使っていません。読む順番の手がかりで、最後は読む人が判断します（選び方はマップの下）。",
        "rec_title": "このグループでまず読みたい資料",
        "rec_note": "このグループの特徴的なことばが多く・よく出てくるものから、似たものが重ならないように選んでいます（同じ種類からは2件まで）。★は中心文献。",
        "star_why": "特徴的なことばを、ほかの {n}件の資料と多く共有している、このマップの中心にある資料です。",
        "star_btn2": "この資料を中心に、関連する研究を見る", "star_back": "もとの宇宙へ（この資料にもどる）", "star_nb": "ほかの {n}件とつながる",
        "m_kind": "種類", "m_grade": "学年", "m_tb": "教材の出典", "m_q": "中心の問い・要点", "m_src": "出典", "m_center": "中心に扱う", "m_touch": "触れている",
        "srcl": {"本文": "本文から", "抜粋": "要旨・紹介文・検索結果の抜粋から", "題名": "題名だけ（本文は読んでいない）"},
        "no_online": "", "ext_chip": "資料を開く",
    }
    _UI_EN = {
        "xf_orig": "Field of the original document: {d}.",
        "hint": "Tap a document to find the keywords that link it", "pairs": "documents linked",
        "done": "All the links from this document have been found.", "linked": "Linked documents", "detail": "",
        "appears": "Documents with this keyword", "papers_unit": "", "logfmt": "“{k}” links {n} documents ({p})",
        "hint_word": "Type a word to link the documents it relates to", "ph": "@ph_en@",
        "word_tip": "Switch to “Find links” to discover keywords from this document.", "word_papers": "Documents related to this word",
        "word_hit": "related", "word_none": "Not found in the documents gathered.", "word_none_toast": "“{k}” was not found in the documents gathered",
        "word_how": "Searched in each document’s title, publisher, summary and the features we read (keywords) — mostly in Japanese, not the full text.",
        "logword": "Your word “{k}” relates to {n} documents ({p})", "lognone": "Your word “{k}” was not found in the documents gathered",
        "more_n": "{n} more", "tab_words": "Words in this group (number of documents)",
        "cmp_and": "Documents with all the chosen words", "cmp_or": "Documents with some of them", "cmp_none": "No document has all of them.",
        "pdf_list": "List of documents (title, author, link)", "pdf_note": "Features are estimates read from full texts, excerpts or titles. Studies outside the map come from CiNii Research and have not been read.",
        "star_hub_about": "Documents linked to many others through distinctive words: candidates for the center of lesson design and study of this material.",
        "star_badge_hub": "★ Most-connected document: at the center of the links", "star_badge": "★ Key document: a good place to start",
        "kstar_title": "Key document for this keyword",
        "kstar_why": "Closest to the centroid (the average pattern of the other keywords) of the {a} documents read from full text or summaries that include this keyword, and {c} (covers {m} of the {n} keywords that most often appear with it)",
        "kstar_note": "Shows the most typical way this keyword is handled across the documents it links. The comparison uses proportions, so longer documents gain no advantage.",
        "star_r1": "Link strength through shared distinctive words: #{r} of {N} (linked to {n})",
        "star_note": "No citation counts or publisher prestige are used. These are hints for what to read first; the final judgment is yours (method below the map).",
        "rec_title": "Start with these in this group",
        "rec_note": "Chosen from the documents that use this group’s distinctive words most, skipping ones too similar (at most two of each kind). ★ marks a key document.",
        "star_why": "Shares many distinctive words with {n} other documents, so it sits at the center of this map.",
        "star_btn2": "Center on this document and find related studies", "star_back": "Back to the map (this document)", "star_nb": "linked to {n} other documents",
        "m_kind": "Type", "m_grade": "Grade", "m_tb": "Textbook source", "m_q": "Central question / summary", "m_src": "Source", "m_center": "main topic", "m_touch": "mentioned",
        "srcl": {"本文": "from the full text", "抜粋": "from a summary, introduction or search excerpt", "題名": "title only (not read)"},
        "no_online": "", "ext_chip": "Open",
    }

    _FILL = {"@ja@": S.ja, "@en@": S.en, "@ro@": S.ro, "@school@": S.school, "@school_en@": S.school_en, "@intro_en@": S.intro_en, "@star@": LV["star"][0], "@star_en@": LV["star"][1],
             "@ext@": f"「{S.ja}」" if S.papers else f"「道徳」「{LV['school']}」", "@ext_en@": f"“{S.ja}” (@en@)" if S.papers else f"“道徳 {LV['school']}” (moral education, {LV['school_en']})",
             "@ph@": S.ph, "@ph_en@": S.ph_en}

    def _fill(x):
        """題名などの @…@ を、この教材のことばに置きかえる"""
        if isinstance(x, str):
            for _ in (0, 1):
                for a, b in _FILL.items():
                    x = x.replace(a, b)
            return x
        if isinstance(x, dict):
            return {k: _fill(v) for k, v in x.items()}
        return type(x)(_fill(v) for v in x) if isinstance(x, (list, tuple)) else x

    TX, UI_JA, UI_EN = _fill(_TX), _fill(_UI_JA), _fill(_UI_EN)

    def _lab(c, lang):
        if c not in VOC:  # この教材の資料には出てこない共通のことば
            return BASE[c][2 if lang == "en" else 1]
        return VOC[c]["en" if lang == "en" else "ja"]

    def _groups(lang):
        if lang == "ja":
            return GROUPS
        return {g: dict(v, label=GROUP_EN[g][0], desc=GROUP_EN[g][1].replace("{item}", S.item_en)) for g, v in GROUPS.items()}

    def build(lang):
        """マップに渡すデータと、ページを作るのに使う値"""
        ja = lang == "ja"
        G = _groups(lang)
        docs = []
        for d in DOCS:
            en = d["en"]
            label = d["type"]
            color = TYPES[label][1]
            kw = {k: W2[v] for k, v in d["f"].items() if k in LINK}
            short, title, q = (d["short"], d["title"], d["q"]) if ja else en
            org = d["org"] if ja else d["org_en"]
            kind = d["kind"] if ja else KIND_EN[d["kind"]]
            grade = d["grade"] if ja else GRADE_EN[d["grade"]]
            tb = d["tb"] if ja else TB_EN[d["tb"]]
            note = {"本文": ("資料の本文から読み取りました。", "Read from the full text."),
                    "抜粋": ("この資料は本文を読めなかったため、要旨・抄録や紹介文、検索結果の抜粋から読み取りました。", "We could not read the full text, so this was read from a summary, introduction or search excerpt."),
                    "題名": ("CiNii Research の論文情報（題名など）から読み取りました。本文は読んでいません。", "Read from the CiNii Research record (title and so on) only; the full text was not read.")}[d["src"]][0 if ja else 1]
            if d.get("hit") == "text":  # J-STAGE の本文検索で見つかった論文
                note = (f"J-STAGE の本文検索で、本文に「{S.ja}」が出てくる論文として見つかりました。題名などの論文情報だけから読み取っており、どのくらいこの教材を扱っているかは確かめていません。" if ja else
                        f"Found by J-STAGE’s full-text search as a paper whose text mentions “{S.en}.” Read from its record only; how much it discusses the story has not been checked.")
            docs.append(dict(id=d["id"], short=short, title=title, org=org, author=d["author"], who=d["author"] or org, year=d["year"], field=label,
                             color=color, kind=kind, grade=grade, tb=tb, q=q, kw=kw, url=d["url"], src=d["src"],
                             go=dict(kind="ext", url=d["url"], chip=("資料を開く" if ja else "Open"),
                                     label=("資料を開く（元のページ）" if ja else "Open the original page (Japanese)"), note=note)))
            # 「ことばを入れる」で探す文字（日本語の題名・要点と、読み取った特徴。英語版は英語も足す）
            tx = [d["title"], d["org"], d["author"], d["kind"], d["grade"], d["tb"], d["q"]] + [_lab(k, "ja") for k in d["f"]]
            if not ja:
                tx += [en[1], en[2], d["org_en"]] + [_lab(k, "en") for k in d["f"]]
            docs[-1]["tx"] = " ".join(tx)
        kind_ja = {d["id"]: d["kind"] for d in DOCS}
        for x in docs:  # 資料の種類のまとまり（指導案・授業の資料／論文・研究・解説）
            x["kg"] = MM.kind_group(kind_ja[x["id"]])
        order = [x for t in TYPES for x in sorted([x for x in docs if x["field"] == t], key=lambda x: -(x["year"] or 0))]
        for i, x in enumerate(order, 1):
            x["no"] = i
        vocab = {c: dict(label=_lab(c, lang), color=GROUPS[GOF[c]]["color"], cat=cat, group=GOF[c],
                         alias=ALIAS.get(c, []) + ([_lab(c, "ja")] if not ja else [])) for c, cat in ((c, v["cat"]) for c, v in VOC.items()) if c in LINK}
        ui = dict(R.TXT[lang]["ui"], **(UI_JA if ja else UI_EN))
        opts = dict(dense=True, **LV["opts"], ext="cinii", extCount=12, extBooks=4, extPrefix=S.ja if S.papers else "道徳 " + LV["school"], bridgeStars=False, kwStars=True,
                    fieldDisc0=["edu", "moral"],  # 「さらに読む文献」の分野：資料はどれも道徳教育
                    yearFilter=True, yearMin=1958,  # 期間で選ぶ（すべての年／年代を区切る）。道徳の時間の特設（1958年）から
                    pubFilter=True, kindGroups=MM.kind_groups_opt(lang))  # 資料をしぼる（資料の種類・発行元。12/28）
        MM.add_facets(docs, DOCS, G, GOF, lambda c: _lab(c, lang), opts)  # 条件を重ねてさがす（1/2）
        fields = {k: dict(label=(v[0] if ja else TYPE_EN[k]), color=v[1]) for k, v in TYPES.items()}
        data = dict(lang=lang, papers=docs, keywords=vocab, fields=fields, ui=ui, opts=opts,
                    groups={g: dict(label=v["label"], color=v["color"], desc=v["desc"]) for g, v in G.items()})
        return data, order

    def _findings(lang, docs, esc):
        """読み取りから見えること（数えただけの結果）。前提のことばも数える"""
        ja = lang == "ja"
        allf = {d["id"]: d["f"] for d in DOCS}
        raw = {d["id"]: d for d in DOCS}
        docs = [d for d in docs if not raw[d["id"]].get("bulk")]  # CiNii・J-STAGE からまとめて足した論文（題名だけ）は集計に入れない

        def has(d, k):
            return allf[d["id"]].get(k, 0) > 0
        N = len(docs)
        codes = list(GOF)
        research = [d for d in docs if d["field"] == "univ"]
        lessons = [d for d in docs if d["field"] != "univ" and raw[d["id"]]["kind"] in ("指導案", "実践報告", "指導資料集", "教師用指導書")]

        def share(g, k):
            return sum(has(d, k) for d in g) / max(1, len(g))

        def pct(x):
            return f"{round(x * 100)}%"
        top = sorted(codes, key=lambda c: -sum(has(d, c) for d in docs))
        diff = sorted(codes, key=lambda c: share(research, c) - share(lessons, c))

        def bar(c):
            n = sum(has(d, c) for d in docs)
            return (f'<li><span class="lb"><i style="--k:{GROUPS[GOF[c]]["color"]}"></i>{esc(_lab(c, lang))}</span>'
                    f'<span class="bar"><b style="width:{100 * n / N:.0f}%"></b></span><span class="n">{n}<small>/{N}</small></span></li>')
        h = [f'<h3>{"よく出てくる特徴（" + str(N) + "件の資料のうち、その特徴が読み取れた件数）" if ja else "Most common features (number of the " + str(N) + " documents where each was found)"}</h3>'
             f'<ul class="tj-bars">{"".join(bar(c) for c in top[:14])}</ul>']
        lr = "".join(f'<li><b>{esc(_lab(c, lang))}</b>：{"授業の資料" if ja else "lessons"} {pct(share(lessons, c))} ／ {"研究" if ja else "research"} {pct(share(research, c))}</li>' for c in diff[:6])
        rl = "".join(f'<li><b>{esc(_lab(c, lang))}</b>：{"研究" if ja else "research"} {pct(share(research, c))} ／ {"授業の資料" if ja else "lessons"} {pct(share(lessons, c))}</li>' for c in diff[::-1][:6])
        if not ja:
            lr, rl = lr.replace("：", ": "), rl.replace("：", ": ")
        if len(research) >= 5:  # 研究の論文が少ないうちは、割合の比較を出さない
            h.append(f'<div class="tj-two"><div><h3>{("授業の資料（" + str(len(lessons)) + "件）に多いもの") if ja else ("More common in lesson materials (" + str(len(lessons)) + ")")}</h3><ul class="tj-list">{lr}</ul></div>'
                     f'<div><h3>{("研究の論文など（" + str(len(research)) + "件）に多いもの") if ja else ("More common in research (" + str(len(research)) + ")")}</h3><ul class="tj-list">{rl}</ul></div></div>')
        old = [d for d in lessons if d["year"] and d["year"] < LV["year"]]
        new = [d for d in lessons if d["year"] and d["year"] >= LV["year"]]
        tl = []
        for c in sorted(codes, key=lambda c: -(share(new, c) - share(old, c)))[:5]:
            a, b = sum(has(d, c) for d in old), sum(has(d, c) for d in new)
            tl.append(f'<li><b>{esc(_lab(c, lang))}</b>：' + (f'{LV['year'] - 1}年まで {a}/{len(old)}件 → {LV['year']}年から {b}/{len(new)}件' if ja else f': up to {LV['year'] - 1} {a}/{len(old)} → from {LV['year']} {b}/{len(new)}').lstrip(": ") + "</li>")
        if not ja:
            tl = [x.replace("</b>：", "</b>: ") for x in tl]
        h.append(f'<h3>{f"授業の資料を、道徳の教科化（{LV['school']}は{LV['year']}年度から）の前と後で比べると" if ja else f"Lesson materials before and after moral education became a subject ({LV['year']} for {LV['school_en']}s)"}</h3>'
                 f'<ul class="tj-list">{"".join(tl)}</ul>'
                 f'<p class="tj-note">{"件数が少ないので、傾向の手がかりとして見てください。" if ja else "The numbers are small, so treat these as hints about trends."}</p>')
        tbc = Counter(raw[d["id"]]["tb"] for d in docs if raw[d["id"]]["tb"])
        h.append(f'<h3>{"教材の出典（教科書）が書かれていた資料" if ja else "Documents that name the textbook source"}</h3><p class="tj-chips">' +
                 "".join(f'<span>{esc(k if ja else TB_EN[k])} <b>{v}</b></span>' for k, v in tbc.most_common()) + "</p>")
        return "".join(h)

    def _rule_box(lang, vocab, esc):
        """キーワードの選び方（一般論）"""
        ja = lang == "ja"
        G = _groups(lang)
        pd = ("、" if ja else ", ").join(f"{_lab(c, lang)}（{round(r * 100)}%）" if ja else f"{_lab(c, lang)} ({round(r * 100)}%)"
                                         for c, r in sorted(PREMISE_DATA.items(), key=lambda x: -x[1]))
        groups = "".join(f'<li><b><i style="--k:{v["color"]}"></i>{esc(v["label"])}</b>{"：" if ja else ": "}{esc(v["desc"])}<br><span>'
                         f'{("、" if ja else ", ").join(esc(_lab(c, lang)) for c in v["ids"] if c in vocab)}</span></li>' for v in G.values())
        if ja:
            return ('<details class="tj-rule" open><summary>キーワードの選び方（一般論）</summary>'
                    '<p>キーワードには、資料によって使ったり使わなかったりする<b>「分かれ目のことば」</b>を選びます。どの資料にも共通する<b>「前提のことば」</b>は、資料の違いを表さないので、つながりに使いません。この考え方は、ほかの教材のマップにもそのまま当てはまるようにしています。</p>'
                    f'<h4>分かれ目のことば（5つの観点）</h4><ul>{groups}</ul><h4>前提のことば（つながりに使わない）</h4><ol>'
                    f'<li><b>資料を集めた条件</b>：教材名「{S.ja}」と、話の筋そのもの（{S.plot}）。</li>'
                    f'<li><b>内容項目</b>：その授業で教える価値（「{S.ja}」なら「{S.item_ja}」）。多くの授業者が共通して設定し、違いが出るのは授業の方法のほうだから。ただし、とらえ方の違い（「{esc(_lab(S.item_eg, lang))}」など）は分かれ目として残します。</li>'
                    f'<li><b>制度・様式のことば</b>：道徳科・特別の教科 道徳、学習指導要領、文部科学省、教科書会社（出典）、指導案の様式の欄（{esc(_lab("hyouka", lang))}）。</li>'
                    f'<li><b>学習指導要領の目標の文言</b>：{esc(_lab("tamen", lang))}（「多面的・多角的に考える」）など。どの授業でもねらいに書かれるため。</li>'
                    f'<li><b>この教材の定番</b>：読み取れた資料（{len(READ)}件）の{round(TEIBAN * 100)}%以上に出てくることば。いまは {esc(pd) or "あてはまることばがありません"}。</li>'
                    '</ol><p class="tj-note">前提のことばも、資料ごとの読み取りには残しています（「ことばを入れる」で探せます）。1件の資料にしか出てこないことばは、つながりになりません。</p></details>')
        return ('<details class="tj-rule" open><summary>How keywords are chosen (general rules)</summary>'
                '<p>Keywords are <b>words that divide the documents</b>: words some documents use and others do not. <b>Shared premises</b>, which every document has in common, say nothing about how documents differ, so they are not used for links. The same rules are meant to work for maps of other materials.</p>'
                f'<h4>Dividing words (five viewpoints)</h4><ul>{groups}</ul><h4>Shared premises (not used for links)</h4><ol>'
                f'<li><b>What the documents were gathered by</b>: the title “{S.en}” and the plot itself ({S.plot_en}).</li>'
                f'<li><b>The value item</b>: the value the lesson teaches (“{S.item_en}” for this story). Most teachers set the same one; what differs is how they teach it. Differences in how the value is understood (such as “{esc(_lab(S.item_eg, lang))}”) are kept as dividing words.</li>'
                f'<li><b>Words from the system and forms</b>: moral education as a subject, the Course of Study, the Ministry of Education, textbook publishers (sources) and the assessment section of lesson-plan forms ({esc(_lab("hyouka", lang))}).</li>'
                f'<li><b>Wording from the Course of Study’s aims</b>: {esc(_lab("tamen", lang))} (“think from many angles”) and the like, written into the aims of almost every lesson.</li>'
                f'<li><b>Standard features of this material</b>: words found in {round(TEIBAN * 100)}% or more of the {len(READ)} documents we could read. Now: {esc(pd) or "none"}.</li>'
                '</ol><p class="tj-note">Premise words are still recorded for each document (you can search them with “Type a word”). A word found in only one document does not make a link.</p></details>')

    def _methods(lang, n_codes, n_link, n_ex, n_ti, y0):
        ja = lang == "ja"
        if ja:
            items = [
                f"<b>集め方</b>：{MM.date_text(PUBLISHED, lang)}に、教材名{S.names}に都道府県名・教育委員会・教育センター・附属学校・教科書会社・活動の名前などを組み合わせて、ウェブ検索で探しました。教育委員会・教育センター・学校・大学（附属学校を含む）・教科書会社や教育出版社・学会・研究会が公開しているものに絞り、Wikipedia、note、個人のブログやSNS、教材共有サイト、学校だより、動画だけのページ（解説文のないもの）は入れていません。年末年始で休止中のサイト（東京書籍「東書Eネット」、愛知県教育委員会「モラルBOX」など）の資料は、再開したあとに確かめて足します。",
                f"<b>論文の網羅</b>：道徳の時間が特設された1958年以降のすべてを対象に、CiNii Research と J-STAGE を教材名で検索しました。{S.found}いちばん古い資料は{y0}年です{S.origin_note}。",
                f"<b>だれでも読める資料にしぼる</b>：教育委員会・大学・出版社などが自分で公開し、だれでもウェブで読める資料だけを入れています。無断で転載されたものは入れません。「資料を開く」を1件ずつ確かめ、ページがなくなった資料と、ウェブに題名しかない論文・雑誌記事は入れていません。1958年以降の古い資料は、国立国会図書館デジタルコレクションの全文検索（ログインなしで読めるもの）でもさがしました。{S.ndl}",
                f"<b>読み取り方</b>：それぞれの資料を AI が読み、あらかじめ決めた {n_codes} の特徴（5つの観点）があるかどうかを、「中心的に扱っている」「触れている」の2段階で記録しました。そのうち、前提のことば {n_codes - n_link} 語はつながりに使わず、{n_link} 語をつながりのキーワードにしています（「キーワードの選び方（一般論）」）。",
                f"<b>本文を読めなかった資料</b>：{n_ex}件は、サイトの設定や画像だけのPDFなどで本文を読めなかったため、要旨・抄録や紹介文、検索結果の抜粋から読み取りました（一覧に「抜粋」と表示）。",
                f"<b>ことばを入れる</b>：入れたことばを、資料の題名・発行元・要点と、読み取った特徴（キーワード）から探して、関わる資料とつなぎます。あわせて、入れたことばと{_fill("@ext@")}で CiNii Research を検索し、まだこのマップに入っていない研究を右どなりの「別の宇宙」に出します。",
                "<b>注意</b>：AI の読み取りには誤りがありえます。研究や授業で使うときは、必ず元の資料で確かめてください。資料の本文はこのページに載せず、元のページへのリンクだけを置いています。",
            ]
        else:
            items = [
                f"<b>How documents were gathered</b>: on {MM.date_text(PUBLISHED, lang)}, by web search, combining the story’s title with the names of prefectures, boards of education, education centers, affiliated schools, publishers and classroom activities. Only material published by boards of education, education centers, schools (including university-affiliated schools), universities, publishers, academic societies and study groups is included; Wikipedia, note, personal blogs, social media, material-sharing sites, school newsletters and video-only pages without commentary are not. Documents on sites closed over the New Year holidays (such as Tokyo Shoseki’s Tōsho E-net and Aichi Prefecture’s Moral BOX) will be checked and added once the sites reopen.",
                f"<b>Covering the papers</b>: we searched CiNii Research and J-STAGE for the story’s title across every year since 1958, when moral education became a weekly lesson in Japanese schools. {S.found_en} The oldest document is from {y0}{S.origin_note_en}.",
                f"<b>Only what anyone can read</b>: we include only documents that boards of education, universities, publishers and others have put online themselves and that anyone can read on the web. Unauthorized copies are not included. We checked the links one by one and left out documents whose pages are gone, and papers and articles for which only the title is online. For older material since 1958 we also ran full-text searches of the National Diet Library Digital Collections (items open without login). {S.ndl_en}",
                f"<b>How they were read</b>: AI read each document and recorded, for {n_codes} preset features (the five viewpoints), whether it treats each as a main topic or mentions it. Of these, {n_codes - n_link} premise words are not used for links, and {n_link} serve as linking keywords (see “How keywords are chosen”).",
                f"<b>Documents whose full text we could not read</b>: {n_ex} were read from a summary, introduction or search excerpt because of site settings or image-only PDFs (marked “excerpt”).",
                f"<b>Type a word</b>: your word is searched in each document’s title, publisher, summary and recorded features, and linked to related documents. It is also searched together with {_fill("@ext_en@")} on CiNii Research, and studies not yet on this map appear in the parallel universe to the right.",
                "<b>Caution</b>: AI readings can contain errors. Check the original document before using it in research or teaching. This page does not reproduce any document; it links to the originals.",
            ]
        return "".join(f"<li>{x}</li>" for x in items)

    def _page(lang, H, C):
        ja = lang == "ja"
        t = TX[lang]
        esc = H.esc
        j = H.jp if ja else H.esc
        data, order = build(lang)
        docs = data["papers"]
        raw = {d["id"]: d for d in DOCS}
        vocab = data["keywords"]
        df = Counter(k for d in docs for k in d["kw"])
        linked = [c for c in vocab if df[c] >= 2]
        years = [d["year"] for d in docs if d["year"]]
        lead = "".join(f"<p>{j(x)}</p>" for x in t["lead"])
        nums = (f'<ul class="tj-nums"><li><b>{len(docs)}</b>{t["nums"][0]}</li><li><b>{len(TYPES)}</b>{t["nums"][1]}</li>'
                f'<li><b>{len(linked)}</b>{t["nums"][2]}</li><li><b>{min(years)}</b>{t["nums"][3]}</li></ul>') if ja else (
                f'<ul class="tj-nums"><li><b>{len(docs)}</b> {t["nums"][0]}</li><li><b>{len(TYPES)}</b> {t["nums"][1]}</li>'
                f'<li><b>{len(linked)}</b> {t["nums"][2]}</li><li>{t["nums"][3]} <b>{min(years)}</b></li></ul>')
        body = H.phero(lang, t["en"], j(t["h1"]), "", *MM.MARK, t["crumbs"])
        legend = "".join(f'<li><i style="--k:{f["color"]}"></i>{esc(f["label"])}</li>' for f in data["fields"].values())
        u = data["ui"]
        # 集めた資料の一覧（番号つき）
        by_type = {k: [d for d in order if d["field"] == k] for k in TYPES}
        plist = "".join(
            f'<div class="tj-g"><h3><i style="--k:{TYPES[k][1]}"></i>{esc(data["fields"][k]["label"])} <small>{len(v)}</small></h3><ol class="tj-links">' +
            "".join(f'<li><a href="{esc(d["url"])}" target="_blank" rel="noopener"><b class="tj-no">{d["no"]}</b>{esc(d["title"])}<span class="ar" aria-hidden="true">↗</span></a>'
                    f'<small>{esc(d["org"])}{(("（" + esc(d["author"]) + "）") if ja else (" (" + esc(d["author"]) + ")")) if d["author"] else ""} ・ {d["year"] or t["year_unknown"]} ・ {esc(d["kind"])}'
                    f'{(" ・ " + esc(d["tb"])) if d["tb"] else ""} ・ {t["read"]}{"：" if ja else ": "}{t["srcw"][d["src"]]}{t["textw"] if raw[d["id"]].get("hit") == "text" else ""}</small>'
                    f'<button type="button" class="tj-onmap" data-p="{d["id"]}">{t["onmap"]}</button></li>' for d in v) + "</ol></div>"
            for k, v in by_type.items())
        G = data["groups"]
        klist = "".join(
            f'<div class="tj-kg"><h4><i style="--k:{v["color"]}"></i>{esc(v["label"])}</h4><p>' +
            "".join(f'<button type="button" class="rk" data-k="{c}" style="--k:{vocab[c]["color"]}"{"" if df[c] >= 2 else " disabled"}>{esc(vocab[c]["label"])}<small>{df[c]}</small></button>'
                    for c in GROUPS[g]["ids"] if c in vocab) + "</p></div>" for g, v in G.items())
        n_ex = sum(d["src"] == "抜粋" for d in docs)
        n_ti = sum(d["src"] == "題名" for d in docs)
        upd = MM.date_text(UPDATED, lang)
        upd_line = (f'<p class="tj-upd">最終更新：{upd}（資料{len(docs)}件）・<a href="#cite">引用のしかた</a>・<a href="{CSV[lang]}" download>資料の一覧（CSV）</a></p>' if ja else
                    f'<p class="tj-upd">Last updated {upd} ({len(docs)} documents) · <a href="#cite">How to cite</a> · <a href="{CSV[lang]}" download>Document list (CSV)</a></p>')
        cite = _cite(lang, len(docs), esc, j)
        body += f'''<section class="band tj-intro"><div class="wrap">{lead}{nums}{upd_line}{MM.request_chip(lang, H)}</div></section>
    <section class="rmap-band"><div class="wrap">
    <div class="rmap{LV["cls"]}" id="rmap">
    <div class="rmap-stage"><canvas role="img" aria-label="{esc(t["canvas"])}"></canvas>
    {R.stage_controls(u, len(linked), legend, t["modes"], esc)}
    </div>
    <p class="rmap-rotate">{j(t["rotate"])}</p>
    <noscript><p class="rmap-nos">{j(t["noscript"])}</p></noscript>
    </div></div></section>
    <section class="band rmap-below-band{LV["below"]}"><div class="wrap">
    <div class="rmap-stars" data-starbox hidden><h2>{j(t["star_h"])}</h2><p>{j(t["star_p"])}</p><ol class="rmap-starlist"></ol>{R.star_method(lang, "資料" if ja else "document", False, bridge=False, kwstar=True)}</div>
    <h2>{j(t["list_h"].format(n=len(docs)))}</h2><p class="tj-note">{j(t["list_note"])} <a href="{CSV[lang]}" download>{"一覧をCSVでダウンロード" if ja else "Download the list as CSV"}</a></p><div class="tj-cols">{plist}</div>
    <div class="rmap-ext" data-extbox hidden><h2>{j(t["ext_h"])}</h2><p>{j(t["ext_lead"])}</p><ol class="rmap-extlist" aria-live="polite"></ol></div>
    <div class="tj-below">
    <div><h2>{j(t["kw_h"])}</h2><p class="tj-note">{j(t["kw_note"])}</p><div class="rmap-kwlist">{klist}</div>{_rule_box(lang, vocab, esc)}</div>
    <div><h2>{j(t["log_h"])}</h2><ol class="rmap-log" aria-live="polite"><li class="empty">{j(t["log_empty"])}</li></ol></div>
    </div>
    <h2>{j(t["find_h"])}</h2>{_findings(lang, docs, esc)}
    <div class="rs-how tj-method"><h3>{j(t["method_h"])}</h3><ul>{_methods(lang, len(GOF), len(LINK), n_ex, n_ti, min(years))}</ul></div>
    {cite}
    <p class="xback"><a class="more" href="{MM.HUB[lang]}">{j(t["back"])}</a></p>
    </div></section>
    <script type="application/json" id="rmap-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
    <script src="/assets/research.js?v={H.ASSET_V["research.js"]}" defer></script>'''
        path = PATHS[lang]
        title, desc = t["title"].format(n=len(docs)), t["desc"].format(n=len(docs), y0=min(years))
        story = {"@type": "CreativeWork", "name": S.ja if ja else f"{S.en} ({S.ro})", "author": {"@type": S.author[0], "name": S.author[1] if ja else S.author[2]}}
        ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["h1"], "url": C.SITE_URL + path, "inLanguage": lang,
              "description": desc, "isPartOf": {"@type": "CollectionPage", "url": C.SITE_URL + MM.HUB[lang]}, "about": story,
              "datePublished": PUBLISHED, "dateModified": UPDATED}
        import datetime
        return dict(path=path, alt=PATHS["en" if ja else "ja"], title=title, desc=desc, body=body, crumbs=t["crumbs"],
                    ld=[H.ld_org(lang), ld, _dataset_ld(lang, C, docs, vocab, linked, years, story)],
                    image=OG[lang], lastmod=datetime.date.fromisoformat(UPDATED))

    def _cite_text(lang, n):
        """引用のしかた（閲覧日はページを開いた日を JS が入れる。JS がないときは空欄）。"""
        upd = MM.date_text(UPDATED, lang)
        y = PUBLISHED[:4]
        if lang == "ja":
            return (f"一般社団法人ラーニング・プランニング研究所（{y}）「教材「{S.ja}」つながりマップ」『道徳教材つながりマップ』{upd}更新（資料{n}件）. "
                    f"https://learning-planning.github.io{PATHS['ja']}"), "（閲覧日：{d}）"
        return (f"Learning Planning Institute. ({y}). {S.en} ({S.ro}) lesson-plan map [Interactive map]. In Moral Story Maps. "
                f"Updated {upd} ({n} documents). https://learning-planning.github.io{PATHS['en']}"), " (accessed {d})"

    def _cite(lang, n, esc, j):
        ja = lang == "ja"
        text, acc = _cite_text(lang, n)
        blank = "　　年　月　日" if ja else "…"
        acc_html = esc(acc).replace("{d}", f'<span data-today="{lang}">{blank}</span>')
        h, p, note, btn = (("このマップを引用するとき", "論文・レポート・研修の資料などで、このマップや「読み取りから見えること」を使うときは、次のように出典を書いてください。",
                            "個々の指導案や論文の内容を引用するときは、元の資料を確かめ、その資料を出典にしてください。", "コピーする") if ja else
                           ("How to cite this map", "If you use this map or “What the readings show” in a paper, report or training material, please cite it like this:",
                            "To quote a particular lesson plan or paper, check the original document and cite it instead.", "Copy"))
        return (f'<div class="mm-cite" id="cite"><h3>{j(h)}</h3><p>{j(p)}</p>'
                f'<p class="mm-cite-t" id="cite-text">{esc(text)}{acc_html}</p>'
                f'<p class="mm-cite-row"><button type="button" class="btn mm-copy" data-copy="#cite-text" data-done="{"コピーしました" if ja else "Copied"}">{btn}</button></p>'
                f'<p class="tj-note">{j(note)}</p></div>')

    def _dataset_ld(lang, C, docs, vocab, linked, years, story):
        """Google のデータセット検索などに向けて、集めた資料の一覧を Dataset として示す（中身はページに見えている一覧と同じ）。"""
        ja = lang == "ja"
        path = PATHS[lang]
        text, _acc = _cite_text(lang, len(docs))
        name = (f"教材「{S.ja}」の指導案・実践報告・研究資料の一覧（{len(docs)}件）" if ja else
                f"Lesson plans, practice reports and studies on the moral education story “{S.en}” ({len(docs)} documents)")
        desc = (f"道徳の読み物教材「{S.ja}」（{S.author[1]}）について、全国の教育委員会・教育センター・学校・大学・教科書会社・研究会がインターネットで公開している指導案・実践報告・研究資料と、"
                f"CiNii Research・J-STAGE で見つけた論文 {len(docs)}件の一覧。資料ごとに、題名・発行元・著者・年・資料の種類・元の資料へのリンクと、"
                f"研究所が読み取った特徴（授業の考え方・授業の方法（発問・場面）・学習活動・価値のとらえ方・研究の論点の5つの観点、{len(linked)}のキーワード）を記録しています。資料の本文は含みません。" if ja else
                f"A list of {len(docs)} lesson plans, practice reports and studies on the Japanese moral education story “{S.en}” ({S.ro}), "
                "published online by boards of education, education centers, schools, universities, textbook publishers and study groups across Japan, plus papers found on CiNii Research and J-STAGE. "
                f"For each document it records the title, publisher, author, year, type and a link to the original, with features read by the institute under five lenses "
                f"(view of the lesson, methods, activities, ways of reading the value, research issues; {len(linked)} keywords). It does not contain the documents themselves.")
        kws = ["道徳", "道徳科", S.ja, "指導案", "発問", "読み物教材", LV["school"], S.item_ja] if ja else ["moral education", "Japan", S.ro, S.en, LV["school_en"], "lesson plans", "reading materials"]
        kws += [vocab[c]["label"] for c in linked][:20]
        return {"@context": "https://schema.org", "@type": "Dataset", "@id": C.SITE_URL + path + "#dataset", "name": name, "description": desc,
                "url": C.SITE_URL + path, "inLanguage": lang, "isAccessibleForFree": True, "keywords": kws,
                "creator": {"@id": C.SITE_URL + "/#org"}, "publisher": {"@id": C.SITE_URL + "/#org"},
                "datePublished": PUBLISHED, "dateModified": UPDATED, "temporalCoverage": f"{min(years)}/{max(years)}",
                "spatialCoverage": {"@type": "Place", "name": "日本" if ja else "Japan"}, "about": story, "creditText": text,
                "variableMeasured": (["題名", "発行元", "著者", "年", "資料の種類", "発行元の種類", "読み取り（本文・抜粋・題名のみ）", "キーワード"] if ja else
                                     ["title", "publisher", "author", "year", "document type", "publisher type", "read from (full text, excerpt, title only)", "keywords"]),
                "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": C.SITE_URL + CSV[lang]}],
                "isPartOf": {"@type": "CollectionPage", "url": C.SITE_URL + MM.HUB[lang]}}

    def csv_text(lang):
        """集めた資料の一覧（CSV、Excel で開けるよう BOM 付き）。題名・発行元・年・リンクなどの情報だけで、本文や要点は入れない。"""
        import csv
        import io
        ja = lang == "ja"
        data, order = build(lang)
        vocab = data["keywords"]
        safe = lambda v: ("'" + v) if isinstance(v, str) and v and v[0] in "=+-@" else v  # 表計算ソフトで式として動かないように
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\r\n")
        w.writerow(["番号", "題名", "発行元", "著者", "年", "資料の種類", "発行元の種類", "教科書", "読み取り", "キーワード", "URL"] if ja else
                   ["No", "Title (our translation)", "Publisher", "Author", "Year", "Type", "Publisher type", "Textbook", "Read from", "Keywords", "URL (Japanese)"])
        srcw = TX[lang]["srcw"]
        for d in sorted(order, key=lambda x: x["no"]):
            kw = "; ".join(vocab[c]["label"] for c in d["kw"] if c in vocab)
            w.writerow([safe(x) for x in [d["no"], d["title"], d["org"], d["author"], d["year"] or "", d["kind"], data["fields"][d["field"]]["label"],
                                          d["tb"], srcw[d["src"]], kw, d["url"]]])
        return "\ufeff" + buf.getvalue()

    def files(lang):
        """ページのほかに書き出すファイル（build.py が書く）。"""
        return [(CSV[lang], csv_text(lang))]

    _CARD = {}

    def card(lang):
        """道徳教材つながりマップの入口とトップページに出すカードの中身。"""
        if lang not in _CARD:
            data, _order = build(lang)
            docs = data["papers"]
            df = Counter(k for d in docs for k in d["kw"])
            ja = lang == "ja"
            byno = sorted(docs, key=lambda d: d["no"])
            ring = [data["fields"][byno[i * len(byno) // 28]["field"]]["color"] for i in range(28)]  # 資料の種類の色（番号順に28点）
            _CARD[lang] = dict(
                path=PATHS[lang], en=S.en if ja else f"{S.ja} ({S.ro})",
                h=f"「{S.ja}」" if ja else f"“{S.en}”",
                p=(f"{S.card}（{S.school}、{S.author[1]}）。指導案・実践報告・研究資料を、発問・活動・価値のとらえ方などのキーワードでつないでいます。" if ja else
                   f"{S.card_en} ({S.school_en}, {S.author[2]}). Lesson plans, practice reports and studies are linked by keywords about questions, activities and ways of reading the value."),
                n=len(docs), kw=sum(1 for c in data["keywords"] if df[c] >= 2), y0=min(d["year"] for d in docs if d["year"]),
                ring=ring, level=LEVEL, kws=[g["color"] for g in GROUPS.values()])
        return _CARD[lang]

    def pages(lang, H, C):
        return [_page(lang, H, C)]

    return SimpleNamespace(PATHS=PATHS, CSV=CSV, OG=OG, PUBLISHED=PUBLISHED, UPDATED=UPDATED, GRADES=GRADES, LEVEL=LEVEL, GROUPS=GROUPS, DOCS=DOCS, TX=TX,
                           build=build, files=files, card=card, pages=pages, slug=S.slug, S=S)
