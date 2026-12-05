"""よくある質問ページ（/faq.html・/en/faq.html）。content.py の pages() から読み込まれます。

2026年12月5日、ご依頼により追加。「色と形とは」「何歳から使えるか」「法人の活動」「開発者（打越正貴・宮本浩紀）」などを
検索した人や AI が、答えをそのまま拾える形（質問＝見出し、答え＝本文）でまとめたページ。
構造化データ（FAQPage）にも同じ文を入れている（ページに見えている文と一致させること）。

書き方：
- 答えの中のリンクは [[表示する文字|/path]] と書く（http で始まる URL は新しいタブで開き「↗」が付く）。
- 使い方ページで「答えは研修で」としているコツ（「形」が使える年齢の目安など）は、ここでも書かない。
- 所属や肩書きを変えたら、content.py の MEMBERS とあわせてここも直す。
"""
import re

LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def _groups(lang, C):
    if lang == "ja":
        return [
            ("method", "「色と形」について", "c", "#EB5F0A", [
                ("「色と形」とは何ですか？", [
                    "「色と形」は、ことばになる前の頭の中のイメージを色と形で描き、それをことばで説明する学びの手法です。【色】で気持ちや感情を、【形】で知識や経験を表します。描いたものを見せ合うと、互いの考えの重なりやずれに気づき、自然な対話が生まれます。",
                    "茨城大学の[[打越正貴|/members.html#uchikoshi]]と[[宮本浩紀|/members.html#miyamoto]]が開発し、日本学術振興会 科学研究費（科研費）による研究として、小・中学校の先生方と授業実践を重ねてきました。"]),
                ("「イメージを見える化する」とは、どういうことですか？", [
                    "人はことばより先に、イメージで考えています。「うまく言えない」ときも、頭の中にはぼんやりとしたイメージがあります。それを色と形で紙の上に取り出すと、本人も周りの人も、その考えを目で見て確かめられるようになります。",
                    "言いたいことが先に見えているので語りやすく、互いの考えが見えるので対話が深まります。くわしくは[[どうして、いまイメージなのか？|/why-image.html]]をご覧ください。"]),
                ("どの教科で使えますか？", [
                    "教科を問いません。これまでに、小学校の国語（かさこじぞう、ごんぎつね）・算数（比例・反比例）・理科（生命の誕生）・社会（工業、江戸時代）・道徳・音楽、中学校の国語・社会（鎌倉、安土桃山）・道徳・特別活動（キャリア教育）・英語などで活用されています。特別支援学級での実践もあります。",
                    "活用の例は[[プロジェクト・社会貢献活動|/projects.html]]でも紹介しています。"]),
            ]),
            ("start", "はじめてみたい方へ", "s", "#8B0000", [
                ("何歳から使えますか？　大人でも使えますか？", [
                    "小学校低学年から中学生まで、授業での実践があります（小学2年の道徳・国語、小学5年の理科、中学2年の社会、中学校の英語など）。大人の方にも使えます。企業や福祉の現場でのワークショップも行っており、研究でも、子どもから高齢の方まで、深い考えを語り始める姿が確認されてきました。",
                    "ハートなど決まった形に色を塗る段階がいちばん手軽で、低学年からでも始めやすい方法です。「形」まで使う段階に進む目安や、学年に合わせた使い分けは、研修や書籍でくわしくお伝えしています。"]),
                ("何を用意すればいいですか？", [
                    "色えんぴつ（12色くらい）、白い紙かワークシート（ノートの余白でもかまいません）、授業のテーマになるキーワードをひとつ。時間は、授業のはじめや終わりの10分ほどです。",
                    "手順は「問いを出す → 色と形で描く → ことばで説明する → 見せ合う」の4ステップです。[[「色と形」の使い方|/howto.html]]で、授業の動画とあわせて紹介しています。"]),
                ("上手に描けなくても大丈夫ですか？", [
                    "大丈夫です。上手に描く必要はありません。大切なのは、頭に浮かんだイメージをそのまま表すことと、「どうしてその色？」「この形は何？」をことばで説明することです。同じ問いでも、選ぶ色と形は一人ひとり違います。その違いが、対話のきっかけになります。"]),
            ]),
            ("org", "法人について", "t", "#37790A", [
                ("一般社団法人ラーニング・プランニング研究所は、どんな法人ですか？", [
                    "「色と形」の研究成果を、学校・企業・福祉の現場へ届けるために設立した一般社団法人です。日本学術振興会 科学研究費（科研費）による研究で実証された知見をもとに活動しています。",
                    "所在地は茨城県潮来市、設立は2026年4月18日です。2026年11月16日には、国立大学法人茨城大学から「茨城大学発ベンチャー」の称号を授与されました。[[本法人設立の主旨・法人概要|/about.html]]もご覧ください。"]),
                ("どんな活動をしていますか？", [
                    "学校教育の支援、ワークショップの運営、認定資格講座の3つの事業を柱にしています。小・中学校の先生方と各教科の授業で「色と形」を活用した学習を行うほか、学校改革に向けたアドバイスも行っています。書籍の出版や、ブログ・YouTube・noteでの発信も続けています。",
                    "くわしくは[[プロジェクト・社会貢献活動|/projects.html]]をご覧ください。"]),
                ("研修や講演をお願いできますか？", [
                    "はい。校内研修や授業づくりのご相談（教科や単元に合わせた、キーワードの選び方から問い返し、評価への生かし方まで）、ワークショップ、講演をお受けしています。[[お問い合わせ|/contact.html]]からご連絡ください。"]),
            ]),
            ("people", "開発者・役員について", "h", "#660AAA", [
                ("「色と形」を開発したのは誰ですか？", [
                    "[[打越正貴|/members.html#uchikoshi]]（うちこし まさき）と[[宮本浩紀|/members.html#miyamoto]]（みやもと ひろき）です。2人は「色と形」シリーズの書籍の著者・編著者でもあります。",
                    "打越正貴は本法人の代表理事で、茨城大学 教育学野 特命研究員。科研費 挑戦的研究（萌芽）「言語とイメージの統合を促す学習方略“色と形”を活用した思考過程の可視化と質的分析」（2021〜2023年度）の研究代表者です。",
                    "宮本浩紀は本法人の理事で、茨城大学 大学院教育学研究科 教育実践高度化専攻（教職大学院）教育方法開発コース所属・全学教職センター 講師。道徳教育を中心に、イメージとことばの関係を心理学・認知科学の知見から研究し、noteでも発信しています。"]),
                ("役員を教えてください。", [
                    "代表理事 [[打越正貴|/members.html#uchikoshi]]（茨城大学 教育学野 特命研究員）、理事 [[宮本浩紀|/members.html#miyamoto]]（茨城大学 講師）、理事 [[成井紀英|/members.html#narui]]（茨城県教育庁 鹿行教育事務所）、監事 [[今泉友里|/members.html#imaizumi]]（茨城大学 教育学野 講師）の4人です。くわしくは[[役員紹介|/members.html]]をご覧ください。"]),
            ]),
            ("more", "本・動画・最新情報", "c", "#9A6B3F", [
                ("「色と形」の本はありますか？", [
                    "4冊あります。小・中学校の14の実践と84の作品を収めた『思考が深まる！対話が生まれる！』（2022年、ネクパブPODアワード2023 優秀賞）、「色と形」が生まれたいきさつとしくみを解き明かす『ことばをひきだす授業論［改訂版］』（2024年）、言語学・教育学・哲学・心理学から迫る『イメージで広がる学習論 改訂版』（2025年）、英語版『Color & Shape』（2026年）です。",
                    "どの本も[[出版情報|/publications.html]]から販売ページへ進めます。"]),
                ("英語の授業や、海外でも使えますか？", [
                    "使えます。中学校の英語の授業では、「speech」ということばを色と形で描き、自分で決めた色の意味を英語で書いて、「なぜその色？」を英語で伝え合う実践がありました。英語版の本『Color & Shape』と、[[英語版のサイト|/en/]]もあります。"]),
                ("授業の動画や最新情報は、どこで見られますか？", [
                    f"[[YouTubeチャンネル|{C.YT}]]で、授業での活用例を公開しています。[[ブログ|/blog/]]は毎日更新しているほか、理事・宮本浩紀の[[note|{C.NOTE}]]や[[X（旧Twitter）|{C.XURL}]]でも発信しています。"]),
            ]),
        ]
    return [
        ("method", "About Color & Shape", "c", "#EB5F0A", [
            ("What is Color & Shape (iro to katachi)?", [
                "Color & Shape is a learning method from Japan. Learners first draw the image in their head in color and shape, then explain it in words. Color carries feelings; shape carries knowledge and experience. When students show each other their drawings, they notice where their ideas overlap and where they differ, and real conversation follows.",
                "It was developed by [[Masaki Uchikoshi|/en/members.html#uchikoshi]] and [[Hiroki Miyamoto|/en/members.html#miyamoto]] at Ibaraki University and refined through classroom practice with elementary and junior-high teachers, in research funded by JSPS KAKENHI."]),
            ("What does “making images visible” mean?", [
                "We think in images before we think in words. Even when someone says “I can’t put it into words,” there is a picture in their head. Drawing it in color and shape puts that thinking on paper, where the learner and the people around them can see it.",
                "With the idea already in front of them, students find words more easily, and seeing each other’s thinking deepens the conversation. Read more in [[Why images|/en/why-image.html]]."]),
            ("Which subjects does it work in?", [
                "Any subject. Teachers in Japan have used it in language arts, math, science, social studies, moral education, music, career education and English, and in special support classes. See examples on our [[Projects|/en/projects.html]] page."]),
        ]),
        ("start", "Getting started", "s", "#8B0000", [
            ("What ages is it for? Can adults use it?", [
                "It has been used in classrooms from the early grades of elementary school through junior high: grade 2 moral education and language arts, grade 5 science, grade 8 history and junior-high English, among others. Adults can use it too. We run workshops in companies and care settings, and our research has seen people from children to older adults begin to talk about their thinking in depth.",
                "Coloring a given shape, such as a heart, is the easiest way in, even for younger children. When to move on to drawing shapes, and how to adapt the method by age, is covered in our training and books."]),
            ("What do I need?", [
                "About 12 colored pencils, plain paper or a worksheet (a notebook margin works too), one keyword from the lesson, and about ten minutes at the start or end of class.",
                "The four steps are ask, draw, explain and share. See [[How to try it|/en/howto.html]], with a classroom video."]),
            ("Do students need to be good at drawing?", [
                "No. Neat drawings are not the point. What matters is putting down the image that comes to mind and explaining it: why this color, what this shape means. The same question brings different colors and shapes from every student, and those differences start the conversation."]),
        ]),
        ("org", "About the institute", "t", "#37790A", [
            ("What is the Learning Planning Institute?", [
                "A Japanese nonprofit general incorporated association (一般社団法人ラーニング・プランニング研究所) founded to bring Color & Shape to schools, companies and care settings. Our work builds on research funded by JSPS KAKENHI.",
                "We are based in Itako, Ibaraki, and were founded on April 18, 2026. On November 16, 2026, Ibaraki University awarded us the title of Ibaraki University Venture. See [[About us|/en/about.html]]."]),
            ("What does the institute do?", [
                "We work in three areas: support for schools, workshops, and certification courses. We work with elementary and junior-high teachers on Color & Shape lessons across subjects and advise schools on reform. We also publish books and share ideas on our blog, YouTube and note.",
                "See our [[Projects|/en/projects.html]] page."]),
            ("Can you run training or give a talk?", [
                "Yes. We offer in-school training and help with lesson design, from choosing keywords to follow-up questions and assessment, as well as workshops and talks. Please [[get in touch|/en/contact.html]]."]),
        ]),
        ("people", "The people behind it", "h", "#660AAA", [
            ("Who developed Color & Shape?", [
                "[[Masaki Uchikoshi|/en/members.html#uchikoshi]] (打越正貴) and [[Hiroki Miyamoto|/en/members.html#miyamoto]] (宮本浩紀). They also wrote and edited the Color & Shape books.",
                "Masaki Uchikoshi is the institute’s Representative Director and a Specially Appointed Researcher at Ibaraki University (education). He was principal investigator of the KAKENHI project “Visualization of Thinking Process through Iro to Katachi (Colors and Shapes), which Combine Language and Image” (2021–2023).",
                "Hiroki Miyamoto is a Director of the institute and a Lecturer at Ibaraki University (Graduate School of Education, Teaching Methods Development course). Working mainly in moral education, he studies how images and words connect, drawing on psychology and cognitive science."]),
            ("Who is on the board?", [
                "Representative Director [[Masaki Uchikoshi|/en/members.html#uchikoshi]] (Ibaraki University); Directors [[Hiroki Miyamoto|/en/members.html#miyamoto]] (Ibaraki University) and [[成井紀英|/en/members.html#narui]] (Rokko Education Office, Ibaraki Prefectural Board of Education); and Auditor [[Yuri Imaizumi|/en/members.html#imaizumi]] (Lecturer, Ibaraki University). See [[Our team|/en/members.html]]."]),
        ]),
        ("more", "Books, videos and news", "c", "#9A6B3F", [
            ("Is there a book in English?", [
                "Yes: Color & Shape: Making Images Visible to Find the Words (2026), the English edition, which opens with a junior-high English class coloring the word “speech.” Three more books are available in Japanese, including Deeper Thinking, Real Dialogue (2022), which won an Excellence Prize at the NextPublishing POD Award 2023.",
                "See [[Books|/en/publications.html]] for links to Amazon."]),
            ("Can I use it in English lessons?", [
                "Yes. In one junior-high English class in Japan, students drew the word “speech” in color and shape, wrote in English what each color meant to them, and asked each other “why that color?” Because the drawing comes before the words, the method is not tied to any one language."]),
            ("Where can I see videos and news?", [
                f"Classroom examples are on our [[YouTube channel|{C.YT}]] (in Japanese). Our [[blog|/en/blog/]] has a new post every day, and Hiroki Miyamoto writes on [[note|{C.NOTE}]] (in Japanese). We are also on [[X|{C.XURL}]]."]),
        ]),
    ]


def _html(text, lang, H):
    """答えの1段落を HTML に。日本語は改行位置を整え、[[文字|URL]] をリンクにする。"""
    body = H.jp(text) if lang == "ja" else H.esc(text)

    def a(m):
        label, href = m.group(1), m.group(2).replace("<wbr>", "")
        if href.startswith("http"):
            return f'<a href="{href}" target="_blank" rel="noopener">{label} ↗</a>'
        return f'<a href="{href}">{label}</a>'
    return LINK.sub(a, body)


def _plain(text):
    """構造化データ用：リンクの記号を外した文。"""
    return LINK.sub(lambda m: m.group(1), text)


def pages(lang, H, C):
    groups = _groups(lang, C)
    ja = lang == "ja"
    j = H.jp if ja else H.esc
    toc = "".join(f'<li><a href="#{gid}">{H.shape(k, col, "ic")}{j(title)}</a></li>' for gid, title, k, col, _ in groups)
    sections, qa_ld = [], []
    n = 0
    for gi, (gid, title, k, col, items) in enumerate(groups):
        qs = []
        for q, paras in items:
            n += 1
            qid = f"q{n}"
            ans = "".join(f"<p>{_html(p, lang, H)}</p>" for p in paras)
            qs.append(f'<article class="faq-item" id="{qid}" style="--k:{col}"><h3>{j(q)}</h3><div class="a">{ans}</div></article>')
            qa_ld.append({"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": "\n".join(_plain(p) for p in paras)}})
        band = "white" if gi % 2 == 0 else ""
        sections.append(f'<section class="band {band} faq-group" id="{gid}" aria-labelledby="{gid}-h"><div class="wrap">'
                        f'<div class="sec-head" style="--k:{col}"><span class="en">{H.shape(k, col, "ic")}</span><h2 id="{gid}-h">{j(title)}</h2></div>'
                        f'<div class="faq-list">{"".join(qs)}</div></div></section>')
    if ja:
        cr = [("ホーム", "/"), ("よくある質問", "/faq.html")]
        lead = j("「色と形」とは？　何歳から使える？　だれが開発したの？") + "<br>" + j("「色と形」と、一般社団法人ラーニング・プランニング研究所について、よくいただく質問にお答えします。")
        head = H.phero("ja", "FAQ", "よくある質問", lead, "h", "var(--c4)", "#660AAA", cr)
        toc_h = "目次"
        title = f"よくある質問｜「色と形」とは？何歳から？開発者は？｜{C.ORG_JA}"
        desc = ("学びの手法「色と形」とは何か、何歳から使えるか、用意するもの、一般社団法人ラーニング・プランニング研究所の活動、"
                "開発者の打越正貴・宮本浩紀について、よくある質問にお答えします。")
        path, alt = "/faq.html", "/en/faq.html"
    else:
        cr = [("Home", "/en/"), ("FAQ", "/en/faq.html")]
        lead = ("What is Color &amp; Shape? What ages is it for? Who developed it? "
                "Answers to the questions we hear most about the method and the Learning Planning Institute.")
        head = H.phero("en", "FAQ", "Frequently asked questions", lead, "h", "var(--c4)", "#660AAA", cr)
        toc_h = "Contents"
        title = "FAQ: What is Color & Shape? Ages, how to start, who developed it | Learning Planning Institute"
        desc = ("Frequently asked questions about Color & Shape, an image-first learning method from Japan: what it is, what ages it suits, "
                "what you need, the Learning Planning Institute, and developers Masaki Uchikoshi and Hiroki Miyamoto.")
        path, alt = "/en/faq.html", "/faq.html"
    body = (head + f'<nav class="band tight faq-toc-band" aria-label="{toc_h}"><div class="wrap"><ul class="faq-toc">{toc}</ul></div></nav>'
            + "".join(sections))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": qa_ld}
    return [dict(path=path, alt=alt, title=title, desc=desc, body=body, crumbs=cr, ld=[H.ld_org(lang), ld])]
