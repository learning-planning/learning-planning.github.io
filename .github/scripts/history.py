"""「本法人の歩み」（/history.html・/en/history.html）。沿革の一覧。フッターのサイトマップの最後からリンクする。
検索には出さない（noindex・サイトマップに入れない）。"""

# (年月日, 内容, リンク, リンクの文字)
JA = [
    ("2022年9月28日", "最初の本『思考が深まる！対話が生まれる！』を刊行", "/publications.html#book-1", "出版情報"),
    ("2023年3月", "「ネクパブPODアワード2023」優秀賞を受賞", "/publications.html", "出版情報"),
    ("2023年11月", "「色と形」の授業の動画を YouTube で公開", "/videos.html", "動画"),
    ("2024年3月31日", "『ことばをひきだす授業論［改訂版］』を刊行", "/publications.html#book-2", "出版情報"),
    ("2024年", "前身の組織として、笠間市でワークショップを実施", "/workshops.html", "ワークショップ／研修"),
    ("2024年8月〜2025年7月", "小学館「みんなの教育技術」で「色と形」の連載（全5回）", "/#pickup", "ピックアップ"),
    ("2026年4月18日", "一般社団法人ラーニング・プランニング研究所を設立", "/about.html", "設立の主旨"),
    ("2026年11月16日", "茨城大学から「茨城大学発ベンチャー」の称号を授与される", "/blog/ibaraki-university-venture.html", "お知らせ"),
    ("2026年12月4日", "いまのホームページを公開。英語版も用意", "/", "ホーム"),
    ("2026年12月24日", "noteの記事を解説する動画を公開", "/videos.html", "動画"),
    ("2026年12月25日", "「研究業績」と、論文のつながりマップを公開", "/research.html", "研究業績"),
    ("2026年12月27日", "「道徳教材マップ」（いまの「道徳教材つながりマップ」）を公開。1つ目の教材は「手品師」", "/moral-maps/", "道徳教材つながりマップ"),
    ("2026年12月30日", "ワークショップ／研修と、認定資格講座の案内を掲載", "/workshops.html", "ワークショップ／研修"),
    ("2027年1月2日", "道徳教材つながりマップに「かぼちゃのつる」「裏庭でのできごと」「二通の手紙」と、「はしのうえのおおかみ」など13教材を公開（あわせて17教材）", "/moral-maps/", "道徳教材つながりマップ"),
]
EN = [
    ("September 28, 2022", "First Color &amp; Shape book published in Japan", "/en/publications.html", "Books"),
    ("March 2023", "Excellence Prize, NextPublishing POD Award 2023", "/en/publications.html", "Books"),
    ("November 2023", "First classroom videos of Color &amp; Shape on YouTube", "/en/videos.html", "Videos"),
    ("March 31, 2024", "Revised edition of our second book published", "/en/publications.html", "Books"),
    ("2024", "Workshops in Kasama City, held as our predecessor group", "/en/workshops.html", "Workshops"),
    ("August 2024 – July 2025", "Five-part series on Color &amp; Shape for a Japanese teachers’ website", "/en/#pickup", "Highlights"),
    ("April 18, 2026", "Learning Planning Institute founded", "/en/about.html", "About us"),
    ("November 16, 2026", "Named an Ibaraki University Venture", "/en/blog/ibaraki-university-venture.html", "News"),
    ("December 4, 2026", "This website opens, with an English edition", "/en/", "Home"),
    ("December 24, 2026", "First video talking through one of our essays", "/en/videos.html", "Videos"),
    ("December 25, 2026", "Research page and map of connected papers published", "/en/research.html", "Research"),
    ("December 27, 2026", "Moral Story Maps open, starting with “The Magician”", "/en/moral-maps/", "Story maps"),
    ("December 30, 2026", "Workshops, training and certification pages added", "/en/workshops.html", "Workshops"),
    ("January 2, 2027", "Moral Story Maps add “The Pumpkin Vine,” “What Happened in the Backyard,” “Two Letters” and 13 more stories, 17 in all", "/en/moral-maps/", "Story maps"),
]

CSS = """<style>
.hs-tl{list-style:none;margin:0;padding:0;max-width:860px}
.hs-tl li{display:grid;grid-template-columns:13em minmax(0,1fr);gap:4px 28px;padding:15px 0;border-top:1px solid var(--line)}
.hs-tl li:last-child{border-bottom:1px solid var(--line)}
.hs-tl b{font-family:var(--mincho);font-size:17px}
.hs-tl p{margin:0}
.hs-tl a{font-size:14px;color:var(--muted);white-space:nowrap}
@media(max-width:760px){.hs-tl li{grid-template-columns:minmax(0,1fr)}}
</style>"""


def pages(lang, H, C):
    ja = lang == "ja"
    j = H.jp if ja else (lambda s: s)
    path, alt = ("/history.html", "/en/history.html") if ja else ("/en/history.html", "/history.html")
    if ja:
        cr = [("ホーム", "/"), ("本法人の歩み", path)]
        head = H.phero("ja", "Our History", "本法人の歩み", j("2026年4月18日の設立の前後から、いままで。"), "h", "var(--c3)", "#37790A", cr)
        h2, rows = "沿革", JA
        title, desc = f"本法人の歩み｜{C.ORG_JA}", "一般社団法人ラーニング・プランニング研究所の歩み。2026年4月18日の設立、茨城大学発ベンチャーの称号などを紹介します。"
    else:
        cr = [("Home", "/en/"), ("Our history", path)]
        head = H.phero("en", "Our History", "Our history", "From before our founding on April 18, 2026 to today.", "h", "var(--c3)", "#37790A", cr)
        h2, rows = "Timeline", EN
        title, desc = "Our history | Learning Planning Institute", "The story of the Learning Planning Institute: founded April 18, 2026 and named an Ibaraki University Venture the same year."

    tl = "".join(f'<li><b>{d}</b><p>{j(t)}　<a href="{u}">{l}</a></p></li>' for d, t, u, l in rows)
    body = head + CSS + f'<section class="band"><div class="wrap"><div class="sec-head" style="--k:var(--c2)"><h2>{h2}</h2></div><ol class="hs-tl">{tl}</ol></div></section>'
    return [dict(path=path, alt=alt, title=title, desc=desc, body=body, crumbs=cr, sitemap=False, noindex=True)]
