"""「どうして、いまイメージなのか？」ページ（/why-image.html・/en/why-image.html）の、研究・世界の実践・世代別の説明と出典。
content.py の why ページから読み込まれます（2026年12月5日、ご依頼により追加）。

方針：
- 論文をそのまま貼らず、何がわかったのかを日本語でかみくだいて書き、出典（論文・公的資料）へリンクする。
- 数字は出典にある値だけを使う。新しい調査が出たら REFS と本文の数字をあわせて更新する。
  （例：厚生労働省 労働安全衛生調査は毎年8〜9月ごろ、総務省の高齢者統計は毎年9月の敬老の日ごろに更新）
- 人の能力を低く見る表現を使わない（CLAUDE.md の「ことば選び」）。
- 本文中のリンクは [[表示する文字|URL]]（研究カードへの参照は [[研究1|@r1]]）。build.py の rich() が <a> にする。
"""

# 出典。short は本文の「出典：」に出す短い表記、cite は出典一覧に出す正式な表記。
REFS = {
    "wammes2016": dict(short_ja="Wammes ほか（2016）", short_en="Wammes et al. (2016)",
                       cite="Wammes, J. D., Meade, M. E., & Fernandes, M. A. (2016). The drawing effect: Evidence for reliable and robust memory benefits in free recall. Quarterly Journal of Experimental Psychology, 69(9).",
                       url="https://doi.org/10.1080/17470218.2015.1094494"),
    "clark1991": dict(short_ja="Clark & Paivio（1991）", short_en="Clark & Paivio (1991)",
                      cite="Clark, J. M., & Paivio, A. (1991). Dual coding theory and education. Educational Psychology Review, 3(3), 149–170.",
                      url="https://doi.org/10.1007/BF01320076"),
    "ainsworth2011": dict(short_ja="Ainsworth ほか（2011）", short_en="Ainsworth et al. (2011)",
                          cite="Ainsworth, S., Prain, V., & Tytler, R. (2011). Drawing to learn in science. Science, 333(6046), 1096–1097.",
                          url="https://doi.org/10.1126/science.1204153"),
    "fiorella2018": dict(short_ja="Fiorella & Zhang（2018）", short_en="Fiorella & Zhang (2018)",
                         cite="Fiorella, L., & Zhang, Q. (2018). Drawing boundary conditions for learning by drawing. Educational Psychology Review, 30(3), 1115–1137.",
                         url="https://doi.org/10.1007/s10648-018-9444-8"),
    "lieberman2007": dict(short_ja="Lieberman ほか（2007）", short_en="Lieberman et al. (2007)",
                          cite="Lieberman, M. D., Eisenberger, N. I., Crockett, M. J., Tom, S. M., Pfeifer, J. H., & Way, B. M. (2007). Putting feelings into words: Affect labeling disrupts amygdala activity in response to affective stimuli. Psychological Science, 18(5), 421–428.",
                          url="https://pubmed.ncbi.nlm.nih.gov/17576282/"),
    "kashdan2015": dict(short_ja="Kashdan ほか（2015）", short_en="Kashdan et al. (2015)",
                        cite="Kashdan, T. B., Barrett, L. F., & McKnight, P. E. (2015). Unpacking emotion differentiation: Transforming unpleasant experience by perceiving distinctions in negativity. Current Directions in Psychological Science, 24(1), 10–16.",
                        url="https://doi.org/10.1177/0963721414550708"),
    "meade2018": dict(short_ja="Meade ほか（2018）", short_en="Meade et al. (2018)",
                      cite="Meade, M. E., Wammes, J. D., & Fernandes, M. A. (2018). Drawing as an encoding tool: Memorial benefits in younger and older adults. Experimental Aging Research, 44(5), 369–396.",
                      url="https://doi.org/10.1080/0361073X.2018.1521432"),
    "meade2019": dict(short_ja="Meade（2019）", short_en="Meade (2019)",
                      cite="Meade, M. E. (2019). The benefits and boundary conditions of drawing on episodic memory (Doctoral dissertation). University of Waterloo.",
                      url="https://uwspace.uwaterloo.ca/handle/10012/15082"),
    "pashler2008": dict(short_ja="Pashler ほか（2008）", short_en="Pashler et al. (2008)",
                        cite="Pashler, H., McDaniel, M., Rohrer, D., & Bjork, R. (2008). Learning styles: Concepts and evidence. Psychological Science in the Public Interest, 9(3), 105–119.",
                        url="https://doi.org/10.1111/j.1539-6053.2009.01038.x"),
    "pz_csi": dict(short_ja="Project Zero「Color, Symbol, Image」", short_en="Project Zero: Color, Symbol, Image",
                   cite="Project Zero, Harvard Graduate School of Education. Color, Symbol, Image (Thinking Routine).",
                   url="https://pz.harvard.edu/resources/color-symbol-image"),
    "pz_peru": dict(short_ja="Barrera & García（Project Zero）", short_en="Barrera & García (Project Zero)",
                    cite="Barrera, M. X., & García, A. Transforming pedagogy with thinking routines: Lessons from our experiences in Peru and Panama. Project Zero, Harvard Graduate School of Education.",
                    url="https://pz.harvard.edu/sites/default/files/2024-12/Transforming%20Pedagogy%20with%20Thinking%20Routines_0.pdf"),
    "pz_images": dict(short_ja="Project Zero「Thinking with Images」", short_en="Project Zero: Thinking with Images",
                      cite="Project Zero, Harvard Graduate School of Education. Thinking with Images (Thinking Routine).",
                      url="https://pz.harvard.edu/sites/default/files/2026-05/Thinking%20with%20Images.pdf"),
    "yale_ruler": dict(short_ja="イェール大学 感情知性センター", short_en="Yale Center for Emotional Intelligence",
                       cite="Yale Center for Emotional Intelligence. RULER: Our community.",
                       url="https://medicine.yale.edu/childstudy/services/community-and-schools-programs/center-for-emotional-intelligence/about/community/"),
    "ascd_ruler": dict(short_ja="ASCD『Educational Leadership』", short_en="ASCD Educational Leadership",
                       cite="ASCD, Educational Leadership. The emotional intelligence we owe students and educators.",
                       url="https://ascd.org/el/articles/the-emotional-intelligence-we-owe-students-and-educators"),
    "zones": dict(short_ja="The Zones of Regulation 公式サイト", short_en="The Zones of Regulation",
                  cite="The Zones of Regulation, Inc. The Zones of Regulation (official website).",
                  url="https://zonesofregulation.com/"),
    "who2019": dict(short_ja="WHO（2019）", short_en="WHO (2019)",
                    cite="Fancourt, D., & Finn, S. (2019). What is the evidence on the role of the arts in improving health and well-being? A scoping review. WHO Regional Office for Europe (Health Evidence Network synthesis report 67).",
                    url="https://www.who.int/europe/publications/i/item/9789289054553"),
    "mext": dict(short_ja="文部科学省", short_en="MEXT, Japan",
                 cite="文部科学省（2020）「主体的・対話的で深い学びの視点からの授業改善」 Ministry of Education, Culture, Sports, Science and Technology, Japan (in Japanese).",
                 url="https://www.mext.go.jp/a_menu/shotou/new-cs/__icsFiles/afieldfile/2020/01/28/20200128_mxt_kouhou02_01.pdf"),
    "mhlw2025": dict(short_ja="厚生労働省（令和7年 労働安全衛生調査）", short_en="MHLW, Japan (2025 survey)",
                     cite="厚生労働省（2026）「令和7(2025)年 労働安全衛生調査（実態調査）結果の概況」 Ministry of Health, Labour and Welfare, Japan (in Japanese).",
                     url="https://www.mhlw.go.jp/toukei/list/dl/r07-46-50_kekka-gaiyo02.pdf"),
    "cao2025": dict(short_ja="内閣府（令和7年 人々のつながりに関する基礎調査）", short_en="Cabinet Office, Japan (2025 survey)",
                    cite="内閣府 孤独・孤立対策推進室（2026）「人々のつながりに関する基礎調査（令和7年）等について」 Cabinet Office, Japan (in Japanese).",
                    url="https://www.cao.go.jp/kodoku_koritsu/torikumi/yushikisha_arikata/dai8/pdf/siryou1-1.pdf"),
    "stat2026": dict(short_ja="総務省統計局（統計トピックス No.149）", short_en="Statistics Bureau of Japan (2026)",
                     cite="総務省統計局（2026）「統計からみた我が国の高齢者 ―『敬老の日』にちなんで―」統計トピックス No.149. Statistics Bureau of Japan (in Japanese).",
                     url="https://www.stat.go.jp/data/topics/topi1490.html"),
}
ORDER = ["wammes2016", "clark1991", "ainsworth2011", "fiorella2018", "lieberman2007", "kashdan2015", "meade2018", "meade2019",
         "pashler2008", "pz_csi", "pz_peru", "pz_images", "yale_ruler", "ascd_ruler", "zones", "who2019", "mext", "mhlw2025",
         "cao2025", "stat2026"]


def _content(lang):
    if lang == "ja":
        return dict(
            toc=[("points", "3つの視点"), ("research", "研究が示すこと"), ("world", "世界の実践"), ("everyone", "子ども・大人・高齢の方"), ("refs", "出典")],
            r_en="Research", r_h="研究が示す、イメージの力",
            r_lead="「描いてから、ことばにする」。この順番には、心理学・脳科学・教育学の裏づけがあります。代表的な研究を、かみくだいてご紹介します。",
            research=[
                ("描画効果", "描くと、覚えている", [
                    "カナダ・ウォータールー大学の研究チームは、単語を「書き写す」か「絵に描く」かで、あとからどれだけ思い出せるかを7つの実験で比べました。描いたほうがよく覚えていて、書いた単語の2倍以上を思い出す参加者も少なくありませんでした。意味をくわしく考える、頭の中で思い浮かべる、絵を眺める、といったほかの覚え方と比べても、描くことが上回りました。",
                    "研究者は、描くときに「意味」「見た目」「手の動き」がひとつの記憶にまとまるためだと考えています。手を動かして描く「色と形」は、学んだことを自分の中に残す手立てにもなります。"],
                 ["wammes2016"]),
                ("二重符号化理論", "ことばとイメージ、2つの道で考える", [
                    "カナダの心理学者アラン・パイヴィオは、人の頭の中には「ことば」を扱うしくみと「イメージ」を扱うしくみがあり、その2つがつながると、よく覚え、よくわかると考えました（二重符号化理論）。教育心理学の分野でも、学びを説明する枠組みとして紹介されてきました。",
                    "「色と形」は、まずイメージで表し、それをことばで説明します。2つの道を、授業の中で意識してつなぐ方法です。"],
                 ["clark1991"]),
                ("描いて学ぶ", "描くことは、考えること", [
                    "科学誌『Science』に載った論文で、イギリスとオーストラリアの研究者は、科学者が図やイメージを描きながら考えていることに注目し、「読む・書く・話す」と並んで「描く」ことを、理科の学びの柱として認めるべきだと提言しました。",
                    "その後の研究のまとめでは、描くことは文章の理解を助ける一方、ただ描かせるだけでは十分でない場合もあり、描き方の手引きや比べ方によって結果が変わることもわかってきました。「色と形」が、描いたあとにことばで説明し、見せ合う流れを大切にしているのも、描くことを学びにつなげるためです。"],
                 ["ainsworth2011", "fiorella2018"]),
                ("感情のラベリング", "気持ちに名前がつくと、心が落ち着く", [
                    "米国カリフォルニア大学ロサンゼルス校（UCLA）の研究では、感情の表れた顔の写真を見て、その気持ちを「怒り」「恐れ」などのことばで名づけると、不安や恐れに関わる脳の部分（扁桃体）の反応が弱まることが、脳画像で確かめられました。",
                    "また、気持ちを細かく見分けられる人ほど、つらい場面にうまく対処しやすいことも報告されています。ぴったりのことばをすぐに見つけるのは、大人でもむずかしいもの。まず色を選び、「なぜその色？」とことばにしていく「色と形」は、気持ちに名前をつけるための足場になります。"],
                 ["lieberman2007", "kashdan2015"]),
                ("年齢と描画効果", "描くことは、年齢を重ねても記憶を助ける", [
                    "同じウォータールー大学のチームは、若い人と高齢の方を比べる実験も行いました。描いて覚えると、どちらもよく覚えていましたが、その効果は高齢の方で特に大きく、絵の上手・下手は関係ありませんでした。続く研究では、認知症の可能性がある方でも、描いて覚えた単語のほうがよく思い出せたと報告されています。",
                    "研究者は、絵や見た目を扱う脳のはたらきが、年齢を重ねても比較的保たれやすいことに理由があると考えています。"],
                 ["meade2018", "meade2019"]),
            ],
            myth_h="よくある誤解：「目で見て学ぶタイプ」だけの話ではありません",
            myth=("人には「目で見て学ぶタイプ」「耳で聞いて学ぶタイプ」があり、タイプに合わせて教えるとよく学べる――という考え（学習スタイル論）は広く知られていますが、"
                  "心理学者による検証では、それを裏づける確かな証拠は見つかっていません。上の研究は、特定のタイプの人に限った話ではありません。ことばとイメージを組み合わせることは、多くの人の学びを助けます。"),
            myth_ref=["pashler2008"],
            w_en="Around the world", w_h="世界で広がる、色や形を使った学び",
            w_lead="色や形、イメージで考えや気持ちを表す方法は、海外の大学や学校、国際機関でも取り入れられています。",
            world=[
                ("ハーバード大学 教育大学院 Project Zero（米国）", "20年以上", "思考を見える化する研究",
                 "考えの核心を「色・シンボル・イメージ」で表す",
                 "ハーバード大学のProject Zeroは、子どもの考えを目に見えるようにする「Visible Thinking（思考の可視化）」の研究を20年以上続けてきました。そこから生まれた「Color, Symbol, Image」という手法では、読んだり聞いたりした内容の核心を、ことばを使わずに色・シンボル・イメージで表し、なぜそれを選んだのかを仲間と伝え合います。ペルーやパナマなど各国の学校とも実践が重ねられ、関連する本は日本でも『子どもの思考が見える21のルーチン』として翻訳されています。",
                 ["pz_csi", "pz_peru"]),
                ("イェール大学 感情知性センター（米国）", "5,000校以上", "RULERを取り入れた学校",
                 "気持ちを4色で見分ける「ムードメーター」",
                 "イェール大学が開発した社会性と感情の学習「RULER」では、気持ちを赤・黄・青・緑の4つの色の枠に分けた「ムードメーター」を使い、子どもも大人も、いまの気持ちを確かめ、ことばにしていきます。米国をはじめ、オーストラリア、中国、イングランド、イタリア、メキシコ、スペインなど、5,000校以上で取り入れられています。",
                 ["yale_ruler", "ascd_ruler"]),
                ("The Zones of Regulation（米国発）", "40か国以上", "米国の全50州でも",
                 "心と体の状態を、4つの色のゾーンで知る",
                 "作業療法士のリア・カイパースが考案した方法です。気持ちやエネルギーの状態を、青・緑・黄・赤の4つのゾーンで表し、自分の状態に気づいて整える力を育てます。米国の全50州と、40か国以上で使われています。",
                 ["zones"]),
                ("世界保健機関（WHO）", "3,000件以上", "の研究をまとめた報告",
                 "芸術活動は、一生を通じて健康を支える",
                 "WHO欧州地域事務局は2019年、3,000件を超える研究をまとめた報告書で、絵を描く・音楽・ダンスなどの芸術活動が、子どもから高齢の方まで、病気の予防や健康づくり、治療やケアに大きな役割を果たしていると結論づけました。認知症の方への芸術活動なども、取り組みを広げるべき例に挙げられています。",
                 ["who2019"]),
            ],
            e_en="For everyone", e_h="子どもにも、大人にも、高齢の方にも",
            e_lead="イメージは、子どもの学びのためだけのものではありません。年齢や立場によって、いまイメージが必要とされる理由は少しずつ違います。",
            everyone=[
                ("c", "#EB5F0A", "子ども", "2017年", "学習指導要領で「主体的・対話的で深い学び」へ", [
                    "学校では、正解を答えるだけでなく、自分の考えを持ち、対話のなかで広げ深める学び（主体的・対話的で深い学び）が求められています。",
                    "ことばになる前の考えも、色と形なら授業に出せます。目の前に描いたものがあるから、「なぜ？」と問い合い、対話が始まります。",
                    "描くことは、覚えることや理解することを助けます（[[研究1|@r1]]・[[3|@r3]]）。気持ちを色で表す経験は、気持ちに名前をつける力の土台にもなります（[[研究4|@r4]]）。"],
                 ["mext"]),
                ("s", "#8B0000", "働く大人", "67.5%", "仕事に強い不安・悩み・ストレスがある労働者（厚生労働省、令和7年）", [
                    "働く人の3人に2人が、仕事に強い不安や悩み、ストレスを感じています。孤独を感じることがある人も、4割近くにのぼります（内閣府、令和7年）。",
                    "気持ちをことばにすると心が落ち着くことがわかっていますが（[[研究4|@r4]]）、すぐにことばにするのは大人でもむずかしいもの。色と形なら、まず外に出せます。",
                    "会議や研修で互いのイメージを見せ合うと、立場や専門、母語の違いを越えて話しやすくなります。ハーバード大学の研究者も、ことばを使わずに考えを重ねる方法は、ことばへのためらいを越える助けになると述べています。"],
                 ["mhlw2025", "cao2025", "pz_images"]),
                ("t", "#37790A", "高齢の方", "29.6%", "65歳以上の人の割合。過去最高（総務省、2026年9月）", [
                    "日本は人口の約3割が65歳以上で、その割合は比較された39か国の中で最も高くなっています。",
                    "描いて覚えると、高齢の方ほど記憶を助ける効果が大きいことが、研究で確かめられています。絵の上手・下手は関係ありません（[[研究5|@r5]]）。",
                    "思い出やいまの気持ちを色と形で表すと、語るきっかけが生まれ、家族や世代を越えた対話にもつながります。私たちの研究でも、高齢の方が深い考えを語り始める姿が見られてきました。WHOも、芸術活動が高齢期を含む一生の健康を支えると報告しています。"],
                 ["stat2026", "who2019"]),
            ],
            close="「色と形」は、こうした研究や世界の実践と同じ方向を向きながら、日本の教室で生まれ、磨かれてきた方法です。",
            close_btns=[("/howto.html", "「色と形」の使い方"), ("/faq.html", "よくある質問")],
            refs_h="出典・参考文献", refs_lead="このページで紹介した研究と資料です。リンク先は英語の論文や外部のサイトを含みます。",
            src="出典", study="研究",
        )
    return dict(
        toc=[("points", "Three reasons"), ("research", "What research shows"), ("world", "Around the world"), ("everyone", "Children, adults, older adults"), ("refs", "Sources")],
        r_en="Research", r_h="What research says about images",
        r_lead="Draw first, then put it into words. That order is backed by psychology, neuroscience and education research. Here are some of the key studies, in plain language.",
        research=[
            ("The drawing effect", "Draw it, and you remember it", [
                "A team at the University of Waterloo in Canada ran seven experiments comparing two ways to study a word: writing it out or drawing it. Drawn words were remembered far better, and many participants recalled more than twice as many drawn words as written ones. Drawing also beat other strategies, such as thinking about the meaning, picturing the word, or looking at a picture of it.",
                "The researchers think drawing works because it ties meaning, appearance and hand movement into a single memory. Drawing in Color & Shape helps learning stay with the learner."],
             ["wammes2016"]),
            ("Dual coding theory", "Two roads for thinking: words and images", [
                "Canadian psychologist Allan Paivio proposed that the mind handles words and images through two connected systems, and that we remember and understand best when both are involved. His dual coding theory has long been used in educational psychology as a framework for explaining learning.",
                "Color & Shape asks learners to show an idea as an image first, then explain it in words, deliberately linking the two roads in class."],
             ["clark1991"]),
            ("Drawing to learn", "Drawing is thinking", [
                "In a paper in Science, researchers from the UK and Australia pointed out that scientists think by drawing, and argued that drawing should stand alongside reading, writing and talking as a core part of learning science.",
                "Later reviews found that drawing can help students understand what they read, but simply asking them to draw is not always enough: results depend on how drawing is guided and what it is compared with. That is one reason Color & Shape always follows drawing with explaining and sharing."],
             ["ainsworth2011", "fiorella2018"]),
            ("Affect labeling", "Naming a feeling calms it", [
                "In a brain-imaging study at UCLA, people who looked at emotional faces and named the feeling in words (angry, afraid and so on) showed less activity in the amygdala, a brain region tied to fear and alarm.",
                "Other research suggests that people who can tell their feelings apart in finer detail cope better when things get hard. Finding the right word straight away is hard even for adults. Choosing a color first, then asking “why that color?”, gives learners a foothold for naming what they feel."],
             ["lieberman2007", "kashdan2015"]),
            ("Drawing and age", "Drawing helps memory at every age", [
                "The same Waterloo team compared younger and older adults. Both remembered more when they drew, and the benefit was especially large for older adults, whether or not they were good at drawing. A follow-up study found the same advantage in people with probable dementia.",
                "The researchers suggest this is because the parts of the brain that handle pictures and visual detail stay relatively intact with age."],
             ["meade2018", "meade2019"]),
        ],
        myth_h="A common misconception: this is not about “visual learners”",
        myth=("The idea that each of us has a learning style (visual, auditory and so on) and learns best when teaching matches it is widely believed, "
              "but a major review by cognitive psychologists found no solid evidence for it. The research above is not about one type of learner: combining words and images helps many people learn."),
        myth_ref=["pashler2008"],
        w_en="Around the world", w_h="Learning with color and shape around the world",
        w_lead="Universities, schools and international bodies use color, shape and images to help people express ideas and feelings.",
        world=[
            ("Project Zero, Harvard Graduate School of Education (USA)", "20+ years", "of research on making thinking visible",
             "Capturing an idea in color, symbol and image",
             "For more than twenty years, Harvard’s Project Zero has studied how to make students’ thinking visible. One of its thinking routines, Color, Symbol, Image, asks learners to capture the heart of what they read or heard in a color, a symbol and an image, without words, then tell a partner why they chose them. Project Zero researchers have worked with schools in countries such as Peru and Panama, and the book Making Thinking Visible has been translated into Japanese.",
             ["pz_csi", "pz_peru"]),
            ("Yale Center for Emotional Intelligence (USA)", "5,000+", "schools have adopted RULER",
             "The Mood Meter: feelings in four colors",
             "RULER, Yale’s approach to social and emotional learning, uses the Mood Meter, a grid of four colored quadrants (red, yellow, blue and green), to help children and adults notice how they feel and put it into words. RULER has been adopted by more than 5,000 schools in the United States and in countries including Australia, China, England, Italy, Mexico and Spain.",
             ["yale_ruler", "ascd_ruler"]),
            ("The Zones of Regulation (USA)", "40+", "countries, and all 50 US states",
             "Four colored zones for feelings and energy",
             "Created by occupational therapist Leah Kuypers, The Zones of Regulation sorts feelings and energy levels into four colored zones (blue, green, yellow and red) so learners can notice their state and find ways to manage it. It is used in all 50 US states and more than 40 countries.",
             ["zones"]),
            ("World Health Organization", "3,000+", "studies reviewed",
             "The arts support health across a lifetime",
             "In 2019, WHO’s Regional Office for Europe reviewed more than 3,000 studies and concluded that arts activities such as drawing, music and dance play a major role in preventing illness, promoting health and supporting treatment and care, from early childhood to old age. Arts activities for people living with dementia are among the examples it suggests building on.",
             ["who2019"]),
        ],
        e_en="For everyone", e_h="For children, adults and older adults",
        e_lead="Images are not only for children’s learning. Why they matter now differs a little by age and situation.",
        everyone=[
            ("c", "#EB5F0A", "Children", "2017", "Japan’s national curriculum calls for proactive, interactive and deep learning", [
                "Schools now ask students not only to give the right answer but to form their own views and deepen them through dialogue.",
                "Ideas that have not yet become words can still join the lesson as colors and shapes. With a drawing in front of them, students start asking each other “why?”",
                "Drawing helps memory and understanding ([[Research 1|@r1]] and [[3|@r3]]), and showing feelings in color lays the groundwork for naming them ([[Research 4|@r4]])."],
             ["mext"]),
            ("s", "#8B0000", "Working adults", "67.5%", "of workers in Japan feel strong anxiety, worry or stress about their work (MHLW, 2025)", [
                "Two in three workers report strong stress about their work, and close to four in ten people say they feel lonely at least sometimes (Cabinet Office, 2025).",
                "Putting feelings into words helps calm them ([[Research 4|@r4]]), but the right words are hard to find on the spot, even for adults. Color and shape get them out first.",
                "In meetings and training, showing each other images makes it easier to talk across roles, specialties and first languages. Harvard researchers note that building on ideas without words can help people past their hesitation about language."],
             ["mhlw2025", "cao2025", "pz_images"]),
            ("t", "#37790A", "Older adults", "29.6%", "of Japan’s population is 65 or older, a record high (Statistics Bureau, September 2026)", [
                "About three in ten people in Japan are 65 or older, the highest share among the 39 countries compared.",
                "Drawing helps older adults remember even more than it helps younger adults, regardless of drawing skill ([[Research 5|@r5]]).",
                "Showing memories and feelings in color and shape gives people something to talk about, opening conversations with family and across generations. In our own research, older adults, too, begin to talk about their thinking in depth. WHO also reports that the arts support health across the whole of life, including later life."],
             ["stat2026", "who2019"]),
        ],
        close="Color & Shape points in the same direction as this research and these practices around the world. It was born and refined in Japanese classrooms.",
        close_btns=[("/en/howto.html", "How to try it"), ("/en/faq.html", "FAQ")],
        refs_h="Sources", refs_lead="The studies and documents cited on this page. Some are in Japanese.",
        src="Source", study="Research",
    )


# 分けたページ。kind -> 日英の情報
def _meta(lang):
    base = "" if lang == "ja" else "/en"
    if lang == "ja":
        return dict(
            hub=("/why-image.html", "どうして、いまイメージなのか？"),
            research=dict(path="/why-image-research.html", en="Research", h1="研究が示す、イメージの力", shape="t", var="var(--c3)", hex="#37790A",
                          lead="「描いてから、ことばにする」。この順番には、心理学・脳科学・教育学の裏づけがあります。代表的な研究を、かみくだいてご紹介します。",
                          card="描くと覚えている「描画効果」、ことばとイメージの二重符号化理論、気持ちに名前をつける効果など、5つの研究をかみくだいて紹介します。",
                          stat="5つの研究",
                          title="研究が示す、イメージの力｜描画効果・二重符号化理論・感情のラベリング",
                          desc="描くと記憶に残る「描画効果」、ことばとイメージの二重符号化理論、描いて学ぶ理科教育、気持ちに名前をつける感情のラベリング、高齢の方と描画の研究を、出典つきでわかりやすく解説します。"),
            world=dict(path="/why-image-world.html", en="Around the world", h1="世界で広がる、色や形を使った学び", shape="s", var="var(--c2)", hex="#8B0000",
                       lead="色や形、イメージで考えや気持ちを表す方法は、海外の大学や学校、国際機関でも取り入れられています。",
                       card="ハーバード大学のProject Zero、イェール大学のムードメーター、WHOの報告など、色や形で考えや気持ちを表す世界の実践を紹介します。",
                       stat="4つの実践",
                       title="世界で広がる、色や形を使った学び｜ハーバード大学・イェール大学・WHO",
                       desc="ハーバード大学 Project Zero の「Color, Symbol, Image」、イェール大学の「ムードメーター」、Zones of Regulation、WHOの芸術と健康の報告など、色や形で考えや気持ちを表す世界の実践を、出典つきで紹介します。"),
            everyone=dict(path="/why-image-everyone.html", en="For everyone", h1="子どもにも、大人にも、高齢の方にも", shape="h", var="var(--c4)", hex="#660AAA",
                          lead="イメージは、子どもの学びのためだけのものではありません。年齢や立場によって、いまイメージが必要とされる理由は少しずつ違います。",
                          card="子ども・働く大人・高齢の方、それぞれに、いまイメージが必要とされる理由を、統計と研究から説明します。",
                          stat="3つの世代",
                          title="子どもにも、大人にも、高齢の方にも｜いまイメージが必要な理由",
                          desc="学校で求められる「主体的・対話的で深い学び」、働く人のストレス、高齢化と記憶――子ども・働く大人・高齢の方それぞれに、いまイメージ（色と形）が必要な理由を、統計と研究から説明します。"),
            more_en="Read more", more_h="もっと詳しく", more_lead="研究、世界の実践、子ども・大人・高齢の方それぞれの理由を、出典つきでご紹介しています。",
            other_h="ほかのページも読む", back="「どうして、いまイメージなのか？」にもどる", read="読む",
        )
    return dict(
        hub=("/en/why-image.html", "Why images"),
        research=dict(path=base + "/why-image-research.html", en="Research", h1="What research says about images", shape="t", var="var(--c3)", hex="#37790A",
                      lead="Draw first, then put it into words. That order is backed by psychology, neuroscience and education research. Here are some of the key studies, in plain language.",
                      card="The drawing effect, dual coding theory, naming feelings and more: five studies explained in plain language.",
                      stat="5 studies",
                      title="What research says about images: the drawing effect, dual coding and affect labeling | Learning Planning Institute",
                      desc="The drawing effect, dual coding theory, drawing to learn in science, affect labeling and drawing in older adults: the research behind starting with images, explained with sources."),
        world=dict(path=base + "/why-image-world.html", en="Around the world", h1="Learning with color and shape around the world", shape="s", var="var(--c2)", hex="#8B0000",
                   lead="Universities, schools and international bodies use color, shape and images to help people express ideas and feelings.",
                   card="Harvard’s Project Zero, Yale’s Mood Meter, WHO’s review of the arts and health, and more.",
                   stat="4 examples",
                   title="Learning with color and shape around the world: Harvard, Yale, WHO | Learning Planning Institute",
                   desc="Harvard Project Zero’s Color, Symbol, Image, Yale’s Mood Meter, The Zones of Regulation and WHO’s review of the arts and health: how color and shape help people express ideas and feelings."),
        everyone=dict(path=base + "/why-image-everyone.html", en="For everyone", h1="For children, adults and older adults", shape="h", var="var(--c4)", hex="#660AAA",
                      lead="Images are not only for children’s learning. Why they matter now differs a little by age and situation.",
                      card="Why images matter now for children, working adults and older adults, with statistics and research.",
                      stat="3 generations",
                      title="Why images matter for children, adults and older adults | Learning Planning Institute",
                      desc="Deeper learning in school, stress at work, an aging society and memory: why images (Color & Shape) matter now for children, working adults and older adults, with sources."),
        more_en="Read more", more_h="Go deeper", more_lead="The research, practices from around the world, and why images matter at every age, with sources.",
        other_h="Keep reading", back="Back to “Why images”", read="Read",
    )


def _src(keys, lang, label, H):
    links = "　".join(f'<a href="{REFS[k]["url"]}" target="_blank" rel="noopener">{H.esc(REFS[k]["short_" + lang])} ↗</a>' for k in keys)
    return f'<p class="xsrc"><b>{label}</b>{links}</p>'


def _text(s, lang, H):
    """本文の1段落。日本語は改行位置を整え、[[研究1|@r1]] のようなリンクを <a> にする（build.py の rich()）。"""
    return H.rich(s.replace("|@r", "|" + _meta(lang)["research"]["path"] + "#r"), lang)


def hub_cards(lang, H, exclude=None):
    """入口のページと各ページの下に出す、3つのページへの案内カード。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    cards = []
    for kind in ("research", "world", "everyone"):
        if kind == exclude:
            continue
        x = m[kind]
        cards.append(f'<a class="xhub" href="{x["path"]}" style="--k:{x["hex"]}"><span class="xhub-top">{H.shape(x["shape"], x["hex"], "ic")}'
                     f'<span class="en">{x["en"]}</span><b class="xhub-stat">{H.esc(x["stat"])}</b></span>'
                     f'<h3>{j(x["h1"])}</h3><p>{j(x["card"])}</p><span class="more">{m["read"]}</span></a>')
    return f'<div class="xhubgrid">{"".join(cards)}</div>'


def hub_section(lang, H):
    """入口のページ（/why-image.html）の「もっと詳しく」。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    return (f'<section class="band sand" id="more" aria-labelledby="more-h"><div class="wrap">'
            f'<div class="sec-head" style="--k:var(--c3)"><span class="en">{m["more_en"]}</span><h2 id="more-h">{j(m["more_h"])}</h2><p>{j(m["more_lead"])}</p></div>'
            f'{hub_cards(lang, H)}</div></section>')


def hub_chips(lang, H):
    """入口のページの上部：3つのページへのボタン。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    lis = "".join(f'<li><a href="{m[k]["path"]}">{H.shape(m[k]["shape"], m[k]["hex"], "ic")}{j(m[k]["h1"])}</a></li>' for k in ("research", "world", "everyone"))
    label = "くわしいページ" if lang == "ja" else "Go deeper"
    return f'<nav class="band tight faq-toc-band" aria-label="{label}"><div class="wrap"><ul class="faq-toc">{lis}</ul></div></nav>'


def _body(kind, lang, H):
    """各ページの本文（カード）と、使った出典のキー。"""
    c = _content(lang)
    j = H.jp if lang == "ja" else H.esc
    t = lambda s: _text(s, lang, H)
    used = []
    use = lambda keys: (used.extend(k for k in keys if k not in used), keys)[1]
    if kind == "research":
        cols = ["#EB5F0A", "#37790A", "#8B0000", "#660AAA", "#EB5F0A"]
        cards = "".join(
            f'<article class="xr" id="r{i + 1}" style="--k:{cols[i]}"><p class="xtag"><span>{c["study"]} {i + 1}</span>{j(tag)}</p>'
            f'<h2 class="xh">{j(h)}</h2>{"".join(f"<p>{t(p)}</p>" for p in paras)}{_src(use(keys), lang, c["src"], H)}</article>'
            for i, (tag, h, paras, keys) in enumerate(c["research"]))
        myth = f'<aside class="xmyth"><h2 class="xh">{j(c["myth_h"])}</h2><p>{t(c["myth"])}</p>{_src(use(c["myth_ref"]), lang, c["src"], H)}</aside>'
        return f'<div class="xrgrid">{cards}</div>{myth}', used
    if kind == "world":
        wcols = ["#8B0000", "#37790A", "#EB5F0A", "#660AAA"]
        world = "".join(
            f'<article class="xw" style="--k:{wcols[i]}"><p class="xorg">{j(org)}</p><p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
            f'<h2 class="xh">{j(h)}</h2><p>{t(p)}</p>{_src(use(keys), lang, c["src"], H)}</article>'
            for i, (org, num, unit, h, p, keys) in enumerate(c["world"]))
        return f'<div class="xwgrid">{world}</div>', used
    every = "".join(
        f'<article class="xa" style="--k:{col}"><h2 class="xh">{H.shape(k, col, "ic")}{j(who)}</h2>'
        f'<p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
        f'<ul>{"".join(f"<li>{t(b)}</li>" for b in bullets)}</ul>{_src(use(keys), lang, c["src"], H)}</article>'
        for k, col, who, num, unit, bullets, keys in c["everyone"])
    return f'<div class="xagrid">{every}</div>', used


def pages(lang, H, C):
    """分けた3ページ（研究・世界の実践・子ども／大人／高齢の方）。content.py の pages() から呼ばれる。"""
    c, m = _content(lang), _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    home = ("ホーム", "/") if lang == "ja" else ("Home", "/en/")
    other = "en" if lang == "ja" else "ja"
    out = []
    for kind in ("research", "world", "everyone"):
        x = m[kind]
        cr = [home, (m["hub"][1], m["hub"][0]), (x["h1"], x["path"])]
        main, used = _body(kind, lang, H)
        btns = "".join(f'<a class="btn" href="{h}">{H.esc(lbl)}</a>' for h, lbl in c["close_btns"])
        refs = "".join(f'<li>{H.esc(REFS[k]["cite"])} <a href="{REFS[k]["url"]}" target="_blank" rel="noopener">{H.esc(REFS[k]["url"])}</a></li>' for k in used)
        body = H.phero(lang, x["en"], j(x["h1"]), j(x["lead"]), x["shape"], x["var"], x["hex"], cr)
        body += f'''<section class="band white"><div class="wrap">{main}
<p class="xclose">{j(c["close"])}</p>
<div class="btn-row center">{btns}</div>
</div></section>
<section class="band" id="refs" aria-labelledby="refs-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c1)"><span class="en">References</span><h2 id="refs-h">{j(c["refs_h"])}</h2><p>{j(c["refs_lead"])}</p></div>
<ol class="xrefs">{refs}</ol>
</div></section>
<section class="band sand" aria-labelledby="other-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c2)"><span class="en">{m["more_en"]}</span><h2 id="other-h">{j(m["other_h"])}</h2></div>
{hub_cards(lang, H, exclude=kind)}
<p class="xback"><a class="more" href="{m["hub"][0]}">{j(m["back"])}</a></p>
</div></section>'''
        title = f'{x["title"]}｜{C.ORG_JA}' if lang == "ja" else x["title"]
        ld = {"@context": "https://schema.org", "@type": "WebPage", "name": x["h1"], "url": C.SITE_URL + x["path"], "inLanguage": lang,
              "description": x["desc"], "isPartOf": {"@type": "WebPage", "url": C.SITE_URL + m["hub"][0]},
              "citation": [{"@type": "CreativeWork", "name": REFS[k]["cite"], "url": REFS[k]["url"]} for k in used]}
        alt = _meta(other)[kind]["path"]
        out.append(dict(path=x["path"], alt=alt, title=title, desc=x["desc"], body=body, crumbs=cr, ld=[H.ld_org(lang), ld]))
    return out
