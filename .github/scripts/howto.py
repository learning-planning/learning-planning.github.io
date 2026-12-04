"""「色と形」の使い方ページ（/howto.html・/en/howto.html）。content.py の pages() から読み込まれます。

動画を増やすときは VIDEOS に1件ずつ足す（id は YouTube の watch?v= のあとの11文字）。
手順は「誰でもすぐ始められる基本」だけを書き、うまくいくためのコツ（答え）は書かない。
コツは「問い」だけを見せて、研修・書籍・お問い合わせへつなげる。
"""

VIDEOS = [
    dict(id="Pa7TzrirWRc", date="2023-11-18",
         ja=dict(title="イメージを色で見える化する！道徳読み物教材「手品師」の心情を思考ツールで表してみたら⁉",
                 tag="小学6年・道徳", note="主人公の気持ちを、子どもはどんな色で表したのか。その色を選んだ理由に、一人ひとりの“こだわり”が表れます。"),
         en=dict(title="Making images visible with color: a Grade 6 moral education lesson on “The Magician”",
                 tag="Grade 6 · Moral education · in Japanese",
                 note="How did a sixth grader color the main character’s feelings? The reason behind each color choice is where a child’s own thinking shows.")),
]

IMG = "/assets/img/blog/howto.png"


def _yt(v, lang, H):
    t = v[lang]
    return (f'<figure class="ytbox"><div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" '
            f'title="{H.esc(t["title"])}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            f'<figcaption><span class="tag">{H.esc(t["tag"])}</span><b>{(H.jp if lang == "ja" else H.esc)(t["title"])}</b>'
            f'<span>{(H.jp if lang == "ja" else H.esc)(t["note"])}</span></figcaption></figure>')


def _steps(items, H, lang):
    j = H.jp if lang == "ja" else (lambda s: s)
    cols = [("c", "#EB5F0A"), ("t", "#37790A"), ("s", "#8B0000"), ("h", "#660AAA")]
    out = []
    for i, (title, text, extra) in enumerate(items):
        k, c = cols[i % 4]
        out.append(f'<li class="hstep" style="--k:{c}"><div class="hnum">{H.shape("c", c, "ic")}<span>{i + 1}</span></div>'
                   f'<div><h3>{j(title)}</h3><p>{j(text)}</p>{extra}</div></li>')
    return f'<ol class="hsteps">{"".join(out)}</ol>'


def _mysteries(items, lock, H, lang):
    j = H.jp if lang == "ja" else (lambda s: s)
    cols = ["#EB5F0A", "#37790A", "#8B0000", "#660AAA", "#EB5F0A", "#37790A"]
    return '<ul class="hq">' + "".join(
        f'<li style="--k:{cols[i % 6]}"><span class="q" aria-hidden="true">?</span><p>{j(q)}</p><span class="lock">{lock}</span></li>'
        for i, q in enumerate(items)) + '</ul>'


def pages(lang, H, C):
    work = lambda key: next(w for w in C.WORKS if w["key"] == key)
    ex = (f'<div class="hex">{C._work(work("speech-a"), lang, H, "h4")}{C._work(work("speech-b"), lang, H, "h4")}</div>')
    vids = "".join(_yt(v, lang, H) for v in VIDEOS)
    sub = C.YT.rstrip("/") + "?sub_confirmation=1"
    if lang == "ja":
        j = H.jp
        cr = [("ホーム", "/"), ("「色と形」の使い方", "/howto.html")]
        body = H.phero("ja", "How to", "「色と形」の使い方",
                       j("色えんぴつと紙があれば、今日の授業から始められます。") + "<br>" + j("基本の4ステップを、動画とあわせてご紹介します。"),
                       "s", "var(--c1)", "#EB5F0A", cr)
        need = [("c", "#EB5F0A", "色えんぴつ", "12色くらいあると、微妙な気持ちの違いも選べます。"),
                ("s", "#8B0000", "白い紙かワークシート", "ノートの余白でもかまいません。"),
                ("t", "#37790A", "キーワードをひとつ", "授業のテーマになることばを選びます。"),
                ("h", "#660AAA", "10分ほどの時間", "授業のはじめや終わりに、少しだけ。")]
        need_html = "".join(f'<li>{H.shape(k, c, "ic")}<b>{j(t)}</b><span>{j(d)}</span></li>' for k, c, t, d in need)
        steps = _steps([
            ("問いを出す", "「今日の学習を、色と形で表してみよう」。授業のテーマになるキーワードや、白抜きのハートのような形を、ひとつ示します。", ""),
            ("色と形で描く", "【色】で気持ちを、【形】で知識や経験を表します。上手に描く必要はありません。頭に浮かんだままを、えんぴつで。", ex),
            ("ことばで説明する", "「どうしてその色？」「この形は何？」を、ひとこと書き添えます。目の前に絵があるので、ことばが出てきやすくなります。", ""),
            ("見せ合う", "となり同士やグループで見せ合い、似ているところと、違うところを探します。その違いが、対話のきっかけになります。", ""),
        ], H, lang)
        levels = [("決まった形に色を塗る", "ハートや風船など。いちばん手軽です"), ("キーワードに色を塗る", "授業のテーマを、色で表します"),
                  ("デザイン（形）を足す", "色に加えて、形でも表します"), ("字体を選ぶ", "ひらがな・カタカナ・漢字・アルファベットから"),
                  ("描くものを自分で決める", "キーワードも描き方も自由。いちばん自由度が高い段階です")]
        lv = "".join(f'<li style="--i:{i}"><span class="lvn">{i + 1}</span><b>{j(t)}</b><span>{j(d)}</span></li>' for i, (t, d) in enumerate(levels))
        mysteries = _mysteries(["キーワードは、何文字くらいがちょうどいい？", "「形」で表せるようになるのは、何歳ごろから？",
                                "ハートのワークシートに潜む、思わぬ“落とし穴”とは？", "手が止まってしまった子に、どんな声をかける？",
                                "同じ色を選んだ2人。その“ちがい”を、どう引き出す？", "描いた作品を、評価や振り返りにどう生かす？"],
                               "答えは研修で", H, lang)
        body += f'''<section class="band white" aria-labelledby="hv-h"><div class="wrap">
<div class="sec-head"><span class="en">Watch</span><h2 id="hv-h">まずは、動画で見てみる</h2><p>{j("実際の授業で、子どもたちが「色と形」を使っている様子です。")}</p></div>
<div class="hvids">{vids}</div>
<div class="btn-row"><a class="pill" href="{sub}" target="_blank" rel="noopener">YouTubeでチャンネル登録 ↗</a><a class="btn" href="{C.YT}" target="_blank" rel="noopener">ほかの動画を見る ↗</a></div>
</div></section>

<section class="band sand" aria-labelledby="hn-h"><div class="wrap">
<div class="sec-head"><span class="en">What you need</span><h2 id="hn-h">用意するもの</h2></div>
<ul class="hneed">{need_html}</ul>
</div></section>

<section class="band white" aria-labelledby="hs-h"><div class="wrap">
<div class="sec-head"><span class="en">4 Steps</span><h2 id="hs-h">基本の4ステップ</h2><p>{j("どの教科でも、流れは同じです。まずは一度、試してみてください。")}</p></div>
<figure class="hfig"><img src="{IMG}" alt="問いを出す、描く、ことばで説明する、見せ合う、の4つのステップを表したイラスト" width="1200" height="630" loading="lazy" decoding="async"></figure>
{steps}
<p class="hpoint"><b>{j("ワンポイント")}</b>{j("単元のはじめと終わりに、同じキーワードで描いてみましょう。2枚を並べると、学びの変化が目に見えてきます。")}</p>
</div></section>

<section class="band" aria-labelledby="hl-h"><div class="wrap">
<div class="sec-head"><span class="en">5 Levels</span><h2 id="hl-h">慣れてきたら、5つの段階で</h2><p>{j("「色と形」には、手軽なものから自由なものまで、5つの使い方があります。")}</p></div>
<ol class="hlv">{lv}</ol>
<p class="note">{j("どの段階から始めるか、学年や教科でどう使い分けるかは、研修や書籍で詳しくお伝えしています。")}</p>
</div></section>

<section class="band dark hsecret" aria-labelledby="hq-h"><div class="wrap">
<div class="sec-head"><span class="en">Tips</span><h2 id="hq-h">{j("ここから先は、「コツ」があります。")}</h2>
<p>{j("同じ手順でも、子どもの考えが深まる授業と、“お絵かき”で終わってしまう授業があります。その差を生むのは、ほんの少しのコツです。")}</p></div>
{mysteries}
<div class="hcta"><div><h3>{j("校内研修・授業づくりのご相談")}</h3><p>{j("実際の教科や単元に合わせて、キーワードの選び方から問い返し、評価への生かし方まで、一緒に授業を組み立てます。ワークショップや講演もお受けしています。")}</p></div>
<div class="btn-row"><a class="pill light" href="/contact.html">相談してみる</a><a class="btn ghost" href="/publications.html">本で詳しく読む</a></div></div>
</div></section>'''
        desc = ("学習方法「色と形」の使い方。用意するもの、基本の4ステップ（問いを出す・描く・説明する・見せ合う）、5つの段階を、授業の動画とあわせて紹介します。")
        return [dict(path="/howto.html", alt="/en/howto.html", title=f"「色と形」の使い方｜基本の4ステップと授業の動画｜{C.ORG_JA}",
                     desc=desc, body=body, crumbs=cr, image=IMG, ld=[H.ld_org("ja"), _howto_ld("ja", desc, H)])]

    e = H.esc
    cr = [("Home", "/en/"), ("How to try it", "/en/howto.html")]
    body = H.phero("en", "How to", "How to try Color &amp; Shape",
                   "All you need is a box of colored pencils and a sheet of paper. Here are the four basic steps, with a lesson on video.",
                   "s", "var(--c1)", "#EB5F0A", cr)
    need = [("c", "#EB5F0A", "Colored pencils", "About 12 colors, so students can choose fine differences in feeling."),
            ("s", "#8B0000", "Plain paper or a worksheet", "The margin of a notebook works too."),
            ("t", "#37790A", "One keyword", "A word at the heart of today’s lesson."),
            ("h", "#660AAA", "About ten minutes", "At the start or end of a lesson.")]
    need_html = "".join(f'<li>{H.shape(k, c, "ic")}<b>{t}</b><span>{d}</span></li>' for k, c, t, d in need)
    steps = _steps([
        ("Ask", "“Show today’s lesson in color and shape.” Give one keyword from the lesson, or an outline such as a blank heart.", ""),
        ("Draw", "Color carries feeling; shape carries knowledge and experience. No drawing skills needed: just put down what comes to mind.", ex),
        ("Explain", "Students add a line or two: why this color, what this shape means. With the picture in front of them, the words come more easily.", ""),
        ("Share", "Pairs or groups compare their drawings and look for what overlaps and what differs. The differences start the conversation.", ""),
    ], H, lang)
    levels = [("Color a given shape", "A heart or a balloon. The easiest way in."), ("Color a keyword", "Show the lesson’s theme in color."),
              ("Add design and shape", "Express ideas through shape as well as color."), ("Choose a script", "Japanese students pick hiragana, katakana, kanji or the alphabet."),
              ("Choose what to draw", "Students pick the keyword and the approach. The most open level.")]
    lv = "".join(f'<li style="--i:{i}"><span class="lvn">{i + 1}</span><b>{t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(levels))
    mysteries = _mysteries(["How long should the keyword be?", "At what age can children start expressing ideas through shape?",
                            "What is the hidden trap in a heart-shaped worksheet?", "What do you say to a student who freezes?",
                            "Two students chose the same color. How do you draw out the difference?", "How do the drawings feed into assessment and reflection?"],
                           "Answered in our training", H, lang)
    body += f'''<section class="band white" aria-labelledby="hv-h"><div class="wrap">
<div class="sec-head"><span class="en">Watch</span><h2 id="hv-h">See it in a real classroom</h2><p>Japanese elementary students using Color &amp; Shape in class. The videos are in Japanese, but the drawings speak for themselves.</p></div>
<div class="hvids">{vids}</div>
<div class="btn-row"><a class="pill" href="{sub}" target="_blank" rel="noopener">Subscribe on YouTube ↗</a><a class="btn" href="{C.YT}" target="_blank" rel="noopener">More videos ↗</a></div>
</div></section>

<section class="band sand" aria-labelledby="hn-h"><div class="wrap">
<div class="sec-head"><span class="en">What you need</span><h2 id="hn-h">What you need</h2></div>
<ul class="hneed">{need_html}</ul>
</div></section>

<section class="band white" aria-labelledby="hs-h"><div class="wrap">
<div class="sec-head"><span class="en">4 Steps</span><h2 id="hs-h">The four basic steps</h2><p>The flow is the same in any subject. Try it once and see what your students draw.</p></div>
<figure class="hfig"><img src="{IMG}" alt="Illustration of the four steps: ask, draw, explain and share" width="1200" height="630" loading="lazy" decoding="async"></figure>
{steps}
<p class="hpoint"><b>Tip</b>Have students draw the same keyword at the start and the end of a unit. Side by side, the two drawings make learning visible.</p>
</div></section>

<section class="band" aria-labelledby="hl-h"><div class="wrap">
<div class="sec-head"><span class="en">5 Levels</span><h2 id="hl-h">Five levels, from easy to open</h2><p>Once your class is comfortable, Color &amp; Shape can grow with them.</p></div>
<ol class="hlv">{lv}</ol>
<p class="note">Which level to start with, and how to choose by age and subject, is covered in our training and in the book.</p>
</div></section>

<section class="band dark hsecret" aria-labelledby="hq-h"><div class="wrap">
<div class="sec-head"><span class="en">Tips</span><h2 id="hq-h">Beyond the basics, there are tricks of the trade.</h2>
<p>With the same four steps, one lesson deepens students’ thinking and another ends as a coloring exercise. The difference comes down to a few small things.</p></div>
{mysteries}
<div class="hcta"><div><h3>Training and lesson design</h3><p>We work with teachers on real units: choosing keywords, follow-up questions, and using the drawings for assessment. Workshops and talks are available too.</p></div>
<div class="btn-row"><a class="pill light" href="/en/contact.html">Get in touch</a><a class="btn ghost" href="/en/publications.html">Read the book</a></div></div>
</div></section>'''
    desc = "How to try Color & Shape: what you need, the four basic steps (ask, draw, explain, share) and five levels, with a classroom video from Japan."
    return [dict(path="/en/howto.html", alt="/howto.html", title="How to try Color & Shape: four steps and a classroom video | Learning Planning Institute",
                 desc=desc, body=body, crumbs=cr, image=IMG, ld=[H.ld_org("en"), _howto_ld("en", desc, H)])]


def _howto_ld(lang, desc, H):
    if lang == "ja":
        names = ["問いを出す", "色と形で描く", "ことばで説明する", "見せ合う"]
        title = "「色と形」の使い方"
        supplies = ["色えんぴつ", "白い紙かワークシート"]
    else:
        names = ["Ask", "Draw", "Explain", "Share"]
        title = "How to try Color & Shape"
        supplies = ["Colored pencils", "Plain paper or a worksheet"]
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": title, "description": desc, "inLanguage": lang,
          "supply": [{"@type": "HowToSupply", "name": n} for n in supplies],
          "step": [{"@type": "HowToStep", "position": i + 1, "name": n} for i, n in enumerate(names)]}
    v = VIDEOS[0]
    ld["video"] = {"@type": "VideoObject", "name": v["ja"]["title"], "description": v["ja"]["note"],
                   "thumbnailUrl": f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg", "uploadDate": v["date"],
                   "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}", "contentUrl": f"https://www.youtube.com/watch?v={v['id']}"}
    return ld
