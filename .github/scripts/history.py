"""「本法人の歩み」（/history.html・/en/history.html）。全ページのフッターのサイトマップの最後からリンクする。
中身は、このサイト・note・X・YouTube ですでに公開している事実と、本人が掲載を了承した指示の原文だけで書く。
理由のうち、本人が書いていないものは「推測」と示す。検索には出さない（noindex・サイトマップに入れない）。"""

NOTE = "https://note.com/mild_rue1780/n/"

# (年月日, 内容, リンク, リンクの文字, 節目か)
JA = [
    ("2022年9月28日", "最初の本『思考が深まる！対話が生まれる！』を刊行", "/publications.html#book-1", "出版情報", 0),
    ("2023年3月", "「ネクパブPODアワード2023」優秀賞を受賞", "/publications.html", "出版情報", 0),
    ("2023年11月", "「色と形」の授業の動画を YouTube で公開", "/videos.html", "動画", 0),
    ("2024年3月31日", "『ことばをひきだす授業論［改訂版］』を刊行", "/publications.html#book-2", "出版情報", 0),
    ("2024年", "前身の組織として、笠間市でワークショップを実施", "/workshops.html", "ワークショップ／研修", 0),
    ("2024年8月〜2025年7月", "小学館「みんなの教育技術」で「色と形」の連載（全5回）", "/#pickup", "ピックアップ", 0),
    ("2026年4月18日", "一般社団法人ラーニング・プランニング研究所を設立", "/about.html", "設立の主旨", 1),
    ("2026年11月16日", "茨城大学から「茨城大学発ベンチャー」の称号を授与される", "/blog/ibaraki-university-venture.html", "お知らせ", 1),
    ("2026年12月4日", "いまのホームページを公開。英語版も用意", "/", "ホーム", 1),
    ("2026年12月22日", "授業で使う「AI口頭試問アプリ」の試行版を公開", NOTE + "n72f339914cd0", "noteの記事", 0),
    ("2026年12月24日", "noteの記事を解説する動画を公開", "/videos.html", "動画", 0),
    ("2026年12月25日", "「研究業績」と、論文のつながりマップを公開", "/research.html", "研究業績", 0),
    ("2026年12月27日", "「道徳教材マップ」を公開。1つ目の教材は「手品師」", "/moral-maps/", "道徳教材マップ", 0),
    ("2026年12月30日", "ワークショップ／研修と、認定資格講座の案内を掲載", "/workshops.html", "ワークショップ／研修", 0),
]
EN = [
    ("September 28, 2022", "First Color &amp; Shape book published in Japan", "/en/publications.html", "Books", 0),
    ("March 2023", "Excellence Prize, NextPublishing POD Award 2023", "/en/publications.html", "Books", 0),
    ("November 2023", "First classroom videos of Color &amp; Shape on YouTube", "/en/videos.html", "Videos", 0),
    ("March 31, 2024", "Revised edition of our second book published", "/en/publications.html", "Books", 0),
    ("2024", "Workshops in Kasama City, held as our predecessor group", "/en/workshops.html", "Workshops", 0),
    ("August 2024 – July 2025", "Five-part series on Color &amp; Shape for a Japanese teachers’ website", "/en/#pickup", "Highlights", 0),
    ("April 18, 2026", "Learning Planning Institute founded", "/en/about.html", "About us", 1),
    ("November 16, 2026", "Named an Ibaraki University Venture", "/en/blog/ibaraki-university-venture.html", "News", 1),
    ("December 4, 2026", "This website opens, with an English edition", "/en/", "Home", 1),
    ("December 22, 2026", "Trial version of our AI Oral Exam App released", NOTE + "n72f339914cd0", "Article (Japanese)", 0),
    ("December 24, 2026", "First video talking through one of our essays", "/en/videos.html", "Videos", 0),
    ("December 25, 2026", "Research page and map of connected papers published", "/en/research.html", "Research", 0),
    ("December 27, 2026", "Moral Story Maps open, starting with “The Magician”", "/en/moral-maps/", "Story maps", 0),
    ("December 30, 2026", "Workshops, training and certification pages added", "/en/workshops.html", "Workshops", 0),
]

# 取り組みごとの歩み： 印, 色, 名前, 見出し, 本人のことば, その出どころ, [(はじめ, 変更後, 理由, 推測か)]
WJA = [
    ("pencil", "#C94E05", "ホームページ", "見た目の相談から、ことばを見つけ直す作業へ",
     "このホームページを見栄えよく直してもらうことってできる？", "AIへの最初の指示（2026年3月）",
     [("飾りの多い、濃い色のデザイン案。", "白を基調に、仕事の相談がしやすい構成へ。", "本人の指示は「おしゃれでワークショップを頼みたくなってしまう雰囲気に」。作品としての美しさより、相談につながることを大切にしたと考えられます。", 1),
      ("AIにサイトを自動で直してもらう。", "「それでは、元のページを生かすことにします。」文章をAIと考え、人が仕上げる形に。", "代わりにログインして操作することはできない、とAIが答えたためです。", 0),
      ("設立の主旨などを、くわしく長く書く。", "「もう少し短めにお願いします。」見出しの一文と短い段落に。", "画面で読み切れる長さを優先したと考えられます。", 1),
      ("画像で受け取った見本。", "「全部テキストで出して」文字で受け取り、12月に独自のサイトとして公開。", "文字のほうが、すぐ使えて直しやすいためと考えられます。", 1)]),
    ("mic", "#8B0000", "音声解説づくり", "「読む」を「聞く」に変える、自分用のアプリ",
     "初心者がこんなアプリを作ってみました。", "本人の投稿（2026年12月12日）",
     [("資料を集め、指示文を貼り、3つの形式を作る。毎回、完成まで約30分つきっきり。", "材料を渡すと、3本の音声をまとめて作るアプリに。", "記事に「他の仕事をしながら、その都度これをくり返すのは、正直かなりの労力でした」とあります。", 0),
      ("サービスの共有機能で聞いてもらう。", "音声ファイル（MP3）で渡せるように。", "教育機関向けのアカウントでは、だれでも聞ける形の共有ができなかったためです。", 0)]),
    ("globe", "#37790A", "音声翻訳ツール", "英語で話しにくいときのために、道具を作ってみる",
     "作ってみると、言語翻訳の壁が見えてきた。", "本人の投稿（2026年12月22日）",
     [("いつでも、どんな内容でも訳せるしくみをめざす。", "発表のスライドや資料を読み込ませ、文脈を補う方向へ。", "AIとのやり取りで、足りないのは翻訳の力より文脈だとわかったためです。", 0)]),
    ("picture", "#660AAA", "動画での講義", "書いた記事を、声で伝える",
     "俺が喋ると、それに反応して、イラストが動くような仕組み作りたいんだけど", "AIへの最初の指示（2026年12月3日）",
     [("記事を丸ごと解説する、約11分の動画。", "短い動画を入口に加え、英語版も用意。", "長い動画は、まず知ってもらう必要があるためと考えられます。", 1)]),
    ("chat", "#7F5530", "AI口頭試問アプリ", "AIが質問する案から、AIが黙っている形へ",
     "学生全員がそれぞれのPCで口頭試問を受けられる仕組みを導入すればいいのでは？", "本人の投稿（2026年12月20日）",
     [("AIが約15分、答えに応じて掘り下げる。", "質問は先に決め、試問の最中にAIは話さない。学生は一斉に声で答え、AIは発言の整理だけを行う。", "記事には、費用、個人情報、公平さ、「隣の人の声」という壁に次々と当たった、とあります。評価は人が行うという考えは、最初から変わっていません。", 0)]),
]
WEN = [
    ("pencil", "#C94E05", "This website", "From a design question to finding our words",
     "Could you make this website look better?", "First request to the AI (March 2026)",
     [("A dark, highly decorated design.", "A mostly white layout that makes it easy to get in touch.", "The request was for something “stylish, that makes people want to ask us for a workshop.” Inviting inquiries probably mattered more than decoration.", 1),
      ("Having the AI rebuild the old site automatically.", "“Then let’s build on the original page.” We worked on the text with the AI and finished the pages by hand.", "The AI explained that it could not sign in and operate the site for us.", 0),
      ("Long, detailed pages about our mission.", "“A little shorter, please.” One headline and a short paragraph each.", "Probably so that visitors could read to the end on a screen.", 1),
      ("A sample delivered as a picture.", "“Give me all of it as text.” In December the new site opened.", "Text was probably easier to use and to revise.", 1)]),
    ("mic", "#8B0000", "Audio explanations", "An app of our own that turns reading into listening",
     "A beginner made an app like this.", "Post on X (December 12, 2026)",
     [("Gathering sources, pasting instructions and making three formats by hand, about 30 minutes each time.", "An app that takes the material and makes all three recordings.", "The article says that repeating this alongside other work was a real burden.", 0),
      ("Sharing through the service itself.", "Audio files (MP3) that can be handed out.", "Accounts for educational institutions could not share recordings with everyone.", 0)]),
    ("globe", "#37790A", "Speech translation tool", "Building a tool for when English is hard to speak",
     "Once I built it, I began to see the wall in translating language.", "Post on X (December 22, 2026)",
     [("Aiming to translate anything, anytime.", "Loading slides and papers so that the tool knows the context.", "Working with the AI showed that what was missing was context, not translating power.", 0)]),
    ("picture", "#660AAA", "Video lectures", "Bringing written essays to life by voice",
     "I want to make something where an illustration moves when I talk.", "First request to the AI (December 3, 2026)",
     [("An 11-minute video covering a whole essay.", "Short videos as a way in, with English versions.", "Probably because people need to discover a long video first.", 1)]),
    ("chat", "#7F5530", "AI Oral Exam App", "From an AI that asks to an AI that stays silent",
     "Why not let every student take an oral exam on their own computer?", "Post on X (December 20, 2026)",
     [("The AI questions each student for about 15 minutes, following up on the answers.", "Questions are set in advance and the AI does not speak during the exam. Students answer aloud together, and the AI only organizes what they said.", "The article describes running into cost, privacy, fairness and the voices of neighbors. One idea never changed: people do the grading.", 0)]),
]

CSS = """<style>
.hs-tl{list-style:none;margin:0;padding:0;max-width:860px}
.hs-tl li{display:grid;grid-template-columns:13em minmax(0,1fr);gap:4px 28px;padding:15px 0;border-top:1px solid var(--line)}
.hs-tl li:last-child{border-bottom:1px solid var(--line)}
.hs-tl b{font-family:var(--mincho);font-size:17px}
.hs-tl p{margin:0}
.hs-tl a{font-size:14px;color:var(--muted);white-space:nowrap}
.hs-tl .on{background:var(--sand);padding-inline:16px;margin-inline:-16px}
.hs-tl .on p{font-weight:700}
.hs-w{border-top:1px solid var(--line);padding:clamp(34px,5vw,56px) 0}
.hs-w:first-of-type{border-top:0;padding-top:0}
.hs-w .nm{display:flex;align-items:center;gap:10px;color:var(--k);font-weight:700;margin:0}
.hs-w .nm svg{width:22px;height:22px;flex:none;stroke:var(--k);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.hs-w h3{font-size:clamp(22px,2.6vw,29px);margin:4px 0 12px}
.hs-say{font-family:var(--mincho);font-weight:700;font-size:18px;line-height:1.8;margin:0}
.hs-src{font-size:14px;color:var(--muted);margin:0 0 20px}
.hs-c{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr) minmax(0,1.3fr);gap:10px 28px;padding:16px 0;border-top:1px dashed var(--tan)}
.hs-c strong{display:block;font-size:14px;color:var(--k)}
.hs-c p{margin:0;font-size:15.5px;line-height:1.85}
.hs-g{font-style:normal;font-size:13px;background:var(--sand);border-radius:99px;padding:1px 10px;margin-left:8px;color:var(--ink)}
@media(max-width:760px){.hs-tl li,.hs-c{grid-template-columns:minmax(0,1fr)}}
</style>"""


def pages(lang, H, C):
    ja = lang == "ja"
    j = H.jp if ja else (lambda s: s)
    path, alt = ("/history.html", "/en/history.html") if ja else ("/en/history.html", "/history.html")
    if ja:
        cr = [("ホーム", "/"), ("本法人の歩み", path)]
        head = H.phero("ja", "Our History", "本法人の歩み", j("2026年4月18日の設立の前後から、いままで。") + "<br>" + j("できあがったものと、その途中で考えが変わったことを紹介します。"), "h", "var(--c3)", "#37790A", cr)
        t = dict(a="沿革", b="つくりながら、考えが変わったこと", lead="研究所では、理事の宮本浩紀がAIと相談しながら、ホームページや学びの道具をつくっています。はじめの案と、変えたあとをならべました。",
                 x="はじめ", y="変えたあと", z="理由", g="推測", q=("「", "」"),
                 n="「推測」と付けた理由は、本人が書き残していないため、AI（Claude）が前後の流れから推測したものです。本人の確認を経た説明ではありません。AIへの指示は、原文から一部を抜き出しています。2026年12月30日時点の内容です。")
        rows, works = JA, WJA
        title, desc = f"本法人の歩み｜{C.ORG_JA}", "一般社団法人ラーニング・プランニング研究所の歩み。2026年4月18日の設立、茨城大学発ベンチャーの称号、ホームページや学びの道具づくりの経過を紹介します。"
    else:
        cr = [("Home", "/en/"), ("Our history", path)]
        head = H.phero("en", "Our History", "Our history", "From before our founding on April 18, 2026 to today: what we made, and how our thinking changed along the way.", "h", "var(--c3)", "#37790A", cr)
        t = dict(a="Timeline", b="How our thinking changed as we built", lead="Hiroki Miyamoto, a director of the institute, builds this website and our learning tools in conversation with an AI. Here are the first ideas beside what they became.",
                 x="At first", y="What it became", z="Why", g="inferred", q=("“", "”"),
                 n="Reasons marked “inferred” were not written down at the time. An AI (Claude) inferred them from the surrounding record, and they have not been confirmed by the author. Quotations are excerpts translated from Japanese. As of December 30, 2026.")
        rows, works = EN, WEN
        title, desc = "Our history | Learning Planning Institute", "The story of the Learning Planning Institute: founded April 18, 2026, named an Ibaraki University Venture, and how our website and learning tools took shape."

    def link(u, s):
        ext = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
        return f'<a href="{u}"{ext}>{s}{" ↗" if ext else ""}</a>'
    tl = "".join(f'<li{" class=on" if on else ""}><b>{d}</b><p>{j(s)}　{link(u, l)}</p></li>' for d, s, u, l, on in rows)
    ws = ""
    for k, col, nm, h, say, src, cs in works:
        c = "".join(f'<div class="hs-c"><p><strong>{t["x"]}</strong>{j(a)}</p><p><strong>{t["y"]}</strong>{j(b)}</p>'
                    f'<p><strong>{t["z"]}{("<em class=hs-g>" + t["g"] + "</em>") if g else ""}</strong>{j(r)}</p></div>' for a, b, r, g in cs)
        ws += (f'<section class="hs-w" style="--k:{col}"><p class="nm">{H.icon(k, col)}{nm}</p><h3>{j(h)}</h3>'
               f'<p class="hs-say">{t["q"][0]}{j(say)}{t["q"][1]}</p><p class="hs-src">{src}</p>{c}</section>')
    body = head + CSS + (f'<section class="band"><div class="wrap"><div class="sec-head" style="--k:var(--c2)"><h2>{t["a"]}</h2></div><ol class="hs-tl">{tl}</ol></div></section>'
                         f'<section class="band white"><div class="wrap"><div class="sec-head" style="--k:var(--c2)"><h2>{j(t["b"])}</h2><p>{j(t["lead"])}</p></div>{ws}'
                         f'<p class="note">{j(t["n"])}</p></div></section>')
    return [dict(path=path, alt=alt, title=title, desc=desc, body=body, crumbs=cr, sitemap=False, noindex=True)]
