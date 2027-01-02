"""教材「かぼちゃのつる」つながりマップ（/moral-maps/kabocha.html・/en/moral-maps/kabocha.html）。2027年1月2日、ご依頼により公開（同日、正式に公開）。

小学校の教材の2つ目。集め方・読み取り方・キーワードの選び方・中心文献は「手品師」（tejina_map.py）と同じ方針で、ページの形も同じ（直すときは全部の教材を見る）。
- データは kabocha_data.py、英語は kabocha_en.py。
- 見た目は小学校の教材の型（手品師と同じ色と、輪の並び）。
"""
import json
from collections import Counter

import moral_maps as MM
import research as R
import tejina_map as T
import kabocha_data as D
import kabocha_en as E

PATHS = {"ja": "/moral-maps/kabocha.html", "en": "/en/moral-maps/kabocha.html"}
CSV = {"ja": "/moral-maps/kabocha-documents.csv", "en": "/en/moral-maps/kabocha-documents.csv"}  # 集めた資料の一覧（題名・発行元・年・リンクなど。本文や要点は入れない）
OG = {"ja": "/assets/img/og/moral-maps-kabocha.png", "en": "/assets/img/og/moral-maps-kabocha-en.png"}  # SNS で共有されたときの画像（make_map_og.py）
# 公開日と最終更新日。資料を足したり外したりしたら UPDATED を変える（ページの「最終更新」・引用のしかた・サイトマップの lastmod・構造化データに出る）
PUBLISHED, UPDATED = "2027-01-02", "2027-01-02"
GRADES = (1,)  # 学年（入口のページの学年のタブ。中学校の教材は中1＝1）
ITEMS = ("節度、節制",)  # 内容項目（入口の「内容項目から選ぶ」。名前は moral_maps.VIEWS）
LEVEL = "es"  # 小学校の教材（moral_maps.LEVELS）
W2 = {2: 3, 1: 1}

# どの教材にも当てはまる5つの観点（キーワードの選び方の一般論）
_GD = {  # 色は小学校の教材の型（手品師と同じ）
    "view": ("授業の考え方", "心情を追うか、考え議論するか、問題を解決するかなど、授業のとらえ方の違い。"),
    "method": ("授業の方法（発問・場面）", "どの場面を取り上げ、何を問い、教材をどう示すかの違い。"),
    "act": ("学習活動・道具", "役割演技、紙芝居、吹き出し、朝顔とのつながりなど、授業の中の活動と道具の違い。"),
    "value": ("価値のとらえ方", "内容項目（「かぼちゃのつる」なら「節度、節制」）そのものではなく、それをどうとらえるかの違い。"),
    "study": ("教材研究・研究の論点", "教材「かぼちゃのつる」そのものの検討や、研究で議論されてきた論点。"),
}
GROUPS = {g: dict(label=v[0], color=T.GROUPS[g]["color"], desc=v[1], ids=[c for c, _l, cat in D.VOCAB if cat == g]) for g, v in _GD.items()}
GOF = {c: g for g, v in GROUPS.items() for c in v["ids"]}
RELABEL = {}
ALIAS = {"yakuwari": ["ロールプレイ", "動作化", "劇"], "kamishibai": ["ペープサート", "パネルシアター", "挿絵"], "fukidashi": ["ふきだし"], "asagao": ["あさがお", "生活科", "写真"],
         "hanashiai": ["話し合い", "話合い", "グループ", "ペア"], "sheet": ["ワークシート", "道徳ノート"], "ict": ["タブレット", "ICT", "端末", "デジタル教材"],
         "setsuwa": ["説話"], "anketo": ["アンケート"], "hyouka": ["評価"], "meiwaku": ["迷惑", "わがまま", "自分勝手"], "chuukoku": ["注意", "忠告"], "yarisugi": ["節度", "節制", "がまん"],
         "negai": ["成長", "個性", "共感"], "giron": ["議論"], "tamen": ["多面的", "多角的"], "hihan": ["批判", "罰", "体罰"], "gensaku": ["大蔵宏之", "母の友", "文部省"], "bungaku": ["国語", "文学", "読み聞かせ"],
         "jinken": ["権利"], "jiga": ["自分との関わり"], "dokode": ["どこでやめるか", "解決"], "mawari": ["みつばち", "ちょうちょ", "すいか", "こいぬ"], "namida": ["泣く", "トラック"]}


# 前提のことば（つながりに使わない）
READ = [d for d in D.ALL_DOCS if d["src"] != "題名" and not d.get("bulk")]  # CiNii・J-STAGE からまとめて足した論文（kabocha_data.M）は数えない
DF_READ = Counter(k for d in READ for k in d["f"])
TEIBAN = 0.7
PREMISE_RULE = {"tamen": "目標の文言", "hyouka": "様式の欄"}
PREMISE_DATA = {c: DF_READ[c] / len(READ) for c in GOF if DF_READ[c] / len(READ) >= TEIBAN}
PREMISE = set(PREMISE_RULE) | set(PREMISE_DATA)
LINK = {c for c in GOF if c not in PREMISE}

TX = {
    "ja": dict(
        h1="教材「かぼちゃのつる」つながりマップ", en="Moral Story Map", crumbs=[("ホーム", "/"), ("道徳教材つながりマップ", MM.HUB["ja"]), ("「かぼちゃのつる」", PATHS["ja"])],
        title="「かぼちゃのつる」の指導案・発問・研究{n}件をつなぐマップ｜道徳教材つながりマップ｜一般社団法人ラーニング・プランニング研究所",
        desc=("小学校1年生の道徳の教材「かぼちゃのつる」の指導案・発問・板書・役割演技から研究論文まで、全国の教育委員会・学校・大学・教科書会社などが公開する{n}件を集め、"
              "授業の考え方・発問・活動・価値のとらえ方などのキーワードでつないだマップ（{y0}年〜）。"),
        lead=["全国の教育委員会・教育センター・学校・大学・教科書会社などがインターネットで公開している、小学校1年生の道徳の教材「かぼちゃのつる」の指導案・実践報告・研究資料を集めて、そのつながりを描きました。",
              "資料の点を押すたびに、その資料とほかの資料をつなぐキーワードがひとつ見つかります。点の中の数字は資料の番号です。"],
        nums=["件の資料", "種類の発行元", "のキーワード", "年から"],
        canvas="「かぼちゃのつる」の資料とキーワードのつながりを描いたマップ。下の「集めた資料の一覧」からも操作できます。",
        star_h="まず読みたい「中心文献」",
        star_p=("ここに出るのは、特徴的なことばでほかの多くの資料とつながる「多くとつながる文献」（金色の ★、同じ種類からは2件まで）です。"
                "キーワードを押すと、そのことばの中心文献（そのことばを中心的に扱う資料のうち、そのことばでつながる資料の「重心」にいちばん近い資料）も ★ で光り、パネルの上に出ます。"
                "題名だけの資料は中心文献にしません。「さらに読む文献」で、その資料を中心にした宇宙に移り、CiNii Research で関連する研究を探します。"),
        list_h="集めた資料の一覧（{n}件）", list_note="題名を押すと元の資料が開きます。「マップで見る」で、マップの上のその資料を選べます。題名の前の番号は、マップの点の中の数字や、パネルの一覧の番号と同じです。",
        onmap="マップで見る", year_unknown="年不明", read="読み取り",
        srcw={"本文": "本文", "抜粋": "抜粋", "題名": "題名のみ"}, textw="（本文で「かぼちゃのつる」に言及）",
        ext_h="別の宇宙で見つかった研究",
        ext_lead="入れたことばと「かぼちゃのつる」で CiNii Research を検索して見つけた、このマップにまだ入っていない論文と図書です（J-STAGE の学会誌、大学のリポジトリの紀要、国立国会図書館の雑誌記事索引などをまとめて探せます。Wikipedia・note・個人のブログなどは出しません）。中身は読み取っていないので、つながりは引いていません。",
        kw_h="キーワードから探す", kw_note="押すと、そのキーワードでつながる資料がマップに出ます。数字は、そのキーワードが読み取れた資料の数です。",
        log_h="見つけたつながり", log_empty="まだありません。マップで資料の点を押すか、ことばを入れてください。",
        find_h="読み取りから見えること", method_h="作り方と注意", back="道徳教材つながりマップへ", rotate="スマホを横向きにすると、マップを大きく見られます。",
        noscript="このマップを見るには JavaScript を有効にしてください。資料の一覧は下にあります。", modes="マップの使い方"),
    "en": dict(
        h1="“The Pumpkin Vine” lesson-plan map", en="Moral Story Map", crumbs=[("Home", "/en/"), ("Moral Story Maps", MM.HUB["en"]), ("“The Pumpkin Vine”", PATHS["en"])],
        title="“The Pumpkin Vine” (Kabocha no Tsuru): {n} moral education lesson plans and studies mapped | Moral Story Maps | Learning Planning Institute",
        desc=("Lesson plans, key questions and studies on “The Pumpkin Vine” (Kabocha no Tsuru), a Japanese Grade 1 moral education story: {n} documents published online by boards of education, "
              "schools, universities and publishers across Japan, linked by keywords about the lesson, questions, activities and ways of reading the value ({y0}–)."),
        lead=["“The Pumpkin Vine” (Kabocha no Tsuru) is one of the best-known readings in Japanese Grade 1 moral education. On a bright morning a pumpkin stretches its vine out of its own field. A bee, a butterfly, a watermelon and a puppy ask it to stop, but it keeps going until a passing cart (a truck in today’s textbooks) cuts the vine, and it cries. "
              "We gathered lesson plans, practice reports and studies on it that boards of education, schools, universities and publishers have put online, and drew how they connect.",
              "Each time you tap a document, one keyword that links it to others is found. The number in each dot is the document’s number. Documents are in Japanese; titles here are our translations."],
        nums=["documents", "kinds of publisher", "keywords", "from"],
        canvas="A map of documents on “The Pumpkin Vine” and the keywords that link them. You can also use the list of documents below.",
        star_h="Start with the key documents",
        star_p=("Listed here are the most-connected documents (gold ★, at most two of each kind), which share distinctive words with many others. "
                "When you open a keyword, its own key document also lights up with ★ and appears at the top of the panel: among the documents that treat the keyword as a main topic, the one closest to the centroid of all the documents it links. "
                "Documents we could read only by title are never key documents. Use “More to read” to move to a universe centered on a document and search CiNii Research for related studies."),
        list_h="All documents ({n})", list_note="Tap a title to open the original (in Japanese). “See on the map” selects it on the map. The number before each title matches the number in its dot and in the panel lists.",
        onmap="See on the map", year_unknown="year unknown", read="Read from",
        srcw={"本文": "full text", "抜粋": "excerpt", "題名": "title only"}, textw=" (mentions the story in its text)",
        ext_h="Found in the parallel universe",
        ext_lead="Papers and books found on CiNii Research with your words and “かぼちゃのつる” (The Pumpkin Vine) that are not on this map yet (it covers J-STAGE journals, university repositories and the National Diet Library’s article index; Wikipedia, note and personal blogs are left out). Their contents have not been read, so no links are drawn.",
        kw_h="Start from a keyword", kw_note="Tap a keyword to see the documents it links on the map. The number is how many documents it was found in.",
        log_h="Links found", log_empty="Nothing yet. Tap a document on the map, or type a word.",
        find_h="What the readings show", method_h="How the map was made, and cautions", back="Back to Moral Story Maps", rotate="Turn your phone sideways to see the map larger.",
        noscript="Please turn on JavaScript to use the map. The list of documents is below.", modes="How to use the map"),
}

UI_JA = {
    "xf_orig": "もとの資料の分野：{d}。",
    "hint": "資料の点を押すと、つながりのキーワードが見つかります", "pairs": "件の資料がつながりました",
    "done": "この資料から見つかるつながりは、ぜんぶ見つかりました。", "linked": "つながっている資料", "detail": "",
    "appears": "このキーワードがある資料", "papers_unit": "件", "logfmt": "「{k}」で {n}件の資料がつながりました（{p}）",
    "hint_word": "ことばを入れると、そのことばに関わる資料とつながります", "ph": "例：紙芝居、役割演技、涙、原作",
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
UI_EN = {
    "xf_orig": "Field of the original document: {d}.",
    "hint": "Tap a document to find the keywords that link it", "pairs": "documents linked",
    "done": "All the links from this document have been found.", "linked": "Linked documents", "detail": "",
    "appears": "Documents with this keyword", "papers_unit": "", "logfmt": "“{k}” links {n} documents ({p})",
    "hint_word": "Type a word to link the documents it relates to", "ph": "e.g. role-play, tears, original tale",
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


def _lab(c, lang):
    if lang == "en":
        return E.LAB_EN.get(c, c)
    return RELABEL.get(c, {k: l for k, l, _ in D.VOCAB}[c])


def _groups(lang):
    if lang == "ja":
        return GROUPS
    return {g: dict(v, label=E.GROUP_EN[g][0], desc=E.GROUP_EN[g][1]) for g, v in GROUPS.items()}


def build(lang):
    """マップに渡すデータと、ページを作るのに使う値"""
    ja = lang == "ja"
    G = _groups(lang)
    docs = []
    for d in D.ALL_DOCS:
        en = E.DOC_EN[d["id"]]
        label = d["type"]
        color = D.TYPES[label][1]
        kw = {k: W2[v] for k, v in d["f"].items() if k in LINK}
        short, title, q = (d["short"], d["title"], d["q"]) if ja else en
        org = d["org"] if ja else E.ORG_EN[d["org"]]
        kind = d["kind"] if ja else E.KIND_EN[d["kind"]]
        grade = d["grade"] if ja else E.GRADE_EN[d["grade"]]
        tb = d["tb"] if ja else E.TB_EN.get(d["tb"], d["tb"])
        note = {"本文": ("資料の本文から読み取りました。", "Read from the full text."),
                "抜粋": ("この資料は本文を読めなかったため、要旨・抄録や紹介文、検索結果の抜粋から読み取りました。", "We could not read the full text, so this was read from a summary, introduction or search excerpt."),
                "題名": ("CiNii Research の論文情報（題名など）から読み取りました。本文は読んでいません。", "Read from the CiNii Research record (title and so on) only; the full text was not read.")}[d["src"]][0 if ja else 1]
        if d.get("hit") == "text":  # J-STAGE の本文検索で見つかった論文
            note = ("J-STAGE の本文検索で、本文に「かぼちゃのつる」が出てくる論文として見つかりました。題名などの論文情報だけから読み取っており、どのくらい「かぼちゃのつる」を扱っているかは確かめていません。" if ja else
                    "Found by J-STAGE’s full-text search as a paper whose text mentions “The Pumpkin Vine.” Read from its record only; how much it discusses the story has not been checked.")
        elif d.get("bulk"):
            note = (f'{d.get("via", "CiNii Research")} の論文情報（題名・キーワード{"・抄録" if d["src"] == "抜粋" else ""}）から読み取りました。本文は読んでいません。' if ja else
                    f'Read from the {d.get("via", "CiNii Research")} record (title, keywords{", abstract" if d["src"] == "抜粋" else ""}) only; the full text was not read.')
        docs.append(dict(id=d["id"], short=short, title=title, org=org, author=d["author"], who=d["author"] or org, year=d["year"], field=label,
                         color=color, kind=kind, grade=grade, tb=tb, q=q, kw=kw, url=d["url"], src=d["src"],
                         go=dict(kind="ext", url=d["url"], chip=("資料を開く" if ja else "Open"),
                                 label=("資料を開く（元のページ）" if ja else "Open the original page (Japanese)"), note=note)))
        # 「ことばを入れる」で探す文字（日本語の題名・要点と、読み取った特徴。英語版は英語も足す）
        tx = [d["title"], d["org"], d["author"], d["kind"], d["grade"], d["tb"], d["q"]] + [_lab(k, "ja") for k in d["f"]]
        if not ja:
            tx += [en[1], en[2], E.ORG_EN[d["org"]]] + [_lab(k, "en") for k in d["f"]]
        docs[-1]["tx"] = " ".join(tx)
    kind_ja = {d["id"]: d["kind"] for d in D.ALL_DOCS}
    for x in docs:  # 資料の種類のまとまり（指導案・授業の資料／論文・研究・解説）
        x["kg"] = MM.kind_group(kind_ja[x["id"]])
    order = [x for t in D.TYPES for x in sorted([x for x in docs if x["field"] == t], key=lambda x: -(x["year"] or 0))]
    for i, x in enumerate(order, 1):
        x["no"] = i
    vocab = {c: dict(label=_lab(c, lang), color=GROUPS[GOF[c]]["color"], cat=cat, group=GOF[c],
                     alias=ALIAS.get(c, []) + ([_lab(c, "ja")] if not ja else [])) for c, l, cat in D.VOCAB if c in LINK}
    ui = dict(R.TXT[lang]["ui"], **(UI_JA if ja else UI_EN))
    opts = dict(dense=True, layout="ring", ext="cinii", extCount=12, extBooks=4, extPrefix="かぼちゃのつる", bridgeStars=False, kwStars=True,
                fieldDisc0=["edu", "moral"],  # 「さらに読む文献」の分野：資料はどれも道徳教育
                yearFilter=True, yearMin=1958,  # 期間で選ぶ（すべての年／年代を区切る）。道徳の時間の特設（1958年）から
                pubFilter=True, kindGroups=MM.kind_groups_opt(lang))  # 資料をしぼる（資料の種類・発行元。12/28）
    MM.add_facets(docs, D.ALL_DOCS, G, GOF, lambda c: _lab(c, lang), opts)  # 条件を重ねてさがす（1/2）
    fields = {k: dict(label=(v[0] if ja else E.TYPE_EN[k]), color=v[1]) for k, v in D.TYPES.items()}
    data = dict(lang=lang, papers=docs, keywords=vocab, fields=fields, ui=ui, opts=opts,
                groups={g: dict(label=v["label"], color=v["color"], desc=v["desc"]) for g, v in G.items()})
    return data, order


def _findings(lang, docs, esc):
    """読み取りから見えること（数えただけの結果）。前提のことばも数える"""
    ja = lang == "ja"
    allf = {d["id"]: d["f"] for d in D.ALL_DOCS}
    raw = {d["id"]: d for d in D.ALL_DOCS}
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
    h.append(f'<div class="tj-two"><div><h3>{("授業の資料（" + str(len(lessons)) + "件）に多いもの") if ja else ("More common in lesson materials (" + str(len(lessons)) + ")")}</h3><ul class="tj-list">{lr}</ul></div>'
             f'<div><h3>{("研究の論文など（" + str(len(research)) + "件）に多いもの") if ja else ("More common in research (" + str(len(research)) + ")")}</h3><ul class="tj-list">{rl}</ul></div></div>')
    old = [d for d in lessons if d["year"] and d["year"] <= 2017]
    new = [d for d in lessons if d["year"] and d["year"] >= 2018]
    tl = []
    for c in sorted(codes, key=lambda c: -(share(new, c) - share(old, c)))[:5]:
        a, b = sum(has(d, c) for d in old), sum(has(d, c) for d in new)
        tl.append(f'<li><b>{esc(_lab(c, lang))}</b>：' + (f'2017年まで {a}/{len(old)}件 → 2018年から {b}/{len(new)}件' if ja else f': up to 2017 {a}/{len(old)} → from 2018 {b}/{len(new)}').lstrip(": ") + "</li>")
    if not ja:
        tl = [x.replace("</b>：", "</b>: ") for x in tl]
    h.append(f'<h3>{"授業の資料を、道徳の教科化（小学校は2018年度から）の前と後で比べると" if ja else "Lesson materials before and after moral education became a subject (2018 for elementary schools)"}</h3>'
             f'<ul class="tj-list">{"".join(tl)}</ul>'
             f'<p class="tj-note">{"件数が少ないので、傾向の手がかりとして見てください。" if ja else "The numbers are small, so treat these as hints about trends."}</p>')
    tbc = Counter(raw[d["id"]]["tb"] for d in docs if raw[d["id"]]["tb"])
    h.append(f'<h3>{"教材の出典（教科書）が書かれていた資料" if ja else "Documents that name the textbook source"}</h3><p class="tj-chips">' +
             "".join(f'<span>{esc(k if ja else E.TB_EN.get(k, k))} <b>{v}</b></span>' for k, v in tbc.most_common()) + "</p>")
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
                '<li><b>資料を集めた条件</b>：教材名「かぼちゃのつる」と、話の筋そのもの（かぼちゃ・つる・みつばちやこいぬ・トラック）。</li>'
                '<li><b>内容項目</b>：その授業で教える価値（「かぼちゃのつる」なら「節度、節制」）。多くの授業者が共通して設定し、違いが出るのは授業の方法のほうだから。ただし、とらえ方の違い（「のびたい願い・成長」など）は分かれ目として残します。</li>'
                f'<li><b>制度・様式のことば</b>：道徳科・特別の教科 道徳、学習指導要領、文部科学省、教科書会社（出典）、指導案の様式の欄（{esc(_lab("hyouka", lang))}）。</li>'
                f'<li><b>学習指導要領の目標の文言</b>：{esc(_lab("tamen", lang))}（「多面的・多角的に考える」）など。どの授業でもねらいに書かれるため。</li>'
                f'<li><b>この教材の定番</b>：読み取れた資料（{len(READ)}件）の{round(TEIBAN * 100)}%以上に出てくることば。いまは {esc(pd) or "あてはまることばがありません"}。</li>'
                '</ol><p class="tj-note">前提のことばも、資料ごとの読み取りには残しています（「ことばを入れる」で探せます）。1件の資料にしか出てこないことばは、つながりになりません。</p></details>')
    return ('<details class="tj-rule" open><summary>How keywords are chosen (general rules)</summary>'
            '<p>Keywords are <b>words that divide the documents</b>: words some documents use and others do not. <b>Shared premises</b>, which every document has in common, say nothing about how documents differ, so they are not used for links. The same rules are meant to work for maps of other materials.</p>'
            f'<h4>Dividing words (five viewpoints)</h4><ul>{groups}</ul><h4>Shared premises (not used for links)</h4><ol>'
            '<li><b>What the documents were gathered by</b>: the title “The Pumpkin Vine” and the plot itself (the pumpkin, its vine, the bee and the puppy, the truck).</li>'
            '<li><b>The value item</b>: the value the lesson teaches (“moderation and self-control” for this story). Most teachers set the same one; what differs is how they teach it. Differences in how the value is understood (such as “the wish to grow”) are kept as dividing words.</li>'
            f'<li><b>Words from the system and forms</b>: moral education as a subject, the Course of Study, the Ministry of Education, textbook publishers (sources) and the assessment section of lesson-plan forms ({esc(_lab("hyouka", lang))}).</li>'
            f'<li><b>Wording from the Course of Study’s aims</b>: {esc(_lab("tamen", lang))} (“think from many angles”) and the like, written into the aims of almost every lesson.</li>'
            f'<li><b>Standard features of this material</b>: words found in {round(TEIBAN * 100)}% or more of the {len(READ)} documents we could read. Now: {esc(pd) or "none"}.</li>'
            '</ol><p class="tj-note">Premise words are still recorded for each document (you can search them with “Type a word”). A word found in only one document does not make a link.</p></details>')


def _methods(lang, n_codes, n_link, n_ex, n_ti):
    ja = lang == "ja"
    if ja:
        items = [
            "<b>集め方</b>：2027年1月2日に、教材名に都道府県名・教育委員会・教育センター・附属学校・教科書会社・活動の名前などを組み合わせて、ウェブ検索で探しました。教育委員会・教育センター・学校・大学（附属学校を含む）・教科書会社や教育出版社・学会・研究会が公開しているものに絞り、Wikipedia、note、個人のブログやSNS、教材共有サイト、学校だより、動画だけのページ（解説文のないもの）は入れていません。年末年始で休止中のサイト（東京書籍「東書Eネット」、愛知県教育委員会「モラルBOX」など）の資料は、再開したあとに確かめて足します。",
            "<b>論文の網羅</b>：道徳の時間が特設された1958年以降のすべてを対象に、CiNii Research と J-STAGE（題名・抄録・キーワード・本文）を「かぼちゃのつる」で検索しました。CiNii Research の13件のうち、だれでもウェブで読める道徳教育の論文3件と、J-STAGE の本文検索11件のうち題名・掲載誌・抄録から道徳教育の論文とわかるもの6件（CiNii と重なるものを除く）を入れ、野菜の病気の研究や、同じことばが出てくる詩の授業などは外しています（図書は入れていません）。あわせて、見つけた論文の文献表からたどった論文・報告4件を足しました。いちばん古い資料は2011年です（原作は1954年の雑誌『母の友』、道徳の資料としては1966年の文部省の指導資料から）。J-STAGE の本文検索で足した論文は、題名などの論文情報だけから読み取っているので、前提のことばの割合と「読み取りから見えること」の集計には入れていません。",
            "<b>だれでも読める資料にしぼる</b>：教育委員会・大学・出版社などが自分で公開し、だれでもウェブで読める資料だけを入れています。無断で転載されたものは入れません。2027年1月2日に「資料を開く」を1件ずつ確かめ、ページがなくなった資料と、ウェブに題名しかない論文・雑誌記事を外しました。1958年以降の古い資料は、国立国会図書館デジタルコレクションの全文検索（ログインなしで読めるもの）でもさがしました。「かぼちゃのつる」では、2011年より前の授業の資料は見つかっていません。",
            f"<b>読み取り方</b>：それぞれの資料を AI が読み、あらかじめ決めた {n_codes} の特徴（5つの観点）があるかどうかを、「中心的に扱っている」「触れている」の2段階で記録しました。そのうち、前提のことば {n_codes - n_link} 語はつながりに使わず、{n_link} 語をつながりのキーワードにしています（「キーワードの選び方（一般論）」）。",
            f"<b>本文を読めなかった資料</b>：{n_ex}件は、サイトの設定や画像だけのPDFなどで本文を読めなかったため、要旨・抄録や紹介文、検索結果の抜粋から読み取りました（一覧に「抜粋」と表示）。CiNii Research で見つけた論文は、大学のリポジトリや J-STAGE で本文を開けたものは本文から読み取り、残りの論文・雑誌記事 {n_ti}件は、題名などの論文情報だけから読み取りました（「題名のみ」）。",
            "<b>ことばを入れる</b>：入れたことばを、資料の題名・発行元・要点と、読み取った特徴（キーワード）から探して、関わる資料とつなぎます。あわせて、入れたことばと「かぼちゃのつる」で CiNii Research を検索し、まだこのマップに入っていない研究を右どなりの「別の宇宙」に出します。",
            "<b>注意</b>：AI の読み取りには誤りがありえます。研究や授業で使うときは、必ず元の資料で確かめてください。資料の本文はこのページに載せず、元のページへのリンクだけを置いています。",
        ]
    else:
        items = [
            "<b>How documents were gathered</b>: on 2 January 2027, by web search, combining the story’s title with the names of prefectures, boards of education, education centers, affiliated schools, publishers and classroom activities. Only material published by boards of education, education centers, schools (including university-affiliated schools), universities, publishers, academic societies and study groups is included; Wikipedia, note, personal blogs, social media, material-sharing sites, school newsletters and video-only pages without commentary are not. Documents on sites closed over the New Year holidays (such as Tokyo Shoseki’s Tōsho E-net and Aichi Prefecture’s Moral BOX) will be checked and added once the sites reopen.",
            "<b>Covering the papers</b>: we searched CiNii Research and J-STAGE (titles, abstracts, keywords and full text) for “かぼちゃのつる” across every year since 1958, when moral education became a weekly lesson in Japanese schools. Of 13 results on CiNii Research we included the 3 papers on moral education that anyone can read online; of 11 full-text results on J-STAGE, the 6 whose title, journal or abstract shows they are about moral education (leaving out one already found on CiNii). Studies of plant disease and lessons on a poem with similar words were left out, as were books. We also added 4 papers and reports traced from the references of the papers we found. The oldest document is from 2011 (the tale first appeared in the magazine Haha no Tomo in 1954, and in a Ministry of Education guide in 1966). The J-STAGE full-text results were read from their records only, so they are not counted in the premise-word shares or in “What the readings show.”",
            "<b>Only what anyone can read</b>: we include only documents that boards of education, universities, publishers and others have put online themselves and that anyone can read on the web. Unauthorized copies are not included. On 2 January 2027 we checked the links one by one and removed documents whose pages are gone, and papers and articles for which only the title is online. For older material since 1958 we also ran full-text searches of the National Diet Library Digital Collections (items open without login). For “The Pumpkin Vine” we found no lesson materials older than 2011.",
            f"<b>How they were read</b>: AI read each document and recorded, for {n_codes} preset features (the five viewpoints), whether it treats each as a main topic or mentions it. Of these, {n_codes - n_link} premise words are not used for links, and {n_link} serve as linking keywords (see “How keywords are chosen”).",
            f"<b>Documents whose full text we could not read</b>: {n_ex} were read from a summary, introduction or search excerpt because of site settings or image-only PDFs (marked “excerpt”). Papers found on CiNii Research were read from the full text when it was open in a university repository or on J-STAGE; the other {n_ti} papers and articles were read from their records only (“title only”).",
            "<b>Type a word</b>: your word is searched in each document’s title, publisher, summary and recorded features, and linked to related documents. It is also searched together with “かぼちゃのつる” on CiNii Research, and studies not yet on this map appear in the parallel universe to the right.",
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
    raw = {d["id"]: d for d in D.ALL_DOCS}
    vocab = data["keywords"]
    df = Counter(k for d in docs for k in d["kw"])
    linked = [c for c in vocab if df[c] >= 2]
    years = [d["year"] for d in docs if d["year"]]
    lead = "".join(f"<p>{j(x)}</p>" for x in t["lead"])
    nums = (f'<ul class="tj-nums"><li><b>{len(docs)}</b>{t["nums"][0]}</li><li><b>{len(D.TYPES)}</b>{t["nums"][1]}</li>'
            f'<li><b>{len(linked)}</b>{t["nums"][2]}</li><li><b>{min(years)}</b>{t["nums"][3]}</li></ul>') if ja else (
            f'<ul class="tj-nums"><li><b>{len(docs)}</b> {t["nums"][0]}</li><li><b>{len(D.TYPES)}</b> {t["nums"][1]}</li>'
            f'<li><b>{len(linked)}</b> {t["nums"][2]}</li><li>{t["nums"][3]} <b>{min(years)}</b></li></ul>')
    body = H.phero(lang, t["en"], j(t["h1"]), "", *MM.MARK, t["crumbs"])
    legend = "".join(f'<li><i style="--k:{f["color"]}"></i>{esc(f["label"])}</li>' for f in data["fields"].values())
    u = data["ui"]
    # 集めた資料の一覧（番号つき）
    by_type = {k: [d for d in order if d["field"] == k] for k in D.TYPES}
    plist = "".join(
        f'<div class="tj-g"><h3><i style="--k:{D.TYPES[k][1]}"></i>{esc(data["fields"][k]["label"])} <small>{len(v)}</small></h3><ol class="tj-links">' +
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
<div class="rmap" id="rmap">
<div class="rmap-stage"><canvas role="img" aria-label="{esc(t["canvas"])}"></canvas>
{R.stage_controls(u, len(linked), legend, t["modes"], esc)}
</div>
<p class="rmap-rotate">{j(t["rotate"])}</p>
<noscript><p class="rmap-nos">{j(t["noscript"])}</p></noscript>
</div></div></section>
<section class="band rmap-below-band"><div class="wrap">
<div class="rmap-stars" data-starbox hidden><h2>{j(t["star_h"])}</h2><p>{j(t["star_p"])}</p><ol class="rmap-starlist"></ol>{R.star_method(lang, "資料" if ja else "document", False, bridge=False, kwstar=True)}</div>
<h2>{j(t["list_h"].format(n=len(docs)))}</h2><p class="tj-note">{j(t["list_note"])} <a href="{CSV[lang]}" download>{"一覧をCSVでダウンロード" if ja else "Download the list as CSV"}</a></p><div class="tj-cols">{plist}</div>
<div class="rmap-ext" data-extbox hidden><h2>{j(t["ext_h"])}</h2><p>{j(t["ext_lead"])}</p><ol class="rmap-extlist" aria-live="polite"></ol></div>
<div class="tj-below">
<div><h2>{j(t["kw_h"])}</h2><p class="tj-note">{j(t["kw_note"])}</p><div class="rmap-kwlist">{klist}</div>{_rule_box(lang, vocab, esc)}</div>
<div><h2>{j(t["log_h"])}</h2><ol class="rmap-log" aria-live="polite"><li class="empty">{j(t["log_empty"])}</li></ol></div>
</div>
<h2>{j(t["find_h"])}</h2>{_findings(lang, docs, esc)}
<div class="rs-how tj-method"><h3>{j(t["method_h"])}</h3><ul>{_methods(lang, len(GOF), len(LINK), n_ex, n_ti)}</ul></div>
{cite}
<p class="xback"><a class="more" href="{MM.HUB[lang]}">{j(t["back"])}</a></p>
</div></section>
<script type="application/json" id="rmap-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="/assets/research.js?v={H.ASSET_V["research.js"]}" defer></script>'''
    path = PATHS[lang]
    title, desc = t["title"].format(n=len(docs)), t["desc"].format(n=len(docs), y0=min(years))
    story = {"@type": "CreativeWork", "name": "かぼちゃのつる" if ja else "The Pumpkin Vine (Kabocha no Tsuru)", "author": {"@type": "Person", "name": "大蔵宏之" if ja else "Hiroyuki Okura"}}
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
        return (f"一般社団法人ラーニング・プランニング研究所（{y}）「教材「かぼちゃのつる」つながりマップ」『道徳教材つながりマップ』{upd}更新（資料{n}件）. "
                f"https://learning-planning.github.io{PATHS['ja']}"), "（閲覧日：{d}）"
    return (f"Learning Planning Institute. ({y}). The Pumpkin Vine (Kabocha no Tsuru) lesson-plan map [Interactive map]. In Moral Story Maps. "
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
    name = (f"教材「かぼちゃのつる」の指導案・実践報告・研究資料の一覧（{len(docs)}件）" if ja else
            f"Lesson plans, practice reports and studies on the moral education story “The Pumpkin Vine” ({len(docs)} documents)")
    desc = (f"道徳の読み物教材「かぼちゃのつる」（作：大蔵宏之）について、全国の教育委員会・教育センター・学校・大学・教科書会社・研究会がインターネットで公開している指導案・実践報告・研究資料と、"
            f"CiNii Research・J-STAGE で見つけた論文 {len(docs)}件の一覧。資料ごとに、題名・発行元・著者・年・資料の種類・元の資料へのリンクと、"
            f"研究所が読み取った特徴（授業の考え方・授業の方法（発問・場面）・学習活動・価値のとらえ方・研究の論点の5つの観点、{len(linked)}のキーワード）を記録しています。資料の本文は含みません。" if ja else
            f"A list of {len(docs)} lesson plans, practice reports and studies on the Japanese moral education story “The Pumpkin Vine” (Kabocha no Tsuru, by Hiroyuki Okura), "
            "published online by boards of education, education centers, schools, universities, textbook publishers and study groups across Japan, plus papers found on CiNii Research and J-STAGE. "
            f"For each document it records the title, publisher, author, year, type and a link to the original, with features read by the institute under five lenses "
            f"(view of the lesson, methods, activities, ways of reading the value, research issues; {len(linked)} keywords). It does not contain the documents themselves.")
    kws = ["道徳", "道徳科", "かぼちゃのつる", "指導案", "発問", "読み物教材", "小学校1年生", "節度、節制"] if ja else ["moral education", "Japan", "Kabocha no Tsuru", "The Pumpkin Vine", "elementary school", "Grade 1", "lesson plans", "reading materials"]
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
            path=PATHS[lang], en="The Pumpkin Vine" if ja else "かぼちゃのつる (Kabocha no Tsuru)",
            h="「かぼちゃのつる」" if ja else "“The Pumpkin Vine”",
            p=("まぶしい朝、かぼちゃが畑の外へつるをのばしていく話（小学校1年、作：大蔵宏之）。指導案・実践報告・研究資料を、発問・活動・価値のとらえ方などのキーワードでつないでいます。" if ja else
               "On a bright morning, a pumpkin stretches its vine out of its field (Grade 1, by Hiroyuki Okura). Lesson plans, practice reports and studies are linked by keywords about questions, activities and ways of reading the value."),
            n=len(docs), kw=sum(1 for c in data["keywords"] if df[c] >= 2), y0=min(d["year"] for d in docs if d["year"]),
            ring=ring, level=LEVEL, kws=[g["color"] for g in GROUPS.values()])
    return _CARD[lang]


def pages(lang, H, C):
    return [_page(lang, H, C)]
