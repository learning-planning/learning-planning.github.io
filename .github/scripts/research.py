"""研究業績（/research.html）と、論文のつながりマップ（/research-map.html）。英語版は /en/ に同じ構成。

2026年12月25日、ご依頼により追加。法人の理事・監事が書いた論文と著書を紹介する。content.py の pages() から読み込まれる。

■ 論文の載せ方
- PAPERS に1件ずつ書く（新しい論文は先頭でも末尾でもよい。表示は日付で並べ替える）。
- kind：大学の紀要＝"kiyo"、学会誌＝"journal"。
  - 紀要：大学のリポジトリで公開されている版（PDF）へ直接リンクする（ダウンロードできる。2026年12月25日、ご依頼）。
  - 学会誌：著作権は学会にあるため、PDF はサイトに置かない。全文を無料で読めるページ（J-STAGE など）か、
    書誌・所蔵がわかるページ（CiNii Research）へリンクする。
  - 「〇〇学会紀要」は名前に「紀要」とあっても学会誌（例：アメリカ教育学会紀要）。
- 受け取った原稿は完成版でないことがあるので、書誌（号・ページ・日付）と題は、リポジトリ・J-STAGE・NDLサーチで確かめた公開版に合わせる。
- title_en：雑誌やリポジトリに英語の題があればそれ（en_official=True）。なければ研究所で訳した題。
- 並べ方は「年代順」「分野別」「種類別」の3通り（assets/research.js がボタンで切り替える。JS がないときは年代順）。
  分野は FIELDS。分野の印は意味を表す線のアイコン（build.py の ICONS）。メニューの形の印（●■▲◗）は使わない。

■ つながりマップ
- 論文の本文で VOCAB のキーワードが出てくる回数を数えた結果（content/research-keywords.json）を使う。
  2本以上の論文に出てくるキーワードが、論文と論文をつなぐ。
- 回数は .github/scripts/paper_keywords.py で数える（本文のファイルはリポジトリに入れない）。
  論文を足したら：PAPERS に1件足す → 本文を <id>.txt にする → paper_keywords.py を実行 → 結果の JSON をコミット。
  新しい分野のことばが出てきたら、VOCAB に足してから数え直す（スクリプトが候補を表示する）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# 分野。color はサイトの4色（一覧で使う）、map はマップ（暗い背景）用の明るい色。icon は build.py の ICONS
FIELDS = {
    "moral": dict(ja="道徳科の授業と教材", en="Moral education lessons & materials", color="#37790A", map="#8FDB63", icon="board"),
    "us": dict(ja="アメリカの道徳教育・人格教育", en="Character education in the U.S.", color="#660AAA", map="#B98AFF", icon="globe"),
    "bully": dict(ja="いじめと子どもの権利", en="Bullying & children’s rights", color="#8B0000", map="#FF7A7A", icon="shield"),
    "read": dict(ja="読むこと・ことばと認知", en="Reading, language & cognition", color="#EB5F0A", map="#FFA24D", icon="book"),
    # 12/27 researchmap の論文を足したときに加えた分野
    "learn": dict(ja="イメージ・思考と学び", en="Images, thinking & learning", color="#0E7C86", map="#5FE0D2", icon="bulb"),
    "teach": dict(ja="授業づくりと教師の学び", en="Lesson design & teacher learning", color="#1D5FA8", map="#7DB8FF", icon="school"),
    "history": dict(ja="教育の歴史と思想", en="History & philosophy of education", color="#7A5230", map="#E3B98A", icon="clock"),
}

KINDS = {
    "kiyo": dict(ja="大学の紀要", en="University bulletin", group_ja="大学の紀要（PDFをダウンロードできます）",
                 group_en="University bulletins (free PDF download)"),
    "journal": dict(ja="学会誌", en="Academic journal", group_ja="学会誌（論文を読めるページ・論文の情報へご案内します）",
                    group_en="Academic journals (links to the article or its record)"),
    "other": dict(ja="論集・報告書", en="Collection or report", group_ja="そのほかの論集・報告書（論文の情報へご案内します）",
                  group_en="Other collections & reports (links to the record)"),
}

# 著者。member は content.py の MEMBERS の id（役員ならリンクが付く）
MIYAMOTO = ("宮本浩紀", "Hiroki Miyamoto", "miyamoto")

WASEDA = dict(journal_ja="早稲田大学大学院教育学研究科紀要 別冊", soc_ja="早稲田大学大学院教育学研究科",
              journal_en="Bulletin of the Graduate School of Education, Waseda University (Separate Volume)", soc_en="")
RINRI = dict(journal_ja="倫理道徳教育研究", soc_ja="日本倫理道徳教育学会",
             journal_en="Rinri Dōtoku Kyōiku Kenkyū", soc_en="Japanese society for ethics and moral education")

PAPERS = [
    dict(id="teaching-materials-2026", date="2026-03", kind="journal", field="moral", also=[],
         authors=[MIYAMOTO], note_ja="研究ノート・査読あり", note_en="Research note, peer-reviewed",
         title_ja="「資料論」と「授業論」の連関に基づく「教材論」確立とその展望", sub_ja="道徳読み物資料が具備すべき要件の解明に着目して",
         title_en="Toward a Theory of Teaching Materials That Links the Study of Materials and the Study of Lessons",
         sub_en="What Story-Based Materials for Moral Education Should Offer", en_official=False,
         **RINRI, vol_ja="第9号", vol_en="No. 9", pages="15–28",
         short_ja="道徳の「教材論」", short_en="A theory of moral materials",
         summary_ja=("1960年代から今日までの、道徳の読み物資料が備えるべき要件の移り変わりをたどり、資料の中身を検討する「資料論」と、"
                     "授業のあり方を考える「授業論」を結ぶ「教材論」の確立を展望した研究ノート。「考え、議論する道徳」に合う資料の要件として、"
                     "登場人物の言動や場面に無理がないこと、道徳的価値があらわに出ていないこと、複数の価値が見いだせることの3点を示した。"),
         summary_en=("Traces how the requirements for story-based moral education materials have changed since the 1960s, and sketches a "
                     "theory of teaching materials that links the study of the materials with the study of lessons. Proposes three requirements "
                     "suited to “think and discuss” moral education: believable characters and settings, values that are not spelled out, "
                     "and room for more than one value."),
         links=[("cinii", "https://cir.nii.ac.jp/crid/1520307966451195904")]),
    dict(id="reading-model-2021", date="2021-03", kind="journal", field="moral", also=["read"],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="認知言語学にもとづく読み物教材読解モデルの構築", sub_ja="道徳科における仮説的推論の活用可能性に着目して",
         title_en="Building a Model of How Children Read Moral Education Stories, Based on Cognitive Linguistics",
         sub_en="The Potential of Abductive Reasoning in Moral Education Lessons", en_official=False,
         **RINRI, vol_ja="第4号", vol_en="No. 4", pages="1–14",
         short_ja="読み物教材の読解モデル", short_en="How children read moral stories",
         summary_ja=("道徳の読み物教材が「わかる」とはどういうことかを、言語学・論理学・認知言語学の知見から考えた論文。"
                     "ことばの意味は読み手の知識と経験によってとらえられること、パースの仮説的推論（アブダクション）によって"
                     "自分の知らない経験にも近づけることを示し、教材「手品師」を例に、子ども一人ひとりの経験を生かす授業を提案した。"),
         summary_en=("Asks what it means to “understand” a story used in moral education, drawing on linguistics, logic and cognitive "
                     "linguistics. Shows that readers grasp meaning through their own knowledge and experience, that Peirce’s abductive "
                     "reasoning lets them reach experiences they have never had, and uses the story “The Magician” to propose lessons "
                     "built on each child’s experience."),
         links=[("cinii", "https://cir.nii.ac.jp/crid/1520573331252311168")]),
    dict(id="anti-bullying-maryland-2018", date="2018-03-31", kind="journal", field="bully", also=["us"],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="反いじめ法施策に基づく子どもの権利保護の枠組み", sub_ja="メリーランド州における学校を基盤としたいじめ対応を中心として",
         title_en="Anti-Bullying Laws and Policies Protecting Child’s Right", sub_en="School-Based Bullying Prevention Strategies in Maryland State",
         en_official=True,
         journal_ja="アメリカ教育研究", soc_ja="アメリカ教育学会", journal_en="American Educational Studies", soc_en="",
         doi="10.51050/jaaes.28.0_110", vol_ja="第28号", vol_en="No. 28", pages="110–126",
         short_ja="反いじめ法と子どもの権利", short_en="Anti-bullying laws & rights",
         summary_ja=("いじめを子どもの基本的人権の問題としてとらえるアメリカの「反いじめ法施策」の成り立ちを整理し、高く評価されている"
                     "メリーランド州について、いじめの報告の手順と、教職員・学校管理者の役割を分析した論文。責任の所在と手続きを"
                     "はっきりさせる仕組みから、日本の「いじめ防止対策推進法」への示唆を引き出した。"),
         summary_en=("Traces how U.S. anti-bullying laws and policies grew out of the protection of children’s basic rights, then analyzes "
                     "Maryland’s highly rated system: how bullying is reported and what teachers and school administrators must do. "
                     "Draws lessons for Japan’s 2013 Act for the Promotion of Measures to Prevent Bullying."),
         links=[("jstage", "https://www.jstage.jst.go.jp/article/jaaes/28/0/28_110/_article/-char/{jl}")]),
    dict(id="character-education-inquiry-2013", date="2013", kind="journal", field="us", also=[],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="20世紀初頭のアメリカにおける道徳教育の特質と課題", sub_ja="Character Education Inquiryの影響に着目して",
         title_en="Features and Issues of Character Education in Early 20th-century America",
         sub_en="Focusing on the Impact of the Character Education Inquiry", en_official=True,
         journal_ja="道徳と教育", soc_ja="日本道徳教育学会", journal_en="Moral and Education", soc_en="Japanese Society for Moral Education",
         vol_ja="第57巻 第331号", vol_en="Vol. 57, No. 331", pages="105–114",
         short_ja="Character Education Inquiry", short_en="The Character Education Inquiry",
         summary_ja=("20世紀初頭のアメリカの道徳教育（character education）の特質と課題を、ハートショーンとメイによる大規模な"
                     "人格性の測定「Character Education Inquiry」の影響から考えた論文。子どもの行動はその場の状況に大きく左右されるという"
                     "調査結果が、価値を直接教える指導の限界を示し、当時の道徳教育が下火になる一因となったことを論じた。"),
         summary_en=("Explores early-20th-century American character education through the impact of Hartshorne and May’s large-scale "
                     "Character Education Inquiry. Its finding that children’s behavior depends heavily on the situation exposed the limits "
                     "of teaching values directly, and helps explain why the movement faded."),
         links=[("cinii", "https://cir.nii.ac.jp/crid/1520853834655831936")]),
    dict(id="service-learning-2013", date="2013-03-30", kind="kiyo", field="us", also=[],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="アメリカにおける道徳教育の新たな展開", sub_ja="人格教育の一手法としてのサービス・ラーニングに注目して",
         title_en="The New Moral Education in the United States", sub_en="Focusing on Service Learning as a Way of Character Education",
         en_official=True, **WASEDA, vol_ja="第20号-2", vol_en="No. 20-2", pages="59–68",
         short_ja="人格教育とサービス・ラーニング", short_en="Service-learning in character education",
         summary_ja=("人格教育の方法の一つとして行われるサービス・ラーニング（地域での活動と教科の学びを結びつける学習）に注目し、"
                     "両者の特質と関係を明らかにした論文。価値を教えるだけでなく、子どもが地域の課題を見つけ、解決を考えて実行し、"
                     "振り返る過程に、価値と実践を結びつける意義があることを示した。"),
         summary_en=("Looks at service-learning, which links community service with classroom subjects, as a method within character "
                     "education. Shows that when children find a local problem, plan and carry out a response and then reflect, values "
                     "and practice come together."),
         links=[("pdf", "https://waseda.repo.nii.ac.jp/record/10471/files/KyoikugakuKenkyukaKiyoBetsu_20_2_Miyamoto.pdf"),
                ("repo", "https://hdl.handle.net/2065/39547")]),
    dict(id="cyberbullying-2012", date="2012-10", kind="journal", field="bully", also=["us"],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="アメリカにおける「ネットいじめ」（cyber-bullying）の現状と対策", sub_ja="各州による「いじめ法施策」策定の特質と課題に焦点を当てて",
         title_en="Situation and Problems of Cyber-Bullying in the United States",
         sub_en="Focusing on the Characteristics and Problems of Bullying Laws and Policies", en_official=True,
         journal_ja="アメリカ教育学会紀要", soc_ja="アメリカ教育学会", journal_en="Japanese Journal of American Educational Studies", soc_en="",
         doi="10.51050/jjaes.23.0_27",
         vol_ja="第23号", vol_en="No. 23", pages="27–39",
         short_ja="アメリカの「ネットいじめ」対策", short_en="Cyberbullying in the U.S.",
         summary_ja=("アメリカで深刻になっている「ネットいじめ」の現状を、従来のいじめと比べながら整理し、各州が定める「いじめ法施策」を"
                     "連邦教育省の報告書（2011年）をもとに比べた論文。州によって中身に大きな差があることを示し、政府・州と学校が担う役割と、"
                     "日本の対策への示唆をまとめた。"),
         summary_en=("Reviews cyberbullying in the United States, comparing it with face-to-face bullying, and compares state anti-bullying "
                     "laws and policies using the U.S. Department of Education’s 2011 analysis. Shows large differences between states and "
                     "outlines the roles of governments and schools, with lessons for Japan."),
         links=[("jstage", "https://www.jstage.jst.go.jp/article/jjaes/23/0/23_27/_article/-char/{jl}")]),
    dict(id="character-education-methods-2012", date="2012-09-30", kind="kiyo", field="us", also=[],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="character educationで用いられる教育方法に関する考察", sub_ja="アメリカにおける取り組みの比較・検討から見出される方法上の特質について",
         title_en="A Study of Methods of Education Used in Character Education",
         sub_en="The Procedural Characteristics by Comparison and Consideration of Activities in United States", en_official=True,
         **WASEDA, vol_ja="第20号-1", vol_en="No. 20-1", pages="47–56",
         short_ja="人格教育の教育方法", short_en="Methods of character education",
         summary_ja=("1990年代からアメリカで広がった人格教育（character education）を、教育方法の面から整理した論文。"
                     "Character Education Partnership・Positive Action・Character Counts の3つの団体の原理を比べ、価値の提示、"
                     "学級・学校の環境づくり、サービス・ラーニング、学校・家庭・地域の連携という4つの方法を見いだした。"),
         summary_en=("Examines U.S. character education since the 1990s through its teaching methods. Comparing the principles of three "
                     "national organizations, it identifies four approaches: presenting core values, improving class and school climate, "
                     "service-learning, and partnership among schools, families and communities."),
         links=[("pdf", "https://waseda.repo.nii.ac.jp/record/10450/files/KyoikugakuKenkyukaKiyoBetsu_20_1_Miyamoto.pdf"),
                ("repo", "https://hdl.handle.net/2065/37465")]),
    dict(id="whole-language-2011", date="2011-09-30", kind="kiyo", field="read", also=[],
         authors=[MIYAMOTO], note_ja="査読あり", note_en="Peer-reviewed",
         title_ja="ホール・ランゲージの基盤を構成する心理言語学の考察", sub_ja="読みのモデルの比較と読みの教育への示唆",
         title_en="A Study of Psycholinguistics on the Basis of Whole Language",
         sub_en="Comparison of Reading Models and Suggestion about Reading Activity", en_official=True,
         **WASEDA, vol_ja="第19号-1", vol_en="No. 19-1", pages="35–46",
         short_ja="ホール・ランゲージと読みのモデル", short_en="Whole Language & reading models",
         summary_ja=("子どもが自然にことばを身につける道すじに沿った言語教育「ホール・ランゲージ」を支える心理言語学を取り上げ、"
                     "ボトムアップ・トップダウン・相互作用の3つの読みのモデルを比べた論文。読むことは、読み手が自分の知識や経験を使い、"
                     "テキストに問いを投げかけながら意味をつくる営みであることを示し、読みの教育への手がかりをまとめた。"),
         summary_en=("Examines the psycholinguistics behind Whole Language, an approach that follows the way children naturally acquire "
                     "language, and compares bottom-up, top-down and interactive models of reading. Shows that readers make meaning by "
                     "bringing their own knowledge and experience and by asking questions of the text, and draws lessons for teaching reading."),
         links=[("pdf", "https://waseda.repo.nii.ac.jp/record/10376/files/KyoikugakuKenkyukaKiyoBetsu_19_1_Miyamoto.pdf"),
                ("repo", "https://hdl.handle.net/2065/33954")]),
]

# 12/27 researchmap をもとに足した論文（research_more.py）
from research_more import PAPERS_MORE  # noqa: E402
PAPERS += PAPERS_MORE

# つながりマップのキーワード。pat は正規表現（本文を NFKC にして空白を取り、英字を小文字にしたものに当てる）。
# min：その回数以上出てきたら「その論文のことば」とする（初期値2）。
VOCAB = [
    dict(id="bullying", ja="いじめ", en="Bullying", pat=["いじめ", "bullying"]),
    dict(id="cyber", ja="ネットいじめ", en="Cyberbullying", pat=["ネットいじめ", "cyber-?bullying"]),
    dict(id="bully_law", ja="いじめ法施策", en="Anti-bullying laws & policies", pat=["法施策", "いじめ法", "bullyinglaws"]),
    dict(id="usdoe", ja="連邦教育省", en="U.S. Department of Education", pat=["連邦教育省", "合衆国教育省", "アメリカ教育省", "departmentofeducation"]),
    dict(id="maryland", ja="メリーランド州", en="Maryland", pat=["メリーランド", "maryland"]),
    dict(id="rights", ja="子どもの権利", en="Children’s rights", pat=["人権", "権利", "公民権"]),
    dict(id="family", ja="家庭・保護者", en="Families & parents", pat=["保護者", "家庭"]),
    dict(id="community", ja="地域社会", en="Community", pat=["地域社会", "コミュニティ", "community"]),
    dict(id="school_climate", ja="学校環境", en="School climate", pat=["学校環境", "学校安全", "安全な学校"]),
    dict(id="char_ed", ja="人格教育", en="Character education", pat=["人格教育", "charactereducation"]),
    dict(id="char_orgs", ja="CEP・Character Counts", en="CEP & Character Counts!", pat=["charactercounts", "charactereducationpartnership", "positiveaction"]),
    dict(id="lickona", ja="リコーナ", en="Thomas Lickona", pat=["リコーナ", "lickona", "likcona"]),
    dict(id="sl", ja="サービス・ラーニング", en="Service-learning", pat=["サービス・ラーニング", "service-?learning"]),
    dict(id="citizenship", ja="公民教育・市民性", en="Citizenship education", pat=["公民教育", "市民性", "citizenship"]),
    dict(id="values_clar", ja="価値の明確化", en="Values clarification", pat=["価値の明確化", "valuesclarification"]),
    dict(id="kohlberg", ja="コールバーグとモラルジレンマ", en="Kohlberg & moral dilemmas", pat=["モラルジレンマ", "コールバーグ", "kohlberg", "moraldilemma"], min=1),
    dict(id="indoctrination", ja="価値の教え込み", en="Indoctrination", pat=["教え込み", "indoctrination", "押しつけ", "押し付け", "インドクトリネーション"]),
    dict(id="moral_value", ja="道徳的価値", en="Moral values", pat=["道徳的価値"]),
    dict(id="evidence", ja="効果の検証", en="Measuring effects", pat=["効果検証", "エビデンス", "効果を検証", "効果測定", "効果の検証"]),
    dict(id="hands_on", ja="体験活動", en="Hands-on experience", pat=["体験"], min=3),
    dict(id="subjects", ja="教科の学び", en="Learning in school subjects", pat=["教科教育", "教科の学習", "教科における学習", "教科内容"]),
    dict(id="mext", ja="文部科学省", en="Japan’s Ministry of Education", pat=["文部科学省", "文部省"]),
    dict(id="cos", ja="学習指導要領", en="Japan’s Course of Study", pat=["学習指導要領"], min=1),
    dict(id="problem_solving", ja="問題解決的な学習", en="Problem-solving learning", pat=["問題解決的な学習", "問題解決学習"], min=1),
    dict(id="moral_subject", ja="道徳科", en="Moral education as a school subject", pat=["道徳科", "特別の教科道徳"]),
    dict(id="reading_mat", ja="読み物教材", en="Story-based materials", pat=["読み物教材", "読み物資料"]),
    dict(id="characters", ja="登場人物", en="Characters in the story", pat=["登場人物", "主人公"]),
    dict(id="magician", ja="教材「手品師」", en="“The Magician”", pat=["手品師"]),
    dict(id="usami", ja="宇佐美寛", en="Hiroshi Usami", pat=["宇佐美"]),
    dict(id="self_inv", ja="自我関与", en="Self-involvement", pat=["自我関与"], min=1),
    dict(id="critical", ja="問い・批判的な検討", en="Questioning & critical review", pat=["批判的", "疑問"]),
    dict(id="reading_models", ja="読みのモデル", en="Models of reading", pat=["読みのモデル", "読解モデル", "読解", "トップダウン", "ボトムアップ"]),
    dict(id="meaning", ja="ことばの意味", en="How words carry meaning", pat=["言葉の意味", "意味の把握", "意味把握", "意味の判別", "意味を把握"]),
    dict(id="knowledge_exp", ja="知識と経験", en="Knowledge & experience", pat=["経験", "背景知識", "知識"], min=4),
    dict(id="inference", ja="推論と予測", en="Inference & prediction", pat=["推論", "推測", "予測"]),
    dict(id="cognition", ja="認知科学・言語学", en="Cognitive science & linguistics", pat=["認知科学", "認知言語学", "心理言語学", "認知心理学", "言語学"]),
    dict(id="history", ja="教育の歴史", en="History of education", pat=["歴史的", "20世紀", "1960年代", "戦後", "教育史"], min=5),
    dict(id="us_ed", ja="アメリカの教育", en="Education in the U.S.", pat=["アメリカ", "合衆国"], min=5),
    dict(id="japan", ja="日本への示唆", en="Lessons for Japan", pat=["我が国", "日本(?:の|に|で|へ)(?!道徳)"], min=3),
    # ---- 12/27 researchmap の論文を足したときに加えたことば（イメージ・思考／授業づくりと教師の学び／歴史と思想／道徳の授業）
    dict(id="image", ja="イメージ", en="Images", pat=["イメージ", "image"], min=3),
    dict(id="thinking", ja="思考の過程と指導", en="Thinking processes", pat=["思考過程", "思考指導", "思考・理解"]),
    dict(id="symbol", ja="記号・シンボル", en="Signs & symbols", pat=["シンボル", "記号"], min=5),
    dict(id="psych", ja="心理学", en="Psychology", pat=["心理学"], min=5),
    dict(id="verbal", ja="言語化", en="Putting things into words", pat=["言語化"], min=3),
    dict(id="selfc", ja="自己・自我", en="The self", pat=["自我", "自己"], min=10),
    dict(id="abstract", ja="抽象概念・抽象語", en="Abstract concepts", pat=["抽象概念", "抽象語", "抽象的な概念"]),
    dict(id="lesson_study", ja="授業研究・校内研修", en="Lesson study & in-school training", pat=["授業研究", "校内研修"], min=3),
    dict(id="mock", ja="模擬授業", en="Practice lessons", pat=["模擬授業"]),
    dict(id="questioning", ja="発問", en="Teachers’ questions", pat=["発問"], min=5),
    dict(id="yusaburi", ja="ゆさぶり", en="Challenging questions (yusaburi)", pat=["ゆさぶり", "揺さぶり"]),
    dict(id="integrated", ja="小中一貫教育", en="Integrated elementary & lower secondary", pat=["小中一貫"]),
    dict(id="early", ja="幼児教育・幼小の接続", en="Early childhood & the move to school", pat=["幼児教育", "幼稚園", "幼小"], min=5),
    dict(id="teacher_ed", ja="教員養成・教職大学院", en="Teacher education", pat=["教員養成", "教育実習", "教職大学院", "養成校"], min=3),
    dict(id="career", ja="キャリア教育・進路指導", en="Career education", pat=["キャリア", "進路指導"]),
    dict(id="tokkatsu", ja="特別活動", en="Special activities", pat=["特別活動"]),
    dict(id="assess", ja="学習の評価", en="Assessing learning", pat=["評価モデル", "指導と評価", "評価方法", "学習評価", "主体の評価", "スタディ・ログ", "学習履歴"]),
    dict(id="regret", ja="後悔", en="Regret", pat=["後悔"], min=3),
    dict(id="tokumoku", ja="徳目主義", en="Virtue-list teaching", pat=["徳目"], min=3),
    dict(id="shinjou", ja="心情理解・心情主義", en="Focus on characters’ feelings", pat=["心情理解", "心情主義", "心情の読み取り"]),
    dict(id="giron", ja="考え、議論する道徳", en="Moral education that thinks and discusses", pat=["考え、議論する", "考え議論する", "議論する道徳", "質的転換"]),
    dict(id="naiyou", ja="内容項目", en="Value items", pat=["内容項目"], min=3),
    dict(id="morality", ja="道徳性", en="Morality", pat=["道徳性"], min=3),
    dict(id="curriculum", ja="教育課程", en="Curriculum", pat=["教育課程", "カリキュラム"], min=5),
    dict(id="philosophy", ja="哲学・思想", en="Philosophy", pat=["哲学", "プラグマティズム"], min=5),
    dict(id="social_studies", ja="社会科", en="Social studies", pat=["社会科"], min=3),
]


def keyword_counts():
    """content/research-keywords.json（paper_keywords.py が書く）。なければ空。"""
    f = ROOT / "content" / "research-keywords.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


# ---------------------------------------------------------------- ページ
PATHS = {"ja": ("/research.html", "/research-map.html"), "en": ("/en/research.html", "/en/research-map.html")}
MARK = ("s", "var(--c4)", "#660AAA")  # メニューの印（紫の四角）。content.py の UI の nav と同じ
MAP_COLORS = ["#FF6B5E", "#FFB547", "#C5E35A", "#3FD0C4", "#5AA2FF", "#B07CFF"]  # キーワードの色（色相環の6色を暗い背景向けに）
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

TXT = {
    "ja": dict(
        h1="研究業績", en="Research",
        lead=["法人の理事・監事が書いた論文と著書を紹介します。",
              "大学の紀要の論文は、PDFをそのままダウンロードできます。学会誌の論文は、本文や論文の情報を読めるページへご案内します。"],
        title="研究業績（論文・著書）｜一般社団法人ラーニング・プランニング研究所",
        desc=("一般社団法人ラーニング・プランニング研究所の理事・監事による論文・著書の一覧。道徳教育、アメリカの人格教育、"
              "いじめと子どもの権利、読むことと認知の研究を、年代順・分野別・種類別に紹介。紀要論文はPDFをダウンロードできます。"),
        papers_h="論文", papers_lead="{n}本の論文を紹介しています。並べ方を選べます。",
        views=[("year", "年代順"), ("field", "分野別"), ("kind", "種類別")], views_label="並べ方",
        unit="本", year_unit="年", by="著者", kw="つながりのことば", map_link="マップで見る",
        orig="", note_kiyo="大学のリポジトリで公開されている版（PDF）です。",
        note_none="本文はオンラインでは公開されていません（題名と掲載誌の情報だけを載せています）。",
        note_cinii_only="本文はオンラインでは公開されていません。CiNii Research で論文の情報と、所蔵している図書館を調べられます。",
        note_cinii="本文は学会誌に掲載されています。CiNii Research で、この号を所蔵している図書館を調べられます。",
        note_jstage="J-STAGE で全文（PDF）を無料で読めます。",
        pdf="PDFをダウンロード", repo="リポジトリのページ", jstage="J-STAGEで読む（全文・無料）", cinii="論文の情報（CiNii Research）",
        more_h="ほかの業績", more_p="ここでは、法人の活動に深く関わる論文を選んで紹介しています。すべての業績は、各役員の researchmap・KAKEN をご覧ください。",
        more_links=[("宮本浩紀（researchmap）", "https://researchmap.jp/airu"), ("打越正貴（KAKEN）", "https://nrid.nii.ac.jp/ja/nrid/1000010764970"),
                    ("今泉友里（researchmap）", "https://researchmap.jp/7000024280")],
        books_h="著書", books_lead="「色と形」シリーズの本です。くわしくは出版情報をご覧ください。", book_more="出版情報で見る",
        mapcard_h="論文のつながりマップ", mapcard_p="論文の点を押すたびに、論文と論文をつなぐキーワードが見つかります。本文に出てくることばから、つながりを自動で判別しています。",
        mapcard_btn="マップを開く", mapcard_en="Research Map", how_h="掲載について",
        how=["大学の紀要の論文は、大学のリポジトリで公開されている版（PDF）へ直接リンクしています。",
             "学会誌の論文は、学会の権利に配慮し、このサイトにはPDFを置かず、J-STAGE（全文を無料で読めるもの）や CiNii Research（論文の情報・所蔵）のページへご案内しています。",
             "英語版の題は、雑誌やリポジトリに英語の題があるものはそのまま、ないものは研究所で訳したものです。"],
        crumbs=[("ホーム", "/"), ("研究業績", "/research.html")],
        # つながりマップ
        m_h1="論文のつながりマップ", m_en="Research Map",
        m_lead=["論文の点を押すたびに、その論文とほかの論文をつなぐキーワードがひとつ見つかります。",
                "好きなことばを入れて論文とつなぐこともでき、そのことばで、まだ読み込んでいない研究を「別の宇宙」に探します。"],
        m_title="論文のつながりマップ｜研究業績｜一般社団法人ラーニング・プランニング研究所",
        m_desc=("理事・監事の論文どうしのつながりを、本文に出てくるキーワードから自動で見つけて描くマップ。論文を押すたびに、"
                "論文と論文をつなぐキーワードが新しく見つかります。"),
        m_crumbs=[("ホーム", "/"), ("研究業績", "/research.html"), ("論文のつながりマップ", "/research-map.html")],
        m_papers_h="論文から探す", m_log_h="見つけたつながり", m_log_empty="まだありません。上のマップで論文の点を押すか、左の論文を選んでください。",
        m_how_h="つながりの見つけ方",
        m_how=["それぞれの論文の本文で、キーワード（{k}語）が何回出てくるかを数えています。2本以上の論文に出てくるキーワードが、論文と論文をつなぎます。",
               "論文を押すと、その論文の中でよく出てきて、まだつながっていない論文と結びつくキーワードから順に見つかります。キーワードを押すと、そのことばが出てくる論文と回数がわかります。",
               "論文を押すと、点のすぐ下と右（スマホでは下）の欄に、論文を読むためのボタンが出ます。大学の紀要の論文は「PDFをダウンロード」、学会誌の論文は「J-STAGEで読む」（全文・無料）か「CiNiiで見る」（論文の情報・所蔵している図書館）です。",
               "「ことばを入れる」に切りかえて好きなことばを入れると、そのことばが各論文に何回出てくるかを数えて（論文の本文から作ったことばの索引を使います）、出てくる論文とつなぎます。",
               "入れたことばでは、CiNii Research（国立情報学研究所の論文検索）でも論文を探し、このマップにまだ入っていない研究を、右どなりの「別の宇宙」に出します。「別の宇宙へ」のボタンで行き来でき、見つかった研究は下の一覧からも開けます。",
               "マップの上の「ことばのグループ」（道徳の授業と教材、人格教育、いじめと子どもの権利など）を選ぶと、そのグループのことばがまとめて大きく出ます。行政の機関や学習指導要領、どの論文にも出てくる広いことば（アメリカの教育、日本への示唆）は、つながりのことばから外しています。",
               "スマホでは、横向きにするとマップが画面いっぱいに大きく表示されます。",
               "キーワードのパネルの「ほかのことばと共通点をさがす」で、ことばを2つ以上えらぶと、全部が出てくる論文と、いっしょに出てくることばがわかります。見つけたつながりや共通点は、マップの左下の「PDF」ボタン（またはパネルのボタン）で、論文の題名・著者・リンクつきの PDF にできます（印刷の画面で「PDFに保存」を選びます）。",
               "論文を追加すると、マップのつながりも新しく計算されます。"],
        m_star_h="まず読みたい「中心文献」", m_star_p="ここに出るのは、特徴的なことばでほかの多くの論文とつながる「多くとつながる文献」（金色の ★、同じ分野からは2本まで）です。キーワードを押すと、そのことばの中心文献（そのことばを中心的に扱う論文のうち、そのことばでつながる論文の「重心」にいちばん近い論文）も ★ で光り、パネルの上に出ます。本文を読めていない論文（題名だけ）は中心文献にしません。「さらに読む文献」で、その論文を中心にした宇宙に移り、関連する先行研究を探せます。",
        m_ext_h="別の宇宙で見つかった研究", m_ext_lead="入れたことばで見つかった、このマップにまだ入っていない論文と図書です（CiNii Research から。J-STAGE の学会誌、大学のリポジトリの紀要、国立国会図書館の雑誌記事索引などをまとめて探せます。Wikipedia・note・個人のブログなどは出しません）。",
        m_rotate="スマホを横向きにすると、マップを大きく見られます。", m_open="開く", m_modes="マップの使い方",
        m_back="研究業績（論文の一覧）へ", m_canvas="論文とキーワードのつながりを描いたマップ。下の「論文から探す」からも操作できます。",
        noscript="このマップを見るには JavaScript を有効にしてください。論文の一覧は「研究業績」のページにあります。",
        ui=dict(hint="論文の点を押すと、つながりのキーワードが見つかります", kw="キーワード", pairs="つながった論文の組",
                auto="自動で見つける", stop="止める", all="ぜんぶ見る", reset="はじめから", next="次のつながりを探す",
                done="この論文から見つかるつながりは、ぜんぶ見つかりました。", complete="すべてのつながりが見つかりました！",
                found="見つけたキーワード", linked="つながっている論文", none="まだありません。", detail="論文の詳細を見る",
                kwlab="キーワード", appears="このことばが出てくる論文", times="回", close="閉じる", papers_unit="本",
                logfmt="「{k}」で {p} がつながりました", sep="・", conj="と", drag="ドラッグで動かせます",
                newpair="新しくつながった組", via="つながりのことば",
                go_pdf="PDFをダウンロード", go_jstage="J-STAGEで読む", go_cinii="CiNiiで見る", no_online="本文はオンラインでは公開されていません。",
                kstar_title="このことばの中心文献", kstar_c="中心的に扱っている", kstar_t="扱っている",
                kstar_why="このことばが本文から読み取れた{a}本の「重心」（いっしょに出てくるほかのことばの平均）にいちばん近く、このことばを{c}論文です（よくいっしょに出てくることば{n}語のうち{m}語を扱っています）",
                kstar_note="このことばでつながる論文の、いちばん典型的な扱い方が見られる論文です。重なりの割合で比べるので、長い論文ほど有利にはなりません。",
                mode_auto="自動で拾う", mode_word="ことばを入れる", hint_word="ことばを入れると、そのことばが出てくる論文とつながります",
                ph="例：いじめ、人格教育、読み物教材", submit="つなぐ", q_label="マップに入れることば", user="あなたのことば",
                word_in="入れたことば", word_tip="「自動で拾う」に切りかえると、この論文からつながりのキーワードが見つかります。",
                word_papers="このことばが出てくる論文", word_hit="出てくる", word_none="読み込んだ論文には出てきませんでした。",
                word_none_toast="「{k}」は、読み込んだ論文には出てきませんでした", word_how="回数は、論文の本文のことばの索引で数えた目安です。",
                logword="あなたのことば「{k}」は {n}本の論文に出てきます（{p}）", lognone="あなたのことば「{k}」は、読み込んだ論文には出てきませんでした",
                more_n="ほか {n}本", etc=" ほか",
                ext_title="別の宇宙：まだ読み込んでいない研究", ext_book="図書", rm_link="researchmap で「{k}」を研究キーワードにしている研究者をさがす", ext_loading="CiNii Research で探しています…", ext_loading_short="別の宇宙を探索中",
                ext_found="別の宇宙で {n}件の研究が見つかりました", ext_none="別の宇宙では見つかりませんでした",
                ext_err="いまは別の宇宙を探せませんでした（通信を確かめてください）", ext_unavail="この画面では別の宇宙を探せません",
                ext_see="別の宇宙で見る", ext_more="CiNii Research で {n}件をすべて見る", ext_list="見つかった研究",
                ext_about="「{k}」で CiNii Research（国立情報学研究所の論文検索）から見つかった、このマップにはまだ入っていない論文です。",
                ext_why="関わり", ext_note="このマップにはまだ読み込んでいない研究です（「{k}」で見つかりました）。中身は読んでいないので、論文とのつながりは引いていません。",
                ext_chip="CiNiiで見る", ext_chip_web="資料を開く", ext_src_web="ウェブ検索", warp_go="別の宇宙へ", warp_back="もとの宇宙へ",
                fs="全画面で見る", fs_exit="全画面を終わる",
                tabs="ことばのグループ", tab_all="すべて", tab_lab="ことばのグループ", tab_words="このグループのことば（出てくる論文の数）",
                tab_how="グループを選ぶと、そのグループのことばがマップに大きく出ます。もう一度押すか「すべて」で、もとにもどります。",
                loglens="「{g}」のことば {n}個を大きく出しました",
                pick="＋ ほかのことばと共通点をさがす", picked="✓ 共通点をさがすことばに入っています（もう一度押すと外す）", picks_lab="えらんだことば",
                picks_go="共通点を見る", cmp_title="ことばの共通点", cmp_and="えらんだことばが全部出てくる論文", cmp_or="一部が出てくる論文",
                cmp_co="いっしょに出てくることば（共通点）", cmp_none="全部が出てくる論文はありません。", cmp_need="ことばを2つ以上えらんでください",
                pdf="つながりをPDFで保存", pdf_cmp="この共通点をPDFで保存", pdf_title_all="見つけたつながり", pdf_title_cmp="ことばの共通点",
                pdf_made="作成日", pdf_list="論文の一覧（題名・著者・リンク）", pdf_none="まだつながりを見つけていません。", pdf_ext="マップの外で見つかった研究",
                pdf_note="回数は論文の本文から数えた目安です。マップの外の研究は、題名などの情報だけで、中身は読んでいません。",
                pdf_print="印刷の画面で「PDFに保存」を選んでください", pdf_wait="PDFを作っています…", pdf_done="PDFを保存しました",
                pdf_fail="PDFを作れませんでした", pdf_unavail="この画面ではPDFを保存できません",
                star_mode_lab="中心文献の種類", star_hub="多くとつながる文献", star_bridge="入口となる文献", star_both="両方",
                star_hub_about="ほかの多くの論文と、特徴的なことばでつながっている論文です。その分野のつながりの中心にある論文の候補です。",
                star_bridge_about="ことばがいくつものテーマ（グループ）にまたがっていて、そこから複数のテーマに入っていける論文です（マップでは水色の ✧）。",
                star_both_about="多くとつながる文献（金色の ★）と入口となる文献（水色の ✧）を、両方表示しています。",
                star_badge_hub="★ 多くとつながる文献：つながりの中心にある論文", star_badge_bridge="✧ 入口となる文献：いくつものテーマへの入口になる論文", star_badge_both="★ 多くとつながる文献・入口となる文献の両方",
                star_r4="広がりの順位：候補{N}本中 {r}位",
                star_r_head="選んだ理由", star_r1="特徴的なことばの重なりでつながる強さ：{N}本中 {r}位（{n}本とつながる）",
                star_r2="ことばのグループへの広がり：{g}つ（{gl}）", star_r3="読み取り：{s}",
                star_note="引用の数や雑誌の格は使っていません。読む順番の手がかりで、最後は読む人が判断します（選び方はマップの下）。",
                rec_title="このグループでまず読みたい論文", rec_why="このグループのことば {n}語（{w}）",
                rec_note="このグループの特徴的なことばが多く・よく出てくるものから、似たものが重ならないように選んでいます。★は中心文献。",
                star_badge="★ 中心文献：まず読みたい論文", star_why="特徴的なことばを、ほかの {n}本の論文と多く共有している、このマップの中心にある論文です。",
                star_btn="この文献を中心に、さらに読む文献を見る", star_btn2="この論文を中心に、関連する文献を見る", star_title="この文献を中心にした宇宙",
                star_about="「{k}」を中心にした宇宙です。この論文の主なことば（{w}）で CiNii Research から探した、関連する先行研究を並べています。",
                yr_label="期間", yr_all="すべての年", yr_range="年代を区切る", yr_pre0="", yr_post0="から", yr_pre1="", yr_post1="まで", yr_unit="年", yr_latest="最新", yr_apply="この期間で見る",
                yr_st_all="すべての年：{n}件（{a}〜{b}年）", yr_st_range="{a}〜{b}年：{n}件（全{N}件のうち）", yr_st_from="{a}年以降：{n}件（全{N}件のうち）",
                yr_unknown="年がわからない資料は、期間を区切ると出ません。", yr_none="この期間の資料はありません。",
                fc_h="条件を重ねてさがす", fc_p="期間・資料の種類・発行元・キーワードを、いくつでも重ねられます。全部にあてはまる資料が、全体マップの中で光ります。",
                fc_view="マップの見せ方", fc_light="全体の中で光らせる", fc_only="あてはまる資料だけ", fc_from="{a}年〜", fc_to="{b}年",
                fc_open="条件をえらぶ", fc_hide="条件をかくす", fc_back="マップを見る（{n}件）",
                fc_kw="キーワード", fc_mx="文部科学省だけ", fc_sel="選んだことば", fc_res="あてはまる資料：{n}件", fc_more="ほか {n}件は、ページの下の「集めた資料の一覧」にあります。",
                fc_center="中心に扱う", fc_touch="触れている", fc_none="全部にあてはまる資料はありません。条件をどれか外してみてください。", fc_rm="外す", fc_sep="：",
                pf_label="資料をしぼる", pf_kind="資料の種類", pf_pub="発行元", pf_all="すべて", pf_on="すべて選ぶ", pf_off="すべて外す",
                pf_st="表示中：{n}件（{N}件のうち）。", pf_st_all="すべての資料：{n}件。", pf_none="この組み合わせの資料はありません。発行元を選んでください。",
                pf_how="発行元のボタン（点の色）は、押すたびに出す・出さないが切りかわります。", pf_reset="しぼらずに見る",
                xf_title="分野で分ける（線の色）", xf_all="両方", xf_same="同じ分野", xf_cross="分野をまたぐ",
                xf_same_h="同じ分野の研究", xf_cross_h="分野をまたぐ研究", xf_orig="もとの論文の分野：{d}。", xf_unclear="分野の手がかりなし",
                xf_how="題名・掲載誌・キーワードのことばから自動で分けた目安です。金色の実線は、もとの分野のことばだけが出てくる研究。桃色の点線は、ほかの分野のことばが出てくる研究と、分野の手がかりがない研究です。",
                star_loading="CiNii Research で関連する文献を探しています…", star_found="関連する文献が {n}件見つかりました", star_back="もとの宇宙へ（この論文にもどる）",
                star_nb="ほかの {n}本とつながる", star_onmap="マップで見る", star_go="さらに読む文献")),
    "en": dict(
        h1="Research", en="Papers & books",
        lead=["Papers and books by the institute’s directors and auditor.",
              "University bulletin papers can be downloaded as PDFs. For journal papers, we link to a page where you can read the article or find its record."],
        title="Research: papers and books | Learning Planning Institute",
        desc=("Papers and books by the board of the Learning Planning Institute: moral education, character education in the U.S., bullying "
              "and children’s rights, and reading and cognition. Sort by year, field or type; bulletin papers are free to download."),
        papers_h="Papers", papers_lead="{n} papers, all written in Japanese. Choose how to sort them.",
        views=[("year", "By year"), ("field", "By field"), ("kind", "By type")], views_label="Sort papers",
        unit="", year_unit="", by="Author", kw="Linking words", map_link="See on the map",
        orig="Original Japanese title", note_kiyo="The version published in the university repository.",
        note_none="The full text is not available online (only the title and journal details are listed).",
        note_cinii_only="The full text is not available online. CiNii Research shows the record and which libraries hold it.",
        note_cinii="The full text is in the journal; CiNii Research shows which libraries hold this issue.",
        note_jstage="The full text (PDF) is free on J-STAGE.",
        pdf="Download PDF", repo="Repository record", jstage="Read on J-STAGE (free full text)", cinii="Article record (CiNii Research)",
        more_h="More publications", more_p="This page features the papers most closely tied to the institute’s work. For complete records, see each member’s researchmap or KAKEN page (in Japanese).",
        more_links=[("Hiroki Miyamoto (researchmap)", "https://researchmap.jp/airu"), ("Masaki Uchikoshi (KAKEN)", "https://nrid.nii.ac.jp/ja/nrid/1000010764970"),
                    ("Yuri Imaizumi (researchmap)", "https://researchmap.jp/7000024280")],
        books_h="Books", books_lead="The Color & Shape series. See Books for details.", book_more="See on Books",
        mapcard_h="Research map", mapcard_p="Tap a paper and a word that links it to another paper appears. The links are found automatically from the words in each paper.",
        mapcard_btn="Open the map", mapcard_en="Explore the links", how_h="About these links",
        how=["University bulletin papers link straight to the PDF published in the university’s repository.",
             "Out of respect for the societies’ rights, we do not host PDFs of journal papers. We link to J-STAGE (free full text) or to CiNii Research (record and library holdings).",
             "English titles are the journals’ or repositories’ own where they exist; the others are our translations."],
        crumbs=[("Home", "/en/"), ("Research", "/en/research.html")],
        m_h1="Research map", m_en="How the papers connect",
        m_lead=["Each time you tap a paper, a new word appears that links it to other papers.",
                "You can also type your own word to link papers, and look for studies we have not read yet in a “parallel universe.”"],
        m_title="Research map: how the papers connect | Learning Planning Institute",
        m_desc=("An interactive map of how the board’s papers connect. Links are found automatically from the words in each paper; "
                "every tap on a paper reveals a new linking word."),
        m_crumbs=[("Home", "/en/"), ("Research", "/en/research.html"), ("Research map", "/en/research-map.html")],
        m_papers_h="Start from a paper", m_log_h="Links found", m_log_empty="Nothing yet. Tap a paper on the map, or choose one from the list.",
        m_how_h="How the links are found",
        m_how=["We count how often each of {k} keywords appears in the full text of each paper. A keyword that appears in two or more papers links them.",
               "When you tap a paper, the next keyword is one that appears often in that paper and connects it to a paper it is not yet linked to. Tap a keyword to see which papers use it, and how often.",
               "Tapping a paper also shows a button for reading it, just below the dot and in the side panel (below the map on phones): “Download PDF” for university bulletin papers, and “Read on J-STAGE” (free full text) or “View on CiNii” (article record and library holdings) for journal papers. All papers are in Japanese.",
               "Switch to “Type a word” and enter any word: we count how often it appears in each paper (using an index of the words in each full text) and link it to those papers. English names of the keywords work too.",
               "Your word is also searched on CiNii Research, Japan’s national database of academic papers. Papers that are not on this map yet appear in a “parallel universe” next door; use the “Parallel universe” button to move between the two, or open them from the list below the map.",
               "Choose a word group above the map (moral lessons, character education, bullying and more) to show all of its words large. Government bodies, the Course of Study and very broad words (education in the U.S., lessons for Japan) are not used as linking words.",
               "On a phone, turn it sideways and the map fills the screen.",
               "In a keyword's panel, use “Compare with other words” to choose two or more words and see the papers that use all of them and the words that come with them. Use the “PDF” button at the lower left of the map (or the button in the panel) to save the links or the comparison as a PDF with each paper's title, authors and link (choose “Save as PDF” in the print window).",
               "When a new paper is added, the links are recalculated."],
        m_star_h="Start with the key papers", m_star_p="Listed here are the most-connected papers (gold ★, at most two per field), which share distinctive words with many other papers. When you open a keyword, its own key paper also lights up with ★ and appears at the top of the panel: among the papers that treat the keyword as a main topic, the one closest to the centroid of all the papers it links. Papers we could read only by title are never key papers. Use “More to read” to move to a universe centered on a paper and find related studies.",
        m_ext_h="Found in the parallel universe", m_ext_lead="Papers and books found with your words that are not on this map yet (from CiNii Research, which covers J-STAGE journals, university repositories and the National Diet Library\u2019s periodicals index; mostly in Japanese). Wikipedia, note and personal blogs are never shown.",
        m_rotate="Turn your phone sideways to see the map larger.", m_open="Open", m_modes="How to use the map",
        m_back="Back to the list of papers", m_canvas="A map of papers and the keywords that link them. You can also use the list of papers below.",
        noscript="Please turn on JavaScript to use the map. The list of papers is on the Research page.",
        ui=dict(hint="Tap a paper to find a linking word", kw="keywords", pairs="linked pairs",
                auto="Auto-discover", stop="Pause", all="Show all", reset="Start over", next="Find the next link",
                done="Every link from this paper has been found.", complete="Every link has been found!",
                found="Keywords found", linked="Linked papers", none="None yet.", detail="Read about this paper",
                kwlab="Keyword", appears="Papers that use this word", times="×", close="Close", papers_unit="",
                logfmt="“{k}” links {p}", sep=", ", conj=" and ", drag="Drag to move",
                newpair="New links", via="Linking words",
                no_online="The full text is not available online.", kstar_title="Key paper for this keyword", kstar_c="treats it as a main topic", kstar_t="mentions it",
                kstar_why="Closest to the centroid (the average pattern of the other keywords) of the {a} papers whose full text includes this keyword, and {c} (covers {m} of the {n} keywords that most often appear with it)",
                kstar_note="Shows the most typical way this keyword is handled across the papers it links. The comparison uses proportions, so longer papers gain no advantage.",
                go_pdf="Download PDF", go_jstage="Read on J-STAGE", go_cinii="View on CiNii",
                mode_auto="Discover", mode_word="Type a word", hint_word="Type a word to link it to the papers that use it",
                ph="e.g. bullying, character education", submit="Link", q_label="A word to add to the map", user="Your word",
                word_in="Your words", word_tip="Switch to “Discover” to find the keywords that link this paper.",
                word_papers="Papers that use this word", word_hit="used", word_none="None of the papers on the map use this word.",
                word_none_toast="None of the papers on the map use “{k}”", word_how="Counts are estimates from an index of the words in each paper.",
                logword="Your word “{k}” appears in {n} papers ({p})", lognone="Your word “{k}” is not used in the papers on the map",
                more_n="{n} more", etc=", and more",
                ext_title="Parallel universe: studies not on the map", ext_book="Book", rm_link="Find researchers who list “{k}” as a research keyword on researchmap (Japanese)", ext_loading="Searching CiNii Research…", ext_loading_short="Searching",
                ext_found="{n} studies found in the parallel universe", ext_none="Nothing found in the parallel universe",
                ext_err="Could not search the parallel universe right now (check your connection)", ext_unavail="The parallel universe is not available here",
                ext_see="See the parallel universe", ext_more="See all {n} results on CiNii Research", ext_list="Studies found",
                ext_about="Papers found on CiNii Research (Japan’s national database of academic papers) with “{k}” that are not on this map yet.",
                ext_why="Why it fits", ext_note="A study not on this map yet (found with “{k}”). We have not read it, so no links are drawn to the papers.",
                ext_chip="View on CiNii", ext_chip_web="Open", ext_src_web="Web search", warp_go="Parallel universe", warp_back="Back to the map",
                fs="Full screen", fs_exit="Exit full screen",
                tabs="Word groups", tab_all="All", tab_lab="Word group", tab_words="Words in this group (number of papers)",
                tab_how="Choose a group to show its words large on the map. Tap it again, or “All,” to go back.",
                loglens="Showing the {n} words in “{g}”",
                pick="+ Compare with other words", picked="✓ Added for comparison (tap again to remove)", picks_lab="Chosen words",
                picks_go="Find what they share", cmp_title="What the words share", cmp_and="Papers that use all the chosen words", cmp_or="Papers that use some of them",
                cmp_co="Words that come with them", cmp_none="No paper uses all of them.", cmp_need="Choose two or more words",
                pdf="Save the links as PDF", pdf_cmp="Save this comparison as PDF", pdf_title_all="Links found", pdf_title_cmp="What the words share",
                pdf_made="Made on", pdf_list="List of papers (title, authors, link)", pdf_none="No links found yet.", pdf_ext="Studies found beyond the map",
                pdf_note="Counts are estimates from each paper's full text. Studies beyond the map were found by title and have not been read.",
                pdf_print="In the print window, choose “Save as PDF”", pdf_wait="Making the PDF…", pdf_done="PDF saved",
                pdf_fail="Could not make the PDF", pdf_unavail="PDF saving is not available here",
                star_mode_lab="Kind of key paper", star_hub="Most connected", star_bridge="Gateway", star_both="Both",
                star_hub_about="Papers linked to many others through distinctive words: candidates for the work at the center of the links.",
                star_bridge_about="Papers whose words span several topics (word groups), so they can lead you into more than one of them (light-blue ✧ on the map).",
                star_both_about="Showing both the most-connected papers (gold ★) and the gateway papers (light-blue ✧).",
                star_badge_hub="★ Most-connected paper: at the center of the links", star_badge_bridge="✧ Gateway paper: a way into several topics", star_badge_both="★ Both most connected and a gateway",
                star_r4="Rank for spread: #{r} of {N} candidates",
                star_r_head="Why it was chosen", star_r1="Link strength through shared distinctive words: #{r} of {N} (linked to {n})",
                star_r2="Word groups spanned: {g} ({gl})", star_r3="Read from: {s}",
                star_note="No citation counts or journal rankings are used. It is a hint for what to read first; the judgment is yours (see how it works below the map).",
                rec_title="Read these first for this group", rec_why="{n} of this group's words ({w})",
                rec_note="Chosen from the papers that use this group's distinctive words most, skipping ones too similar to those already listed. ★ marks a key paper.",
                star_badge="★ Key paper: a must-read", star_why="Shares many distinctive words with {n} other papers, so it sits at the center of this map.",
                star_btn="Put this paper at the center and find more to read", star_btn2="Center on this paper and find related studies", star_title="A universe around this paper",
                star_about="A universe centered on “{k}.” These are related studies found on CiNii Research with this paper’s main words ({w}); most are in Japanese.",
                yr_label="Years", yr_all="All years", yr_range="Choose a period", yr_pre0="from", yr_post0="", yr_pre1="to", yr_post1="", yr_unit="", yr_latest="the latest", yr_apply="Show this period",
                yr_st_all="All years: {n} documents ({a}–{b})", yr_st_range="{a}–{b}: {n} of {N} documents", yr_st_from="{a} onward: {n} of {N} documents",
                yr_unknown="Documents with no known year are left out when you choose a period.", yr_none="No documents in this period.",
                fc_h="Combine conditions", fc_p="Combine any number of years, types, publishers and keywords. Documents that match them all light up on the whole map.",
                fc_view="Show on the map", fc_light="Light up within the whole map", fc_only="Matching documents only", fc_from="{a}–", fc_to="{b}",
                fc_open="Choose conditions", fc_hide="Hide conditions", fc_back="See the map ({n})",
                fc_kw="Keywords", fc_mx="Ministry of Education only", fc_sel="Chosen", fc_res="Matching documents: {n}", fc_more="{n} more in the document list further down the page.",
                fc_center="main topic", fc_touch="mentioned", fc_none="No document matches them all. Try removing a condition.", fc_rm="Remove", fc_sep=": ",
                pf_label="Filter documents", pf_kind="Type", pf_pub="Publisher", pf_all="All", pf_on="Select all", pf_off="Clear all",
                pf_st="Showing {n} of {N} documents.", pf_st_all="All documents: {n}.", pf_none="No documents match. Choose at least one publisher.",
                pf_how="Each publisher button (dot color) turns those documents on or off.", pf_reset="Show everything",
                xf_title="Split by field (line color)", xf_all="Both", xf_same="Same field", xf_cross="Across fields",
                xf_same_h="Studies in the same field", xf_cross_h="Studies across fields", xf_orig="Field of the original paper: {d}.", xf_unclear="field unclear",
                xf_how="A rough guide, sorted automatically from the words in each title, journal name and keywords. Solid gold lines: studies whose words belong only to the original field. Dotted pink lines: studies with words from other fields, or with no clue to their field.",
                star_loading="Searching CiNii Research for related studies…", star_found="{n} related studies found", star_back="Back to the map (this paper)",
                star_nb="linked to {n} other papers", star_onmap="See on the map", star_go="More to read")),
}


def _papers():
    return sorted(PAPERS, key=lambda p: p["date"], reverse=True)


# つながりのことばから外すもの（2026年12月27日、ご依頼）：行政の機関・学習指導要領や、どの論文にも出てくる広いことばは、
# 「あまりにも共通する語」として、つながり（マップ・一覧のキーワード）に使わない
NOT_LINKING = {"mext", "cos", "usdoe", "us_ed", "japan"}

# マップの上のグループ（タブ）。選ぶと、そのグループのことばがまとめて大きく出る（2026年12月27日、ご依頼）
KW_GROUPS = {
    "lesson": dict(ja="道徳の授業と教材", en="Moral lessons & materials", color="#8FDB63",
                   desc_ja="道徳科の授業づくりと、読み物教材の研究に関わることば。", desc_en="Words about planning moral lessons and studying reading materials.",
                   ids=["moral_subject", "reading_mat", "characters", "magician", "usami", "self_inv", "critical", "problem_solving", "moral_value", "subjects",
                        "regret", "tokumoku", "shinjou", "giron", "naiyou", "morality"]),
    "image": dict(ja="イメージ・思考と心理学", en="Images, thinking & psychology", color="#5FE0D2",
                  desc_ja="イメージと言葉、思考の過程、心理学に関わることば。", desc_en="Words about images and words, thinking processes and psychology.",
                  ids=["image", "thinking", "symbol", "psych", "verbal", "selfc", "abstract"]),
    "teach": dict(ja="授業づくりと教師の学び", en="Lesson design & teacher learning", color="#7DB8FF",
                  desc_ja="発問や授業研究、教員養成、評価、学校段階のつながりに関わることば。", desc_en="Words about questioning, lesson study, teacher education, assessment and links between school stages.",
                  ids=["questioning", "yusaburi", "mock", "lesson_study", "teacher_ed", "assess", "career", "tokkatsu", "integrated", "early"]),
    "hist": dict(ja="教育の歴史と思想", en="History & philosophy of education", color="#E3B98A",
                 desc_ja="教育の歴史、教育課程の変化、哲学・思想に関わることば。", desc_en="Words about the history of education, changes in the curriculum, and philosophy.",
                 ids=["history", "curriculum", "philosophy", "social_studies"]),
    "char": dict(ja="人格教育・アメリカの道徳教育", en="Character education in the U.S.", color="#B98AFF",
                 desc_ja="アメリカの人格教育の考え方・方法・歴史に関わることば。", desc_en="Ideas, methods and history of character education in the U.S.",
                 ids=["char_ed", "char_orgs", "lickona", "sl", "citizenship", "values_clar", "kohlberg", "indoctrination", "evidence", "hands_on"]),
    "bully": dict(ja="いじめと子どもの権利", en="Bullying & children’s rights", color="#FF7A7A",
                  desc_ja="いじめへの対応と、子どもの権利に関わることば。", desc_en="Words about responding to bullying and children’s rights.",
                  ids=["bullying", "cyber", "bully_law", "maryland", "rights"]),
    "school": dict(ja="学校・家庭・地域", en="School, family & community", color="#F6C453",
                   desc_ja="学校の環境と、家庭・地域とのつながりに関わることば。", desc_en="Words about the school climate and ties with families and communities.",
                   ids=["family", "community", "school_climate"]),
    "read": dict(ja="読むこと・ことばと認知", en="Reading, language & cognition", color="#FFA24D",
                 desc_ja="文章を読んで理解するしくみに関わることば。", desc_en="Words about how we read and understand texts.",
                 ids=["reading_models", "meaning", "knowledge_exp", "inference", "cognition"]),
}


TEIBAN = 0.7  # 本文を読めた論文の7割以上に出てくることばは、この論文群の「定番」（前提）とみなす（12/27、手品師のマップと同じ一般論）


def _teiban(counts):
    """本文を読めた論文の7割以上に出てくることば（つながりに使わない）。{id: 割合}"""
    full = [p["id"] for p in PAPERS if p.get("src", "本文") != "題名"]
    seen = {}
    for pid in full:
        for k in counts.get(pid, {}):
            seen[k] = seen.get(k, 0) + 1
    return {k: n / len(full) for k, n in seen.items() if full and n / len(full) >= TEIBAN}


def _connective(counts):
    """2本以上の論文に出てくるキーワード（つながりになることば）。NOT_LINKING（制度・行政のことばなど）と、定番のことばは外す。"""
    seen = {}
    for d in counts.values():
        for k in d:
            seen[k] = seen.get(k, 0) + 1
    tb = _teiban(counts)
    return {k for k, n in seen.items() if n >= 2 and k not in NOT_LINKING and k not in tb}


def _date(d, lang):
    y, *rest = d.split("-")
    m = int(rest[0]) if rest else None
    if lang == "ja":
        return f"{y}年{m}月" if m else f"{y}年"
    return f"{MONTHS[m - 1]} {y}" if m else y


def _kw_label(kid, lang):
    kw = next(k for k in VOCAB if k["id"] == kid)
    return kw["ja"] if lang == "ja" else kw["en"]


def _top_keywords(p, counts, conn, n=6):
    d = counts.get(p["id"], {})
    return [k for k, _ in sorted(((k, c) for k, c in d.items() if k in conn), key=lambda x: -x[1])][:n]


def _link(p, kind, url, lang, H, primary):
    t = TXT[lang]
    jl = "ja" if lang == "ja" else "en"
    url = url.replace("{jl}", jl)
    cls = "pill" if primary else "btn"
    if kind == "pdf":
        hj, he = (("茨城大学学術情報リポジトリ", "Ibaraki University Repository") if "rose-ibadai" in url else
                  ("信州豊南短期大学リポジトリ", "Shinshu Honan Junior College Repository") if "honan.repo" in url else
                  ("早稲田大学リポジトリ", "Waseda University Repository"))
        host = f"（{hj}）" if lang == "ja" else f" ({he})"
        return (f'<a class="{cls} rs-pdf" href="{url}" target="_blank" rel="noopener" type="application/pdf">'
                f'{H.icon("download")}{H.esc(t["pdf"])}<small>{H.esc(host)}</small></a>')
    label = {"repo": t["repo"], "jstage": t["jstage"], "cinii": t["cinii"]}[kind]
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{H.esc(label)} ↗</a>'


def _card(p, lang, H, C, counts, conn):
    ja = lang == "ja"
    t = TXT[lang]
    f = FIELDS[p["field"]]
    k = KINDS[p["kind"]]
    j = H.jp if ja else H.esc
    if ja:
        title = f'{H.jp(p["title_ja"])}<span class="rs-sub">―{H.jp(p["sub_ja"])}―</span>'
        orig = ""
    else:
        title = f'{H.esc(p["title_en"])}<span class="rs-sub">{H.esc(p["sub_en"])}</span>'
        orig = (f'<p class="rs-orig"><span>{t["orig"]}:</span> <span lang="ja">{H.esc(p["title_ja"])}―{H.esc(p["sub_ja"])}―</span></p>')
    members = C.UI[lang]["members"]
    auth = []
    for name_ja, name_en, mid in p["authors"]:
        nm = name_ja if ja else name_en
        auth.append(f'<a href="{members}#{mid}">{H.esc(nm)}</a>' if mid else H.esc(nm))
    date = _date(p["date"], lang)
    if ja:
        soc = f'、{H.esc(p["soc_ja"])}' if p.get("soc_ja") else ""
        cite = f'『{H.esc(p["journal_ja"])}』{H.esc(p["vol_ja"])}、{p["pages"]}頁{soc}、<span class="nw">{date}</span>'
        note = H.esc(p["note_ja"])
    else:
        soc = f' ({H.esc(p["soc_en"])})' if p.get("soc_en") else ""
        cite = f'<i>{H.esc(p["journal_en"])}</i>{soc}, {H.esc(p["vol_en"])}, pp. {p["pages"]}, <span class="nw">{date}</span>'
        note = H.esc(p["note_en"])
    kws = _top_keywords(p, counts, conn)
    mp = PATHS[lang][1]
    chips = "".join(f'<a href="{mp}?kw={kid}">{H.esc(_kw_label(kid, lang))}</a>' for kid in kws)
    chips = f'<p class="rs-kw"><span>{t["kw"]}</span>{chips}</p>' if chips else ""
    acts = "".join(_link(p, kind, url, lang, H, i == 0) for i, (kind, url) in enumerate(p["links"]))
    first = p["links"][0][0] if p["links"] else ""
    hint = {"pdf": t["note_kiyo"], "jstage": t["note_jstage"], "cinii": t["note_cinii"]}.get(first, "")
    if p.get("src") == "題名":  # 本文がオンラインで公開されていない論文（12/27）
        hint = t["note_cinii_only"] if p["links"] else t["note_none"]
    return f'''<article class="rs-card" id="{p["id"]}" data-year="{p["date"][:4]}" data-field="{p["field"]}" data-kind="{p["kind"]}" data-date="{p["date"]}" style="--k:{f["color"]}">
<div class="rs-meta"><span class="rs-kindb {p["kind"]}">{H.esc(k["ja"] if ja else k["en"])}</span><span class="rs-fld">{H.icon(f["icon"], f["color"])}{H.esc(f["ja"] if ja else f["en"])}</span><span class="rs-date">{date}</span></div>
<h4 class="rs-title">{title}</h4>{orig}
<p class="rs-auth">{"・".join(auth) if ja else ", ".join(auth)}</p>
<p class="rs-cite">{cite}<span class="rs-note">{note}</span></p>
{f'<p class="rs-sum">{j(p["summary_ja"] if ja else p["summary_en"])}</p>' if p.get("summary_ja") else ""}
{chips}
<div class="rs-act">{acts}<a class="more" href="{mp}?p={p["id"]}">{t["map_link"]}</a></div>
<p class="rs-hint">{j(hint)}</p>
</article>'''


def _groups(lang, H):
    """並べ方ごとのまとまり（見出し・印・色）。assets/research.js が使う。"""
    ja = lang == "ja"
    t = TXT[lang]
    ps = _papers()
    years = sorted({p["date"][:4] for p in ps}, reverse=True)
    def lab(s):
        return H.jp(s) if ja else H.esc(s)
    return {
        "unit": t["unit"],
        "year": [dict(id=y, label=f'{y}{t["year_unit"]}', color="var(--ink)") for y in years],
        "field": [dict(id=fid, label=lab(f["ja"] if ja else f["en"]), color=f["color"], icon=H.icon(f["icon"], f["color"]))
                  for fid, f in FIELDS.items()],
        "kind": [dict(id=kid, label=lab(k["group_ja"] if ja else k["group_en"]), color="var(--c4)",
                      icon=H.icon("download" if kid == "kiyo" else "book", "var(--c4)")) for kid, k in KINDS.items()],
    }


def _group_html(g, cards, unit):
    icon = g.get("icon", "")
    return (f'<section class="rs-group" style="--k:{g["color"]}"><h3 class="rs-gh">{icon}<span>{g["label"]}</span>'
            f'<small>{len(cards)}{unit}</small></h3><div class="rs-cards">{"".join(cards)}</div></section>')


def _mini_map():
    """研究業績ページの、マップへの入口に描く小さな図（飾り）。"""
    pts = [(60, 70, "#8FDB63"), (150, 40, "#B98AFF"), (240, 86, "#FF7A7A"), (120, 140, "#FFA24D"), (210, 160, "#B98AFF"), (290, 40, "#FF7A7A")]
    kws = [(110, 92, "#FFB547"), (200, 110, "#3FD0C4"), (240, 40, "#5AA2FF")]
    links = [(0, 0), (3, 0), (1, 1), (4, 1), (2, 1), (2, 2), (5, 2), (1, 2)]
    ls = "".join(f'<line x1="{kws[k][0]}" y1="{kws[k][1]}" x2="{pts[p][0]}" y2="{pts[p][1]}" stroke="{kws[k][2]}" stroke-opacity=".55" stroke-width="1.6"/>' for p, k in links)
    ns = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#1d1714" stroke="{c}" stroke-width="3"/>' for x, y, c in pts)
    ks = "".join(f'<rect x="{x - 16}" y="{y - 7}" width="32" height="14" rx="7" fill="{c}" fill-opacity=".25" stroke="{c}"/>' for x, y, c in kws)
    return f'<svg class="rs-mini" viewBox="0 0 340 190" aria-hidden="true">{ls}{ks}{ns}</svg>'


def _books(lang, H, C):
    ja = lang == "ja"
    t = TXT[lang]
    pub = "/publications.html" if ja else "/en/publications.html"
    out = []
    for i, b in enumerate(C.BOOKS):
        n = i + 1
        if ja:
            lang_attr = ' lang="en"' if b["key"] == "book4" else ""
            title = f'<h3{lang_attr}>{b["title_ja"]}</h3>'
            by = f'<p class="by"{lang_attr}>{b["by_ja"]}</p>'
            meta = f'{H.esc(b["publisher_ja"])}、{b["date_ja"]}'
        else:
            is_en = b["key"] == "book4"
            title = f'<h3>{H.esc(b["title_en"] if is_en else b["gloss_en"])}</h3>'
            by = '<p class="by">Masaki Uchikoshi &amp; Hiroki Miyamoto</p>'
            meta = f'{H.esc(b["publisher_en"])}, {b["year"]}'
        amz = "".join(f'<a href="{u}" target="_blank" rel="noopener">{H.esc(x)} ↗</a>' for x, u in C.amazon_links(b, lang, short=True))
        out.append(f'<article class="rs-book">{C.cover(b, lang, H, w=160, h=235)}<div>{title}{by}<p class="meta">{meta}</p>'
                   f'<p class="links"><a href="{pub}#book-{n}">{t["book_more"]}</a>{amz}</p></div></article>')
    return "".join(out)


def _list_page(lang, H, C):
    ja = lang == "ja"
    t = TXT[lang]
    j = H.jp if ja else H.esc
    counts = keyword_counts()
    conn = _connective(counts)
    ps = _papers()
    groups = _groups(lang, H)
    cards = {p["id"]: _card(p, lang, H, C, counts, conn) for p in ps}
    initial = "".join(_group_html(g, [cards[p["id"]] for p in ps if p["date"][:4] == g["id"]], groups["unit"]) for g in groups["year"])
    path, mp = PATHS[lang]
    alt = PATHS["en" if ja else "ja"][0]
    lead = "<br>".join(j(x) for x in t["lead"])
    body = H.phero(lang, t["en"], j(t["h1"]), lead, *MARK, t["crumbs"])
    views = "".join(f'<button type="button" data-view="{v}" aria-pressed="{"true" if v == "year" else "false"}">{H.esc(lbl)}</button>' for v, lbl in t["views"])
    how = "".join(f"<li>{j(x)}</li>" for x in t["how"])
    more = "".join(f'<a class="btn" href="{u}" target="_blank" rel="noopener">{H.esc(x)} ↗</a>' for x, u in t["more_links"])
    body += f'''<section class="band rs-top"><div class="wrap">
<a class="rs-mapcard" href="{mp}">{_mini_map()}<span class="rs-mc-t"><span class="en">{t["mapcard_en"]}</span><b>{j(t["mapcard_h"])}</b><span>{j(t["mapcard_p"])}</span></span><span class="pill light">{H.esc(t["mapcard_btn"])} →</span></a>
</div></section>
<section class="band white rs-papers" id="papers" aria-labelledby="papers-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c4)"><span class="en">Papers</span><h2 id="papers-h">{j(t["papers_h"])}</h2><p>{j(t["papers_lead"].format(n=len(ps)))}</p></div>
<div class="rs-views" role="group" aria-label="{H.esc(t["views_label"])}">{views}</div>
<div class="rs-list" data-view="year">{initial}</div>
<script type="application/json" id="rs-groups">{json.dumps(groups, ensure_ascii=False).replace("</", "<\\/")}</script>
<div class="rs-how"><h3>{j(t["how_h"])}</h3><ul>{how}</ul></div>
</div></section>
<section class="band rs-books-band" id="books" aria-labelledby="books-h"><div class="wrap">
<div class="sec-head" style="--k:var(--c4)"><span class="en">Books</span><h2 id="books-h">{j(t["books_h"])}</h2><p>{j(t["books_lead"])}</p></div>
<div class="rs-books">{_books(lang, H, C)}</div>
<div class="rs-more"><h3>{j(t["more_h"])}</h3><p>{j(t["more_p"])}</p><div class="btn-row">{more}</div></div>
</div></section>
<script src="/assets/research.js?v={H.ASSET_V["research.js"]}" defer></script>'''
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "url": C.SITE_URL + path, "inLanguage": lang,
          "description": t["desc"], "hasPart": [_article_ld(p, lang, C, counts, conn) for p in ps]}
    return dict(path=path, alt=alt, title=t["title"], desc=t["desc"], body=body, crumbs=t["crumbs"], ld=[H.ld_org(lang), ld])


def _article_ld(p, lang, C, counts, conn):
    url = p["links"][0][1].replace("{jl}", "ja" if lang == "ja" else "en") if p["links"] else C.SITE_URL + "/research.html#" + p["id"]
    d = {"@type": "ScholarlyArticle", "@id": C.SITE_URL + "/research.html#" + p["id"],
         "headline": f'{p["title_ja"]}―{p["sub_ja"]}―', "alternativeHeadline": f'{p["title_en"]}: {p["sub_en"]}',
         "inLanguage": "ja", "datePublished": p["date"], "pagination": p["pages"].replace("–", "-"),
         "author": [{"@type": "Person", "name": a[0], "alternateName": a[1],
                     **({"@id": C.SITE_URL + "/members.html#" + a[2], "url": C.SITE_URL + "/members.html#" + a[2]} if a[2] else {})}
                    for a in p["authors"]],
         "isPartOf": {"@type": "Periodical", "name": p["journal_ja"], "alternateName": p["journal_en"]},
         "url": url, "keywords": [_kw_label(k, "ja") for k in _top_keywords(p, counts, conn, 8)],
         **({"abstract": p["summary_ja"] if lang == "ja" else p["summary_en"]} if p.get("summary_ja") else {})}
    if p.get("soc_ja"):
        d["publisher"] = {"@type": "Organization", "name": p["soc_ja"]}
    if p.get("doi"):
        d["sameAs"] = "https://doi.org/" + p["doi"]
    pdf = next((u for k, u in p["links"] if k == "pdf"), None)
    if pdf:
        d["encoding"] = {"@type": "MediaObject", "contentUrl": pdf, "encodingFormat": "application/pdf"}
        d["isAccessibleForFree"] = True
    elif any(k == "jstage" for k, _ in p["links"]):  # J-STAGE で全文を無料で読める
        d["isAccessibleForFree"] = True
    return d


def _go(p, lang):
    """マップで論文を押したときに出すボタン（紀要＝PDFのダウンロード、学会誌＝J-STAGE か CiNii）。"""
    t = TXT[lang]
    if not p["links"]:
        return None
    kind, url = p["links"][0]
    url = url.replace("{jl}", "ja" if lang == "ja" else "en")
    return dict(kind=kind, url=url, label=t[kind], chip=t["ui"]["go_" + kind],
                note={"pdf": t["note_kiyo"], "jstage": t["note_jstage"], "cinii": t["note_cinii"]}[kind])


def map_data(lang):
    """つながりマップに渡すデータ（論文・キーワード・分野・画面の文言）。"""
    ja = lang == "ja"
    counts = keyword_counts()
    conn = _connective(counts)
    list_path = PATHS[lang][0]
    papers = []
    for no, p in enumerate(_papers(), 1):
        f = FIELDS[p["field"]]
        papers.append(dict(id=p["id"], short=p["short_ja"] if ja else p["short_en"],
                           title=(f'{p["title_ja"]}―{p["sub_ja"]}―' if ja else f'{p["title_en"]}: {p["sub_en"]}'),
                           year=p["date"][:4], field=p["field"], color=f["map"],
                           journal=(p["journal_ja"] if ja else p["journal_en"]), href=f'{list_path}#{p["id"]}',
                           go=_go(p, lang), who=("・" if ja else ", ").join(a[0] if ja else a[1] for a in p["authors"]),
                           kw={k: c for k, c in counts.get(p["id"], {}).items() if k in conn}, src=p.get("src", "本文"), no=no))
    ids = [k["id"] for k in VOCAB if k["id"] in conn]
    gof = {k: g for g, v in KW_GROUPS.items() for k in v["ids"]}
    keywords = {kid: dict(label=_kw_label(kid, lang), color=KW_GROUPS[gof[kid]]["color"] if kid in gof else MAP_COLORS[i % len(MAP_COLORS)],
                          alias=[_kw_label(kid, "en" if ja else "ja")], group=gof.get(kid))
                for i, kid in enumerate(ids)}
    groups = {g: dict(label=v["ja" if ja else "en"], color=v["color"], desc=v["desc_ja" if ja else "desc_en"])
              for g, v in KW_GROUPS.items() if any(k in keywords for k in v["ids"])}
    fields = {fid: dict(label=f["ja"] if ja else f["en"], color=f["map"]) for fid, f in FIELDS.items()}
    # ことばを入れるモード：論文の本文のことばの索引（.github/scripts/paper_terms.py が作る assets/research-terms.json）
    # 別の宇宙：入れたことばで CiNii Research を検索（2026年12月27日）
    opts = dict(terms="/assets/research-terms.json", ext="cinii", extCount=12, extBooks=4,
                # 「さらに読む文献」の分野（12/27）：論文の分野ごとに「同じ分野」とみなす分野（research.js の DISC の記号）
                fieldDisc=dict(moral=["edu", "moral"], us=["edu", "moral"], bully=["edu", "law"], read=["edu", "lang", "psy"],
                               learn=["edu", "psy"], teach=["edu"], history=["edu", "hist", "phil"]),
                # 12/27 ご依頼：手品師のつながりマップと同じ方針（論文が多いときの並べ方・番号、✧ は出さない、ことばごとの中心文献）
                dense=True, layout="ring", numbers=True, bridgeStars=False, kwStars=True)
    return dict(lang=lang, papers=papers, keywords=keywords, fields=fields, groups=groups, ui=TXT[lang]["ui"], opts=opts)


_LK_ICON = {
    "pdf": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11 M7.5 10.5L12 15l4.5-4.5 M5 19.5h14"/></svg>',
    "jstage": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5 M19 5l-8 8 M17 13.5V19H5V7h5.5"/></svg>',
    "cinii": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5 M19 5l-8 8 M17 13.5V19H5V7h5.5"/></svg>',
    "ext": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5 M19 5l-8 8 M17 13.5V19H5V7h5.5"/></svg>'}
def _lk_chip(chip, esc):
    """一覧の「CiNiiで見る」などのボタン。幅がせまいときは「で見る」などを隠し、題名の場所を広げる（CSS の .lk-x）。"""
    m = re.match(r"^(.*?)(PDF|J-STAGE|CiNii)(.*)$", chip)
    if not m:
        return esc(chip)
    a, k, b = m.groups()
    x = lambda t: f'<span class="lk-x">{esc(t)}</span>' if t else ""
    return x(a) + esc(k) + x(b)


_FS_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5 M20 9V4h-5 M4 15v5h5 M20 15v5h-5"/></svg>'


STAR_REFS = [
    ("Aksnes, D. W., Langfeldt, L., &amp; Wouters, P. (2019). Citations, citation indicators, and research quality: An overview of basic concepts and theories. <i>SAGE Open</i>, 9(1).", "https://doi.org/10.1177/2158244019829575"),
    ("Herrmannova, D., Patton, R. M., Knoth, P., &amp; Stahl, C. G. (2018). Do citations and readership identify seminal publications? <i>Scientometrics</i>, 115(1), 239–262.", "https://doi.org/10.1007/s11192-018-2669-y"),
    ("文部科学省 科学技術・学術審議会 学術分科会 人文学・社会科学特別委員会（2023）「人文学・社会科学の研究成果のモニタリング指標について（とりまとめ）」", "https://www.mext.go.jp/content/20230328-mxt_sinkou01-000029028_07.pdf"),
    ("Gough, D. (2007). Weight of Evidence: a framework for the appraisal of the quality and relevance of evidence. <i>Research Papers in Education</i>, 22(2), 213–228.", "https://doi.org/10.1080/02671520701296189"),
    ("Hicks, D., Wouters, P., Waltman, L., de Rijcke, S., &amp; Rafols, I. (2015). Bibliometrics: The Leiden Manifesto for research metrics. <i>Nature</i>, 520, 429–431.", "https://doi.org/10.1038/520429a"),
    ("小野寺夏生・伊神正貫（2016）「研究計量に関するライデン声明について」『STI Horizon』2(4), 35–39.", "https://doi.org/10.15108/stih.00050"),
    ("Salton, G., Wong, A., &amp; Yang, C. S. (1975). A vector space model for automatic indexing. <i>Communications of the ACM</i>, 18(11), 613–620.", "https://doi.org/10.1145/361219.361220"),
    ("Salton, G., &amp; Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. <i>Information Processing &amp; Management</i>, 24(5), 513–523.", "https://doi.org/10.1016/0306-4573(88)90021-0"),
    ("Boyack, K. W., Newman, D., Duhon, R. J., Klavans, R., &amp; Patek, M. (2011). Clustering more than two million biomedical publications: Comparing the accuracies of nine text-based similarity approaches. <i>PLoS ONE</i>, 6(3), e18029.", "https://doi.org/10.1371/journal.pone.0018029"),
    ("Guimerà, R., &amp; Amaral, L. A. N. (2005). Functional cartography of complex metabolic networks. <i>Nature</i>, 433, 895–900.", "https://doi.org/10.1038/nature03288"),
    ("Stirling, A. (2007). A general framework for analysing diversity in science, technology and society. <i>Journal of the Royal Society Interface</i>, 4(15), 707–719.", "https://doi.org/10.1098/rsif.2007.0213"),
    ("Carbonell, J., &amp; Goldstein, J. (1998). The use of MMR, diversity-based reranking for reordering documents and producing summaries. <i>Proceedings of SIGIR '98</i>, 335–336.", "https://doi.org/10.1145/290941.291025"),
]


def star_method(lang="ja", unit="論文", all_full=True, bridge=True, kwstar=False):
    """「中心文献」と「グループのおすすめ」の選び方と、その根拠の文献（研究業績マップと試作で共通）。12/27 の文献検討をふまえて書き直し"""
    ja = lang == "ja"
    if ja:
        sm = "中心文献とおすすめの選び方（根拠の文献）"
        lead = (f"どの{unit}が大切かを、引用の数や雑誌の格で決めることはしていません。引用の数は研究の影響をある程度表しますが、確かさ・独創性・社会的な価値を表すという証拠は見当たらず、"
                f"総説と画期的な論文を見分ける精度も低〜中くらいにとどまります（Aksnes ほか 2019、Herrmannova ほか 2018）。日本の人文学・社会科学では、大学の紀要や図書、日本語の{unit}が多く、"
                "引用のデータベースにはあまり入っていません（文部科学省 2023）。そこで、本文のことばをもとに、次のように選んでいます。中心文献は「大切さの順位」ではなく、読みはじめる手がかりの候補です。")
        items = [
            f"<b>特徴的なことばの重み</b>：その{unit}によく出てきて、ほかの{unit}にはあまり出てこないことばほど重くします（tf-idf。Salton &amp; Buckley 1988）。これは「その{unit}らしさ」を表す重みで、ことばの大切さそのものではありません。どの{unit}にも出てくることばは重さ0で、1本にしか出てこないことばは数えません。数えるのは研究所が選んだキーワードだけです。",
            f"<b>多くとつながる文献（★）</b>：特徴的なことばの重みがどれだけ似ているかを、ほかの全部の{unit}と比べて足し合わせ、その大きい順に選びます（ベクトル空間モデル。Salton ほか 1975、Boyack ほか 2011）。その分野のつながりの中心にある{unit}の候補です。",
            f"<b>入口となる文献（✧）</b>：ことばが一つのグループにかたよらず、いくつものグループ（テーマ）にまたがる{unit}を選びます（グループごとの重みの割合から求める多様性の指標。Stirling 2007）。ほかとのつながりが中くらい以上で、2つ以上のグループにまたがるものが候補です。そこから複数のテーマへ入っていける{unit}の候補です。ただし、概説や研究動向をまとめた{unit}かどうかを確かめたものではありません。",
            f"<b>二つを混ぜない</b>：つながりの強さと広がりを一つの点数にまとめると、片方がほとんどを決めてしまいます。そこで、ネットワーク研究で「多くとつながるもの」と「グループのあいだをつなぐもの」を別々の役割として扱う考え方（Guimerà &amp; Amaral 2005）にならって、二つを別々に選び、切りかえて見られるようにしています。",
            f"<b>題名だけの{unit}は中心文献にしない</b>：題名しか読めていない{unit}は、中身の大切さに関係なく、マップがそのことばを知らないので点が低く出ます。そこで、点数を割り引くのではなく、中心文献やおすすめの候補から外し、「読み取り」の表示で区別します" + ("（このマップの論文は、すべて本文から読み取っています）。" if all_full else "。"),
        ]
        tail = ("どちらの中心文献も、すでに選んだものと似すぎないものを順に選びます（似たものばかりにならないための方法 MMR。Carbonell &amp; Goldstein 1998）。資料が多いときは、同じ種類から2件までです。"
                "グループのおすすめは、そのグループの特徴的なことばの重みの合計をもとに、同じように選びます（Gough 2007 の「問いとの関わり」の考え方に近いものです）。"
                "数字は順位と件数だけを出し、選んだ理由をパネルに示しています。指標は読む順番の手がかりで、最後の判断は読む人にゆだねます（ライデン声明 2015）。"
                "研究業績マップの論文は一人の研究者のものなので、ここでの「中心」は、その研究のまとまりの中での位置です。")
        refh = "根拠の文献"
    else:
        sm = "How the key papers and recommendations are chosen (sources)"
        lead = ("Stars are not chosen by citation counts or journal rankings. Citations reflect part of a study's impact, but there is no evidence that they capture its soundness, originality or value to society, "
                "and they tell seminal papers from reviews with only low to moderate accuracy (Aksnes et al. 2019; Herrmannova et al. 2018). In Japan's humanities and social sciences, much of the work appears in university bulletins, "
                f"books and Japanese-language {unit}s that citation databases barely cover (MEXT 2023). So the key papers are drawn from each {unit}'s full text, as follows. A key paper is a suggested place to start reading, not a ranking of importance.")
        items = [
            f"<b>Weight of distinctive words</b>: a word counts more when it appears often in a {unit} and rarely in the others (tf-idf; Salton &amp; Buckley 1988). It shows what is distinctive about a {unit}, not how important the word is. Words found in every {unit} weigh nothing, words found in only one are not counted, and only the institute's chosen keywords are used.",
            f"<b>Most-connected {unit}s (★)</b>: how similar a {unit}'s weighted words are to every other {unit}, added up (the vector space model; Salton et al. 1975; Boyack et al. 2011). These are candidates for the work at the center of the links.",
            f"<b>Gateway {unit}s (✧)</b>: {unit}s whose words spread across several word groups (topics) instead of staying in one (a diversity measure based on each group's share of the weight; Stirling 2007). Candidates must be at least moderately connected and span two or more groups. These are candidates for a way into several topics at once. The map does not check whether a {unit} is a survey or review.",
            "<b>Kept separate</b>: folding connection and spread into one score lets one of them decide almost everything. Following the network-science practice of treating “well connected” and “linking groups” as two different roles (Guimerà &amp; Amaral 2005), the two kinds are chosen separately and you can switch between them.",
            f"<b>Title-only items are never key {unit}s</b>: when only a title has been read, the map knows too few of its words, so it scores low whatever its real value. Instead of discounting it, the map leaves it out of key {unit}s and recommendations and marks how it was read" + (f" (every {unit} on this map was read in full)." if all_full else "."),
        ]
        tail = ("Both kinds are picked one by one, skipping ones too similar to those already chosen (maximal marginal relevance; Carbonell &amp; Goldstein 1998), with at most two of the same kind when there are many items. "
                "Group recommendations are picked the same way from the total weight of that group's distinctive words (close to Gough's “relevance to the question”, 2007). "
                "Only ranks and counts are shown, with the reasons in the panel. The signals are hints for what to read first; the final judgment is the reader's (Leiden Manifesto 2015). "
                "All papers on the research map are by one researcher, so “central” means central within that body of work.")
        refh = "Sources"
    if not bridge:  # 試作：教材全体の入口（✧）は星にしない（12/27 ご依頼）
        items = [x for x in items if "（✧）" not in x and "(✧)" not in x and "二つを混ぜない" not in x and "Kept separate" not in x]
        tail = tail.replace("どちらの中心文献も、", "中心文献は、").replace("Both kinds are picked", "Key {unit}s are picked".replace("{unit}", unit))
    if kwstar:  # キーワードごとの中心文献（12/27 ご依頼）
        items.append(
            f"<b>ことばごとの中心文献</b>：キーワードを押すと、そのことばを中心的に扱っている{unit}の中から、そのことばでつながる{unit}の「重心」（いっしょに出てくるほかのことばの出方の平均）にいちばん近い{unit}を1つ選び、パネルとマップに ★ で示します。重心に近い文書を、そのまとまりの代表とみなす考え方です（Radev ほか 2004）。ことばは中心的に扱っていれば1、触れていれば0.5とし、特徴的かどうか（tf-idf）は使いません。重なりの割合（コサイン類似度）で比べるので、長い{unit}ほど有利にはなりません。題名だけの{unit}は使いません。"
            if ja else
            f"<b>A key {unit} for each keyword</b>: when you open a keyword, the map picks, among the {unit}s that treat it as a main topic, the one closest to the “centroid” of all the {unit}s linked by that keyword (the average pattern of the other keywords found with it), and marks it ★ in the panel and on the map: the document nearest the centroid is taken as the most representative of the group (Radev et al. 2004). Keywords count 1 for a main topic and 0.5 for a mention, without tf-idf, and the comparison uses cosine similarity, so longer {unit}s gain no advantage. Title-only {unit}s are not used.")
    refs_extra = [("Radev, D. R., Jing, H., Styś, M., &amp; Tam, D. (2004). Centroid-based summarization of multiple documents. <i>Information Processing &amp; Management</i>, 40(6), 919–938.", "https://doi.org/10.1016/j.ipm.2003.10.006")] if kwstar else []
    lis = "".join(f"<li>{x}</li>" for x in items)
    refs = "".join(f'<li>{t} <a href="{u}" target="_blank" rel="noopener">{u.replace("https://", "")}</a></li>' for t, u in STAR_REFS + refs_extra)
    return (f'<details class="rmap-why"><summary>{sm}</summary><p>{lead}</p><ol>{lis}</ol><p>{tail}</p>'
            f'<p class="rh">{refh}</p><ul class="refs">{refs}</ul></details>')


def kw_rule_box(lang, counts, conn, esc):
    """キーワードの選び方（一般論）。教材「手品師」つながりマップと同じ考え方（12/27 ご依頼）"""
    ja = lang == "ja"
    full = [p for p in PAPERS if p.get("src", "本文") != "題名"]
    tb = _teiban(counts)
    sep = "、" if ja else ", "
    groups = "".join(f'<li><b><i style="--k:{v["color"]}"></i>{esc(v["ja"] if ja else v["en"])}</b>{"：" if ja else ": "}{esc(v["desc_ja"] if ja else v["desc_en"])}<br><span>'
                     f'{sep.join(esc(_kw_label(k, lang)) for k in v["ids"] if k in conn)}</span></li>' for v in KW_GROUPS.values())
    lab = lambda ks: sep.join(_kw_label(k, lang) for k in ks)
    pd = sep.join((f"{_kw_label(k, lang)}（{round(r * 100)}%）" if ja else f"{_kw_label(k, lang)} ({round(r * 100)}%)") for k, r in sorted(tb.items(), key=lambda x: -x[1])) or ("なし" if ja else "none")
    if ja:
        return ('<details class="tj-rule" open><summary>キーワードの選び方（一般論）</summary>'
                '<p>キーワードには、論文によって使ったり使わなかったりする<b>「分かれ目のことば」</b>を選びます。どの論文にも共通する<b>「前提のことば」</b>は、論文の違いを表さないので、つながりに使いません（教材「手品師」つながりマップと同じ考え方です）。</p>'
                f'<h4>分かれ目のことば（ことばのグループ）</h4><ul>{groups}</ul><h4>前提のことば（つながりに使わない）</h4><ol>'
                '<li><b>論文を集めた条件</b>：研究所の理事・監事の、教育学の論文であること（いまは宮本浩紀の論文）。「教育」「学校」「子ども」「授業」のような広いことばは、はじめからキーワードにしていません。</li>'
                f'<li><b>制度・行政のことば</b>：{esc(lab(["mext", "cos", "usdoe"]))}。</li>'
                f'<li><b>どの論文にも出てくる広いことば</b>：{esc(lab(["us_ed", "japan"]))}。</li>'
                f'<li><b>この論文群の定番</b>：本文を読めた論文（{len(full)}本）の{round(TEIBAN * 100)}%以上に出てくることば。いまは {esc(pd)}。</li>'
                '</ol><p class="tj-note">前提のことばも数えています（「ことばを入れる」で探せます）。本文がオンラインで公開されていない論文は、題名と副題のことばだけで数えています。</p></details>')
    return ('<details class="tj-rule" open><summary>How keywords are chosen (general rules)</summary>'
            '<p>Keywords are <b>words that divide the papers</b>: words some papers use and others do not. <b>Shared premises</b>, which every paper has in common, say nothing about how papers differ, so they are not used for links (the same rules as the “The Magician” lesson-plan map).</p>'
            f'<h4>Dividing words (keyword groups)</h4><ul>{groups}</ul><h4>Shared premises (not used for links)</h4><ol>'
            '<li><b>What the papers were gathered by</b>: education papers by the institute’s directors and auditor (for now, Hiroki Miyamoto’s). Broad words such as education, school, children and lessons were never made keywords.</li>'
            f'<li><b>Words from the system and government</b>: {esc(lab(["mext", "cos", "usdoe"]))}.</li>'
            f'<li><b>Broad words found in almost every paper</b>: {esc(lab(["us_ed", "japan"]))}.</li>'
            f'<li><b>Standard features of these papers</b>: words found in {round(TEIBAN * 100)}% or more of the {len(full)} papers we could read in full. Now: {esc(pd)}.</li>'
            '</ol><p class="tj-note">Premise words are still counted (you can search them with “Type a word”). Papers whose full text is not online are counted from their titles and subtitles only.</p></details>')


def stage_controls(u, nkw, legend, modes_label, esc):
    """マップの上の操作（モードの切りかえ・自動で見つける・ことばを入れる・別の宇宙・全画面）。「手品師」マップの試作でも使う"""
    return f'''<div class="rmap-top"><div class="rmap-modes" role="group" aria-label="{esc(modes_label)}"><button type="button" data-mode="auto" aria-pressed="true">{esc(u["mode_auto"])}</button><button type="button" data-mode="word" aria-pressed="false">{esc(u["mode_word"])}</button></div>
<p class="rmap-hint">{esc(u["hint"])}</p><p class="rmap-count"><b data-n="kw">0</b><span> / {nkw} {esc(u["kw"])}</span><span class="sep">・</span><b data-n="pair">0</b><span data-n="pairtot"> {esc(u["pairs"])}</span></p></div>
<div class="rmap-ctrl"><button type="button" data-act="auto" aria-pressed="false">▶ {esc(u["auto"])}</button><button type="button" data-act="all">{esc(u["all"])}</button><button type="button" data-act="reset">{esc(u["reset"])}</button></div>
<form class="rmap-word" hidden><label class="rmap-vh" for="rmap-q">{esc(u["q_label"])}</label><input id="rmap-q" name="q" type="search" enterkeyhint="go" autocomplete="off" maxlength="40" placeholder="{esc(u["ph"])}"><button type="submit">{esc(u["submit"])}</button><button type="button" data-act="reset" class="sub">{esc(u["reset"])}</button></form>
<ul class="rmap-legend">{legend}</ul>
<a class="rmap-go" hidden target="_blank" rel="noopener"></a>
<button type="button" class="rmap-warp" hidden></button>
<button type="button" class="rmap-fs" hidden aria-label="{esc(u["fs"])}" title="{esc(u["fs"])}" aria-pressed="false">{_FS_ICON}</button>
<p class="rmap-toast" aria-hidden="true"></p></div>
<aside class="rmap-panel" hidden></aside>'''


def _map_page(lang, H, C):
    ja = lang == "ja"
    t = TXT[lang]
    j = H.jp if ja else H.esc
    data = map_data(lang)
    path = PATHS[lang][1]
    alt = PATHS["en" if ja else "ja"][1]
    lead = "<br>".join(j(x) for x in t["m_lead"])
    body = H.phero(lang, t["m_en"], j(t["m_h1"]), lead, *MARK, t["m_crumbs"])
    legend = "".join(f'<li><i style="--k:{f["color"]}"></i>{H.esc(f["label"])}</li>' for f in data["fields"].values())
    plist = "".join(f'<li><button type="button" data-p="{p["id"]}"><b class="rp-no">{p["no"]}</b><i style="--k:{p["color"]}"></i><b>{H.esc(p["short"])}</b><small>{p["year"]}</small></button>'
                    + (f'<a class="lk" href="{H.esc(p["go"]["url"])}" target="_blank" rel="noopener" title="{H.esc(p["go"]["label"])}" aria-label="{H.esc(p["go"]["label"])}（{H.esc(p["short"])}）">'
                       f'{_LK_ICON[p["go"]["kind"]]}<span>{_lk_chip(p["go"]["chip"], H.esc)}</span></a>' if p["go"] else "") + '</li>'
                    for p in data["papers"])
    how = "".join(f"<li>{j(x.format(k=len(data['keywords'])))}</li>" for x in t["m_how"])
    u = t["ui"]
    body += f'''<section class="rmap-band"><div class="wrap">
<div class="rmap" id="rmap">
<div class="rmap-stage"><canvas role="img" aria-label="{H.esc(t["m_canvas"])}"></canvas>
{stage_controls(u, len(data["keywords"]), legend, t["m_modes"], H.esc)}
</div>
<p class="rmap-rotate">{j(t["m_rotate"])}</p>
<noscript><p class="rmap-nos">{j(t["noscript"])}</p></noscript>
</div></section>
<section class="band rmap-below-band"><div class="wrap">
<div class="rmap-below">
<div><h2>{j(t["m_papers_h"])}</h2><ul class="rmap-papers">{plist}</ul></div>
<div><h2>{j(t["m_log_h"])}</h2><ol class="rmap-log" aria-live="polite"><li class="empty">{j(t["m_log_empty"])}</li></ol></div>
</div>
<div class="rmap-stars" data-starbox hidden><h2>{j(t["m_star_h"])}</h2><p>{j(t["m_star_p"])}</p><ol class="rmap-starlist"></ol>{star_method(lang, "論文" if lang == "ja" else "paper", False, bridge=False, kwstar=True)}</div>
{kw_rule_box(lang, keyword_counts(), _connective(keyword_counts()), H.esc)}
<div class="rmap-ext" data-extbox hidden><h2>{j(t["m_ext_h"])}</h2><p>{j(t["m_ext_lead"])}</p><ol class="rmap-extlist" aria-live="polite"></ol></div>
<div class="rs-how"><h3>{j(t["m_how_h"])}</h3><ul>{how}</ul></div>
<p class="xback"><a class="more" href="{PATHS[lang][0]}">{j(t["m_back"])}</a></p>
</div></section>
<script type="application/json" id="rmap-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="/assets/research.js?v={H.ASSET_V["research.js"]}" defer></script>'''
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": t["m_h1"], "url": C.SITE_URL + path, "inLanguage": lang,
          "description": t["m_desc"], "isPartOf": {"@type": "WebPage", "url": C.SITE_URL + PATHS[lang][0]},
          "about": [{"@id": C.SITE_URL + "/research.html#" + p["id"]} for p in PAPERS]}
    # マップに描かれているキーワード（2本以上の論文に出てくることば）。絵（canvas）の中身を、検索・AI にも読めるように（2026年12月26日）
    terms = []
    for k, kw in data["keywords"].items():
        ps = [q for q in data["papers"] if q["kw"].get(k)]
        if len(ps) >= 2:
            names = ("、" if ja else "; ").join(q["short"] for q in ps)
            terms.append({"@type": "DefinedTerm", "name": kw["label"],
                          "description": (f"{len(ps)}本の論文に出てくることば（{names}）" if ja else f"Appears in {len(ps)} papers ({names})")})
    kws = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": C.SITE_URL + path + "#keywords",
           "name": "論文をつなぐキーワード" if ja else "Keywords that link the papers", "hasDefinedTerm": terms}
    return dict(path=path, alt=alt, title=t["m_title"], desc=t["m_desc"], body=body, crumbs=t["m_crumbs"], ld=[H.ld_org(lang), ld, kws])


def pages(lang, H, C):
    return [_list_page(lang, H, C), _map_page(lang, H, C)]


def member_papers(mid):
    """役員紹介ページで「研究業績」へのリンクを出すかどうか（その役員の論文がここにあるか）。"""
    return any(a[2] == mid for p in PAPERS for a in p["authors"])
