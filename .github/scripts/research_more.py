"""研究業績：researchmap（https://researchmap.jp/airu/published_papers）をもとに 2026年12月27日に足した論文（ご依頼）。

research.py の PAPERS に足して使う。書き方は research.py の PAPERS と同じ（ただし summary は本文を読めた論文だけ）。
- 本文は、大学のリポジトリ（茨城大学学術情報リポジトリ ROSE、信州豊南短期大学リポジトリ）で公開されている PDF から読み、
  キーワードの回数とことばの索引だけを作った（本文のファイルはリポジトリに入れない）。
- オンラインで本文が公開されていない論文は、題名・掲載誌の情報だけを載せ、要旨は書かない（読んでいない中身を書かないため）。
  そのような論文のつながりは、題名と副題のことばからだけ数える（マップでは「題名だけ」と表示し、中心文献にはしない）。
- 著者のうち、研究所の役員（content.py の MEMBERS）にはリンクが付く。役員でない共著者は、英語版でも原文の表記のまま。
"""

M = ("宮本浩紀", "Hiroki Miyamoto", "miyamoto")
U = ("打越正貴", "Masaki Uchikoshi", "uchikoshi")
I = ("今泉友里", "Yuri Imaizumi", "imaizumi")


def a(*names):
    """役員でない共著者（英語版も原文の表記）"""
    return [(n, n, "") for n in names]


ROSE = "https://rose-ibadai.repo.nii.ac.jp"
HONAN = "https://honan.repo.nii.ac.jp"
CIR = "https://cir.nii.ac.jp/crid/"

J_JISSEN = dict(journal_ja="茨城大学教育実践研究", soc_ja="", journal_en="Ibaraki University Journal of Educational Practice", soc_en="")
J_KIYO = dict(journal_ja="茨城大学教育学部紀要（教育科学）", soc_ja="",
              journal_en="Bulletin of the College of Education, Ibaraki University (Educational Sciences)", soc_en="")
J_CENTER = dict(journal_ja="茨城大学全学教職センター研究論集", soc_ja="",
                journal_en="Research Papers of the Center for Teacher Education, Ibaraki University", soc_en="")
J_CENTER_R = dict(journal_ja="茨城大学全学教職センター研究報告", soc_ja="",
                  journal_en="Research Report of the Center for Teacher Education, Ibaraki University", soc_en="")
J_GAKKO = dict(journal_ja="学校教育実践研究論集", soc_ja="", journal_en="Gakkō Kyōiku Jissen Kenkyū Ronshū (school practice research papers)", soc_en="")
J_HONAN = dict(journal_ja="信州豊南短期大学紀要", soc_ja="", journal_en="Bulletin of Shinshu Honan Junior College", soc_en="")
J_WSOC = dict(journal_ja="早稲田大学教育学会紀要", soc_ja="早稲田大学教育学会",
              journal_en="Bulletin of the Waseda University Society of Education", soc_en="Waseda University Society of Education")
J_KASUMI = dict(journal_ja="令和5年度かすみがうら市小中一貫教育の歩み", soc_ja="かすみがうら市教育委員会",
                journal_en="Integrated Elementary and Lower Secondary Education in Kasumigaura City, FY2023", soc_en="Kasumigaura City Board of Education")


def P(id, date, kind, field, authors, title_ja, sub_ja, title_en, sub_en, J, vol, pages, short_ja, short_en, links,
      also=(), summary_ja="", summary_en="", src="本文", note_ja="", note_en=""):
    vol_ja = (f"第{vol}号" if vol and vol.isdigit() and len(vol) < 4 else (f"{vol}年度" if vol else ""))
    vol_en = (f"No. {vol}" if vol and vol.isdigit() and len(vol) < 4 else (f"FY{vol}" if vol else ""))
    return dict(id=id, date=date, kind=kind, field=field, also=list(also), authors=authors, note_ja=note_ja, note_en=note_en,
                title_ja=title_ja, sub_ja=sub_ja, title_en=title_en, sub_en=sub_en, en_official=False, **J,
                vol_ja=vol_ja, vol_en=vol_en, pages=pages, short_ja=short_ja, short_en=short_en,
                summary_ja=summary_ja, summary_en=summary_en, links=links, src=src, added="researchmap")


def rose(rid, f):
    return [("pdf", f"{ROSE}/record/{rid}/files/{f}"), ("repo", f"{ROSE}/records/{rid}")]


def honan(rid, f):
    return [("pdf", f"{HONAN}/record/{rid}/files/{f}"), ("repo", f"{HONAN}/records/{rid}")]


def cinii(crid):
    return [("cinii", CIR + crid)]


T = "題名"  # 本文がオンラインで公開されていない論文

PAPERS_MORE = [
    P("schank-script-2026", "2026-08-03", "kiyo", "learn", a("出羽拓真") + [M],
      "シャンクのスクリプト理論に基づく知識の実践的活用", "中学校外国語科における生徒の経験を踏まえたシミュレーション型授業の提案",
      "Putting Knowledge to Work with Schank’s Script Theory", "A Simulation-Based Lesson Built on Students’ Experiences in Lower Secondary English",
      J_JISSEN, "45", "56–68", "スクリプト理論と外国語の授業", "Script theory in English lessons", [], src=T),
    P("expression-evaluation-2026", "2026-08-03", "kiyo", "learn", a("佐藤雄紀") + [M],
      "教育目標論の整理に基づく表現活動評価モデルの提案", "音のイメージを言葉・視覚・身体へ変換する学習活動の意義に注目して",
      "An Assessment Model for Expressive Activities Based on Theories of Educational Objectives", "Turning Images of Sound into Words, Pictures and Movement",
      J_JISSEN, "45", "42–55", "表現活動の評価モデル", "Assessing expressive activities", [], also=("teach",), src=T),
    P("off-ct-2026", "2026-03-04", "kiyo", "teach", [M, U, I] + a("辻中勝輝", "宮田祐大"),
      "教職キャリアの橋渡し期における学び続ける教師としての基礎能力獲得とその変容",
      "教職大学院の正規カリキュラムとOff-CT（Off the Curriculum Training）プログラムの連関を通して",
      "Building the Foundations of Lifelong Learning as a Teacher at the Bridge into the Profession",
      "Linking the Professional Graduate School Curriculum with the Off-CT (Off the Curriculum Training) Program",
      J_JISSEN, "44", "342–357", "教職大学院と学び続ける教師", "Becoming a teacher who keeps learning", [], src=T),
    P("triadic-lesson-2026", "2026-03-04", "kiyo", "moral", [M] + a("安暁彦", "大久保こころ", "菊池将太", "今野大生", "額賀浩司", "古屋美咲"),
      "授業の三項関係からみた道徳科の授業づくりの比較分析", "内容項目と読み物資料と子ども、各優先順位に関する院生模擬授業実践者ごとの違い",
      "Comparing How Moral Lessons Are Designed Through the Lesson Triangle",
      "How Graduate Students Giving Practice Lessons Rank the Value Item, the Reading Material and the Children",
      J_JISSEN, "44", "327–341", "三項関係からみた道徳の授業づくり", "The lesson triangle in moral lessons", [], also=("teach",), src=T),
    P("abstract-concepts-2026", "2026-03-04", "kiyo", "moral", a("菊池将太") + [M],
      "学習言語を意識した抽象概念理解のための支援枠組みの構築", "道徳科の授業で活用し得る各アプローチの提示とその整理",
      "A Framework for Supporting the Understanding of Abstract Concepts with Academic Language in Mind",
      "Approaches That Can Be Used in Moral Education Lessons",
      J_JISSEN, "44", "241–253", "抽象概念の理解を支える", "Supporting abstract concepts", [], also=("learn",), src=T),
    P("storytelling-2026", "2026-01-31", "other", "learn", [M],
      "知識の相互共有に関する心理学的考察", "ストーリーテリングを通じた自己開示を手立てとして",
      "A Psychological Study of Sharing Knowledge with One Another", "Self-Disclosure Through Storytelling",
      J_GAKKO, "4", "39–50", "ストーリーテリングと知識の共有", "Sharing knowledge through stories", cinii("1520589375760946304"), src=T),
    P("autonomous-questions-2026", "2026-01-31", "other", "learn", [M],
      "認知発達上の障壁解消を促進する児童生徒による自律的問いの研究", "問いの種別とその効果発現の条件解明に着目して",
      "Students’ Own Questions as a Way Past Barriers in Cognitive Development", "Types of Questions and the Conditions Under Which They Work",
      J_GAKKO, "4", "27–37", "子どもが自ら立てる問い", "Questions students ask themselves", cinii("1520870850737633536"), src=T),
    P("creativity-music-2026", "2026-01-13", "kiyo", "teach", a("佐藤雄紀") + [M],
      "学校教育における創造性育成に関する研究", "創造性研究の動向把握に基づく小学校音楽科におけるモデル授業の提案",
      "Fostering Creativity in School Education", "A Model Elementary Music Lesson Based on Trends in Creativity Research",
      J_JISSEN, "44", "117–130", "創造性を育てる音楽の授業", "Creativity in music lessons", [], also=("learn",), src=T),
    P("study-log-2025", "2025-03", "other", "teach", [M],
      "2020年代の学校教育が目指す子供の「個」の姿", "「学習履歴」（「スタディ・ログ」）記載事項の選定に係る今後の在り方",
      "The Individual Child That School Education Aims for in the 2020s", "Choosing What to Record in Learning Histories (Study Logs)",
      J_GAKKO, "3", "27–37", "スタディ・ログと子どもの「個」", "Study logs and the individual child", cinii("1010869680184696321"), src=T),
    P("hanasaki-yama-2025", "2025-03", "kiyo", "moral", [M] + a("小林伸彦", "石井孝典", "生井沢慎之助", "齊藤優介"),
      "発問の工夫・精選を通じた「感動，畏敬の念」の理解の支援", "小学校道徳科における「花さき山」を活用した模擬授業の分析を通じて",
      "Supporting the Understanding of “Awe and Being Moved” Through Well-Chosen Questions",
      "An Analysis of Practice Lessons Using “Hanasaki-yama” in Elementary Moral Education",
      J_CENTER, "2024", "155–169", "「花さき山」の模擬授業", "Practice lessons on “Hanasaki-yama”", cinii("1010869680184696330"), src=T),
    P("hikigaeru-roba-2025", "2025-03", "kiyo", "moral", [M] + a("小林伸彦", "宮田祐大", "田辺虎大", "辻中勝輝"),
      "教材批判の視点を生かした「生命の尊さ」の探究", "小学校道徳科における「ヒキガエルとロバ」の模擬授業の分析を通じて",
      "Exploring “the Preciousness of Life” with a Critical Eye on the Material",
      "An Analysis of Practice Lessons Using “The Toad and the Donkey” in Elementary Moral Education",
      J_CENTER, "2024", "124–139", "「ヒキガエルとロバ」の模擬授業", "Practice lessons on “The Toad and the Donkey”", cinii("1010869680184696324"), src=T),
    P("naita-akaoni-2025", "2025-03", "kiyo", "moral", [M] + a("小林伸彦", "金子佳奈", "大竹宗", "津﨑柊人"),
      "「ゆさぶり」の手法を活用した「友情，信頼」観の内包・外延の拡張", "小学校道徳科における「ないた赤おに」を活用した模擬授業の分析を通じて",
      "Widening the Meaning of “Friendship and Trust” with Challenging Questions",
      "An Analysis of Practice Lessons Using “The Red Ogre Who Cried” in Elementary Moral Education",
      J_CENTER, "2024", "140–154", "「ないた赤おに」の模擬授業", "Practice lessons on “The Red Ogre Who Cried”", cinii("1010869680184696325"), src=T),
    P("abstract-words-2025", "2025-03", "kiyo", "moral", a("金子聡") + [M],
      "言語活用困難児における抽象語理解支援のための論点整理", "自閉スペクトラム症研究の道徳科授業づくりへの援用",
      "Issues in Supporting the Understanding of Abstract Words When Using Language Is Hard",
      "Bringing Research on Autism Spectrum Disorder into Moral Lesson Design",
      J_CENTER, "2024", "110–123", "抽象語の理解を支える授業づくり", "Supporting abstract words in moral lessons", cinii("1010869680184696327"), also=("learn",), src=T),
    P("kasumigaura-2024", "2024-03-31", "other", "teach", [U, I, M],
      "主体的な学びを育む学習指導法の改善", "小中一貫教育を推進するための取り組みを通して",
      "Improving Teaching to Foster Self-Directed Learning", "Work to Advance Integrated Elementary and Lower Secondary Education",
      J_KASUMI, "", "63–73", "小中一貫教育と主体的な学び", "Self-directed learning across school stages", cinii("1010021218992116608"),
      src=T, note_ja="招待あり", note_en="Invited"),
    P("vygotsky-image-2024", "2024-03-06", "kiyo", "learn", [U, M] + a("武藤裕子", "鈴木陽子", "横田沙織", "小野美穂子", "井本真弓", "渡邊良江"),
      "特別支援学級児における言語上の学習障壁の解消", "ヴィゴツキー理論に基づくイメージを活用した思考と言葉の接合",
      "Easing Language Barriers to Learning in a Special Support Class", "Connecting Thought and Words Through Images, Based on Vygotsky",
      J_CENTER, "", "108–122", "イメージで思考と言葉をつなぐ", "Images that link thought and words", cinii("1010021218929697027"), src=T),
    P("image-debate-2023", "2023-08-31", "kiyo", "learn", [U, M],
      "学校教育における学習とイメージ研究史の結節点", "「イメージ論争」の帰結に着目して",
      "Where Learning in Schools Meets the History of Imagery Research", "What the “Imagery Debate” Left Behind",
      J_KIYO, "73", "527–540", "イメージ論争と学校の学び", "The imagery debate and school learning", rose(2000714, "RRI_20230077.pdf")),
    P("image-prehistory-2023", "2023-08-31", "kiyo", "learn", [M, U],
      "心理学におけるイメージ概念活用の前史", "イメージは知覚か概念か経験か？",
      "A Prehistory of the Concept of Image in Psychology", "Is an Image a Perception, a Concept or an Experience?",
      J_KIYO, "73", "541–553", "心理学のイメージ概念の前史", "Image in early psychology", rose(2000715, "RRI_20230078.pdf")),
    P("school-training-2023", "2023-08-31", "kiyo", "teach", [I, U, M],
      "視点を設定した授業研究中心の校内研修の成果と課題", "教員アンケート結果の経時的変化の分析を通して",
      "In-School Training Centred on Lesson Study with Set Viewpoints: Results and Issues", "Changes over Time in a Teacher Survey",
      J_KIYO, "73", "515–526", "視点を決めた校内研修", "Lesson study with set viewpoints", rose(2000713, "RRI_20230076.pdf")),
    P("image-concept-2023", "2023-03-10", "kiyo", "learn", [U, M],
      "授業におけるイメージ概念の活用に関する考察", "イメージと言葉の異同の把握を手がかりとして",
      "Using the Concept of Image in Lessons", "How Images and Words Are Alike and Different",
      J_KIYO, "72", "403–417", "授業でイメージを生かす", "Using images in lessons", rose(20215, "RRI_20220137.pdf")),
    P("career-education-2022", "2022-02-17", "kiyo", "teach", [M],
      "学校教育全体を通じた進路指導・キャリア教育の展開", "特別活動を柱とした教育課程の編成と運用に注目して",
      "Career Guidance and Career Education Across the Whole School", "A Curriculum Built Around Special Activities",
      J_CENTER_R, "", "307–318", "特別活動を柱にしたキャリア教育", "Career education through special activities", [], src=T),
    P("lesson-study-survey-2022", "2022-01-05", "kiyo", "teach", [I, U, M],
      "教員アンケートから見る校内授業研究の意義と課題", "",
      "What a Teacher Survey Shows About In-School Lesson Study", "Its Value and Issues",
      J_CENTER_R, "", "163–170", "教員アンケートと校内授業研究", "A teacher survey on lesson study", [], src=T),
    P("image-thinking-2022", "2022-01", "kiyo", "learn", [U, M],
      "子どもの思考過程におけるイメージのはたらき", "",
      "The Role of Images in Children’s Thinking", "",
      J_KIYO, "71", "529–546", "子どもの思考とイメージ", "Images in children’s thinking", rose(20012, "kyoiku_kk_71 (39).pdf")),
    P("child-assessment-2021", "2021-11", "kiyo", "moral", [M],
      "子ども主体の評価に基づく思考・理解の深化", "「指導と評価の一体化」を踏まえた小学校道徳科の授業デザイン",
      "Deepening Thinking and Understanding Through Assessment Led by Children",
      "Designing Elementary Moral Lessons That Join Teaching and Assessment",
      J_CENTER_R, "", "135–150", "子どもが主体の評価", "Assessment led by children", cinii("1010857593592154496"), src=T),
    P("thinking-guidance-2021", "2021-01", "kiyo", "learn", [U, M],
      "子どもの思考指導に関する研究", "思考過程におけるイメージと概念の相互関係に着目して",
      "Guiding Children’s Thinking", "How Images and Concepts Interact in the Thinking Process",
      J_KIYO, "70", "471–485", "イメージと概念の行き来", "How images and concepts interact", rose(18979, "20200094.pdf")),
    P("literacy-wac-2021", "2021-01", "kiyo", "read", [M, U],
      "認知科学の視点からみたリテラシー教育の展望", "Writing Across the Curriculumにおける理論と実践の統合",
      "Literacy Education from the Viewpoint of Cognitive Science", "Bringing Theory and Practice Together in Writing Across the Curriculum",
      J_KIYO, "70", "507–520", "Writing Across the Curriculum", "Writing Across the Curriculum", rose(18981, "20200096.pdf"), also=("learn",)),
    P("regret-1-2020", "2020-10", "kiyo", "moral", [M],
      "「後悔」とは何か（1）", "道徳読み物教材「卒業文集最後の二行」の分析を通じて",
      "What Is Regret? (1)", "An Analysis of the Moral Reading Material “The Last Two Lines in the Graduation Anthology”",
      J_JISSEN, "39", "289–304", "「後悔」とは何か（1）", "What is regret? (1)", rose(18878, "20200024.pdf")),
    P("regret-2-2020", "2020-10", "kiyo", "moral", [M],
      "「後悔」とは何か（2）", "道徳読み物教材「足袋の季節」の分析を通じて",
      "What Is Regret? (2)", "An Analysis of the Moral Reading Material “The Season of Tabi Socks”",
      J_JISSEN, "39", "305–318", "「後悔」とは何か（2）", "What is regret? (2)", rose(18879, "20200025.pdf")),
    P("kangae-giron-2020", "2020-10", "kiyo", "moral", [M],
      "「考え、議論する道徳」への「質的転換」の成立過程", "公的文書に用いられた道徳教育諸概念の整理を手がかりとして",
      "How the “Qualitative Shift” to “Moral Education That Thinks and Discusses” Came About",
      "Sorting Out the Moral Education Terms Used in Official Documents",
      J_JISSEN, "39", "319–331", "「考え、議論する道徳」への転換", "The shift to thinking and discussing", rose(18880, "20200026.pdf")),
    P("tokumoku-2020", "2020-10", "kiyo", "moral", [M],
      "改めて道徳教育における「徳目主義」批判とは何だったのか", "宇佐美・藤田論争の分析を通じて",
      "What Was the Critique of “Virtue-List Teaching” in Moral Education, Really?", "An Analysis of the Usami–Fujita Debate",
      J_JISSEN, "39", "333–345", "「徳目主義」批判と宇佐美・藤田論争", "The Usami–Fujita debate", rose(18881, "20200027.pdf"), also=("history",)),
    P("yusaburi-2020", "2020-10", "kiyo", "teach", [U, M, I] + a("栗原秀雄"),
      "「学びに向かう力」を育む学習指導の在り方", "「ゆさぶり」を活用した中学校における授業実践の分析",
      "Teaching That Builds the Drive to Learn", "An Analysis of Lower Secondary Lessons That Use Challenging Questions (Yusaburi)",
      J_JISSEN, "39", "259–274", "「ゆさぶり」で学びに向かう力を", "Challenging questions and the drive to learn", rose(18876, "20200022.pdf")),
    P("bullying-problem-solving-2019", "2019-10", "kiyo", "moral", [M],
      "道徳教育におけるいじめの問題の対応", "「問題解決的な学習」のプロセスと実施上の課題",
      "Responding to Bullying in Moral Education", "The Process of Problem-Solving Learning and Issues in Practice",
      J_JISSEN, "38", "223–233", "いじめと問題解決的な学習", "Bullying and problem-solving learning", rose(18148, "20190046.pdf"), also=("bully",)),
    P("evidence-character-2019", "2019-08", "kiyo", "us", [M],
      "アメリカにおける効果測定制度の運用と実態", "「エビデンスに基づく人格教育」の特質と課題",
      "How Programme Evaluation Works in Practice in the United States", "Features and Issues of “Evidence-Based Character Education”",
      J_KIYO, "69", "463–477", "エビデンスに基づく人格教育", "Evidence-based character education", rose(18751, "20190102.pdf")),
    P("william-james-2019", "2019-03", "kiyo", "history", [M],
      "基礎づけ主義哲学の転換期における人間観と世界観", "寄る辺なき時代に対するウィリアム・ジェイムズの思想",
      "Views of Humanity and the World at the Turning Point of Foundationalist Philosophy", "William James’s Thought for an Age Without Firm Ground",
      J_HONAN, "36", "37–59", "ウィリアム・ジェイムズの思想", "The thought of William James", honan(2000129, "横04_P37-P59 宮本_36号.pdf")),
    P("curriculum-history-2018", "2018-03", "kiyo", "history", [M],
      "戦後教育史における改訂学習指導要領の位置づけ", "資質・能力及びその育成に資する教育方法の歴史的変遷",
      "The Revised Course of Study in the History of Postwar Education", "How Views of Competencies and the Methods That Build Them Have Changed",
      J_HONAN, "35", "15–37", "戦後教育史と学習指導要領", "The Course of Study in postwar history", honan(378, "紀要35号_宮本先生2017_横P15-P37.pdf"), also=("teach",)),
    P("teaching-practice-2017", "2017-03", "kiyo", "teach", [M],
      "各養成校における教育実習指導の共通性と多様性", "幼稚園教員に求められる資質能力の具体的把握を目的として",
      "What Teacher Training Colleges Share and Where They Differ in Guiding Practice Teaching",
      "Toward a Concrete Picture of the Qualities Kindergarten Teachers Need",
      J_HONAN, "34", "57–78", "幼稚園の教育実習指導", "Guiding kindergarten practice teaching", honan(363, "34-7-hirokimiyamoto.pdf")),
    P("kindergarten-moral-2016", "2016-03", "kiyo", "moral", [M],
      "幼小の連携・接続を踏まえた今後の道徳教育政策の方向性", "",
      "Where Moral Education Policy Should Go, Given the Link Between Kindergarten and Elementary School", "",
      J_HONAN, "33", "39–50", "幼小の接続と道徳教育政策", "Moral education across kindergarten and school", honan(372, "33-5-hirokimiyamoto.pdf")),
    P("self-psychology-2015", "2015-03", "kiyo", "learn", [M],
      "子どもにおける「自己」の働き", "20世紀心理学史の回顧と発達心理学研究の展望を踏まえて",
      "The Workings of the “Self” in Children", "A Look Back at 20th-Century Psychology and Ahead in Developmental Research",
      J_HONAN, "32", "45–63", "子どもの「自己」の働き", "The self in children", honan(348, "32-5-hirokimiyamoto.pdf"), also=("history",)),
    P("postwar-moral-2013", "2013", "journal", "history", [M],
      "戦後日本教育史における道徳教育の特質", "社会科創設から「道徳の時間」特設に注目して",
      "Features of Moral Education in Postwar Japanese Educational History", "From the Founding of Social Studies to the Special Moral Education Period",
      J_WSOC, "15", "9–16", "戦後の道徳教育の歴史", "Moral education in postwar Japan", cinii("1520853832676740608"), also=("moral",), src=T),
    P("service-learning-tokkatsu-2012", "2012", "journal", "us", [M],
      "特別活動論からみたサービス・ラーニングに関する一考察", "キャリア発達を促すリフレクションの特質に着目して",
      "Service-Learning Seen from the Theory of Special Activities", "Reflection That Supports Career Development",
      J_WSOC, "14", "163–169", "特別活動とサービス・ラーニング", "Special activities and service-learning", cinii("1520853832210406016"), also=("teach",), src=T),
    P("us-moral-practice-2011", "2011", "journal", "us", [M],
      "アメリカにおける道徳教育の実践", "道徳教育の変遷における人格教育(character education)の位置づけに着目して",
      "Moral Education in Practice in the United States", "Where Character Education Stands in the History of Moral Education",
      J_WSOC, "13", "57–63", "アメリカの道徳教育の実践", "Moral education practice in the U.S.", cinii("1520853834079394304"), src=T),
    P("great-debate-2010", "2010", "journal", "read", [M],
      "アメリカの国語教育における\"The Great Debate\"の歴史的展開", "伝統的な教育とホール・ランゲージの比較",
      "The History of “The Great Debate” in American Reading Education", "Traditional Instruction Compared with Whole Language",
      J_WSOC, "12", "189–195", "\"The Great Debate\"", "“The Great Debate”", cinii("1520853833981595264"), also=("us",), src=T),
    P("durkheim-2009", "2009", "journal", "history", [M],
      "子どもの道徳性育成における段階的区別", "デュルケームの示した道徳性の三要素の考察を通じて",
      "Stages in Fostering Children’s Morality", "A Study of Durkheim’s Three Elements of Morality",
      J_WSOC, "11", "143–148", "デュルケームと道徳性の三要素", "Durkheim’s three elements of morality", cinii("1520853834378319616"), also=("moral",), src=T),
]

# 要旨（本文を読めた論文だけ。研究所がまとめたもの）
SUMMARIES = {
    "image-debate-2023": ("学校教育でイメージがどう研究されてきたかと、心理学・認知科学の「イメージ論争」が残したものを整理し、学校の学びの中にイメージをどう位置づけるかを考えた論文。",
                          "Traces how images have been studied in school education and what the “imagery debate” in psychology and cognitive science left behind, and considers where images belong in school learning."),
    "image-prehistory-2023": ("ロック、ヒューム、サルトルらの哲学から心理学まで、イメージが知覚・観念・経験のどれとして扱われてきたかをたどり、イメージという概念の前史を整理した論文。",
                              "Follows how the image was treated — as perception, idea or experience — from Locke, Hume and Sartre to psychology, mapping the prehistory of the concept."),
    "school-training-2023": ("ある市の小中一貫教育の取り組みの中で、視点を決めて行った授業研究中心の校内研修について、教員アンケートの経年の変化から成果と課題を分析した論文。",
                             "Analyzes in-school training centered on lesson study with set viewpoints, within one city’s integrated elementary and lower secondary program, through changes over time in a teacher survey."),
    "image-concept-2023": ("学校教育で広く使われてきた「イメージ」ということばについて教育学者の議論を検討し、イメージと言葉の重なりと違いから、授業での生かし方を考えた論文。",
                           "Examines how educators have used the word “image”, and from how images and words overlap and differ, considers how to use images in lessons."),
    "image-thinking-2022": ("思考の過程でイメージが果たす役割を、記号・シンボルの理論（ランガーなど）や宇佐美寛の議論を手がかりに考察した論文。",
                            "Considers what images do in children’s thinking, drawing on theories of signs and symbols (such as Langer’s) and on Hiroshi Usami."),
    "thinking-guidance-2021": ("子どもの思考・理解を言語化されたものだけで捉える見方を問い直し、思考の過程でイメージと概念がどう行き来するかから、思考の指導のあり方を考えた論文。",
                               "Questions judging children’s thinking only by what they put into words, and looks at how images and concepts interact in thinking to suggest ways of guiding it."),
    "literacy-wac-2021": ("アメリカの Writing Across the Curriculum（教科を横断して書く力を育てる取り組み）を取り上げ、文章を書く過程の認知科学のモデル（エミグなど）と実践の結びつきから、リテラシー教育の展望を示した論文。",
                          "Examines Writing Across the Curriculum in the U.S., linking cognitive models of the writing process (such as Emig’s) with classroom practice, and outlines prospects for literacy education."),
    "regret-1-2020": ("道徳の読み物教材「卒業文集最後の二行」を、いじめの加害と後悔・謝罪の観点から読み解き、「後悔」とは何かを授業づくりのために考えた論文。",
                      "Reads the moral material “The Last Two Lines in the Graduation Anthology”, a story about bullying, through regret and apology, to ask what regret is and how lessons might take it up."),
    "regret-2-2020": ("読み物教材「足袋の季節」を、内容項目が現実の出来事を抽象化したものであることに注意しながら、本文に書かれた事実と推測を分けて読み解き、後悔の意味を考えた論文。",
                      "Reads “The Season of Tabi Socks” by separating facts in the text from inferences, keeping in mind that value items abstract real events, to consider what regret means."),
    "kangae-giron-2020": ("「考え、議論する道徳」への「質的転換」が、審議会の議事録などの公的文書の中でどのように成り立ったかを、「道徳的実践力」「内面的資質」などの概念の整理からたどった論文。",
                          "Traces how the “qualitative shift” to moral education that thinks and discusses took shape in official documents and council minutes, by sorting out terms such as “moral practical ability” and “inner qualities”."),
    "tokumoku-2020": ("道徳教育で続いてきた「徳目主義」批判を、宇佐美寛と藤田氏の論争の分析から問い直し、価値を表すことば（徳目）を授業でどう扱うべきかを考えた論文。",
                      "Revisits the long-running critique of “virtue-list teaching” through the debate between Hiroshi Usami and Fujita, asking how words that name virtues should be handled in lessons."),
    "yusaburi-2020": ("中学校の校内研修で行った授業（理科の酸化の授業など）を分析し、「ゆさぶり」の発問が、生徒の学びに向かう力をどう引き出すかを考えた論文。",
                      "Analyzes lessons from a lower secondary school’s in-school training (such as a science lesson on oxidation) to see how challenging questions (yusaburi) draw out students’ drive to learn."),
    "bullying-problem-solving-2019": ("道徳教育に期待されるいじめの問題への対応を、学習指導要領の枠組みと「問題解決的な学習」のプロセスから整理し、実施するうえでの課題を示した論文。",
                                      "Sorts out what moral education is expected to do about bullying, using the Course of Study framework and the process of problem-solving learning, and sets out issues in practice."),
    "evidence-character-2019": ("アメリカの What Works Clearinghouse などの効果測定の制度を取り上げ、「エビデンスに基づく人格教育」がどのように運用され、どんな特質と課題をもつかを考察した論文。",
                                "Examines U.S. systems for evaluating programs, such as the What Works Clearinghouse, and how “evidence-based character education” works in practice, with its features and limits."),
    "william-james-2019": ("都市化と工業化が進む19世紀のアメリカに生きたウィリアム・ジェイムズの思想を、哲学史を気質の衝突として見る見方、プラグマティズム、宗教的経験の議論からたどり、その人間観と世界観を考察した論文。",
                           "Explores how William James, who lived through 19th-century America’s urbanization, saw humanity and the world, through his idea of philosophy as a clash of temperaments, his pragmatism and his work on religious experience."),
    "curriculum-history-2018": ("2017年の学習指導要領の改訂を、戦後の経験主義と系統主義の教育観の移り変わりの中に位置づけ、資質・能力とそれを育てる教育方法の歴史的な変化をたどった論文。",
                                "Places the 2017 Course of Study revision within postwar shifts between experience-based and discipline-based views of education, tracing how ideas of competencies and the methods that build them have changed."),
    "teaching-practice-2017": ("幼稚園教員を養成する学校が行う教育実習の指導を比べ、共通点と違いから、幼稚園教員に求められる資質能力を具体的に捉えることをめざした論文。",
                               "Compares how colleges that train kindergarten teachers guide practice teaching, and from what they share and where they differ, seeks a concrete picture of the qualities kindergarten teachers need."),
    "kindergarten-moral-2016": ("教育基本法の改正や幼稚園教育要領の改訂のあとの幼児教育政策を整理し、幼稚園と小学校の連携・接続をふまえた道徳教育政策の方向性を考えた論文。",
                                "Reviews early childhood education policy since the revised Basic Act on Education and kindergarten guidelines, and considers where moral education policy should go given the link between kindergarten and elementary school."),
    "self-psychology-2015": ("20世紀の心理学が人間を受け身の存在と能動的な存在のどちらと見てきたかを、フロイト、行動主義、ゲシュタルト心理学などからたどり、子どもの「自己」の働きを考える手がかりを示した論文。",
                             "Traces whether 20th-century psychology saw people as passive or active — through Freud, behaviorism and Gestalt psychology — and draws clues for thinking about the self in children."),
}
for _p in PAPERS_MORE:
    if _p["id"] in SUMMARIES:
        _p["summary_ja"], _p["summary_en"] = SUMMARIES[_p["id"]]
