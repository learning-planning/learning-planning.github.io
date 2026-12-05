"""「どうして、いまイメージなのか？」ページ（/why-image.html・/en/why-image.html）の、くわしいページ4つと出典。
content.py の why ページから読み込まれます（2026年12月5日、ご依頼により追加）。
- /why-image-feelings.html  いま、気持ちとイメージが大切にされる理由（次期学習指導要領の審議まとめ・これまでの日本・世界・これから）
- /why-image-research.html  研究が示す、イメージの力（＋「色と形」の開発者・打越正貴／宮本浩紀の論文。茨城大学リポジトリへリンク）
- /why-image-world.html     世界で広がる、色や形を使った学び
- /why-image-everyone.html  子どもにも、大人にも、高齢の方にも
トップページの「いま、気持ちとイメージが大切にされています」（home_section）もここで作る。

方針：
- 論文をそのまま貼らず、何がわかったのかを日本語でかみくだいて書き、出典（論文・公的資料）へリンクする。
- 数字は出典にある値だけを使う。新しい調査が出たら REFS と本文の数字をあわせて更新する。
  （例：厚生労働省 労働安全衛生調査は毎年8〜9月ごろ、総務省の高齢者統計は毎年9月の敬老の日ごろに更新）
- 人の能力を低く見る表現を使わない（CLAUDE.md の「ことば選び」）。
- 本文中のリンクは [[表示する文字|URL]]（研究カードへの参照は [[研究1|@r1]]、開発者の論文へは [[私たちの研究|@ours]]）。build.py の rich() が <a> にする。
- 審議まとめは、答申（2026年度冬ごろ予定）や学習指導要領の告示が出たら、本文と REFS を更新する。
"""
import re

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
    "mext": dict(short_ja="文部科学省", short_en="MEXT, Japan (Japanese)",
                 cite="文部科学省（2020）「主体的・対話的で深い学びの視点からの授業改善」 Ministry of Education, Culture, Sports, Science and Technology, Japan (in Japanese).",
                 url="https://www.mext.go.jp/a_menu/shotou/new-cs/__icsFiles/afieldfile/2020/01/28/20200128_mxt_kouhou02_01.pdf"),
    "mhlw2025": dict(short_ja="厚生労働省（令和7年 労働安全衛生調査）", short_en="MHLW, Japan (2025 survey, Japanese)",
                     cite="厚生労働省（2026）「令和7(2025)年 労働安全衛生調査（実態調査）結果の概況」 Ministry of Health, Labour and Welfare, Japan (in Japanese).",
                     url="https://www.mhlw.go.jp/toukei/list/dl/r07-46-50_kekka-gaiyo02.pdf"),
    "cao2025": dict(short_ja="内閣府（令和7年 人々のつながりに関する基礎調査）", short_en="Cabinet Office, Japan (2025 survey, Japanese)",
                    cite="内閣府 孤独・孤立対策推進室（2026）「人々のつながりに関する基礎調査（令和7年）等について」 Cabinet Office, Japan (in Japanese).",
                    url="https://www.cao.go.jp/kodoku_koritsu/torikumi/yushikisha_arikata/dai8/pdf/siryou1-1.pdf"),
    "stat2026": dict(short_ja="総務省統計局（統計トピックス No.149）", short_en="Statistics Bureau of Japan (2026, Japanese)",
                     cite="総務省統計局（2026）「統計からみた我が国の高齢者 ―『敬老の日』にちなんで―」統計トピックス No.149. Statistics Bureau of Japan (in Japanese).",
                     url="https://www.stat.go.jp/data/topics/topi1490.html"),
    # ---- 2026年12月5日追加：次期学習指導要領の審議まとめ・これまでの日本の教育・世界とこれから（/why-image-feelings.html）
    "mext2026": dict(short_ja="中央教育審議会（2026）「審議まとめ」", short_en="Central Council for Education (2026, Japanese)",
                     cite="中央教育審議会（2026）「次期学習指導要領等に向けた審議まとめ」（2026年10月5日） Central Council for Education, Japan: Summary of deliberations toward the next Courses of Study (in Japanese).",
                     url="https://www.mext.go.jp/b_menu/shingi/chukyo/chukyo3/004/gaiyou/1292164_00001.htm"),
    "mext_sched": dict(short_ja="文部科学省「改訂に関するスケジュール（イメージ）」", short_en="MEXT: revision schedule (Japanese)",
                       cite="文部科学省（2026）「学習指導要領等の改訂に関するスケジュール（イメージ）」 MEXT, Japan (in Japanese).",
                       url="https://www.mext.go.jp/content/20261005-mxt_kyoiku01-110452_014.pdf"),
    "mext_gengo": dict(short_ja="文部科学省「言語活動の充実に関する指導事例集」", short_en="MEXT: language activities across subjects (Japanese)",
                       cite="文部科学省「言語活動の充実に関する指導事例集【小学校版】」 MEXT, Japan: Case studies on enriching language activities, elementary school edition (in Japanese).",
                       url="https://www.mext.go.jp/a_menu/shotou/new-cs/gengo/1301088.htm"),
    "mext_youji": dict(short_ja="幼稚園教育要領（2017）", short_en="Kindergarten curriculum guidelines (2017, Japanese)",
                       cite="文部科学省（2017）「幼稚園教育要領」より「幼児期の終わりまでに育ってほしい姿」 MEXT, Japan: Course of Study for Kindergarten (in Japanese).",
                       url="https://www.mext.go.jp/content/1422303_08.pdf"),
    "oecd_sses": dict(short_ja="OECD（2024）", short_en="OECD (2024)",
                      cite="OECD (2024). Social and Emotional Skills for Better Lives: Findings from the OECD Survey on Social and Emotional Skills 2023. OECD Publishing, Paris.",
                      url="https://doi.org/10.1787/35ca7b7c-en"),
    "wef2025": dict(short_ja="世界経済フォーラム（2025）", short_en="World Economic Forum (2025)",
                    cite="World Economic Forum (2025). The Future of Jobs Report 2025.",
                    url="https://www.weforum.org/publications/the-future-of-jobs-report-2025/"),
    # ---- 「色と形」の開発者（打越正貴・宮本浩紀）の論文。茨城大学 学術情報リポジトリで本文（PDF）が読める
    "uchikoshi2024": dict(short_ja="打越・宮本（2024）", short_en="Uchikoshi & Miyamoto (2024, Japanese)",
                          cite="打越正貴・宮本浩紀（2024）「学校教育における学習とイメージ研究史の結節点―「イメージ論争」の帰結に着目して―」『茨城大学教育学部紀要（教育科学）』73, 527–540. Uchikoshi, M., & Miyamoto, H. The nexus of learning and image research history: Focusing on the consequences of the imagery debate (in Japanese). https://doi.org/10.34405/0002000714",
                          url="https://rose-ibadai.repo.nii.ac.jp/records/2000714"),
    "miyamoto2024": dict(short_ja="宮本・打越（2024）", short_en="Miyamoto & Uchikoshi (2024, Japanese)",
                         cite="宮本浩紀・打越正貴（2024）「心理学におけるイメージ概念活用の前史―イメージは知覚か概念か経験か？―」『茨城大学教育学部紀要（教育科学）』73, 541–553. Miyamoto, H., & Uchikoshi, M. Prehistory of the use of image in psychology: Images are perceptions, concepts or experiences? (in Japanese). https://doi.org/10.34405/0002000715",
                         url="https://rose-ibadai.repo.nii.ac.jp/records/2000715"),
    "kaken18477": dict(short_ja="科研費 21K18477（打越・宮本）", short_en="JSPS KAKENHI 21K18477 (Japanese)",
                       cite="打越正貴（研究代表者）・宮本浩紀（研究分担者）「言語とイメージの統合を促す学習方略“色と形”を活用した思考過程の可視化と質的分析」日本学術振興会 科学研究費助成事業 挑戦的研究（萌芽）21K18477, 2021–2023年度. Visualization of thinking process through “Iro to Katachi (Colors and Shapes)”, which combines language and image (JSPS KAKENHI, in Japanese).",
                       url="https://kaken.nii.ac.jp/ja/grant/KAKENHI-PROJECT-21K18477/"),
}
ORDER = ["wammes2016", "clark1991", "ainsworth2011", "fiorella2018", "lieberman2007", "kashdan2015", "meade2018", "meade2019",
         "pashler2008", "pz_csi", "pz_peru", "pz_images", "yale_ruler", "ascd_ruler", "zones", "who2019", "mext", "mhlw2025",
         "cao2025", "stat2026", "mext2026", "mext_sched", "mext_gengo", "mext_youji", "oecd_sses", "wef2025",
         "uchikoshi2024", "miyamoto2024", "kaken18477"]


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
                    "描くことは、覚えることや理解することを助けます（[[研究1|@r1]]・[[3|@r3]]）。気持ちを色で表す経験は、気持ちに名前をつける力の土台にもなります（[[研究4|@r4]]）。",
                    "2026年10月の次期学習指導要領の「審議まとめ」では、表に出にくい気持ちや感性（情意・感性）も、学びを方向づけるものとして大切にされています（[[くわしく|/why-image-feelings.html]]）。"],
                 ["mext", "mext2026"]),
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
            # ---- 研究のページの「開発者による研究」（論文は茨城大学 学術情報リポジトリへリンク）
            ours=dict(
                en="Our research", h="「色と形」の開発者による研究（茨城大学）",
                lead="「色と形」は、茨城大学の打越正貴・宮本浩紀が、日本学術振興会の科研費による研究として開発し、教室で確かめてきた方法です。論文は茨城大学の学術情報リポジトリで公開されていて、どなたでも無料で読めます。",
                papers=[
                    ("uchikoshi2024", "2024年", "茨城大学教育学部紀要（教育科学）第73号",
                     "学校教育における学習とイメージ研究史の結節点―「イメージ論争」の帰結に着目して―", "打越正貴・宮本浩紀",
                     "心理学で長く続いた「イメージ論争」の帰結に注目して、学校での学習とイメージをめぐる研究の歴史を整理した論文です。",
                     "論文を読む（茨城大学リポジトリ）"),
                    ("miyamoto2024", "2024年", "茨城大学教育学部紀要（教育科学）第73号",
                     "心理学におけるイメージ概念活用の前史―イメージは知覚か概念か経験か？―", "宮本浩紀・打越正貴",
                     "イメージは知覚なのか、概念なのか、それとも経験なのか。心理学がイメージという考え方を使うようになるまでの歩みをたどった論文です。",
                     "論文を読む（茨城大学リポジトリ）"),
                    ("kaken18477", "2021〜2023年度", "科研費 挑戦的研究（萌芽）",
                     "言語とイメージの統合を促す学習方略“色と形”を活用した思考過程の可視化と質的分析", "研究代表者 打越正貴・研究分担者 宮本浩紀",
                     "子どもの思考を見えるようにすることを目指し、「色と形」を使った授業で子どもの考えがどう表れ、どう深まるかを分析した研究です。研究成果報告書も読めます。",
                     "研究の概要と報告書（KAKEN）"),
                ],
                others_h="このほかの論文",
                others=[
                    "打越正貴・宮本浩紀（2022）「子どもの思考過程におけるイメージのはたらき」『茨城大学教育学部紀要（教育科学）』第71号",
                    "打越正貴・宮本浩紀（2023）「授業におけるイメージ概念の活用に関する考察―イメージと言葉の異同の把握を手がかりとして―」『茨城大学教育学部紀要（教育科学）』第72号",
                    "打越正貴・宮本浩紀ほか（2024）「特別支援学級児における言語上の学習障壁の解消―ヴィゴツキー理論に基づくイメージを活用した思考と言葉の接合―」『茨城大学全学教職センター研究論集』",
                ],
                others_note="これらもオープンアクセスで公開されています。茨城大学 学術情報リポジトリで題名を入れて検索すると、本文を読めます。",
                links=[("茨城大学 学術情報リポジトリ", "https://rose-ibadai.repo.nii.ac.jp/"),
                       ("打越正貴の論文一覧（KAKEN）", "https://nrid.nii.ac.jp/ja/nrid/1000010764970"),
                       ("宮本浩紀の研究業績（researchmap）", "https://researchmap.jp/airu")],
            ),
            # ---- 「いま、気持ちとイメージが大切にされる理由」（/why-image-feelings.html）
            feel=dict(
                toc=[("mext", "文部科学省の審議まとめ"), ("history", "これまでの日本の教育"), ("world", "世界の動き"), ("future", "これからの社会")],
                mext=dict(
                    en="MEXT · October 2026", h="次の学習指導要領は、気持ちと感性を大切にする",
                    lead="2026年10月5日、中央教育審議会は「次期学習指導要領等に向けた審議まとめ」を公表しました。学習指導要領は、全国の学校で教える内容や育てたい力を定める、国の基準です。",
                    paras=[
                        "審議まとめは、学校で育てる力の柱の一つ「学びに向かう力、人間性等」を、4つの要素に整理しました。「初発の思考や行動を起こす力・好奇心」「学びの主体的な調整」「他者との対話や協働」の3つは、学習の中で外に表れやすいもの。もう1つの「学びを方向付ける人間性」は、気持ちや感性にかかわる【情意・感性】の側面で、学習の中では表に出にくい、内面の側面だとされています。",
                        "外に表れる3つの力を働かせる学びを通して、内側にある情意・感性が育まれていく。審議まとめは、4つの要素をそのような関係として示しています。",
                    ],
                    fig_out=["初発の思考や行動を起こす力・好奇心", "学びの主体的な調整", "他者との対話や協働"],
                    fig_core=("学びを方向付ける人間性", "【情意・感性】表に出にくい内面"),
                    fig_cap="「学びに向かう力、人間性等」の4つの要素（審議まとめの整理をもとに、当研究所が簡略化して作図）",
                    sub_h="教科の学びでも、気持ちや感性が",
                    subjects=[
                        ("芸術（音楽・美術など）", "「感性」は知性と一体となって創造性の根幹をなすものとされ、心が動く体験や、感情や感覚と結びついた深い理解が大切にされています。"),
                        ("国語", "多様な他者の感性や情緒を理解し、豊かに想像したり表現したりする力を育てる方向が示されています。"),
                        ("生活科", "体験の中で生まれた気付きを言語化し、対話によって考えを巡らすことが求められています。"),
                        ("学習評価", "直接観察するのが難しい情意の面について、表に出てきたものを手がかりに見取る、という考え方が示されています。"),
                        ("学級づくり", "総則では、心理的安全性を確保する学級・集団づくりや、学級全体のウェルビーイングの実現が示されました。算数・数学でも、「間違っても良い」「分からないと言える」授業の大切さに触れています。"),
                    ],
                    ours_h="私たちの読み取り",
                    ours="気持ちや感性は、大切だとわかっていても、目に見えにくく、ことばにもしにくいものです。次の学習指導要領のもとでは、表に出にくい内面をどう表し、どう見取り、どう分かち合うかが、授業の大きな問いになると私たちは考えています。【色】で感情を、【形】で知識や経験を表し、描いたものをことばで説明して見せ合う「色と形」は、この問いに教室で応える方法の一つです。",
                    sched="今後は答申（2026年度の冬ごろの予定）を経て学習指導要領が改訂され、小学校では2030年度からの全面実施が予定されています（予定は変わることがあります）。",
                    keys=["mext2026", "mext_sched"]),
                history=dict(
                    en="Until now", h="これまで：ことばの力から、ことばの前にある内面へ",
                    lead="日本の学校は、この20年ほど、考えをことばにし、伝え合い、深める力を大切にしてきました。",
                    items=[
                        ("2008", "#37790A", "「言語活動の充実」",
                         "学習指導要領の改訂で、国語だけでなくすべての教科で、考えをことばで表し、説明し、伝え合う活動を充実させることになりました。思考力・判断力・表現力を育てるためです。", ["mext_gengo"]),
                        ("2017", "#8B0000", "「主体的・対話的で深い学び」",
                         "次の改訂では、自分の考えを持ち、対話を通して深める学びが掲げられました。幼稚園教育要領でも、幼児期の終わりまでに育ってほしい姿として、「言葉による伝え合い」とともに「豊かな感性と表現」が示されました。", ["mext", "mext_youji"]),
                        ("2026", "#EB5F0A", "「情意・感性」",
                         "審議まとめでは、学びを方向づける内面として、表に出にくい情意・感性が位置づけられました。ことばで表し、対話で深める学びの、さらに土台にあるものへ目が向けられています。", ["mext2026"]),
                    ],
                    note="子どもが心に描くイメージも、心理学や学校教育の中で長く研究されてきました。私たちも、その歴史を論文で整理しています（[[私たちの研究|@ours]]）。ことばになる前のイメージは、内面とことばとをつなぐ手がかりです。",
                    note_keys=["uchikoshi2024", "miyamoto2024"]),
                world=dict(
                    en="Around the world", h="世界でも：気持ちを学び、見えるかたちにする",
                    lead="気持ちや感性を学びの大切な一部とする流れは、世界でも広がっています。",
                    cards=[
                        ("OECD（経済協力開発機構）", "10歳・15歳", "の社会情動的スキルを国際調査",
                         "気持ちを調える力や共感が、学びと暮らしを支える",
                         "OECDの「社会情動的スキル調査」は、10歳と15歳を対象にした、この分野で最大の国際調査です。気持ちを調える力（ストレスへの強さ、感情のコントロール、楽観性）や、協働する力（共感、信頼）などが、学業の成果、生活への満足度、健康的な行動、テストへの不安の少なさと結びついていると報告されています。2023年の調査には、日本から群馬県が参加しました。",
                         ["oecd_sses"]),
                        ("イェール大学（米国）", "5,000校以上", "がRULERを導入",
                         "気持ちを4つの色で見分ける",
                         "気持ちを赤・黄・青・緑の4色の枠で見分ける「ムードメーター」を使い、子どもも大人も、いまの気持ちに気づき、ことばにしていきます。",
                         ["yale_ruler"]),
                        ("ハーバード大学 Project Zero（米国）", "20年以上", "思考を見える化する研究",
                         "考えの核心を、色・シンボル・イメージで",
                         "読んだり聞いたりしたことの核心を、ことばを使わずに色・シンボル・イメージで表し、選んだ理由を伝え合う手法が、各国の学校で使われています。",
                         ["pz_csi"]),
                    ],
                    more="世界の実践をもっと見る"),
                future=dict(
                    en="Looking ahead", h="これから：AIの時代に、気持ちを見える化し、ことばにする力",
                    lead="技術が急速に進む社会で、人が生きていくうえで欠かせない力として、気持ちや創造性があらためて注目されています。",
                    cards=[
                        ("c", "#EB5F0A", "仕事と社会", "1,000社以上", "の雇用主が答えた調査（世界経済フォーラム、2025年）", [
                            "世界経済フォーラムは、55の経済圏の1,000社以上（働く人は合わせて1,400万人以上）に、2030年までに求められる力をたずねました。",
                            "AIやビッグデータなどの技術とともに、創造的に考える力、困難から立ち直る力や柔軟さ、好奇心と学び続ける力が、ますます大切になると見込まれています。共感と傾聴も、仕事の中心となる力に挙げられています。"],
                         ["wef2025"]),
                        ("s", "#8B0000", "心の健康", "67.5%", "仕事に強い不安・悩み・ストレスがある労働者（厚生労働省、令和7年）", [
                            "気持ちに名前をつけると心が落ち着くことが、脳の研究で確かめられています（[[研究4|@r4]]）。",
                            "ぴったりのことばがすぐに見つからないときでも、色と形なら、まず気持ちを外に出せます。"],
                         ["mhlw2025", "lieberman2007"]),
                        ("t", "#37790A", "AIとともに生きる", None, None, [
                            "生成AIは、文章をすばやく整えてくれます。だからこそ、「自分はいま何を感じ、どう考えているのか」を自分でつかむ力が、人にしかできない学びの中心になっていきます。",
                            "子どもも、働く大人も、高齢の方も。気持ちやイメージを見えるかたちにし、ことばにし、分かち合う積み重ねが、これからの社会を生きる力になると私たちは考えています（[[子ども・大人・高齢の方それぞれの理由|/why-image-everyone.html]]）。"],
                         []),
                    ]),
                close="気持ちやイメージは、目に見えないからこそ、見えるかたちにする手立てが必要です。「色と形」は、ことばにしにくい内面を色と形で外に出し、ことばにし、分かち合うための方法です。",
            ),
            # ---- トップページの「いま、気持ちとイメージが大切にされています」
            home=dict(
                en="Why now", h="いま、気持ちとイメージが大切にされています",
                lead="2026年10月に公表された次期学習指導要領の「審議まとめ」は、表に出にくい内面「情意・感性」を、学びを方向づけるものとして位置づけました。日本の教育の流れ、世界の動き、これからの社会から、その意味をご紹介します。",
                cards=[
                    ("#EB5F0A", "文部科学省・中央教育審議会", "2026", "次期学習指導要領の審議まとめ",
                     "表に出にくい気持ちや感性を、学びの中心に",
                     "「学びに向かう力、人間性等」を4つに整理し、その一つ「学びを方向付ける人間性」を情意・感性の側面としました。心理的安全性やウェルビーイングも重視されています。", ["mext2026"]),
                    ("#37790A", "これまでの日本の教育", "2008→2017", "言語活動の充実から、対話的で深い学びへ",
                     "ことばの力から、ことばの前にある内面へ",
                     "考えをことばで表す「言語活動の充実」、対話で深める「主体的・対話的で深い学び」。その土台にある気持ちや感性に、いま光が当たっています。", ["mext_gengo", "mext"]),
                    ("#8B0000", "世界の動き", "5,000校以上", "気持ちを色で見分けるイェール大学のRULER",
                     "気持ちを学び、見えるかたちにする学校",
                     "OECDは10歳と15歳の社会情動的スキルを国際調査（群馬県も参加）。ハーバード大学は考えを色や形で表す手法を広めています。", ["yale_ruler", "oecd_sses"]),
                    ("#660AAA", "これからの社会", "1,000社以上", "世界の雇用主が答えた調査（世界経済フォーラム、2025年）",
                     "AIの時代こそ、人の気持ちと創造性",
                     "技術の力とともに、創造的に考える力、立ち直る力、共感がますます大切に。気持ちを見えるかたちにし、ことばにする力は、子どもにも大人にも欠かせません。", ["wef2025"]),
                ],
                btn="くわしく読む", btn2="どうして、いまイメージなのか？",
            ),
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
                "Drawing helps memory and understanding ([[Research 1|@r1]] and [[3|@r3]]), and showing feelings in color lays the groundwork for naming them ([[Research 4|@r4]]).",
                "Japan’s October 2026 summary toward the next curriculum also puts feelings and sensibility, the inner side of learning that rarely shows, at the heart of school ([[more|/en/why-image-feelings.html]])."],
             ["mext", "mext2026"]),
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
        ours=dict(
            en="Our research", h="Research by the developers of Color & Shape (Ibaraki University)",
            lead="Color & Shape was developed and tested in classrooms by Masaki Uchikoshi and Hiroki Miyamoto at Ibaraki University, with research grants from the Japan Society for the Promotion of Science (JSPS KAKENHI). Their papers are open access in the Ibaraki University repository and free for anyone to read (in Japanese).",
            papers=[
                ("uchikoshi2024", "2024", "Bulletin of the College of Education, Ibaraki University (Educational Sciences), No. 73",
                 "The Nexus of Learning and Image Research History: Focusing on the Consequences of the Imagery Debate", "Masaki Uchikoshi & Hiroki Miyamoto",
                 "Traces the history of research on learning and images in school education, focusing on what came out of psychology’s long-running “imagery debate.”",
                 "Read the paper (Ibaraki Univ. repository, Japanese)"),
                ("miyamoto2024", "2024", "Bulletin of the College of Education, Ibaraki University (Educational Sciences), No. 73",
                 "Prehistory of the Use of Image in Psychology: Images are Perceptions, Concepts or Experiences?", "Hiroki Miyamoto & Masaki Uchikoshi",
                 "Is an image a perception, a concept or an experience? This paper traces how psychology came to use the idea of the image.",
                 "Read the paper (Ibaraki Univ. repository, Japanese)"),
                ("kaken18477", "2021–2023", "JSPS KAKENHI, Challenging Research (Exploratory)",
                 "Visualization of Thinking Process through “Iro to Katachi (Colors and Shapes)”, which Combines Language and Image", "Principal investigator Masaki Uchikoshi, with Hiroki Miyamoto",
                 "A project to make children’s thinking visible, analyzing how their ideas appear and deepen in Color & Shape lessons. The final report is available.",
                 "Project summary and report (KAKEN, Japanese)"),
            ],
            others_h="More papers (in Japanese; titles translated)",
            others=[
                "Uchikoshi, M., & Miyamoto, H. (2022). The role of images in children’s thinking processes. Bulletin of the College of Education, Ibaraki University (Educational Sciences), 71.",
                "Uchikoshi, M., & Miyamoto, H. (2023). Using the concept of image in lessons: Grasping how images and words differ and overlap. Bulletin of the College of Education, Ibaraki University (Educational Sciences), 72.",
                "Uchikoshi, M., Miyamoto, H., et al. (2024). Removing language-related barriers to learning for children in special support classes: Linking thought and words through images, based on Vygotsky’s theory. Research Bulletin of the Center for Teacher Education, Ibaraki University.",
            ],
            others_note="These are also open access. Search for the Japanese title in the Ibaraki University repository to read them.",
            links=[("Ibaraki University repository (Japanese)", "https://rose-ibadai.repo.nii.ac.jp/"),
                   ("Masaki Uchikoshi on KAKEN (Japanese)", "https://nrid.nii.ac.jp/ja/nrid/1000010764970"),
                   ("Hiroki Miyamoto on researchmap", "https://researchmap.jp/airu")],
        ),
        feel=dict(
            toc=[("mext", "Japan’s next curriculum"), ("history", "How Japan got here"), ("world", "Around the world"), ("future", "Looking ahead")],
            mext=dict(
                en="MEXT · October 2026", h="Japan’s next curriculum puts feelings and sensibility at the center",
                lead="On October 5, 2026, Japan’s Central Council for Education published its summary of deliberations toward the next national curriculum (the Courses of Study), which sets out what every school in Japan teaches and the qualities it aims to nurture.",
                paras=[
                    "The summary reorganizes one pillar of the curriculum, the “motivation to learn and humanity” that drives learning, into four elements. Three of them, curiosity and the drive to start thinking and acting, self-directed regulation of learning, and dialogue and collaboration with others, tend to show up in what learners do. The fourth, the “humanity that gives learning its direction,” covers feelings and sensibility: an inner side that, in the summary’s words, tends to be hard to see in the learning process.",
                    "Through learning that puts the three outward elements to work, the inner side of feelings and sensibility is nurtured. That is how the summary relates the four elements.",
                ],
                fig_out=["Curiosity and the drive to start thinking and acting", "Self-directed regulation of learning", "Dialogue and collaboration with others"],
                fig_core=("The humanity that gives learning its direction", "Feelings and sensibility: the inner side that rarely shows"),
                fig_cap="Four elements of the motivation to learn (simplified by the institute from the summary)",
                sub_h="Feelings and sensibility across subjects",
                subjects=[
                    ("The arts (music, art and more)", "Sensibility is described as working together with intellect at the root of creativity, and the summary values experiences that move the heart and understanding tied to feelings and the senses."),
                    ("Japanese language", "Students should come to understand the sensibilities and emotions of diverse others, and imagine and express richly."),
                    ("Life environment studies", "Children put what they notice through hands-on experience into words and think it through in dialogue."),
                    ("Assessment", "Feelings and attitudes are hard to observe directly, so teachers look for the ways they come to the surface."),
                    ("Classrooms", "The general provisions call for classrooms built on psychological safety and for the well-being of the whole class. Mathematics, too, stresses lessons where students can make mistakes and say “I don’t understand.”"),
                ],
                ours_h="Our reading",
                ours="Feelings and sensibility matter, yet they are hard to see and hard to put into words. Under the next curriculum, we believe a central question for every lesson will be how to express this inner side, how to notice it, and how to share it. Color & Shape, which shows feelings in color and knowledge and experience in shape, then explains and shares the drawing in words, is one way to answer that question in the classroom.",
                sched="A formal report is expected this winter (2026–27), followed by the revised curriculum; elementary schools are scheduled to implement it in full from April 2030 (the schedule may change).",
                keys=["mext2026", "mext_sched"]),
            history=dict(
                en="How Japan got here", h="From the power of words to what lies beneath them",
                lead="For about twenty years, Japanese schools have worked on helping students put ideas into words, share them and deepen them.",
                items=[
                    ("2008", "#37790A", "Language activities in every subject",
                     "The curriculum revision asked every subject, not only Japanese, to give students more chances to express, explain and discuss their ideas in words, to build thinking, judgment and expression.", ["mext_gengo"]),
                    ("2017", "#8B0000", "Proactive, interactive and deep learning",
                     "The next revision called for learning in which students form their own views and deepen them through dialogue. Kindergarten guidelines listed “communicating through words” alongside “rich sensibility and expression” among the qualities to see by the end of early childhood.", ["mext", "mext_youji"]),
                    ("2026", "#EB5F0A", "Feelings and sensibility",
                     "The new summary places feelings and sensibility, the inner side that rarely shows, as what gives learning its direction. Attention is turning to what lies beneath expressing ideas in words and deepening them through dialogue.", ["mext2026"]),
                ],
                note="The images children hold in their minds have long been studied in psychology and education, and we have traced that history in our own papers ([[our research|@ours]]). Images that come before words link the inner side to language.",
                note_keys=["uchikoshi2024", "miyamoto2024"]),
            world=dict(
                en="Around the world", h="Around the world: learning about feelings and making them visible",
                lead="Treating feelings and sensibility as part of learning is a worldwide trend.",
                cards=[
                    ("OECD", "Ages 10 & 15", "in an international survey of social and emotional skills",
                     "Managing feelings and empathy support learning and life",
                     "The OECD Survey on Social and Emotional Skills is the largest international effort of its kind among 10- and 15-year-olds. It links skills such as emotional regulation (stress resistance, emotional control, optimism) and collaboration (empathy, trust) with academic success, life satisfaction, healthier behaviors and less test anxiety. Gunma Prefecture in Japan took part in the 2023 round.",
                     ["oecd_sses"]),
                    ("Yale University (USA)", "5,000+", "schools have adopted RULER",
                     "Telling feelings apart by color",
                     "With the Mood Meter, a grid of four colored quadrants (red, yellow, blue and green), children and adults notice how they feel and put it into words.",
                     ["yale_ruler"]),
                    ("Project Zero, Harvard University (USA)", "20+ years", "of research on making thinking visible",
                     "The heart of an idea in color, symbol and image",
                     "Schools in many countries use a routine in which learners capture the core of what they read or heard in a color, a symbol and an image, without words, and explain their choices.",
                     ["pz_csi"]),
                ],
                more="More practices from around the world"),
            future=dict(
                en="Looking ahead", h="Looking ahead: making feelings visible in the age of AI",
                lead="As technology races ahead, feelings and creativity are drawing new attention as capacities people need to live well.",
                cards=[
                    ("c", "#EB5F0A", "Work and society", "1,000+", "employers surveyed by the World Economic Forum (2025)", [
                        "The World Economic Forum asked more than 1,000 employers in 55 economies, together employing over 14 million people, which skills will matter by 2030.",
                        "Alongside AI and big data, they expect creative thinking, resilience and flexibility, and curiosity and lifelong learning to grow in importance. Empathy and active listening are also among the core skills."],
                     ["wef2025"]),
                    ("s", "#8B0000", "Mental health", "67.5%", "of workers in Japan feel strong anxiety, worry or stress about their work (MHLW, 2025)", [
                        "Brain research shows that naming a feeling helps calm it ([[Research 4|@r4]]).",
                        "When the right words are hard to find, color and shape let feelings out first."],
                     ["mhlw2025", "lieberman2007"]),
                    ("t", "#37790A", "Living with AI", None, None, [
                        "Generative AI can polish a paragraph in seconds. That makes it all the more important to grasp for ourselves what we feel and think, a kind of learning only people can do.",
                        "Children, working adults, older adults: we believe that making feelings and images visible, putting them into words and sharing them builds the strength to live in the world ahead ([[why images matter at every age|/en/why-image-everyone.html]])."],
                     []),
                ]),
            close="Feelings and images are invisible, which is exactly why we need ways to make them visible. Color & Shape helps people bring what is inside out in color and shape, put it into words and share it.",
        ),
        home=dict(
            en="Why now", h="Why feelings and images matter now",
            lead="In October 2026, Japan’s Central Council for Education set out the direction for the next national curriculum. It places feelings and sensibility, the inner side of learning that rarely shows, at the heart of what schools nurture. Here is what that means, and why the rest of the world is moving the same way.",
            cards=[
                ("#EB5F0A", "Japan’s Ministry of Education (MEXT)", "2026", "Summary toward the next national curriculum",
                 "Feelings and sensibility at the center",
                 "The summary sorts the motivation to learn into four elements. One, the “humanity that gives learning its direction,” covers feelings and sensibility. Psychological safety and well-being also feature.", ["mext2026"]),
                ("#37790A", "Japanese schools so far", "2008→2017", "From language activities to dialogue-rich learning",
                 "From words to what lies beneath them",
                 "Japan’s curriculum first stressed putting ideas into words, then deepening them through dialogue. Now attention turns to the feelings and sensibility underneath.", ["mext_gengo", "mext"]),
                ("#8B0000", "Around the world", "5,000+", "schools use Yale’s RULER and its color-coded Mood Meter",
                 "Schools that teach and show feelings",
                 "The OECD surveys the social and emotional skills of 10- and 15-year-olds worldwide, and Harvard’s Project Zero helps learners show ideas in color, symbol and image.", ["yale_ruler", "oecd_sses"]),
                ("#660AAA", "Looking ahead", "1,000+", "employers surveyed by the World Economic Forum (2025)",
                 "In the age of AI, human feelings and creativity",
                 "Alongside technology skills, employers expect creative thinking, resilience and empathy to matter more. Making feelings visible and putting them into words is a skill for children and adults alike.", ["wef2025"]),
            ],
            btn="Read more", btn2="Why start with images?",
        ),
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
            feelings=dict(path="/why-image-feelings.html", en="Why now", h1="いま、気持ちとイメージが大切にされる理由", shape="c", var="var(--c1)", hex="#EB5F0A",
                          lead="2026年10月、次期学習指導要領に向けた「審議まとめ」が公表されました。そこには、ことばになりにくい内面――気持ちや感性――を大切にする方向がはっきり示されています。これまでの日本の教育、世界の動き、これからの社会から、その意味を考えます。",
                          card="次期学習指導要領の「審議まとめ」が重視する「情意・感性」、これまでの日本の教育、世界の動き、AI時代の社会から、気持ちを見える化しことばにする意味を考えます。",
                          stat="文部科学省 2026",
                          title="いま、気持ちとイメージが大切にされる理由｜次期学習指導要領の審議まとめと世界の動き",
                          desc="2026年10月の中央教育審議会「次期学習指導要領等に向けた審議まとめ」は、表に出にくい内面の「情意・感性」を、学びを方向づけるものとして位置づけました。言語活動の充実から主体的・対話的で深い学びへと続いた日本の教育の流れ、OECDやイェール大学など世界の動き、AI時代に求められる力から、気持ちやイメージを見える化し、ことばにする意味を出典つきで解説します。"),
            research=dict(path="/why-image-research.html", en="Research", h1="研究が示す、イメージの力", shape="t", var="var(--c3)", hex="#37790A",
                          lead="「描いてから、ことばにする」。この順番には、心理学・脳科学・教育学の裏づけがあります。代表的な研究を、かみくだいてご紹介します。",
                          card="描くと覚えている「描画効果」、ことばとイメージの二重符号化理論、気持ちに名前をつける効果など5つの研究と、「色と形」の開発者による論文を紹介します。",
                          stat="5つの研究",
                          title="研究が示す、イメージの力｜描画効果・二重符号化理論・感情のラベリング",
                          desc="描くと記憶に残る「描画効果」、ことばとイメージの二重符号化理論、描いて学ぶ理科教育、気持ちに名前をつける感情のラベリング、高齢の方と描画の研究を、出典つきでわかりやすく解説します。「色と形」を開発した打越正貴・宮本浩紀（茨城大学）の論文も、茨城大学 学術情報リポジトリへのリンクつきで紹介します。"),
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
            more_en="Read more", more_h="もっと詳しく", more_lead="文部科学省の新しい方向（次期学習指導要領の審議まとめ）、研究、世界の実践、子ども・大人・高齢の方それぞれの理由を、出典つきでご紹介しています。",
            other_h="ほかのページも読む", back="「どうして、いまイメージなのか？」にもどる", read="読む",
        )
    return dict(
        hub=("/en/why-image.html", "Why images"),
        feelings=dict(path=base + "/why-image-feelings.html", en="Why now", h1="Why feelings and images matter now", shape="c", var="var(--c1)", hex="#EB5F0A",
                      lead="In October 2026, Japan’s Central Council for Education set out the direction for the next national curriculum, and it puts feelings and sensibility, the inner side of learning, at the center. Here is what it says, how Japan got here, what is happening around the world, and why it matters for the future.",
                      card="Japan’s next curriculum, twenty years of Japanese education, schools around the world and the future of work: why making feelings visible matters now.",
                      stat="MEXT 2026",
                      title="Why feelings and images matter now: Japan’s next curriculum and the world | Learning Planning Institute",
                      desc="Japan’s October 2026 summary toward the next national curriculum places feelings and sensibility, the inner side of learning, at its heart. How Japanese education got here, what the OECD, Yale and Harvard are doing, and why making feelings visible and putting them into words matters in the age of AI, with sources."),
        research=dict(path=base + "/why-image-research.html", en="Research", h1="What research says about images", shape="t", var="var(--c3)", hex="#37790A",
                      lead="Draw first, then put it into words. That order is backed by psychology, neuroscience and education research. Here are some of the key studies, in plain language.",
                      card="The drawing effect, dual coding theory, naming feelings and more: five studies explained in plain language, plus papers by the developers of Color & Shape.",
                      stat="5 studies",
                      title="What research says about images: the drawing effect, dual coding and affect labeling | Learning Planning Institute",
                      desc="The drawing effect, dual coding theory, drawing to learn in science, affect labeling and drawing in older adults: the research behind starting with images, explained with sources. Includes open-access papers by Masaki Uchikoshi and Hiroki Miyamoto (Ibaraki University), the developers of Color & Shape."),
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
        more_en="Read more", more_h="Go deeper", more_lead="Japan’s next national curriculum, the research, practices from around the world, and why images matter at every age, with sources.",
        other_h="Keep reading", back="Back to “Why images”", read="Read",
    )


KINDS = ("feelings", "research", "world", "everyone")  # 分けたページ（12/5 に「feelings」＝次期学習指導要領・世界・これからを追加）


def _src(keys, lang, label, H):
    if not keys:
        return ""
    links = "　".join(f'<a href="{REFS[k]["url"]}" target="_blank" rel="noopener">{H.esc(REFS[k]["short_" + lang])} ↗</a>' for k in keys)
    return f'<p class="xsrc"><b>{label}</b>{links}</p>'


def _text(s, lang, H):
    """本文の1段落。日本語は改行位置を整え、[[研究1|@r1]]（研究カード）や [[私たちの研究|@ours]] のようなリンクを <a> にする（build.py の rich()）。"""
    return H.rich(re.sub(r"\|@(\w+)\]\]", lambda m: "|" + _meta(lang)["research"]["path"] + "#" + m.group(1) + "]]", s), lang)


def hub_cards(lang, H, exclude=None):
    """入口のページと各ページの下に出す、くわしいページへの案内カード。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    cards = []
    for kind in KINDS:
        if kind == exclude:
            continue
        x = m[kind]
        cards.append(f'<a class="xhub" href="{x["path"]}" style="--k:{x["hex"]}"><span class="xhub-top">{H.shape(x["shape"], x["hex"], "ic")}'
                     f'<span class="en">{x["en"]}</span><b class="xhub-stat">{H.esc(x["stat"])}</b></span>'
                     f'<h3>{j(x["h1"])}</h3><p>{j(x["card"])}</p><span class="more">{m["read"]}</span></a>')
    return f'<div class="xhubgrid n{len(cards)}">{"".join(cards)}</div>'


def hub_section(lang, H):
    """入口のページ（/why-image.html）の「もっと詳しく」。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    return (f'<section class="band sand" id="more" aria-labelledby="more-h"><div class="wrap">'
            f'<div class="sec-head" style="--k:var(--c3)"><span class="en">{m["more_en"]}</span><h2 id="more-h">{j(m["more_h"])}</h2><p>{j(m["more_lead"])}</p></div>'
            f'{hub_cards(lang, H)}</div></section>')


def hub_chips(lang, H):
    """入口のページの上部：くわしいページへのボタン。"""
    m = _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    lis = "".join(f'<li><a href="{m[k]["path"]}">{H.shape(m[k]["shape"], m[k]["hex"], "ic")}{j(m[k]["h1"])}</a></li>' for k in KINDS)
    label = "くわしいページ" if lang == "ja" else "Go deeper"
    return f'<nav class="band tight faq-toc-band" aria-label="{label}"><div class="wrap"><ul class="faq-toc">{lis}</ul></div></nav>'


def home_section(lang, H):
    """トップページの上のほう（ヒーローのすぐ下）に置く「いま、気持ちとイメージが大切にされています」（12/5 ご依頼）。
    くわしい内容と出典は /why-image-feelings.html。"""
    c, m = _content(lang), _meta(lang)
    h = c["home"]
    j = H.jp if lang == "ja" else H.esc
    cards = "".join(
        f'<article class="nowc" style="--k:{col}"><p class="xorg">{j(org)}</p><p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
        f'<h3 class="xh">{j(hh)}</h3><p>{j(p)}</p>{_src(keys, lang, c["src"], H)}</article>'
        for col, org, num, unit, hh, p, keys in h["cards"])
    return (f'<section class="band white now" aria-labelledby="now-h"><div class="wrap">'
            f'<div class="sec-head" style="--k:var(--c1)"><span class="en">{h["en"]}</span><h2 id="now-h">{j(h["h"])}</h2><p>{j(h["lead"])}</p></div>'
            f'<div class="nowgrid">{cards}</div>'
            f'<div class="btn-row center"><a class="btn" href="{m["feelings"]["path"]}">{j(h["btn"])}</a>'
            f'<a class="pill" href="{m["hub"][0]}">{j(h["btn2"])}</a></div>'
            f'</div></section>')


def _sechead(en, h, lead, color, id_, j):
    return (f'<div class="sec-head" style="--k:{color}"><span class="en">{en}</span><h2 id="{id_}-h">{j(h)}</h2>'
            + (f'<p>{j(lead)}</p>' if lead else "") + '</div>')


def _body(kind, lang, H):
    """各ページの本文（カード）と、使った出典のキー。"""
    c = _content(lang)
    m = _meta(lang)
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
        # 開発者（打越・宮本）の論文。茨城大学 学術情報リポジトリ・KAKEN で本文や報告書が読める
        o = c["ours"]
        pcols = ["#660AAA", "#37790A", "#EB5F0A"]
        papers = "".join(
            f'<article class="xp" style="--k:{pcols[i]}"><p class="xtag"><span>{H.esc(yr)}</span><em>{j(jn)}</em></p>'
            f'<h3 class="xh">{j(ttl)}</h3><p class="xby">{j(by)}</p><p>{j(d)}</p>'
            f'<p class="xread"><a class="pill" href="{REFS[use([k])[0]]["url"]}" target="_blank" rel="noopener">{j(btn)} ↗</a></p></article>'
            for i, (k, yr, jn, ttl, by, d, btn) in enumerate(o["papers"]))
        others = "".join(f"<li>{j(x)}</li>" for x in o["others"])
        links = "".join(f'<a class="pill" href="{u}" target="_blank" rel="noopener">{j(lbl)} ↗</a>' for lbl, u in o["links"])
        ours = (f'<div class="xsec" id="ours">{_sechead(o["en"], o["h"], o["lead"], "var(--c4)", "ours", j)}'
                f'<div class="xpgrid">{papers}</div>'
                f'<div class="xothers"><h3 class="xh">{j(o["others_h"])}</h3><ul>{others}</ul><p>{j(o["others_note"])}</p>'
                f'<div class="btn-row">{links}</div></div></div>')
        return f'<div class="xrgrid">{cards}</div>{myth}{ours}', used
    if kind == "world":
        wcols = ["#8B0000", "#37790A", "#EB5F0A", "#660AAA"]
        world = "".join(
            f'<article class="xw" style="--k:{wcols[i]}"><p class="xorg">{j(org)}</p><p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
            f'<h2 class="xh">{j(h)}</h2><p>{t(p)}</p>{_src(use(keys), lang, c["src"], H)}</article>'
            for i, (org, num, unit, h, p, keys) in enumerate(c["world"]))
        return f'<div class="xwgrid">{world}</div>', used
    if kind == "feelings":
        f = c["feel"]
        # 1) 文部科学省：審議まとめ
        a = f["mext"]
        fig = (f'<figure class="xfig" style="--k:#EB5F0A"><div class="xfig-out">{"".join(f"<span>{j(x)}</span>" for x in a["fig_out"])}</div>'
               f'<span class="xfig-arrow" aria-hidden="true">↓</span>'
               f'<div class="xfig-in"><b>{j(a["fig_core"][0])}</b><small>{j(a["fig_core"][1])}</small></div>'
               f'<figcaption>{j(a["fig_cap"])}</figcaption></figure>')
        subj = "".join(f'<li><b>{j(sname)}</b>{j(stext)}</li>' for sname, stext in a["subjects"])
        s1 = (f'<div class="xsec" id="mext" aria-labelledby="mext-h">{_sechead(a["en"], a["h"], a["lead"], "var(--c1)", "mext", j)}'
              f'<div class="xprose">{"".join(f"<p>{t(p)}</p>" for p in a["paras"])}</div>{fig}'
              f'<h3 class="xh xsub">{j(a["sub_h"])}</h3><ul class="xlist" style="--k:#EB5F0A">{subj}</ul>'
              f'<aside class="xmyth"><h3 class="xh">{j(a["ours_h"])}</h3><p>{t(a["ours"])}</p></aside>'
              f'<p class="xnote">{j(a["sched"])}</p>{_src(use(a["keys"]), lang, c["src"], H)}</div>')
        # 2) これまで
        b = f["history"]
        items = "".join(
            f'<li style="--k:{col}"><span class="yr">{yr}</span><div><h3 class="xh">{j(hh)}</h3><p>{t(p)}</p>{_src(use(keys), lang, c["src"], H)}</div></li>'
            for yr, col, hh, p, keys in b["items"])
        s2 = (f'<div class="xsec" id="history" aria-labelledby="history-h">{_sechead(b["en"], b["h"], b["lead"], "var(--c3)", "history", j)}'
              f'<ol class="xtl">{items}</ol><div class="xprose"><p>{t(b["note"])}</p></div>{_src(use(b["note_keys"]), lang, c["src"], H)}</div>')
        # 3) 世界
        w = f["world"]
        wcols = ["#8B0000", "#37790A", "#660AAA"]
        wcards = "".join(
            f'<article class="xw" style="--k:{wcols[i]}"><p class="xorg">{j(org)}</p><p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
            f'<h3 class="xh">{j(hh)}</h3><p>{t(p)}</p>{_src(use(keys), lang, c["src"], H)}</article>'
            for i, (org, num, unit, hh, p, keys) in enumerate(w["cards"]))
        s3 = (f'<div class="xsec" id="world" aria-labelledby="world-h">{_sechead(w["en"], w["h"], w["lead"], "var(--c2)", "world", j)}'
              f'<div class="xwgrid">{wcards}</div><p class="xback"><a class="more" href="{m["world"]["path"]}">{j(w["more"])}</a></p></div>')
        # 4) これから
        fu = f["future"]
        fcards = "".join(
            f'<article class="xa" style="--k:{col}"><h3 class="xh">{H.shape(k, col, "ic")}{j(who)}</h3>'
            + (f'<p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>' if num else "")
            + f'<ul>{"".join(f"<li>{t(x)}</li>" for x in bullets)}</ul>{_src(use(keys), lang, c["src"], H)}</article>'
            for k, col, who, num, unit, bullets, keys in fu["cards"])
        s4 = (f'<div class="xsec" id="future" aria-labelledby="future-h">{_sechead(fu["en"], fu["h"], fu["lead"], "var(--c4)", "future", j)}'
              f'<div class="xagrid">{fcards}</div></div>')
        return s1 + s2 + s3 + s4, used
    every = "".join(
        f'<article class="xa" style="--k:{col}"><h2 class="xh">{H.shape(k, col, "ic")}{j(who)}</h2>'
        f'<p class="xstat"><b>{H.esc(num)}</b><span>{j(unit)}</span></p>'
        f'<ul>{"".join(f"<li>{t(b)}</li>" for b in bullets)}</ul>{_src(use(keys), lang, c["src"], H)}</article>'
        for k, col, who, num, unit, bullets, keys in c["everyone"])
    return f'<div class="xagrid">{every}</div>', used


def pages(lang, H, C):
    """分けた4ページ（いま気持ちとイメージ・研究・世界の実践・子ども／大人／高齢の方）。content.py の pages() から呼ばれる。"""
    c, m = _content(lang), _meta(lang)
    j = H.jp if lang == "ja" else H.esc
    home = ("ホーム", "/") if lang == "ja" else ("Home", "/en/")
    other = "en" if lang == "ja" else "ja"
    out = []
    for kind in KINDS:
        x = m[kind]
        cr = [home, (m["hub"][1], m["hub"][0]), (x["h1"], x["path"])]
        main, used = _body(kind, lang, H)
        btns = "".join(f'<a class="btn" href="{h}">{H.esc(lbl)}</a>' for h, lbl in c["close_btns"])
        refs = "".join(f'<li>{H.esc(REFS[k]["cite"])} <a href="{REFS[k]["url"]}" target="_blank" rel="noopener">{H.esc(REFS[k]["url"])}</a></li>' for k in used)
        close = c["feel"]["close"] if kind == "feelings" else c["close"]
        body = H.phero(lang, x["en"], j(x["h1"]), j(x["lead"]), x["shape"], x["var"], x["hex"], cr)
        if kind == "feelings":  # ページ内の目次（スマホで長くなるため）
            lis = "".join(f'<li><a href="#{a}">{j(lbl)}</a></li>' for a, lbl in c["feel"]["toc"])
            body += f'<nav class="band tight faq-toc-band" aria-label="{"このページの内容" if lang == "ja" else "On this page"}"><div class="wrap"><ul class="faq-toc">{lis}</ul></div></nav>'
        body += f'''<section class="band white"><div class="wrap">{main}
<p class="xclose">{j(close)}</p>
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


def hub_parts(lang):
    """入口ページの JSON-LD（hasPart）に入れる、くわしいページの URL。"""
    m = _meta(lang)
    return [m[k]["path"] for k in KINDS]
