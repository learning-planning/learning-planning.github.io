"""ワークショップ／研修のページ（/workshops.html・/en/workshops.html）。content.py の pages() から読み込まれます。

2026年12月30日、ご依頼により追加。素案（Claude のドキュメント「研修・ワークショップ・資格講座の素案」）をもとにした公開用のページ。
- どのプログラムも、参加者どうしの交流のしかたで3つのステップに分ける：〈じぶんをしる〉〈ともによりそう〉〈いきるをつくる〉（どのステップも色と形の両方を使う）。
- 認定資格講座の段階は ベーシック〈じぶんをしる〉→ アドバンスト〈ともによりそう〉→ エキスパート〈いきるをつくる〉（12/30 ご本人が決定）。
- トップのページ案内では「よくある質問」の前に置く（お問い合わせは横いっぱいで大きめ）。ヘッダーのメニューには入れていない
  （スマホのメニューとフッターのサイトマップには「よくある質問」と同じく入れる）。印は WORKSHOP_MARK（content.py）。
- 使い方ページで「答えは研修で」としているコツ（キーワードの文字数、「形」が使える年齢の目安など）は、このページにも書かない。
- 料金・開講時期は未定。資格講座は「予定」として載せている。決まったら書き足す。
- 2024年の笠間市のワークショップ（前身の組織として）は records()。プロジェクト・社会貢献活動のページでも使う。
  施設名・会場・主催者・月・人数は、先方の了解とご本人の確認が取れるまで書かない。
"""

PATHS = {"ja": "/workshops.html", "en": "/en/workshops.html"}

# ステップの色（チップ・カードの線）。メニューの印（.mk）とは別の飾り。
LV_COL = {"mise": "#EB5F0A", "yori": "#37790A", "tsuku": "#660AAA"}
# 暗い背景（コンセプトの帯）で読みやすい明るめの色（2026年12月30日）
LV_LIGHT = {"mise": "#F7A26A", "yori": "#9BD07A", "tsuku": "#C79BF0"}

TX = {
    "ja": dict(
        title="ワークショップ／研修｜「色と形」のワークショップ・教員研修・組織づくり｜一般社団法人ラーニング・プランニング研究所",
        desc=("「色と形」で気持ちと考えを見えるかたちにするワークショップ、教員研修（子どもの気持ちの変化・思考の可視化）、"
              "同僚どうしの意思疎通の研修、校長経験者と考える学校の働き方。"
              "どのプログラムも〈じぶんをしる〉〈ともによりそう〉〈いきるをつくる〉の3つのステップで組み立てます。"),
        en="Workshops &amp; Training", h1="ワークショップ／研修",
        lead=["「色と形」で、気持ちと考えを見えるかたちに。", "学校・地域・会社・自治体の目的に合わせて、ワークショップと研修を行います。"],
        crumbs=[("ホーム", "/"), ("ワークショップ／研修", "/workshops.html")],
        toc=[("steps", "3つのステップ"), ("workshops", "ワークショップ"), ("training", "研修"), ("start", "どれから始める？"),
             ("course", "認定資格講座"), ("record", "これまでの実施")],
        toc_label="このページの内容",
        lv_en="Concept", lv_h="ワークショップと研修に共通する、3つのステップ",
        lv_p="ワークショップも研修も、この3つのステップに沿って組み立てます。どのステップでも色と形の両方を使い、参加者どうしの交流のしかたで分けています。",
        vers_h="3つのステップでの進め方",
        scope="見つめる範囲",
        levels=[
            ("mise", "picture", "〈じぶんをしる〉", "Step 1 · Know yourself",
             "描いたものを見せ合い、参加者どうしや組織の中の交流を生みます。同じことばなのに、人によって表し方が違う。その違いから、自分の見方や感じ方に気づき、仲間の一面に出会います。",
             "自分と、目の前の仲間"),
            ("yori", "chat", "〈ともによりそう〉", "Step 2 · Stand together",
             "相手の気持ちに寄り添う力を養い、組織の中に寄り添いを育てます。ほかの人の作品をどう受けとめるかを一人ひとりが決め、問いで相手のことばを引き出し、自分の作品と照らし合わせて、自分の経験や知識、思いを振り返ります。",
             "相手と自分"),
            ("tsuku", "sprout", "〈いきるをつくる〉", "Step 3 · Shape our lives",
             "交流と対話を経て、組織の共通の理念や課題を見極め、地域や社会をどうつくっていくか、どう生きていくかを考えます。自分が生きる地域や国、地球のこと、組織が社会の中で果たす意味、そこで働くやりがいを、みんなで探し、つくりあげます。",
             "地域・社会・組織"),
        ],
        base_h="「色と形」の基本は、ことばに描くこと",
        base_p=["ワークショップでは、全員に同じことば（キーワード）を示し、そのことばに色と形を描きます。描いたものを自分のことばで説明し、見せ合います。",
                "キーワードの選び方など、うまく進めるためのコツは、研修と認定資格講座でお伝えします。「色と形」は心理検査や診断ではありません。"],
        base_btn=("「色と形」の使い方", "/howto.html"),
        ws_en="Workshops", ws_h="ワークショップ",
        ws_p="参加者が手を動かして体験し、その場で気づきを持ち帰るプログラムです。",
        ws=[
            dict(icon="pencil", col="#EB5F0A", en="Workshop A", h="「色と形」体験ワークショップ",
                 p="全員が同じキーワードに色と形を描き、ほかの人との違いや自分の変化から、考えや気持ちの動きに気づきます。交流のしかたで3つの版があります。",
                 vers=[("mise", "描いて、見せ合う", "60分"), ("yori", "受けとめて、問い、照らし合わせる", "90分"),
                       ("tsuku", "わたしたちの未来を描く", "120分（または90分×2回）")],
                 meta=[("対象", "学校の先生、保護者、地域の方、会社の方など。子ども向け・親子向け・子育て中の保護者向け・高齢の方向けの版もあります"),
                       ("人数", "8〜24人ほど（4人のグループで）"), ("場所", "対面が基本。オンラインでも、手元の紙に描いてカメラに見せる形でできます")]),
            dict(icon="school", col="#8B0000", en="Workshop B", h="「スキ」で回る学校 ― 先生の“好き”を、学校の力に変える",
                 p="公立小・中学校の校長経験者が講師です。教職員一人ひとりの「スキ」（好きなこと・得意なこと・やってみたいこと）を学校の力に変える学校運営を、実際の学校の経験をもとに考え、自分の学校の最初の一歩を決めます。「好きだから長く働く」にならないよう、仕事をやめる・まかせる話とセットで考えます。",
                 vers=[("mise", "校内研修版の前半：わたしの「スキ」を書いて見せ合う", ""), ("yori", "校内研修版の後半：ペアで聞き合い、強みを返す", ""),
                       ("tsuku", "管理職・リーダー版：学校の仕事を仕分け、学校の意義とめざす姿をつくる", "")],
                 meta=[("対象", "管理職・リーダー版（校長・教頭・主幹教諭など、半日）／校内研修版（全教職員、90分）")]),
        ],
        tr_en="Training", tr_h="研修",
        tr_p="学んだ方法を、教室や職場で続けて使えるように。演習と実践の計画、後日のふりかえりまでを含めます。",
        tr=[
            dict(icon="clock", col="#EB5F0A", en="Step 1", h="「きょうの色と形」で、子どもの気持ちの変化に気づく",
                 p="その日の曜日のことば（「月曜日」〜「金曜日」）を白抜きの文字にして、1日3分ほど色をぬったり描き足したりする記録を学級で続けます。小さな変化に気づいて声をかけ、校内のチームにつなぐまでを学びます。文部科学省の「心の健康観察」と組み合わせて使えます。描いたものだけで子どもの状態を判断することはしません。",
                 vers=[("mise", "学級で毎日描き、週に一度見せ合う", ""), ("yori", "研修の中心：先生が変化に気づき、寄り添って声をかけ、チームにつなぐ", ""),
                       ("tsuku", "学期の終わりに、子どもが自分で選んだ1枚を持ち寄り、学級で大事にしたいことを話し合う", "")],
                 meta=[("研修の形態", "90分の研修を2回。そのあいだに4〜6週間、学級で実践します"),
                       ("研修の参加者（案）", "学級担任、養護教諭、特別支援学級の担任、教育相談の担当、スクールカウンセラーなど")]),
            dict(icon="board", col="#37790A", en="Step 2", h="「色と形」で、学習の思考を見えるかたちに",
                 p="各教科の単元で、全員に同じキーワードを示して色と形で描きます。単元のはじめと終わりの2枚と、友だちとの違いから、子どもの考えの深まりを見取る授業づくりの研修です。「使い方」のページで「答えは研修で」としているコツは、この研修でお伝えします。",
                 vers=[("mise", "基礎編：描く → ことばで説明する → 見せ合う", ""), ("yori", "応用編：問い返し、重なりとずれ、2枚の比較", ""),
                       ("tsuku", "発展編：総合的な学習・特別活動・社会科・道徳で、地域や社会、将来を考える単元", "")],
                 meta=[("研修の形態", "事前研修（90分）→ 授業づくりの相談 → 研究授業と事後研究会"), ("研修の参加者（案）", "小・中学校の先生（校内研修、教科部会、市町村の授業研究会）")]),
            dict(icon="nodes", col="#660AAA", en="Step 3", h="「言えない」「聞けない」「気を配れない」を減らすチームづくり ― 同僚どうしの意思疎通と気持ちの見える化",
                 p="学校・会社・自治体のリーダー向けの研修で、組織の「関係の課題」と「理念の共有の課題」を見立てます。そのうえで、その組織に合わせたワークショップで解決を試し、1〜3か月後にふりかえります。この研修は、「色と形」を使わずに組むこともできます。ワークショップで出た話は、人事評価には使いません。",
                 vers=[("mise", "関係：「わたしの働き方メモ」を交換する", ""), ("yori", "会議：会議の始め方・終わり方、問いの立て方を試す", ""),
                       ("tsuku", "理念：「いちばん良かった瞬間」から理念を語り直す", "")],
                 meta=[("研修の形態", "リーダー研修（半日）→ 組織ごとのワークショップ（90〜120分）→ ふりかえり（オンライン60分）"),
                       ("研修の参加者（案）", "学校の管理職・主任、会社の部長・課長・チームリーダー、自治体の課長・係長など")]),
        ],
        start_en="Where to start", start_h="どれから始める？",
        start_p="ご相談の内容に合わせて、どのステップから始めるかを一緒に決め、〈じぶんをしる〉→〈ともによりそう〉→〈いきるをつくる〉の順に積み上げていきます。",
        start_th=("ご相談の例", "おすすめ"),
        start=[("学校の校内研修で「色と形」を知りたい", "ワークショップA〈じぶんをしる〉→ 研修のステップ2（基礎編から）"),
               ("子どもの気持ちの変化に早く気づきたい", "研修のステップ1"),
               ("教職員の働き方・職員室の雰囲気を変えたい", "ワークショップB（管理職・リーダー版 → 校内研修版）"),
               ("会社・自治体のチームの関係を良くしたい", "研修のステップ3（関係から始めるなら〈じぶんをしる〉、理念の共有なら〈いきるをつくる〉）"),
               ("地域や組織で、理念やこれからを考えたい", "ワークショップA〈いきるをつくる〉"),
               ("自分たちでワークショップを開きたい", "認定資格講座（ベーシック〈じぶんをしる〉から）")],
        co_en="Certification", co_h="認定資格講座（更新中）",
        co_p="ワークショップを、ご自分の学校・地域・職場で開きたい方のための講座です。ベーシック〈じぶんをしる〉→ アドバンスト〈ともによりそう〉→ エキスパート〈いきるをつくる〉の3つのステップがあります。講座の方針と内容は、いま整えています。",
        co_btn=("認定資格講座のページへ", "/certification.html"),
        rec_en="Past workshops", rec_h="これまでの実施",
        rec_p="本法人の設立（2026年4月）の前に、前身の組織として、茨城県笠間市で次のワークショップを行いました。",
        rec_more=("プロジェクト・社会貢献活動", "/projects.html"),
        records=[("2024年", "笠間市", "高齢者施設（2回）", "「色と形」体験ワークショップ", "施設の利用者のみなさんが、「色と形」を体験しました。"),
                 ("2024年", "笠間市", "幼児と保護者", "親子ワークショップ", "幼児と保護者が、自分の気持ちや思い、知っていることを色と形で表し、ことばで伝え合いました。"),
                 ("2024年", "笠間市", "子育て中の保護者", "子育てを語るワークショップ", "子育て中の保護者が、自分の子育てなどへの思いを色と形で表し、ことばにして語り合いました。")],
        ask_h="ご相談・お申し込み", ask_p="内容・時間・人数・料金は、目的に合わせてご相談に応じます。お問い合わせのフォームから、「ワークショップ」か「授業づくり・校内研修」を選んでお送りください。",
        ask_btn="お問い合わせ",
        proj_h="地域でのワークショップ", proj_p="本法人の前身の組織として、茨城県笠間市で、子どもから高齢の方まで、さまざまな方と「色と形」のワークショップを行ってきました。",
        proj_btn=("いまのワークショップ／研修を見る", "/workshops.html"),
    ),
    "en": dict(
        title="Workshops & training: Color & Shape workshops, teacher training and team building | Learning Planning Institute",
        desc=("Workshops that make feelings and thinking visible with Color & Shape, teacher training (noticing how students feel, making thinking visible), "
              "team communication training and a school-leadership workshop with former principals, all built on three steps: Know yourself, Stand together and Shape our lives."),
        en="Workshops &amp; Training", h1="Workshops &amp; training",
        lead=["Make feelings and thinking visible with Color &amp; Shape.",
              "We run workshops and training for schools, communities, companies and local governments."],
        crumbs=[("Home", "/en/"), ("Workshops & training", "/en/workshops.html")],
        toc=[("steps", "Three steps"), ("workshops", "Workshops"), ("training", "Training"), ("start", "Where to start"),
             ("course", "Certification"), ("record", "Past workshops")],
        toc_label="On this page",
        lv_en="Our approach", lv_h="Three steps behind every workshop and training",
        lv_p="All our workshops and training follow these three steps. Every step uses both color and shape; what changes is how participants engage with one another.",
        vers_h="How it runs through the three steps",
        scope="Focus",
        levels=[
            ("mise", "picture", "Know yourself", "Step 1",
             "Participants show one another what they drew, and conversation starts, within the group and across the organization. One word, many ways of showing it: the differences reveal how you yourself see and feel, and let you meet a new side of the people around you.",
             "Yourself and the people around you"),
            ("yori", "chat", "Stand together", "Step 2",
             "Participants practice standing alongside another person’s feelings, and the organization grows more caring. Each person decides how they will receive others’ work, asks questions that draw out the other person’s words, then holds their own work up against it to look back on their own experience, knowledge and feelings.",
             "The other person, and yourself"),
            ("tsuku", "sprout", "Shape our lives", "Step 3",
             "Through conversation, participants find the shared values and challenges of their organization and think about the community and society they want to build, and how they want to live: their town, their country, the planet, what their organization means to society, and what makes the work worth doing.",
             "Community, society and organization"),
        ],
        base_h="The heart of Color &amp; Shape: drawing a word",
        base_p=["In a workshop, everyone gets the same word, a keyword, and draws it in color and shape. Then each person explains their drawing in their own words, and everyone shares.",
                "The finer points, such as how to choose a keyword, are taught in our training and certification. Color &amp; Shape is not a psychological test or a diagnosis."],
        base_btn=("How to try it", "/en/howto.html"),
        ws_en="Workshops", ws_h="Workshops",
        ws_p="Hands-on sessions: participants draw, talk and take new insights home the same day.",
        ws=[
            dict(icon="pencil", col="#EB5F0A", en="Workshop A", h="Color &amp; Shape workshop",
                 p="Everyone draws the same keyword in color and shape, then notices how their thinking and feelings move, through the differences between people and the change between their own drawings. There are three versions, one for each step.",
                 vers=[("mise", "Draw and share", "60 min"), ("yori", "Receive, ask and compare", "90 min"),
                       ("tsuku", "Draw our future together", "120 min (or 2 × 90 min)")],
                 meta=[("Who", "Teachers, parents, community members and company staff. There are also versions for children, for parents with young children, for parents raising children, and for older adults"),
                       ("Group size", "About 8–24 people, in groups of four"), ("Where", "In person is best. Online works too: people draw on paper and hold it up to the camera")]),
            dict(icon="school", col="#8B0000", en="Workshop B", h="A school that runs on what teachers love",
                 p="Led by former principals of public elementary and junior-high schools. Drawing on real schools, participants explore how to turn what each staff member loves, is good at and wants to try into strength for the whole school, and decide on a first step for their own school. To make sure “doing what you love” never means longer hours, it always comes with a look at which tasks to stop or hand over.",
                 vers=[("mise", "Staff version, first half: write and share what you love about the work", ""),
                       ("yori", "Staff version, second half: listen in pairs and name each other’s strengths", ""),
                       ("tsuku", "Leaders’ version: sort the school’s tasks, and shape what the school is for and where it is heading", "")],
                 meta=[("Who", "Leaders’ version (principals, vice-principals and lead teachers, half a day) / staff version (all staff, 90 min)")]),
        ],
        tr_en="Training", tr_h="Training",
        tr_p="So the method keeps working in the classroom and the workplace: practice, a plan for putting it to use, and a follow-up session.",
        tr=[
            dict(icon="clock", col="#EB5F0A", en="Step 1", h="“Today in color &amp; shape”: noticing how students feel",
                 p="Each school day, students spend about three minutes coloring in the name of the day, “Monday” through “Friday,” printed in outline letters, and adding shapes around it. Teachers learn to notice small changes, talk with the student about their drawing, and bring in the school team when needed. It works alongside the student well-being checks many Japanese schools now run on tablets. A drawing alone is never used to judge how a child is doing.",
                 vers=[("mise", "The class draws every day and shares once a week", ""),
                       ("yori", "The core of the training: teachers notice changes, check in with care, and connect with the school team", ""),
                       ("tsuku", "At the end of term, students bring one drawing of their choice and talk about what matters to the class", "")],
                 meta=[("Training format", "Two 90-minute sessions, with four to six weeks of classroom practice in between"),
                       ("Participants (proposed)", "Homeroom teachers, school nurses, special support class teachers, counselors")]),
            dict(icon="board", col="#37790A", en="Step 2", h="Making thinking visible in lessons",
                 p="In any subject, the whole class draws the same keyword in color and shape. By comparing each student’s drawings from the start and end of a unit, and the differences between classmates, teachers see how thinking deepens. The tips our How to page leaves for training are covered here.",
                 vers=[("mise", "Basics: draw, explain in words, share", ""), ("yori", "Next step: follow-up questions, overlaps and differences, comparing two drawings", ""),
                       ("tsuku", "Going further: units on the community, society and the future", "")],
                 meta=[("Training format", "Preparation session (90 min), lesson-planning consultation, then a research lesson with a review session"),
                       ("Participants (proposed)", "Elementary and junior-high teachers")]),
            dict(icon="nodes", col="#660AAA", en="Step 3", h="Teams where people can speak up, listen and look out for one another: making feelings visible between colleagues",
                 p="Leaders of schools, companies and local governments first map their organization’s relationship challenges and shared-values challenges. Then a workshop designed for that organization tries out solutions, followed by a check-in one to three months later. This training can also run without Color &amp; Shape. What is said in the workshops is never used in performance reviews.",
                 vers=[("mise", "Relationships: swap “how I work best” notes", ""), ("yori", "Meetings: try new ways to open and close meetings and to frame questions", ""),
                       ("tsuku", "Values: retell your values from your best moments at work", "")],
                 meta=[("Training format", "Leaders’ session (half a day), team workshop (90–120 min), online check-in (60 min)"),
                       ("Participants (proposed)", "School leaders, managers and team leaders at companies, section heads in local government")]),
        ],
        start_en="Where to start", start_h="Where to start",
        start_p="We decide together which step to start from, then build up from Know yourself to Stand together to Shape our lives.",
        start_th=("If you want to…", "We suggest"),
        start=[("Introduce Color &amp; Shape at your school", "Workshop A (Know yourself), then Training Step 2 (basics)"),
               ("Notice sooner how students are feeling", "Training Step 1"),
               ("Change how staff work, and the mood in the staff room", "Workshop B (leaders’ version, then staff version)"),
               ("Improve relationships in a company or local-government team", "Training Step 3 (Know yourself for relationships, Shape our lives for shared values)"),
               ("Think about the values and future of your community or organization", "Workshop A (Shape our lives)"),
               ("Run workshops yourselves", "Certification, starting with Basic (Know yourself)")],
        co_en="Certification", co_h="Facilitator certification (being updated)",
        co_p="For people who want to run Color &amp; Shape workshops at their own school, in their community or at work. There are three steps: Basic (Know yourself), Advanced (Stand together) and Expert (Shape our lives). We are still finalizing the course policy and content.",
        co_btn=("About the certification", "/en/certification.html"),
        rec_en="Past workshops", rec_h="Past workshops",
        rec_p="Before the institute was founded in April 2026, its predecessor group ran these workshops in Kasama, Ibaraki.",
        rec_more=("Projects", "/en/projects.html"),
        records=[("2024", "Kasama", "Care facility for older adults (2 sessions)", "Color &amp; Shape for residents", "Residents tried Color &amp; Shape for themselves."),
                 ("2024", "Kasama", "Young children and their parents", "A workshop for children and parents",
                  "Children and parents showed their feelings, thoughts and what they know in color and shape, then put them into words."),
                 ("2024", "Kasama", "Parents raising young children", "Talking about parenting",
                  "Parents showed what raising their children means to them in color and shape, and talked it through together.")],
        ask_h="Ask us", ask_p="Content, length, group size and fees are tailored to your goals. Send us a message through the contact form.",
        ask_btn="Contact us",
        proj_h="Community workshops", proj_p="Before the institute was founded, its predecessor group ran Color &amp; Shape workshops in Kasama, Ibaraki, for people of all ages, from young children to older adults.",
        proj_btn=("See our workshops and training", "/en/workshops.html"),
    ),
}


def _t(lang, H, s):
    return H.jp(s) if lang == "ja" else s


def _btn(lang, H, s):
    """ボタンの文字は jp() を通さない（.btn・.pill は inline-flex で gap があり、jp() の span が離れて並ぶため。12/30）。"""
    return H.esc(s) if lang == "ja" else s


def _chip(lang, H, lv, T):
    name = {x[0]: x[2] for x in T["levels"]}[lv]
    return f'<span class="wk-chip" style="--lv:{LV_COL[lv]}">{name if lang == "en" else H.esc(name)}</span>'


def records(lang, H):
    """2024年の笠間市のワークショップ（前身の組織として）。ワークショップ／研修のページと、プロジェクトのページで使う。"""
    T = TX[lang]
    t = lambda s: _t(lang, H, s)
    cards = "".join(f'<li><p class="wk-rmeta">{t(y)}｜{t(p)}｜{t(who)}</p><h3>{t(h)}</h3><p>{t(d)}</p></li>' if lang == "ja" else
                    f'<li><p class="wk-rmeta">{y} · {p} · {who}</p><h3>{h}</h3><p>{d}</p></li>'
                    for y, p, who, h, d in T["records"])
    return f'<ul class="wk-rec">{cards}</ul>'


def project_section(lang, H):
    """プロジェクト・社会貢献活動のページに入れる「地域でのワークショップ」の欄。"""
    T = TX[lang]
    t = lambda s: _t(lang, H, s)
    label, href = T["proj_btn"]
    return (f'<div class="sec-head" style="--k:var(--c2)"><span class="en">Community</span>'
            f'<h2>{t(T["proj_h"])}</h2><p>{t(T["proj_p"])}</p></div>{records(lang, H)}'
            f'<div class="btn-row"><a class="btn" href="{href}">{_btn(lang, H, label)} →</a></div>')


# 雰囲気動画（2026年12月30日、ご依頼「ボタンを押せば雰囲気動画を確認できるように埋め込む」）。
# ボタン（details）を開くと、YouTube のプライバシー強化モードのプレーヤーをその場で読み込む（assets/main.js の details.wk-video）。
# 英語版ページには英語版の動画（できるまでは日本語版に「in Japanese」）。
VIDEOS = {
    "ws": {"ja": "uzQK9G7L390", "en": "t-UpiFf2bNk"},
    "tr": {"ja": "t0HFb6D9xzk", "en": "p-atIjq0Iqg"},
}
VTX = {
    "ja": dict(btn="動画で雰囲気を見る", len="約2分・音声あり", yt="YouTube で見る",
               cap={"ws": "「色と形」のワークショップ（ワークショップA）の進み方", "tr": "3つの研修の進み方"}),
    "en": dict(btn="Watch a short video", len="about 1 minute, with narration", ja_len="about 2 minutes, with narration", yt="Watch on YouTube", ja_note=" (in Japanese)",
               cap={"ws": "How a Color & Shape workshop (Workshop A) runs", "tr": "How the three trainings run"}),
}


def _video(lang, H, key):
    import youtube as YT
    T = VTX[lang]
    vid = VIDEOS[key].get(lang) or VIDEOS[key]["ja"]
    note = T.get("ja_note", "") if (lang == "en" and not VIDEOS[key].get("en")) else ""
    cap = T["cap"][key] + note
    url = f"https://youtu.be/{vid}"
    t = (lambda s: H.esc(s)) if lang == "en" else (lambda s: H.jp(s))
    return (f'<details class="wk-video"><summary><span class="wk-vbtn">{YT.PLAY}<span>{H.esc(T["btn"])}</span></span>'
            f'<span class="wk-vlen">{H.esc((T.get("ja_len", T["len"]) if note else T["len"]) + note)}</span></summary>'
            f'<div class="wk-vbox"><div class="yt"><a class="yt-play" href="{url}" data-yt="{vid}" target="_blank" rel="noopener" aria-label="{H.esc(cap)}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">{YT.PLAY}</a></div>'
            f'<p class="wk-vcap">{t(cap)}<a href="{url}" target="_blank" rel="noopener">{H.esc(T["yt"])} ↗</a></p></div></details>')


def _program(lang, H, T, d):
    t = lambda s: _t(lang, H, s)
    vers = "".join(f'<li>{_chip(lang, H, lv, T)}<span>{t(name)}</span>{f"<em>{t(tm)}</em>" if tm else ""}</li>' for lv, name, tm in d["vers"])
    meta = "".join(f'<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>' for k, v in d["meta"])
    return (f'<article class="wk-prog" style="--k:{d["col"]}"><div class="wk-ph">{H.icon(d["icon"], d["col"])}<span class="en">{d["en"]}</span></div>'
            f'<h3>{t(d["h"])}</h3><p>{t(d["p"])}</p><p class="wk-vh">{t(T["vers_h"])}</p><ul class="wk-vers">{vers}</ul><dl class="wk-meta">{meta}</dl></article>')


def pages(lang, H, C):
    T = TX[lang]
    ja = lang == "ja"
    t = lambda s: _t(lang, H, s)
    btn = lambda s: _btn(lang, H, s)
    k, col = C.WORKSHOP_MARK
    hexcol = {"var(--c1)": "#EB5F0A", "var(--c2)": "#8B0000", "var(--c3)": "#37790A", "var(--c4)": "#660AAA"}.get(col, col)
    lead = "<br>".join(t(x) for x in T["lead"])
    head = H.phero(lang, T["en"], T["h1"], lead, k, col, hexcol, T["crumbs"])
    toc = "".join(f'<li><a href="#{i}">{t(x)}</a></li>' for i, x in T["toc"])
    # 3つのステップ＝ワークショップと研修に共通する考え方（コンセプト）。2026年12月30日ご依頼で、プログラムの一覧と見せ方を分けた
    lv = "".join(f'<li class="wk-lv" style="--lv:{LV_LIGHT[key]}"><span class="wk-no" aria-hidden="true">{i}</span>{H.icon(ic, LV_LIGHT[key])}<p class="wk-lvname">{t(name) if ja else name}</p>'
                 f'<p class="wk-lven">{sub}</p><p>{t(p)}</p><p class="wk-scope"><b>{t(T["scope"])}</b>{t(scope)}</p></li>'
                 for i, (key, ic, name, sub, p, scope) in enumerate(T["levels"], 1))
    base = "".join(f"<p>{t(x)}</p>" for x in T["base_p"])
    ws = "".join(_program(lang, H, T, d) for d in T["ws"])
    tr = "".join(_program(lang, H, T, d) for d in T["tr"])
    rows = "".join(f'<tr><th scope="row">{t(a)}</th><td>{t(b)}</td></tr>' for a, b in T["start"])
    bl, bh = T["base_btn"]
    rl, rh = T["rec_more"]
    body = head + f'''<nav class="band tight faq-toc-band" aria-label="{T["toc_label"]}"><div class="wrap"><ul class="faq-toc wk-toc">{toc}</ul></div></nav>
<section class="band dark wk-concept" id="steps" aria-labelledby="steps-h"><div class="wrap">
<div class="sec-head" style="--k:#F7B98E"><span class="en">{T["lv_en"]}</span><h2 id="steps-h">{t(T["lv_h"])}</h2><p>{t(T["lv_p"])}</p></div>
<ol class="wk-levels">{lv}</ol>
<div class="wk-base"><h3>{t(T["base_h"])}</h3>{base}<a class="btn" href="{bh}">{btn(bl)} →</a></div>
</div></section>
<section class="band" id="workshops" aria-labelledby="ws-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c1)"><span class="en">{T["ws_en"]}</span><h2 id="ws-h">{t(T["ws_h"])}</h2><p>{t(T["ws_p"])}</p></div>
{_video(lang, H, "ws")}
<div class="wk-progs">{ws}</div>
</div></section>
<section class="band white" id="training" aria-labelledby="tr-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c3)"><span class="en">{T["tr_en"]}</span><h2 id="tr-h">{t(T["tr_h"])}</h2><p>{t(T["tr_p"])}</p></div>
{_video(lang, H, "tr")}
<div class="wk-progs three">{tr}</div>
</div></section>
<section class="band" id="start" aria-labelledby="st-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c2)"><span class="en">{T["start_en"]}</span><h2 id="st-h">{t(T["start_h"])}</h2><p>{t(T["start_p"])}</p></div>
<table class="tbl wk-start"><thead><tr><th scope="col">{t(T["start_th"][0])}</th><th scope="col">{t(T["start_th"][1])}</th></tr></thead><tbody>{rows}</tbody></table>
</div></section>
<section class="band white" id="course" aria-labelledby="co-h"><div class="wrap">
<div class="wk-course" style="--k:var(--c4)"><div><span class="en">{T["co_en"]}</span><h2 id="co-h">{t(T["co_h"])}</h2><p>{t(T["co_p"])}</p></div>
<a class="pill" href="{T["co_btn"][1]}">{btn(T["co_btn"][0])} →</a></div>
</div></section>
<section class="band" id="record" aria-labelledby="rec-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c2)"><span class="en">{T["rec_en"]}</span><h2 id="rec-h">{t(T["rec_h"])}</h2><p>{t(T["rec_p"])}</p></div>
{records(lang, H)}
<div class="btn-row"><a class="btn" href="{rh}">{btn(rl)} →</a></div>
</div></section>
<section class="band white" aria-labelledby="ask-h"><div class="wrap wk-ask">
<h2 id="ask-h">{t(T["ask_h"])}</h2><p>{t(T["ask_p"])}</p><a class="pill" href="{C.UI[lang]["contact"]}">{btn(T["ask_btn"])}</a>
</div></section>'''
    path, alt = PATHS[lang], PATHS["en" if ja else "ja"]
    return [dict(path=path, alt=alt, title=T["title"], desc=T["desc"], body=body, crumbs=T["crumbs"], ld=[H.ld_org(lang)])] + cert_pages(lang, H, C)


# ------------------------------------------------------------------
# 認定資格講座のページ（/certification.html・/en/certification.html）
# 2026年12月30日、ご依頼「認定資格講座は、研修とは別にコンテンツを設けて」「今後方針を紹介するので（更新中）と記して」。
# 見出しに（更新中）。講座の方針・受講料・開講時期が決まったら書き足し、（更新中）を外す。
# 受講料・形態の素案は Claude のドキュメント（素案）にあり、まだページには載せていない。
CERT_PATHS = {"ja": "/certification.html", "en": "/en/certification.html"}

CERT = {
    "ja": dict(
        title="認定資格講座（更新中）｜「色と形」ワークショップ認定ファシリテーター講座｜一般社団法人ラーニング・プランニング研究所",
        desc=("「色と形」のワークショップを、研究所の考え方に沿って安全に、楽しく運営できる人を認定する講座。"
              "ベーシック〈じぶんをしる〉→ アドバンスト〈ともによりそう〉→ エキスパート〈いきるをつくる〉の3つのステップ（講座の方針と内容は更新中）。"),
        en="Certification", h1="認定資格講座（更新中）",
        lead=["「色と形」ワークショップ認定ファシリテーター講座。", "ワークショップを、研究所の考え方に沿って安全に、楽しく運営できる人を育てます。"],
        crumbs=[("ホーム", "/"), ("認定資格講座", "/certification.html")],
        notice_h="更新中です",
        notice="講座の方針と内容は、いま整えています。決まりしだい、このページでご紹介します。下の内容は、いまの予定です。",
        toc=[("about", "講座について"), ("steps", "3つのステップ"), ("flow", "講座の流れ"), ("points", "認定の観点"), ("after", "認定のあと")],
        toc_label="このページの内容",
        about_en="About", about_h="講座について",
        about_p=["認定を受けた方は、研究所の教材を使って、ご自分の学校・地域・職場で「色と形」のワークショップを開けます。",
                 "どのステップも、はじめから色と形の両方を使ったワークショップを運営します。ステップは、参加者どうしの交流のしかたで分けています。"],
        who_h="こんな方に",
        who=["学校の先生、保育者", "福祉・医療・子育て支援の現場の方", "会社や自治体で、研修や組織づくりを担当する方", "地域で活動している方、学生のみなさん"],
        steps_en="Three steps", steps_h="3つのステップ",
        steps_p="ベーシックから順に受講します。ステップが上がるほど、運営できるワークショップの幅が広がります。",
        steps=[("mise", "ベーシック", "〈じぶんをしる〉", [("運営できる", "ワークショップA〈じぶんをしる〉"),
                                                  ("学ぶこと", "「色と形」の考え方、安心して描ける場のつくり方、描いたものを見せ合って交流を生む進め方、参加者への配慮"),
                                                  ("受けられる人", "どなたでも"),
                                                  ("学び方", "事前学習（オンライン約2時間）、集合講座（6時間）、実習1回、面談")]),
               ("yori", "アドバンスト", "〈ともによりそう〉", [("運営できる", "ワークショップA〈じぶんをしる〉〈ともによりそう〉"),
                                                  ("学ぶこと", "作品の受けとめ方の示し方、問いで相手のことばを引き出す進め方、自分の作品と照らし合わせて振り返る進め方、つらい気持ちが出たときの寄り添い方とつなぎ方"),
                                                  ("受けられる人", "ベーシックの認定を受け、ワークショップを3回以上開いた方"),
                                                  ("学び方", "集合講座（6時間）、実習2回、面談")]),
               ("tsuku", "エキスパート", "〈いきるをつくる〉", [("運営できる", "ワークショップAのすべての版と、目的に合わせて一から設計する版"),
                                                    ("学ぶこと", "依頼する方の目的と課題の聞き取り、作品から共通の理念や課題をことばにする進め方、みんなで1枚を描く進め方、ワークショップの設計"),
                                                    ("受けられる人", "アドバンストの認定から1年以上、ワークショップを6回以上開いた方"),
                                                    ("学び方", "集合講座（6時間）、自分で設計したワークショップ2回、事例報告")])],
        flow_en="How it works", flow_h="講座の流れ",
        flow=[("事前学習", "動画と本で、「色と形」の考え方と、子どもたちの作品を学びます（ベーシック、オンライン約2時間）。"),
              ("集合講座", "6時間。ワークショップを参加者として体験し、しくみを分けて学び、交代で進行役を務める模擬ワークショップを行います。"),
              ("実習", "3か月以内に、学んだワークショップを開き、決まった様式で記録を書きます。研究所の講師などが見学します（オンラインも可）。"),
              ("面談・認定", "記録をもとに面談し、認定します。エキスパートは、認定者の集まりでの事例報告があります。"),
              ("更新", "2年ごとに、ワークショップを開いた報告と、更新研修（オンライン2時間）への参加で更新します。")],
        points_en="Assessment", points_h="認定の観点",
        points_p="どのステップも、同じ5つの観点で確かめます。ステップが上がるほど、求める深さが上がります。",
        points=["「色と形」の考え方を、自分のことばで説明できる（色は気持ち、形は知識や経験。お絵かきでも、診断でもないこと）",
                "安心して描ける場をつくれる（約束、時間、選べる自由）",
                "目的と参加者に合わせて、キーワードとステップに合った交流のしかたを組み立てられる",
                "本人のことばを引き出す問い返しと、相手を受けとめる聞き方ができる",
                "参加者の心と体、個人情報に配慮し、困ったときに適切につなげられる"],
        after_en="After certification", after_h="認定のあと",
        after=["研究所の教材（スライド・ワークシート・進行台本）を使って、ワークショップを開けます",
               "認定者どうしの集まり（年2回、オンライン）で、実践を分かち合えます",
               "希望する方は、研究所のサイトに、お名前・ステップ・地域を載せられます"],
        rules_h="認定者の約束",
        rules=["「研究所認定」と名乗れるのは、認定の有効期間中だけです",
               "研究所の教材は、ご自分で開くワークショップでだけ使えます（転売や、ほかの講座への流用はできません）",
               "子どもの作品を外に出すときは、本人と保護者の同意を得て、名前などがわからない形にします",
               "「色と形」は心理検査や診断ではありません。描いたものの意味を、ほかの人が決めつけません"],
        note="開講の時期・受講料は、決まりしだいこのページでお知らせします。",
        ask_h="講座についてのお問い合わせ",
        ask_p="開講のお知らせを希望される方や、団体での受講をお考えの方は、お問い合わせのフォームから「資格講座について」とお書き添えのうえお送りください。",
        ask_btn="お問い合わせ", back=("ワークショップ／研修", "/workshops.html"),
    ),
    "en": dict(
        title="Facilitator certification (being updated): Color & Shape workshop facilitator course | Learning Planning Institute",
        desc=("A course that certifies people to run Color & Shape workshops safely and enjoyably, in line with the institute’s approach. "
              "Three steps: Basic (Know yourself), Advanced (Stand together) and Expert (Shape our lives). Course policy and details are being updated."),
        en="Certification", h1="Facilitator certification (being updated)",
        lead=["The Color &amp; Shape workshop facilitator course.", "We train people to run our workshops safely and enjoyably, in line with the institute’s approach."],
        crumbs=[("Home", "/en/"), ("Certification", "/en/certification.html")],
        notice_h="Being updated",
        notice="We are still finalizing the course policy and content, and will share them here once they are set. What follows is the current plan.",
        toc=[("about", "About the course"), ("steps", "Three steps"), ("flow", "How it works"), ("points", "Assessment"), ("after", "After certification")],
        toc_label="On this page",
        about_en="About", about_h="About the course",
        about_p=["Certified facilitators can run Color &amp; Shape workshops at their own school, in their community or at work, using the institute’s materials.",
                 "At every step, facilitators run workshops using both color and shape. The steps differ in how participants engage with one another."],
        who_h="Who it’s for",
        who=["Teachers and early-childhood educators", "People working in welfare, health care and family support", "Staff who run training or team building at companies and local governments", "Community organizers and students"],
        steps_en="Three steps", steps_h="Three steps",
        steps_p="You start with Basic. Each step widens the range of workshops you can run.",
        steps=[("mise", "Basic", "Know yourself", [("Can run", "Workshop A (Know yourself)"),
                                           ("You learn", "The thinking behind Color &amp; Shape, how to make a space where people feel safe to draw, how to spark conversation by sharing drawings, and how to look after participants"),
                                           ("Open to", "Anyone"),
                                           ("How you learn", "Online preparation (about 2 hours), a 6-hour course, one practicum, an interview")]),
               ("yori", "Advanced", "Stand together", [("Can run", "Workshop A (Know yourself, Stand together)"),
                                                  ("You learn", "How to set out ways of receiving others’ work, draw out the other person’s words with questions, and compare drawings to look back on oneself, and how to support someone when difficult feelings come up"),
                                                  ("Open to", "Basic facilitators who have run at least three workshops"),
                                                  ("How you learn", "A 6-hour course, two practicums, an interview")]),
               ("tsuku", "Expert", "Shape our lives", [("Can run", "Every version of Workshop A, plus workshops designed from scratch"),
                                                 ("You learn", "How to hear out a client’s goals and challenges, turn shared values and challenges in the drawings into words, lead a group in drawing one picture together, and design workshops"),
                                                 ("Open to", "Advanced facilitators of at least a year who have run at least six workshops"),
                                                 ("How you learn", "A 6-hour course, two workshops of your own design, a case report")])],
        flow_en="How it works", flow_h="How it works",
        flow=[("Preparation", "Videos and our book introduce the thinking behind Color &amp; Shape and students’ drawings (Basic, about 2 hours online)."),
              ("Course day", "Six hours: experience the workshop as a participant, take it apart step by step, and take turns leading a practice workshop."),
              ("Practicum", "Within three months, run the workshop you learned and write it up in a set format. An institute trainer observes, online if needed."),
              ("Interview and certification", "An interview based on your report, then certification. Expert candidates also present a case at a facilitators’ meeting."),
              ("Renewal", "Every two years: a report on the workshops you ran, plus a 2-hour online refresher.")],
        points_en="Assessment", points_h="What we look for",
        points_p="Every step uses the same five points. The higher the step, the deeper we look.",
        points=["You can explain the thinking behind Color &amp; Shape in your own words (color for feelings, shape for knowledge and experience; not an art lesson, not a diagnosis)",
                "You can create a space where people feel safe to draw (ground rules, timing, freedom to choose)",
                "You can choose a keyword and a way of engaging that fit the goal, the participants and the step",
                "You can ask follow-up questions that draw out a person’s own words, and listen in a way that receives them",
                "You look after participants’ well-being and privacy, and know where to turn when someone needs support"],
        after_en="After certification", after_h="After certification",
        after=["Run workshops with the institute’s materials (slides, worksheets, facilitator scripts)",
               "Share your practice at facilitators’ meetings (twice a year, online)",
               "If you wish, have your name, step and region listed on our website"],
        rules_h="Facilitator commitments",
        rules=["Only facilitators with a current certification may call themselves institute-certified",
               "Institute materials may be used only in workshops you run yourself (no resale or use in other courses)",
               "Children’s drawings are shared outside the workshop only with the consent of the child and a parent, with names removed",
               "Color &amp; Shape is not a psychological test or a diagnosis. No one decides for someone else what their drawing means"],
        note="Dates and fees will be posted here once they are set.",
        ask_h="Questions about the course",
        ask_p="If you would like to hear when the course opens, or are thinking of enrolling as a group, send us a message through the contact form and mention the certification course.",
        ask_btn="Contact us", back=("Workshops &amp; training", "/en/workshops.html"),
    ),
}


def cert_pages(lang, H, C):
    T = CERT[lang]
    ja = lang == "ja"
    t = lambda s: _t(lang, H, s)
    btn = lambda s: _btn(lang, H, s)
    k, col = C.CERT_MARK
    hexcol = {"var(--c1)": "#EB5F0A", "var(--c2)": "#8B0000", "var(--c3)": "#37790A", "var(--c4)": "#660AAA"}.get(col, col)
    head = H.phero(lang, T["en"], T["h1"], "<br>".join(t(x) for x in T["lead"]), k, col, hexcol, T["crumbs"])
    toc = "".join(f'<li><a href="#{i}">{t(x)}</a></li>' for i, x in T["toc"])
    about = "".join(f"<p>{t(x)}</p>" for x in T["about_p"])
    who = "".join(f"<li>{t(x)}</li>" for x in T["who"])
    steps = "".join(f'<li class="wk-step" style="--lv:{LV_COL[lvk]}"><p class="wk-stn">{t(nm)}<span class="wk-sub">{t(sub) if ja else sub}</span></p>'
                    f'<dl>{"".join(f"<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>" for a, b in rows_)}</dl></li>'
                    for lvk, nm, sub, rows_ in T["steps"])
    flow = "".join(f'<li><b>{t(a)}</b><span>{t(b)}</span></li>' for a, b in T["flow"])
    points = "".join(f"<li>{t(x)}</li>" for x in T["points"])
    after = "".join(f"<li>{t(x)}</li>" for x in T["after"])
    rules = "".join(f"<li>{t(x)}</li>" for x in T["rules"])
    bl, bh = T["back"]
    body = head + f'''<section class="band tight ct-nband"><div class="wrap"><div class="ct-notice" role="note"><b>{t(T["notice_h"])}</b><p>{t(T["notice"])}</p></div></div></section>
<nav class="band tight faq-toc-band" aria-label="{T["toc_label"]}"><div class="wrap"><ul class="faq-toc wk-toc">{toc}</ul></div></nav>
<section class="band white" id="about" aria-labelledby="about-h"><div class="wrap ct-about">
<div><div class="sec-head" style="--k:var(--c4)"><span class="en">{T["about_en"]}</span><h2 id="about-h">{t(T["about_h"])}</h2></div>{about}</div>
<div class="ct-who"><h3>{t(T["who_h"])}</h3><ul>{who}</ul></div>
</div></section>
<section class="band" id="steps" aria-labelledby="steps-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c4)"><span class="en">{T["steps_en"]}</span><h2 id="steps-h">{t(T["steps_h"])}</h2><p>{t(T["steps_p"])}</p></div>
<ol class="wk-steps">{steps}</ol>
</div></section>
<section class="band white" id="flow" aria-labelledby="flow-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c4)"><span class="en">{T["flow_en"]}</span><h2 id="flow-h">{t(T["flow_h"])}</h2></div>
<ol class="ct-flow">{flow}</ol>
</div></section>
<section class="band" id="points" aria-labelledby="points-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c4)"><span class="en">{T["points_en"]}</span><h2 id="points-h">{t(T["points_h"])}</h2><p>{t(T["points_p"])}</p></div>
<ol class="ct-points">{points}</ol>
</div></section>
<section class="band white" id="after" aria-labelledby="after-h"><div class="wrap ct-two">
<div><div class="sec-head" style="--k:var(--c4)"><span class="en">{T["after_en"]}</span><h2 id="after-h">{t(T["after_h"])}</h2></div><ul class="ct-list">{after}</ul></div>
<div><h3 class="ct-h3">{t(T["rules_h"])}</h3><ul class="ct-list">{rules}</ul></div>
</div><div class="wrap"><p class="note ct-note">{t(T["note"])}</p></div></section>
<section class="band" aria-labelledby="cask-h"><div class="wrap wk-ask">
<h2 id="cask-h">{t(T["ask_h"])}</h2><p>{t(T["ask_p"])}</p>
<div class="btn-row center"><a class="pill" href="{C.UI[lang]["contact"]}">{btn(T["ask_btn"])}</a><a class="btn" href="{bh}">{btn(bl)} →</a></div>
</div></section>'''
    path, alt = CERT_PATHS[lang], CERT_PATHS["en" if ja else "ja"]
    return [dict(path=path, alt=alt, title=T["title"], desc=T["desc"], body=body, crumbs=T["crumbs"], ld=[H.ld_org(lang)])]
