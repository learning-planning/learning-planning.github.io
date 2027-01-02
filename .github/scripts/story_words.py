"""どの教材のマップにも使うことば・訳（story_map.py が使う）。教材だけのことばは stories/<slug>.py の WORDS に書く。"""
TYPE_JA = {"board": "文部科学省・教育委員会・教育センター", "school": "公立学校", "fuzoku": "大学の附属学校", "company": "教科書会社・教育出版社など", "univ": "大学・研究者・学会", "group": "研究会・団体"}
TYPE_EN = {"board": "Ministry, boards of education & education centers", "school": "Public schools", "fuzoku": "University-affiliated schools",
           "company": "Textbook & education publishers", "univ": "Universities, researchers & societies", "group": "Study groups & associations"}
KIND_EN = {"指導案": "Lesson plan", "実践報告": "Practice report", "指導資料集": "Collection of teaching guides", "教師用指導書": "Teacher’s guide", "雑誌記事": "Magazine article",
           "研究論文": "Research paper", "研究報告書の要旨": "Research report summary", "解説・コラム": "Commentary or column", "座談会": "Round-table talk", "書評": "Book review"}
GRADE_EN = {"": "", "小学校": "Elementary", "中学校": "Junior high", "小・中学校": "Elementary & junior high", "低学年": "Grades 1–2", "中学年": "Grades 3–4", "高学年": "Grades 5–6",
            "特別支援学校": "Special needs school", "高校": "High school", "大学": "University"}
GRADE_EN.update({f"小{i}": f"Grade {i}" for i in range(1, 7)})
GRADE_EN["小2・小4"] = "Grades 2 & 4"
GRADE_EN.update({f"中{i}": f"Grade {i + 6}" for i in range(1, 4)})
TB_EN = {"": "", "光村図書": "Mitsumura Tosho", "日本文教出版": "Nihon Bunkyo Shuppan", "学研": "Gakken", "教育出版": "Kyoiku Shuppan", "東京書籍": "Tokyo Shoseki", "廣済堂あかつき": "Kosaido Akatsuki",
         "光文書院": "Kobun Shoin", "文溪堂": "Bunkeido", "東京学校図書": "Tokyo Gakko Tosho", "学校図書": "Gakko Tosho", "文部省資料": "Ministry of Education material", "文部科学省資料": "Ministry of Education (MEXT) material",
         "日本教科書": "Nihon Kyokasho", "絵本": "Picture book", "教育委員会の資料": "Board of education reader", "正進社": "Seishinsha", "明治図書": "Meiji Tosho"}
GROUP_JA = {
    "view": ("授業の考え方", "心情を追うか、考え議論するか、問題を解決するかなど、授業のとらえ方の違い。"),
    "method": ("授業の方法（発問・場面）", "どの場面を取り上げ、何を問い、教材をどう示すかの違い。"),
    "act": ("学習活動・道具", "役割演技、話合い、ワークシート、ICT、板書など、授業の中の活動と道具の違い。"),
    "value": ("価値のとらえ方", "内容項目（「{t}」なら「{item}」）そのものではなく、それをどうとらえるかの違い。"),
    "study": ("教材研究・研究の論点", "教材「{t}」そのものの検討や、研究で議論されてきた論点。"),
}
GROUP_EN = {
    "view": ("How lessons are framed", "Whether a lesson follows the characters’ feelings, asks children to think and discuss, or solves a problem."),
    "method": ("Lesson methods (questions & scenes)", "Which scene is taken up, what is asked, and how the story is presented."),
    "act": ("Activities & tools", "Role-play, discussion, worksheets, ICT, board writing and other activities and tools."),
    "value": ("How the value is understood", "Not the value item itself ({item}) but how it is understood."),
    "study": ("Studies of the story & research issues", "Studies of the story itself, and issues raised in research."),
}
# 共通のことば：code: (観点, 日本語, 英語, 検索で同じとみなすことば)。同じ code を WORDS に書くと、その教材だけ言いかえられる
BASE = {
    "shinjou": ("view", "登場人物の心情を追う", "Following the characters’ feelings", "気持ち"),
    "giron": ("view", "考え、議論する道徳", "Moral education that thinks and discusses", "議論"),
    "mondai": ("view", "問題解決的な学習", "Problem-solving learning", "問題解決"),
    "jiga": ("view", "自我関与（自分との関わりで考える）", "Relating it to oneself", "自分との関わり、自分事"),
    "tunagi": ("view", "教科・体験・行事とつなぐ", "Linking with other subjects & experience", "総合的な学習、特別活動、関連"),
    "keiken": ("method", "自分の経験から入る", "Starting from one’s own experience", "導入"),
    "jibun": ("method", "自分だったらどうするか", "What would I do?", "自分なら"),
    "yusaburi": ("method", "問い返し・ゆさぶり", "Follow-up questions that probe", "問い返し、補助発問"),
    "hikaku": ("method", "場面や人物を比べる", "Comparing scenes & characters", "比較"),
    "teema": ("method", "価値そのものを問う（テーマ発問）", "Asking about the value itself", "テーマ発問"),
    "toi": ("method", "子どもが問いをつくる", "Questions made by the children", "問い作り"),
    "yakuwari": ("act", "役割演技・動作化", "Role-play & acting out", "ロールプレイ、劇、劇化"),
    "kamishibai": ("act", "紙芝居・ペープサート・挿絵", "Picture cards, puppets & illustrations", "パネルシアター、場面絵"),
    "fukidashi": ("act", "吹き出し・手紙を書く", "Speech bubbles & letters", "ふきだし"),
    "suuchoku": ("act", "数直線・心情円盤・色カード", "Number lines, heart meters & color cards", "心のものさし、心情円、座標軸"),
    "hanashiai": ("act", "ペア・グループの話合い", "Pair & group discussion", "話し合い、グループ、ペア"),
    "ict": ("act", "タブレット・ICT", "Tablets & ICT", "端末、ロイロノート、デジタル教材"),
    "eizou": ("act", "映像・音楽・読み聞かせ", "Film, music & reading aloud", "動画、ビデオ、朗読、BGM"),
    "sheet": ("act", "ワークシート・道徳ノート", "Worksheets & moral notebooks", "道徳ノート"),
    "bansho": ("act", "構造的な板書", "Structured board writing", "板書"),
    "furikaeri": ("act", "自分の生活をふり返る", "Looking back on one’s own life", "ふりかえり、振り返り"),
    "setsuwa": ("act", "教師の説話", "The teacher’s closing talk", "説話"),
    "anketo": ("act", "事前アンケート・実態の調査", "Pre-lesson survey", "アンケート、実態"),
    "hyouka": ("act", "評価の観点", "Assessment points", "評価"),
    "tamen": ("value", "多面的・多角的", "From many angles", "多面的、多角的"),
    "gensaku": ("study", "原作・教材の成り立ち", "Original story & how the text was made", "原作、作者"),
    "bungaku": ("study", "文学・国語との違い", "Literature & Japanese classes", "国語、文学"),
    "bunseki": ("study", "教材の分析", "Analysis of the story", "教材分析、教材研究"),
    "hihan": ("study", "批判的な検討", "Critical readings", "批判"),
    "hatsuwa": ("study", "発言・発話の分析", "Analysis of what children said", "発話分析、授業分析"),
    "hattatsu": ("study", "道徳性の発達", "Moral development", "発達、コールバーグ"),
    "rekishi": ("study", "道徳教育の歴史", "History of moral education", "歴史"),
}
