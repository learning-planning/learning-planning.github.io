"""サイトの文章と設定（日本語・英語）。build.py から読み込まれます。

よく変える項目:
  FORM_URL   お問い合わせ（Googleフォーム）の回答用URL。空欄のときはメールアドレスを案内します。
  OFFICERS   役員
  BOOKS      書籍
"""
import json
import re
import why  # 「どうして、いまイメージなのか？」のくわしいページと、トップページの Why now 欄（why.py）
import research  # 研究業績（research.py）

SITE_URL = "https://learning-planning.github.io"
ORG_JA = "一般社団法人ラーニング・プランニング研究所"
ORG_EN = "Learning Planning Institute"
# 法人の Google アカウントのフォーム「お問い合わせ（ホームページ）」（2026年12月17日に公開）。
# 送信されると、Apps Script「ホームページのお問い合わせ通知」（.github/apps-script/contact-notify.gs）が法人のアドレスに内容入りのメールを送る。
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScYyxalizMf3dJ2o6iJ3q1uat2IZf7LqCRjS2IP-8a0bfZp_g/viewform"
YT = "https://www.youtube.com/@image-visualize-project"
XURL = "https://x.com/suigoujugyo"
# アクセス解析（2026年12月7日、ご依頼）：Google アナリティクスだけを使う（Cloudflare などほかの解析は入れない）。
# 空のあいだはタグもサイトポリシーの説明も出さない。
GA_ID = "G-R6VXBK8YVC"  # Google アナリティクス 4 の測定ID。法人の Google アカウント（learning.planning.institute@gmail.com）のプロパティ「learning-planning.github.io」


def analytics_policy(lang):
    """サイトポリシーの「アクセス解析について」（日英）。GA_ID が入っているときだけ出す。"""
    if not GA_ID:
        return ""
    ext = ' target="_blank" rel="noopener"'
    if lang == "ja":
        return ('<h2>アクセス解析について</h2>\n<p>本サイトでは、どのページがどのくらい読まれているかを知り、サイトをよりよくするために、Google LLC の「Google アナリティクス」を利用しています。'
                'Google アナリティクスは Cookie を使って、閲覧したページ、どこから来たか（検索・SNS など）、おおよその地域、端末やブラウザの種類などの情報を集めます。'
                '集めた情報は統計として利用し、お名前やメールアドレスなど個人を特定する情報は含みません。広告のための機能は使っていません。</p>\n'
                f'<p>情報の収集は、ブラウザの設定で Cookie を無効にするか、<a href="https://tools.google.com/dlpage/gaoptout?hl=ja"{ext}>Google アナリティクス オプトアウト アドオン</a>で止めることができます。'
                f'Google による情報の扱いは、<a href="https://policies.google.com/technologies/partner-sites?hl=ja"{ext}>Google のサービスを使用するサイトやアプリから収集した情報の Google による使用</a>をご覧ください。</p>')
    return ('<h2>Analytics</h2>\n<p>To learn which pages people read and to improve this site, we use Google Analytics, provided by Google LLC. '
            'It uses cookies to collect information such as the pages you view, how you arrived (for example, from a search or social media), your approximate region, and your device and browser type. '
            'We use this only as statistics; it does not include your name, email address or anything else that identifies you, and we do not use advertising features.</p>\n'
            f'<p>You can stop it by turning off cookies in your browser or by installing the <a href="https://tools.google.com/dlpage/gaoptout"{ext}>Google Analytics opt-out browser add-on</a>. '
            f'For how Google uses this information, see <a href="https://policies.google.com/technologies/partner-sites"{ext}>How Google uses information from sites or apps that use our services</a>.</p>')
NOTE = "https://note.com/mild_rue1780"
VIDEO = "https://www.youtube.com/watch?v=Pa7TzrirWRc"
MAIL_HTML = 'learning.planning.institute<span aria-label="アットマーク">★</span>gmail.com'
AWARD_SLUG = "ibaraki-university-venture"

REDIRECTS = {
    "/blog-color-and-shape-learning.html": "color-and-shape-learning",
    "/blog-idea-image-project.html": "idea-image-project",
    "/blog-image-expression-for-all-ages.html": "image-expression-for-all-ages",
    "/blog.html": None,
}
REDIRECTS = {k: v for k, v in REDIRECTS.items() if v}

OFFICERS = {
    "ja": [("代表理事", "打越正貴"), ("理事", "宮本浩紀"), ("理事", "成井紀英"), ("監事", "今泉友里")],
    "en": [("Representative Director", "Masaki Uchikoshi (打越正貴)"), ("Director", "Hiroki Miyamoto (宮本浩紀)"),
           ("Director", "Norihide Narui (成井紀英)"), ("Auditor", "Yuri Imaizumi (今泉友里)")],
}

# 役員紹介ページ（/members.html・/en/members.html）。名前で検索したときにこのサイトが出るように、
# フルネーム・読み・所属をページ本文・タイトル・構造化データ（Person）に入れている（2026年12月5日、ご依頼）。
# 所属は KAKEN（科研費データベース）・researchmap（2026年12月確認）と、ご本人からのお知らせによる。変わったらここを直す。
# 2026年12月5日ご依頼：打越正貴＝茨城大学 教育学野 特命研究員、成井紀英＝茨城県教育庁 鹿行教育事務所。
# 2026年12月31日ご依頼：打越・宮本・今泉に、茨城大学より前の経歴を加えた（career_*・edu_*・awards_*）。打越＝書籍の編著者紹介
# （『思考が深まる！対話が生まれる！』『ことばをひきだす授業論［改訂版］』）と researchmap（学歴・受賞・委員歴）、宮本・今泉＝researchmap の経歴・学歴。
# 宮本の所属は researchmap の「2026年4月〜 教育方法開発コース 講師」に合わせた（全学教職センター 講師は 2026年4月まで）。
# 同日ご本人から：打越の最後の学校＝鹿嶋市立平井中学校の校長。成井＝公立小学校・中学校の教諭 → 指導主事 → 守谷市立御所ケ丘小学校の校長 → 鹿行教育事務所 → 潮来市立津知小学校の校長 → 鹿行教育事務所（現在）。
# 成井紀英の読み・ローマ字は 2026年12月30日ご依頼で「Norihide Narui」（英語版はすべてこの表記。読みはそこから「なるい のりひで」）。
IBADAI = {"@type": "CollegeOrUniversity", "name": "茨城大学", "alternateName": "Ibaraki University", "url": "https://www.ibaraki.ac.jp/"}
MEMBERS = [
    dict(id="uchikoshi", name="打越正貴", kana="うちこし まさき", en="Masaki Uchikoshi", shape=("c", "#EB5F0A"),
         role_ja="代表理事", role_en="Representative Director",
         aff_ja="茨城大学 教育学野 特命研究員", aff_en="Specially Appointed Researcher, Ibaraki University (education)",
         bio_ja=["小・中学校の先生方と授業実践を重ねながら、日本学術振興会 科学研究費（科研費）による研究を続けています。",
                 "民間企業を経て教職に就き、小・中学校の教諭、教頭、指導主事、中学校の校長として学校教育に携わったのち、茨城大学で、先生をめざす学生や現職の先生の学びを支えてきました。「色と形」は、社会科の教諭だったころの授業から生まれました。",
                 "科研費 挑戦的研究（萌芽）「言語とイメージの統合を促す学習方略“色と形”を活用した思考過程の可視化と質的分析」（2021〜2023年度）研究代表者。「色と形」シリーズの書籍の編著者。水郷授業研究会の会長、鹿嶋市子ども子育て会議の委員長、茨城県教育研究連盟の幹事も務めています。"],
         bio_en=["He works with elementary and junior-high teachers on classroom practice and leads research funded by JSPS KAKENHI.",
                 "He came to teaching from the private sector and served in schools as a teacher, vice-principal, board-of-education supervisor and junior-high principal before moving to Ibaraki University, where he has worked with student teachers and practicing teachers. Color & Shape grew out of his own social-studies lessons as a teacher.",
                 "Principal investigator of the KAKENHI project “Visualization of Thinking Process through Iro to Katachi (Colors and Shapes), which Combine Language and Image” (2021–2023). Co-editor of the Color & Shape books. He also chairs the Suigo Lesson Study Group and the Kashima City Council on Children and Child-Rearing, and serves as a secretary of the Ibaraki Prefectural Federation of Education Research."],
         career_ja=[("", "民間企業に勤務"), ("", "公立小学校・中学校の教諭、小学校の教頭"), ("", "教育委員会の指導主事"),
                    ("", "鹿嶋市立平井中学校の校長"), ("", "茨城大学 教育学部 准教授"),
                    ("", "茨城大学 大学院教育学研究科 教育実践高度化専攻（教職大学院）教授"), ("現在", "茨城大学 教育学野 特命研究員")],
         career_en=[("", "Worked in the private sector"), ("", "Teacher at public elementary and junior-high schools; elementary-school vice-principal"),
                    ("", "Supervisor at a board of education"), ("", "Principal, Hirai Junior High School, Kashima City"),
                    ("", "Associate Professor, Faculty of Education, Ibaraki University"),
                    ("", "Professor, Professional Graduate School of Teacher Education, Ibaraki University"),
                    ("Now", "Specially Appointed Researcher, Ibaraki University")],
         edu_ja=["茨城大学大学院 教育学研究科（学校教育専攻）修了（1999年）。修士（教育学）"],
         edu_en=["Graduate School of Education, Ibaraki University (school education), 1999. Master’s degree in education."],
         awards_ja=[("1998年", "茨城県教育研究会 第32回教育論文 優良賞（社会科の授業で「色と形」の絵文字表現を生かした学習指導の研究）"),
                    ("2003年", "茨城県教育弘済会 第27回研究論文 最優秀賞（総合的な学習の時間の授業改善の研究）"),
                    ("2003年", "第10回全国小学校・中学校環境教育賞 優秀賞（小学館。地域の教育資源を生かした環境学習）"),
                    ("2023年", "ネクパブPODアワード2023 優秀賞（『思考が深まる！対話が生まれる！』、宮本浩紀と共同）")],
         awards_en=[("1998", "Merit Award, 32nd Education Paper Awards, Ibaraki Prefectural Education Research Society, for a study of social-studies teaching built on Color & Shape pictograph drawing"),
                    ("2003", "Grand Prize, 27th Research Paper Awards, Ibaraki Kyoiku Kosaikai, for a study of integrated-studies lessons"),
                    ("2003", "Excellence Award, 10th National Environmental Education Awards for Elementary and Junior-High Schools (Shogakukan)"),
                    ("2023", "NextPublishing POD Award 2023, Excellence Prize, with Hiroki Miyamoto")],
         links=[("researchmap", "researchmap", "https://researchmap.jp/uchikoshi-"),
                ("KAKEN（科研費データベース）", "KAKEN researcher page (Japanese)", "https://nrid.nii.ac.jp/ja/nrid/1000010764970")],
         knows=["色と形", "イメージ", "思考の可視化", "社会科教育", "教師教育"],
         org=dict(IBADAI), alumni=[dict(IBADAI)]),
    dict(id="miyamoto", name="宮本浩紀", kana="みやもと ひろき", en="Hiroki Miyamoto", shape=("t", "#37790A"),
         role_ja="理事", role_en="Director",
         aff_ja="茨城大学 大学院教育学研究科 教育実践高度化専攻（教職大学院）教育方法開発コース 講師",
         aff_en="Lecturer, Ibaraki University (Graduate School of Education, Teaching Methods Development course)",
         bio_ja=["打越正貴とともに「色と形」を開発。道徳教育を中心に、イメージとことばの関係を心理学・認知科学の知見から研究しています。",
                 "科研費 基盤研究（C）「文章理解の認知科学的研究に基づく道徳教材モデルの開発と授業実践を通じた効果検証」（2021〜2023年度）研究代表者。論文に「心理学におけるイメージ概念活用の前史 ― イメージは知覚か概念か経験か？ ―」（宮本浩紀・打越正貴、茨城大学教育学部紀要（教育科学）73号、2024年）など。noteでも発信しています。"],
         bio_en=["Co-developer of Color & Shape with Masaki Uchikoshi. Working mainly in moral education, he studies how images and words connect, drawing on psychology and cognitive science.",
                 "Principal investigator of the KAKENHI project on moral-education materials grounded in the cognitive science of text comprehension (2021–2023). Author of a paper on the history of the concept of the image in psychology (with Masaki Uchikoshi, 2024). He also writes on note (in Japanese)."],
         career_ja=[("2013年", "信州豊南短期大学 幼児教育学科 助教"), ("2017年", "信州豊南短期大学 幼児教育学科 専任講師"),
                    ("2019年", "茨城大学 大学院教育学研究科 教育実践高度化専攻（教職大学院）助教"),
                    ("2025年", "茨城大学 全学教職センター 講師"),
                    ("2026年〜", "茨城大学 大学院教育学研究科 教育実践高度化専攻（教職大学院）教育方法開発コース 講師")],
         career_en=[("2013", "Assistant Professor, Department of Early Childhood Education, Shinshu Honan Junior College"),
                    ("2017", "Lecturer, Department of Early Childhood Education, Shinshu Honan Junior College"),
                    ("2019", "Assistant Professor, Professional Graduate School of Teacher Education, Ibaraki University"),
                    ("2025", "Lecturer, Center for Teacher Education, Ibaraki University"),
                    ("2026–", "Lecturer, Teaching Methods Development course, Professional Graduate School of Teacher Education, Ibaraki University")],
         edu_ja=["早稲田大学大学院 教育学研究科 修士課程（学校教育専攻）修了（2011年）。修士（教育学）",
                 "早稲田大学大学院 教育学研究科 博士後期課程（教育基礎学専攻）単位取得退学（2016年）"],
         edu_en=["Master’s program in school education, Graduate School of Education, Waseda University, 2011. Master’s degree in education.",
                 "Doctoral program in educational foundations, Graduate School of Education, Waseda University; completed the coursework in 2016."],
         awards_ja=[("2023年", "ネクパブPODアワード2023 優秀賞（『思考が深まる！対話が生まれる！』、打越正貴と共同）"),
                    ("2025年", "道徳と特別活動の教育研究賞 敢闘賞（一般財団法人 総合初等教育研究所。成井紀英・打越正貴と共同）")],
         awards_en=[("2023", "NextPublishing POD Award 2023, Excellence Prize, with Masaki Uchikoshi"),
                    ("2025", "Encouragement Award, Moral Education and Special Activities Research Awards, with Norihide Narui and Masaki Uchikoshi")],
         alumni=[{"@type": "CollegeOrUniversity", "name": "早稲田大学", "alternateName": "Waseda University", "url": "https://www.waseda.jp/"}],
         links=[("researchmap", "researchmap", "https://researchmap.jp/airu"),
                ("KAKEN（科研費データベース）", "KAKEN researcher page (Japanese)", "https://nrid.nii.ac.jp/ja/nrid/1000000737918/"),
                ("note", "note (Japanese)", NOTE)],
         knows=["色と形", "イメージ", "道徳教育", "教育方法", "思考の可視化"],
         org={"@type": "EducationalOrganization", "name": "茨城大学 大学院教育学研究科 教育実践高度化専攻 教育方法開発コース",
              "parentOrganization": IBADAI}),
    dict(id="narui", name="成井紀英", kana="なるい のりひで", en="Norihide Narui", shape=("s", "#8B0000"),
         role_ja="理事", role_en="Director",
         aff_ja="茨城県教育庁 鹿行教育事務所", aff_en="Rokko Education Office, Ibaraki Prefectural Board of Education",
         bio_ja=["公立小学校の教諭から教職を歩み始め、公立中学校の教諭、教育委員会の指導主事、守谷市立御所ケ丘小学校と潮来市立津知小学校の校長を務め、現在は茨城県教育庁 鹿行教育事務所に勤めています。小学校の教室での実践をもとに、「色と形」を使った授業の研究に取り組んでいます。",
                 "論文「思考内容の可視化・言語化・共有化を促す指導方法（教具）の開発 ―児童が頭の中のイメージを「色と形」で表す道徳科の授業実践―」（成井紀英・打越正貴・宮本浩紀）で、道徳と特別活動の教育研究賞 敢闘賞（2025年2月、一般財団法人 総合初等教育研究所）。論文に「困っている子どもへの教育的支援の在り方 ―適切な学びの場の検討を通して―」（成井紀英・打越正貴、茨城大学教育学部紀要（教育科学）74号、2025年）など。"],
         bio_en=["He began his career as a public elementary-school teacher, then taught at junior-high level, served as a board-of-education supervisor and was principal of Goshogaoka Elementary School in Moriya and Tsuchi Elementary School in Itako. He now works at the Rokko Education Office of the Ibaraki Prefectural Board of Education. Drawing on classroom practice in elementary schools, he researches Color & Shape lessons and what the method brings out in children.",
                 "Lead author of a paper on moral-education lessons in which children show the images in their heads in color and shape (with Masaki Uchikoshi and Hiroki Miyamoto), which received an Encouragement Award in Japan’s Moral Education and Special Activities Research Awards in February 2025."],
         career_ja=[("", "公立小学校の教諭"), ("", "公立中学校の教諭"), ("", "教育委員会の指導主事"),
                    ("", "守谷市立御所ケ丘小学校の校長"), ("", "茨城県教育庁 鹿行教育事務所"),
                    ("", "潮来市立津知小学校の校長"), ("現在", "茨城県教育庁 鹿行教育事務所")],
         career_en=[("", "Teacher at public elementary schools"), ("", "Teacher at public junior-high schools"),
                    ("", "Supervisor at a board of education"), ("", "Principal, Goshogaoka Elementary School, Moriya City"),
                    ("", "Rokko Education Office, Ibaraki Prefectural Board of Education"),
                    ("", "Principal, Tsuchi Elementary School, Itako City"),
                    ("Now", "Rokko Education Office, Ibaraki Prefectural Board of Education")],
         links=[], knows=["色と形", "イメージ", "道徳教育", "小学校教育"],
         org={"@type": "GovernmentOrganization", "name": "茨城県教育庁 鹿行教育事務所",
              "alternateName": "Rokko Education Office, Ibaraki Prefectural Board of Education"}),
    dict(id="imaizumi", name="今泉友里", kana="いまいずみ ゆり", en="Yuri Imaizumi", shape=("h", "#660AAA"),
         role_ja="監事", role_en="Auditor",
         aff_ja="茨城大学 教育学野 講師", aff_en="Lecturer, Ibaraki University (education)",
         bio_ja=["教師教育と教師教育史を専門に、教職大学院や教職専門開発学校（PDS）の研究、学校と大学をつなぐ授業研究や校内研修に取り組んでいます。",
                 "論文に「視点を設定した授業研究中心の校内研修の成果と課題 ― 教員アンケート結果の経時的変化の分析を通して ―」（今泉友里・打越正貴・宮本浩紀、茨城大学教育学部紀要（教育科学）73号、2024年）など。"],
         bio_en=["Specializing in teacher education and its history, she researches professional graduate schools for teachers and professional development schools (PDS), and works on lesson study and in-school training that link schools and universities.",
                 "Lead author of a 2024 paper on lesson-study-centered in-school training (with Masaki Uchikoshi and Hiroki Miyamoto)."],
         career_ja=[("2013〜2017年", "神奈川大学 経営学部 非常勤講師"),
                    ("2016〜2018年", "東京大学 高大接続研究開発センター 特任研究員"),
                    ("2016〜2018年", "横浜国立大学 教育人間科学部・和光大学 非常勤講師"),
                    ("2018年", "茨城大学 教育学部 学校教育教員養成課程 助教"),
                    ("2025年〜", "茨城大学 教育学部 学校教育教員養成課程 講師（大学院教育学研究科 教育実践高度化専攻 講師を兼任）")],
         career_en=[("2013–2017", "Part-time Lecturer, Faculty of Business Administration, Kanagawa University"),
                    ("2016–2018", "Project Researcher, Center for Research and Development on Transition from Secondary to Higher Education, The University of Tokyo"),
                    ("2016–2018", "Part-time Lecturer, College of Education and Human Sciences, Yokohama National University, and Wako University"),
                    ("2018", "Assistant Professor, teacher-education program, Faculty of Education, Ibaraki University"),
                    ("2025–", "Lecturer, teacher-education program, Faculty of Education, Ibaraki University (also teaching in the Professional Graduate School of Teacher Education)")],
         edu_ja=["東京大学 教育学部 卒業（2006年）", "東京大学大学院 教育学研究科 学校教育高度化専攻（2006〜2016年）。修士（教育学）"],
         edu_en=["Faculty of Education, The University of Tokyo, 2006.",
                 "Graduate School of Education, The University of Tokyo (advanced program in school education), 2006–2016. Master’s degree in education."],
         alumni=[{"@type": "CollegeOrUniversity", "name": "東京大学", "alternateName": "The University of Tokyo", "url": "https://www.u-tokyo.ac.jp/"}],
         links=[("researchmap", "researchmap", "https://researchmap.jp/7000024280")],
         knows=["教師教育", "授業研究", "校内研修", "教職大学院"], org=dict(IBADAI)),
]

# カテゴリ: key -> (表示名, 色, 形)
CATS = {
    "ja": {"basics": ("「色と形」の基本", "#EB5F0A", "c"), "origin": ("誕生ストーリー", "#8B0000", "s"),
           "classroom": ("授業の実践", "#37790A", "t"), "theory": ("しくみと理論", "#660AAA", "h"),
           "books": ("本の話", "#9A6B3F", "c"), "news": ("お知らせ", "#1d1915", "s")},
    "en": {"basics": ("Color & Shape basics", "#EB5F0A", "c"), "origin": ("Origin story", "#8B0000", "s"),
           "classroom": ("In the classroom", "#37790A", "t"), "theory": ("How it works", "#660AAA", "h"),
           "books": ("Books", "#9A6B3F", "c"), "news": ("News", "#1d1915", "s")},
}
# ブログの分類のアイコン（2026年12月6日：メニューの印と同じ形を使わないように、意味を表す線のアイコンに）
CAT_ICONS = {"basics": "star", "origin": "sprout", "classroom": "board", "theory": "layers", "books": "book", "news": "megaphone"}
CAT_DESC = {
    "ja": {"basics": "「色と形」とはどんな学び方なのか。はじめての方に向けて、基本の考え方を紹介します。",
           "origin": "「色と形」は、ある中学校の社会科の教室から生まれました。誕生のいきさつをたどります。",
           "classroom": "小学校・中学校の授業で、子どもたちが描いた作品と、そこから生まれた学びを紹介します。",
           "theory": "なぜ、色と形で表すと考えが深まるのか。イメージとことばの関係を、理論から読み解きます。",
           "books": "「色と形」シリーズの書籍について、読みどころや執筆の背景をお伝えします。",
           "news": "研究所からのお知らせです。"},
    "en": {"basics": "New to Color & Shape? Start here: the core idea, in plain words.",
           "origin": "Color & Shape began in one Japanese junior-high history classroom. Here is how.",
           "classroom": "Real student work from Japanese elementary and junior-high lessons, and what it taught us.",
           "theory": "Why does drawing in color and shape help children find their words? The thinking behind the method.",
           "books": "Notes on the Color & Shape books, including the English edition.",
           "news": "News from the Learning Planning Institute."},
}

# ブログ記事の「なるほど」ボタン（いいね・スキの代わりの、研究所オリジナルの印。2026年12月9日、ご依頼）
# 最初は「色をおくる」「色がとどきました」だったが、同日「宗教的な雰囲気がある」とのことで「なるほど」に変えた
# 押されると、記事と押された日時を、法人の Google アカウントのスプレッドシート（Google Apps Script のウェブアプリ、
# .github/apps-script/naruhodo.gs）に記録し、Google アナリティクスにもイベント send_color を送る。お名前・メールアドレスなどは記録しない。
# 押された回数（日英の合計）は、各記事のボタンの横と、トップページのブログ新着のカードに表示する（12/9 ご依頼）。
# NARUHODO_API（ウェブアプリの /exec の URL）が空のあいだは、回数の表示とスプレッドシートへの記録はしない（ボタンとアナリティクスだけ）。
NARUHODO_API = "https://script.google.com/macros/s/AKfycbx5p2uXuz5f7MhxVdh8B8Iog9J7GweUTFSpbTIKiUdpr4Lj4fo_fVg4GuG0RCmsb1X-/exec"
# ↑ 法人の Google アカウントの Apps Script「ブログ「なるほど」の記録と回数」（12/9 公開）。記録はスプレッドシート「ブログ「なるほど」の記録」のシート「記録」
SEND_COLOR = {
    "ja": {"q": "読んでみて、いかがでしたか", "btn": "なるほど", "done": "ありがとうございます！",
           "note": "押した方のお名前などは記録しません", "count": "なるほど {n}件"},
    "en": {"q": "Did this post give you an idea?", "btn": "Aha!", "done": "Thanks for letting us know!",
           "note": "We never record who pressed it, only when.", "count": "{n} Aha!"},
}


def send_color_policy(lang):
    """サイトポリシーの「「なるほど」ボタンについて」（日英）。"""
    if lang == "ja":
        where = ("Google LLC の「Google Apps Script」「Google スプレッドシート」と、上記の「Google アナリティクス」" if NARUHODO_API
                 else "上記の「Google アナリティクス」")
        shown = "押された回数は、記事などに表示します。" if NARUHODO_API else ""
        return ('<h2>ブログの「なるほど」ボタンについて</h2>\n<p>ブログ記事の「なるほど」ボタンを押すと、押された記事の名前・アドレス・言語と、押された日時を記録します'
                f'（記録には{where}を使います）。お名前・メールアドレスなど、押した人がわかる情報は記録しません。{shown}'
                '同じブラウザで同じ記事に何度も押されないよう、押したことをお使いのブラウザに保存します。</p>')
    where = ("Google Apps Script and Google Sheets, together with Google Analytics, all provided by Google LLC" if NARUHODO_API
             else "Google Analytics, provided by Google LLC")
    shown = "The number of presses is shown on the site. " if NARUHODO_API else ""
    return ('<h2>The “Aha!” button</h2>\n<p>When you press “Aha!” on a blog post, we record the post’s title, address and language, and the time it was pressed '
            f'(using {where}). We do not record your name, email address or anything else that identifies you. {shown}'
            'Your browser remembers that you pressed it, so the same post is not counted twice from the same browser.</p>')


# ブログ記事の最後の「「色と形」をもっと知る」：分類ごとに、サイト内のくわしいページへ案内する
# （2026年12月8日、ご依頼による検索対策。記事どうし・記事とくわしいページを内部リンクでつなぐ）
PILLAR_LINKS = {
    "ja": {"basics": [("/howto.html", "「色と形」の使い方"), ("/why-image.html", "どうして、いまイメージなのか？"), ("/faq.html", "よくある質問")],
           "origin": [("/about.html", "本法人設立の主旨"), ("/members.html", "役員紹介"), ("/publications.html", "出版情報")],
           "classroom": [("/howto.html", "「色と形」の使い方"), ("/projects.html", "プロジェクト・社会貢献活動"), ("/faq.html", "よくある質問")],
           "theory": [("/why-image-research.html", "研究が示す、イメージの力"), ("/why-image-feelings.html", "気持ちが、学びの真ん中へ"), ("/why-image.html", "どうして、いまイメージなのか？")],
           "books": [("/publications.html", "出版情報"), ("/howto.html", "「色と形」の使い方"), ("/faq.html", "よくある質問")],
           "news": [("/about.html", "本法人設立の主旨"), ("/members.html", "役員紹介"), ("/projects.html", "プロジェクト・社会貢献活動")]},
    "en": {"basics": [("/en/howto.html", "How to try Color & Shape"), ("/en/why-image.html", "Why start with images?"), ("/en/faq.html", "Frequently asked questions")],
           "origin": [("/en/about.html", "About the institute"), ("/en/members.html", "Meet the team"), ("/en/publications.html", "Books")],
           "classroom": [("/en/howto.html", "How to try Color & Shape"), ("/en/projects.html", "Color & Shape in Japanese schools"), ("/en/faq.html", "Frequently asked questions")],
           "theory": [("/en/why-image-research.html", "What research says about images"), ("/en/why-image-feelings.html", "Feelings move to the heart of learning"), ("/en/why-image.html", "Why start with images?")],
           "books": [("/en/publications.html", "Books"), ("/en/howto.html", "How to try Color & Shape"), ("/en/faq.html", "Frequently asked questions")],
           "news": [("/en/about.html", "About the institute"), ("/en/members.html", "Meet the team"), ("/en/projects.html", "Color & Shape in Japanese schools")]},
}
# 続きもののブログ記事（front matter の series: に書くキー）。記事の下に、同じシリーズの公開済みの記事を順に並べる。
SERIES = {
    "howto": {"ja": "シリーズ「色と形」の使い方", "en": "Series: How to use Color & Shape"},
    "worries": {"ja": "シリーズ 授業の悩みと「色と形」", "en": "Series: Common classroom challenges"},
    "tips": {"ja": "シリーズ「色と形」のコツ", "en": "Series: Color & Shape tips"},
    "practice": {"ja": "シリーズ 教室の実践から", "en": "Series: From the classroom"},
}
BLOG_LABELS = {
    "ja": {"more": "「色と形」をもっと知る", "updated": "更新", "series_now": "この記事"},
    "en": {"more": "Learn more about Color & Shape", "updated": "Updated", "series_now": "You are here"},
}

UI = {
    "ja": dict(
        home="/", home_label="ホーム", other="en", other_home="/en/", switch_label="EN", switch_long="English（英語版）", view_pc="PC版を表示", view_sp="スマホ版を表示", view_label="表示の切り替え",
        skip="本文へスキップ", org=ORG_JA, org_short="ラーニング・プランニング研究所", menu_label="メインメニュー",
        nav=[("/why-image.html", "どうして、いまイメージなのか？", "なぜ、いまイメージか", "c", "var(--c1)"),
             ("/howto.html", "「色と形」の使い方", "使い方", "s", "var(--c1)"),
             ("/about.html", "本法人設立の主旨", "設立の主旨", "s", "var(--c2)"),
             ("/members.html", "役員紹介", "役員紹介", "t", "var(--c2)"),
             ("/projects.html", "プロジェクト・社会貢献活動", "プロジェクト", "t", "var(--c3)"),
             ("/publications.html", "出版情報", "出版情報", "h", "var(--c4)"),
             ("/research.html", "研究業績", "研究業績", "s", "var(--c4)"),  # 2026年12月25日追加（research.py）。紫の四角
             ("/moral-maps/", "道徳教材つながりマップ", "道徳教材つながりマップ", "c", "var(--c3)"),  # 2026年12月27日追加（moral_maps.py）。緑の円
             ("/blog/", "ブログ", "ブログ", "c", "#9A6B3F"),
             ("/videos.html", "YouTube チャンネル", "YouTube", "t", "var(--c1)")],  # 2026年12月28日追加（youtube.py）。オレンジの三角
        contact="/contact.html", contact_label="お問い合わせ", policy="/policy.html", policy_label="サイトポリシー・プライバシーポリシー",
        blog="/blog/", blog_label="ブログ", blog_title="ブログ｜一般社団法人ラーニング・プランニング研究所",
        blog_h1="ブログ", blog_lead="「色と形」の学びを、毎日すこしずつ。授業のエピソードや考え方、書籍の読みどころをお届けします。",
        blog_desc="「色と形」を使った授業のエピソード、イメージとことばの関係、書籍の読みどころを毎日紹介するブログです。",
        all="すべて", cats_label="カテゴリ", newer="新しい記事", older="以前の記事", prev_post="前の記事", next_post="次の記事",
        related="あわせて読みたい", share="この記事をシェア", back_blog="ブログ一覧へ",
        cta_en="Contact", cta_h="本研究所の事業について、お気軽にご相談ください",
        cta_p="学校教育の支援（授業づくり・校内研修）、ワークショップの運営、認定資格講座、講演のご依頼など、どうぞお気軽にお声がけください。",
        cta_btn="お問い合わせ", sitemap="サイトマップ", follow="お問い合わせ・SNS", menu_more="SNS・その他", rss="ブログのRSS",
        ext_links=[("YouTube", YT), ("X（旧Twitter）", XURL), ("note（理事 宮本浩紀）", NOTE)],
        foot_desc="ことばになる前のイメージを「色と形」で描き、考えや想いを見えるかたちに。科研費研究の成果を、学校・企業・福祉の現場へ届けています。",
        foot_addr="茨城県潮来市｜2026年4月18日設立",
        members="/members.html", members_label="役員紹介", faq="/faq.html", faq_label="よくある質問", workshops="/workshops.html", workshops_label="ワークショップ／研修", workshops_short="ワークショップ／研修", history="/history.html", history_label="本法人の歩み", cert="/certification.html", cert_label="認定資格講座",
        foot_team="役員：代表理事 打越正貴／理事 宮本浩紀・成井紀英／監事 今泉友里",
        award_post="/blog/" + AWARD_SLUG + ".html", award_short="茨城大学発ベンチャー（2026年11月 称号授与）",
        foot_tag="「色と形」の学び｜イメージでアタマの中が見える化プロジェクト",
        org_desc="ことばになる前のイメージを「色と形」で描き、思考を見えるかたちにする学びの手法を、学校・企業・福祉の現場へ届ける一般社団法人。茨城大学発ベンチャー。",
        award_ld="「茨城大学発ベンチャー」称号（国立大学法人茨城大学、2026年）",
    ),
    "en": dict(
        home="/en/", home_label="Home", other="ja", other_home="/", switch_label="日本語", switch_long="日本語版（Japanese）", view_pc="Desktop version", view_sp="Mobile version", view_label="Language and display",
        skip="Skip to content", org=ORG_EN, org_short="Learning Planning Institute", menu_label="Main menu",
        nav=[("/en/why-image.html", "Why images", "Why images", "c", "var(--c1)"),
             ("/en/howto.html", "How to try it", "How to", "s", "var(--c1)"),
             ("/en/about.html", "About us", "About", "s", "var(--c2)"),
             ("/en/members.html", "Our team", "Team", "t", "var(--c2)"),
             ("/en/projects.html", "Projects", "Projects", "t", "var(--c3)"),
             ("/en/publications.html", "Books", "Books", "h", "var(--c4)"),
             ("/en/research.html", "Research", "Research", "s", "var(--c4)"),
             ("/en/moral-maps/", "Moral Story Maps", "Story maps", "c", "var(--c3)"),
             ("/en/blog/", "Blog", "Blog", "c", "#9A6B3F"),
             ("/en/videos.html", "Our YouTube channel", "YouTube", "t", "var(--c1)")],
        contact="/en/contact.html", contact_label="Get in touch", policy="/en/policy.html", policy_label="Privacy & site policy",
        blog="/en/blog/", blog_label="Blog", blog_title="Blog | Learning Planning Institute",
        blog_h1="The Color & Shape blog", blog_lead="Short reads on helping learners show what is in their heads: classroom stories, the ideas behind the method, and notes from our books.",
        blog_desc="Classroom stories and ideas from Color & Shape, an image-based learning method from Japan that helps students put their thinking into words.",
        all="All posts", cats_label="Categories", newer="Newer", older="Older", prev_post="Previous", next_post="Next",
        related="Keep reading", share="Share", back_blog="All posts",
        cta_en="Get in touch", cta_h="Let’s work together",
        cta_p="Support for schools (lesson design, teacher training), workshops, certification courses, talks, or a question about the book — we would love to hear from you.",
        cta_btn="Contact us", sitemap="Explore", follow="Connect", menu_more="Connect", rss="Blog RSS feed",
        ext_links=[("YouTube", YT), ("X (Twitter)", XURL), ("note (Japanese)", NOTE)],
        foot_desc="Color & Shape helps learners draw the images in their heads, then find the words. Research-based, from Ibaraki, Japan.",
        foot_addr="Itako, Ibaraki, Japan · Founded April 18, 2026",
        members="/en/members.html", members_label="Our team", faq="/en/faq.html", faq_label="FAQ", workshops="/en/workshops.html", workshops_label="Workshops & training", workshops_short="Workshops", history="/en/history.html", history_label="Our history", cert="/en/certification.html", cert_label="Certification",
        foot_team="Board: Masaki Uchikoshi (Representative Director), Hiroki Miyamoto, Norihide Narui, Yuri Imaizumi",
        award_post="/en/blog/" + AWARD_SLUG + ".html", award_short="Ibaraki University Venture (recognized Nov 2026)",
        foot_tag="Color & Shape — making images visible to find the words",
        org_desc="A Japanese nonprofit general incorporated association that brings Color & Shape, a research-based, image-first learning method, to schools, companies and care settings. An Ibaraki University Venture.",
        award_ld="Ibaraki University Venture title (Ibaraki University, 2026)",
    ),
}

BOOKS = [
    dict(key="book1", mid="book-1.jpg", cb="#F7DC3E", isbn="978-4-600-01106-2", price_ja="本体1,980円",
         url="https://www.amazon.co.jp/dp/4600011066", year=2022, date_ja="2022年9月28日", iso="2022-09-28",
         publisher_ja="NextPublishing Authors Press", publisher_en="NextPublishing Authors Press (Japanese)",
         short_ja="思考が深まる！対話が生まれる！",
         title_ja="思考が深まる！対話が生まれる！<br>イメージからことばをひきだす「色と形」の授業づくりアイデア",
         plain_ja="思考が深まる！対話が生まれる！ イメージからことばをひきだす「色と形」の授業づくりアイデア",
         sub_ja="小学校・中学校「主体的・対話的で深い学び」子どもの学びが見える14の実践",
         by_ja="打越正貴・宮本浩紀 編著", catch_ja="「どの子も夢中になれる授業がしたい」",
         badge_ja="ネクパブPODアワード2023 優秀賞受賞", badge_en="NextPublishing POD Award 2023, Excellence Prize",
         # 受賞の出典：主催 株式会社PUBFUN の結果発表（2023年3月28日）
         badge_url="https://pubfun.jp/pressrelease/20230328/",
         award_ld="ネクパブPODアワード2023 優秀賞（主催：株式会社PUBFUN）",
         desc_ja=["【色】で自分や登場人物の感情を、【形】で知識や経験を表します。",
                  "表す・伝え合う・気づく・悩む――そんな学びを “楽しく・わかりやすく・手軽に” 実現します。小学校・中学校の14の実践と84の子どもの作品を、すべてカラーで紹介しています。"],
         title_en="Shikō ga fukamaru! Taiwa ga umareru!", gloss_en="Deeper Thinking, Real Dialogue: 14 Color & Shape Lessons",
         desc_en="The practical handbook: fourteen elementary and junior-high lessons across social studies, science, music, moral education and more, with 84 student works in full color. Japanese edition."),
    dict(key="book2", mid="book-2.jpg", cb="#ffffff", isbn="978-4-9913617-0-8", price_ja="本体1,980円",
         # 買える版（ISBN-10 が商品番号）。旧リンク B0CZJRGQSS は Amazon で買えない版（12/4 ご指摘で差し替え）
         url="https://www.amazon.co.jp/dp/4991361702", year=2024, date_ja="2024年3月31日", iso="2024-03-31",
         publisher_ja="株式会社PUBFUN", publisher_en="PUBFUN (Japanese)",
         short_ja="ことばをひきだす授業論 改訂版", title_ja="ことばをひきだす授業論［改訂版］",
         plain_ja="ことばをひきだす授業論［改訂版］ 「色と形」で子どものアタマとココロが見えてくる",
         sub_ja="「色と形」で子どものアタマとココロが見えてくる", by_ja="打越正貴・宮本浩紀 著",
         catch_ja="《いま注目の新アプローチ!!》《非認知・非言語能力を活用!!》", badge_ja="", badge_en="",
         desc_ja=["言葉は、頭を整理し、考えをまとめるのに不可欠。それでも、子どもの頭の中を知るのは難しい。それを「色と形」が解決します。",
                  "「色と形」が生まれたいきさつと、イメージがことばを引き出すしくみを、教室のエピソードとともに解き明かします。"],
         title_en="Kotoba o hikidasu jugyōron (Revised)", gloss_en="Drawing Out Words: How Color & Shape Reveals Children's Minds and Hearts",
         desc_en="The story of how Color & Shape was born, and the mechanism behind it: why images draw out words. The basis of the English edition. Japanese edition."),
    dict(key="book3", mid="book-3.jpg", cb="#F2A3BC", isbn="", price_ja="本体2,200円",
         url="https://www.amazon.co.jp/s?k=%E3%82%A4%E3%83%A1%E3%83%BC%E3%82%B8%E3%81%A7%E5%BA%83%E3%81%8C%E3%82%8B%E5%AD%A6%E7%BF%92%E8%AB%96+%E6%89%93%E8%B6%8A%E6%AD%A3%E8%B2%B4",
         year=2025, date_ja="2025年3月31日", iso="2025-03-31", publisher_ja="株式会社PUBFUN", publisher_en="PUBFUN (Japanese)",
         short_ja="イメージで広がる学習論 改訂版", title_ja="イメージで広がる学習論 改訂版",
         plain_ja="イメージで広がる学習論 改訂版 「色と形」で子どもの学びがつながる",
         sub_ja="「色と形」で子どもの学びがつながる ―「色と形」シリーズ第3弾", by_ja="打越正貴・宮本浩紀 著",
         catch_ja="《イメージが学びをつくる》", badge_ja="", badge_en="",
         desc_ja=["授業で文章を書かせても、子どもの考えはわからない？",
                  "言葉は、頭を整理し、考えをまとめるのに不可欠。でも、子どもが何を考えているのか知ることは難しい。その問題を「色と形」は解決します。言語学・教育学・哲学・心理学から迫ります。"],
         title_en="Imēji de hirogaru gakushūron (Revised)", gloss_en="Learning That Grows Through Images",
         desc_en="Third in the series: linguistics, education, philosophy and psychology on why images build learning. Japanese edition."),
    dict(key="book4", mid="book-4.jpg", cb="#F1EADB", isbn="978-4-9913617-2-2", price_ja="本体2,200円",
         url="https://www.amazon.co.jp/dp/4991361729", url_intl="https://www.amazon.com/dp/4991361729", asin="4991361729",
         # 欧米のほかの Amazon（KDP のペーパーバックが売られる国。イギリスで売られていれば欧州の表の国すべてで売られる）
         stores_more=["co.uk", "ca", "ie", "de", "fr", "es", "it", "nl", "com.be", "se", "pl"], year=2026, date_ja="2026年5月31日", iso="2026-05-31",
         publisher_ja="Suigo Lesson Study Network, Japan（水郷授業研究会）", publisher_en="Suigo Lesson Study Network, Japan",
         short_ja="Color & Shape（英語版）", title_ja="Color &amp; Shape",
         plain_ja="Color & Shape: Making Images Visible to Find the Words",
         sub_ja="Making Images Visible to Find the Words", by_ja="Edited by Masaki Uchikoshi &amp; Hiroki Miyamoto",
         catch_ja="《ついに、英語版も刊行!!》", badge_ja="", badge_en="",
         desc_ja=["本書は、『イメージで広がる学習論』の第2弾を英語版として増補改訂したものです。「色と形」メソッドのみならず、日本の学校教育制度がわかるような補足説明を行っています。",
                  "巻頭には、中学校の英語の授業で「speech」という単語を色で描いた実践を収めています。"],
         title_en="Color & Shape: Making Images Visible to Find the Words", gloss_en="The English edition",
         desc_en="Children draw what is in their heads, in color and shape, and the words follow. A student-centered method for any subject and any grade, with notes on the Japanese school system for international readers. Opens with an English-class report: junior-high students coloring the word speech."),
]


def book_by(key):
    return next(b for b in BOOKS if b["key"] == key)


def amazon_links(b, lang, short=False):
    """本の Amazon リンク [(表示名, URL)]。英語版（book4）は海外の Amazon.com（url_intl）も。
    方針：英語版の本へのリンクは、どのページでも日本と海外の両方を出す。英語ページでは海外を先に。"""
    jp, intl = b["url"], b.get("url_intl")
    if not intl:
        return [("Amazon" if short else ("Amazonで見る" if lang == "ja" else "View on Amazon"), jp)]
    if short:
        return [("Amazon.co.jp", jp), ("Amazon.com", intl)] if lang == "ja" else [("Amazon.com", intl), ("Amazon.co.jp", jp)]
    if lang == "ja":
        return [("Amazon（日本）で見る", jp), ("Amazon.com（アメリカ）で見る", intl)]
    return [("View on Amazon.com", intl), ("Amazon Japan", jp)]


def amazon_buttons(b, lang):
    """1つ目は塗りのボタン、2つ目以降は線のボタン。"""
    return "".join(f'<a class="{"pill" if i == 0 else "btn"}" href="{u}" target="_blank" rel="noopener">{t} ↗</a>'
                   for i, (t, u) in enumerate(amazon_links(b, lang)))


STORE_NAMES = {"co.uk": ("イギリス", "United Kingdom"), "ca": ("カナダ", "Canada"), "ie": ("アイルランド", "Ireland"),
               "de": ("ドイツ", "Germany"), "fr": ("フランス", "France"), "es": ("スペイン", "Spain"), "it": ("イタリア", "Italy"),
               "nl": ("オランダ", "Netherlands"), "com.be": ("ベルギー", "Belgium"), "se": ("スウェーデン", "Sweden"),
               "pl": ("ポーランド", "Poland")}


def amazon_more(b):
    """日本・アメリカ以外の Amazon [(国コード, URL)]（英語版だけ）。"""
    return [(t, f"https://www.amazon.{t}/dp/{b['asin']}") for t in b.get("stores_more", [])]


def amazon_more_html(b, lang, compact=False):
    """ほかの国の Amazon へのリンクの列。compact は作品カード用（たたんでおき、押すと開く）。"""
    more = amazon_more(b)
    if not more:
        return ""
    i = 0 if lang == "ja" else 1
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener">{STORE_NAMES[t][i]}<span aria-hidden="true"> ↗</span></a>' for t, u in more)
    label = "ほかの国のAmazon" if lang == "ja" else "Amazon in other countries"
    if compact:
        return f'<details class="stores"><summary>{label}</summary><span class="stores-list">{links}</span></details>'
    return f'<p class="stores"><span class="stores-h">{label}</span><span class="stores-list">{links}</span></p>'


LAZY = {True: "", False: ' loading="lazy"'}


# ------------------------------------------------------------------ 児童生徒の作品（書籍に掲載したもの）
# 画像は assets/img/works/ に置く。w・h は画像の実寸（px）。名前など個人がわかる部分は画像から消しておくこと。
# spots: 表示する場所（複数可）
#   home   … トップページ「子どもたちの『色と形』」
#   intro  … トップページ「『色と形』とは」（英語版は How it works の下）
#   kotoba / jidai / image … 「どうして、いまイメージなのか？」の3つの視点
# ja / en: title（見出し）、desc（説明）、subject（教科）、grade（学校種・学年）、alt（画像の説明・読み上げ用）
#          desc_kotoba など「desc_場所」があれば、その場所ではそちらの説明を使う
# book: 出典（BOOKS の key）。日英で違うときは dict(ja=..., en=...)
# color: 学年の札の色（社会＝紅、理科＝緑、英語＝紫）
_SOC, _SCI, _ENG = "#8B0000", "#37790A", "#660AAA"
_J2 = dict(ja="中学2年", en="Junior high, Year 2")
WORKS = [
    dict(key="azuchi", img="azuchi-momoyama.jpg", w=1000, h=672, color=_SOC, book=dict(ja="book2", en="book4"),
         spots=["home", "jidai"],
         ja=dict(grade=_J2["ja"], subject="社会（歴史）", title="「安土ももヤマ」に込めた、5文字の意味",
                 desc="1文字ずつ色と字体を選んでいます。「土」の赤い丸と線は「みんながたのしそうに顔見知りなのを表したかった」。「もも」は日本の文化だからひらがな、「ヤマ」は海外から来たものを表すカタカナです。",
                 desc_jidai="授業者は「生徒は授業で学んだ知識を作品に表すはず」と考えていました。ところが「土」の線は「みんながたのしそうに顔見知りなのを表したかった」。時代のとらえ方に、正解はひとつではありません。",
                 alt="「安土ももヤマ」と書かれた作品。「安」は赤く縁取られ黒い線が重なり、「土」は黄色に赤い丸と線、「もも」はピンクと黄色、「ヤ」は茶と黄の縞、「マ」は青い波模様。"),
         en=dict(grade=_J2["en"], subject="Social studies (history)", title="“Azuchi-Momoyama,” one character at a time",
                 desc="She gave each character its own color and script. The red circles and lines on 土 show “everyone having fun and on familiar terms.” Momo is in hiragana because it is Japanese culture; yama is in katakana for things that came from abroad.",
                 desc_jidai="Her teacher assumed students would draw the facts taught in class. Instead, the lines on 土 show “everyone having fun and on familiar terms.” There is no single right way to picture a historical era.",
                 alt="The phrase Azuchi-Momoyama in mixed Japanese scripts: a red, scratched first character, a yellow one dotted with red circles and lines, pink and yellow momo, a striped ya and a blue wave-patterned ma.")),
    dict(key="inochi", img="inochi.jpg", w=1000, h=750, color=_SCI, book=dict(ja="book2", en="book4"),
         spots=["home", "kotoba"],
         ja=dict(grade="小学5年", subject="理科", title="命をつつむ、4色の炎",
                 desc="生き物や人の誕生を学んだ単元の終わりに描いた作品です。炎の色は年齢を表し、外側のおれんじが0〜20歳、内側へ進むほど年をとり、まんなかが90〜100歳。「いのちはすごくはかないからです」と書いています。",
                 desc_kotoba="説明には「いのちはすごくはかないからです」と書かれています。そのことばの奥にある「年齢ごとに色が変わる命の炎」という人の一生への深い見方を、色と形が見えるかたちにしています。ことばだけでは伝えきれない思いが、絵の中にあります。",
                 alt="「命」という字を中心に、水色・赤・黄・オレンジの層が炎のように取り囲む作品。"),
         en=dict(grade="Elementary, Grade 5", subject="Science", title="A four-color flame around life",
                 desc="Drawn at the end of a unit on how living things are born and grow. Each layer is an age: orange on the outside is 0 to 20, the ages rise toward the center, 90 to 100. “When this flame burns out, the person dies.”",
                 desc_kotoba="Behind his written explanation lies a striking view of a human life: a flame whose color changes with age. The colors and shapes make that view visible. Some thoughts are more than words alone can carry.",
                 alt="The character for life at the center, surrounded like a flame by layers of light blue, red, yellow and orange.")),
    dict(key="speech-c", img="speech-c.jpg", w=632, h=262, color=_ENG, book="book4", spots=["home"],
         ja=dict(grade="中学校", subject="英語", title="「speech」は、みんなが幸せになるもの",
                 desc="「スピーチをすると、話す人も聞く人も幸せになれる。だから全部の色を入れたかった」。黒を選んだ友だちの作品と並べると、「なぜその色？」という本物の英語のやりとりが生まれました。",
                 alt="「speech」の文字を赤・青・オレンジ・ピンク・緑・黄で塗り分け、上に虹がかかった作品。"),
         en=dict(grade="Junior high", subject="English", title="“Speech” as joy for everyone",
                 desc="“When you give a speech, both the speaker and the listeners can become happy, so I wanted every colour in there.” Set beside a classmate’s black speech, it sparked the class’s first real English exchange: Why did you choose that colour?",
                 alt="The word speech in red, blue, orange, pink, green and yellow letters under a rainbow.")),
    dict(key="speech-d", img="speech-d.jpg", w=611, h=192, color=_ENG, book="book4", spots=["home", "image"],
         ja=dict(grade="中学校", subject="英語", title="色に、気持ちの英語をつける",
                 desc="「赤は情熱、オレンジはふつう、緑はやさしい、青は悲しい、紫は難しい、黄色は太陽」。自分で決めた色の意味を英語で書き、その色で「speech」を塗りました。",
                 desc_image="色を選んだあと、その色に英語で名前をつけました。「赤は情熱、青は悲しい、紫は難しい」。絵を説明したいという気持ちが、新しいことばを探す理由になりました。",
                 alt="「speech」の各文字を赤・黄・青・ピンク・黄・緑の線で縁取った作品。"),
         en=dict(grade="Junior high", subject="English", title="Giving every colour a feeling",
                 desc="“Red is passion, orange is normal, green is kind, blue is sad, purple is difficult, yellow is sunshine.” He wrote his own colour meanings in English, then coloured the letters of speech with them.",
                 desc_image="After choosing his colours, he named each one in English: red is passion, blue is sad, purple is difficult. Wanting to explain his picture gave him a real reason to reach for new words.",
                 alt="The letters of speech outlined in red, yellow, blue, pink, yellow and green.")),
    dict(key="kamakura-i-before", img="kamakura-i-before.jpg", w=1000, h=701, color=_SOC, book=dict(ja="book2", en="book4"), spots=["home"],
         ja=dict(grade=_J2["ja"], subject="社会（歴史）", title="「鎌倉」――単元のはじめ（Iさん）",
                 desc="武士の時代だから、かたいイメージの漢字に。紫は「はなやかではなく戦いばっかりやってた」と思う地味な色。弓と剣は中国と日本の対決、赤は「日本で戦い、いっぱい死んでそうだから」。",
                 alt="紫の「鎌倉」の文字を赤いギザギザの線がはさみ、下に弓と矢、刀、赤い点が描かれた作品。"),
         en=dict(grade=_J2["en"], subject="Social studies (history)", title="“Kamakura” at the start of the unit (I)",
                 desc="Kanji for a “hard” age of samurai; sober purple because it was “not gorgeous, just battles.” The bow and sword show China and Japan in confrontation, and the red is because “many people died there.”",
                 alt="The word Kamakura in purple between jagged red lines, with a bow and arrow, a sword and red spots below.")),
    dict(key="kamakura-i-after", img="kamakura-i-after.jpg", w=1000, h=710, color=_SOC, book=dict(ja="book2", en="book4"), spots=["home"],
         ja=dict(grade=_J2["ja"], subject="社会（歴史）", title="「鎌倉」――単元のおわり（Iさん）",
                 desc="上下に分けたのは源家の力。3代目で暗殺されて弱くなるので、剣がささった「倉」は小さく。後ろの「鎌鎌」は、はじめは隠れていたのにだんだん強くなった北条氏です。右上は元との戦い。",
                 alt="青と黄の「鎌」、剣が刺さった小さな「倉」、黄色い神さまのような人形、右上に元との戦いが描かれた作品。"),
         en=dict(grade=_J2["en"], subject="Social studies (history)", title="“Kamakura” at the end of the unit (I)",
                 desc="Split top and bottom for the Minamoto family’s power, weakened when the third shogun was assassinated, so the small 倉 is pierced by a sword. The repeated 鎌 behind it is the Hōjō clan, hidden at first, then strong. Top right: the Mongol invasions.",
                 alt="A blue and yellow kama character, a small kura pierced by swords, a yellow god-like figure, and a battle scene at the top right.")),
    dict(key="kamakura-k-before", img="kamakura-k-before.jpg", w=1000, h=717, color=_SOC, book=dict(ja="book2", en="book4"), spots=["home"],
         ja=dict(grade=_J2["ja"], subject="社会（歴史）", title="「鎌倉」――単元のはじめ（Kさん）",
                 desc="武士や幕府が中心の強いイメージだから「鎌」を大きく「ドカーン」と。「倉」が小さいのは、武士に働かされる農民。まわりの模様で、明るい感じと「ドヨーン」とした感じの両方を出しました。",
                 alt="黄土色の大きな「鎌」と小さな「倉」。まわりに赤い線、「倉」の上に青い雨のような線が描かれた作品。"),
         en=dict(grade=_J2["en"], subject="Social studies (history)", title="“Kamakura” at the start of the unit (K)",
                 desc="A big, sturdy 鎌 for a strong age centered on the samurai and the shogunate. The small 倉 is the farmers made to work for them. The patterns around them show a bright feeling and a gloomy one at once.",
                 alt="A large ochre kama and a small kura, with red strokes around them and blue rain-like lines over kura.")),
    dict(key="kamakura-k-after", img="kamakura-k-after.jpg", w=1000, h=711, color=_SOC, book=dict(ja="book2", en="book4"), spots=["home"],
         ja=dict(grade=_J2["ja"], subject="社会（歴史）", title="「鎌倉」――単元のおわり（Kさん）",
                 desc="新しい政治や約束ができた時代なので、漢字と角字でガッチリと。かねへんは新しいことがたくさんできた黄色、「兼」は悪い事件や殺しもあったので黒に。「倉」は、税をおさめていた農民です。",
                 alt="黄色のかねへん、赤い線の中に黒い「兼」、こげ茶の「倉」で描かれた「鎌倉」。"),
         en=dict(grade=_J2["en"], subject="Social studies (history)", title="“Kamakura” at the end of the unit (K)",
                 desc="Kanji mixed with blocky square-style letters, for an age of new politics and agreements. The gold radical is yellow for the many new things; the rest of 鎌 turns black for the violent events. The small 倉 is still the farmers, who paid taxes.",
                 alt="Kamakura drawn with a yellow metal radical, a black character inside red hatching, and a dark brown kura.")),
    dict(key="speech-a", img="speech-a.jpg", w=611, h=177, color=_ENG, book="book4", spots=["intro"],
         ja=dict(grade="中学校", subject="英語", title="【色】黒は「緊張」の色",
                 desc="「スピーチする友だちは、すごく明るく輝いて見える。でも黒も残した。黒は緊張の色だから」。外は輝いて、内側は緊張。色が、ことばにしにくい気持ちを先に表しています。",
                 alt="「speech」の文字の上半分が黄色とオレンジ、下半分が黒く塗られた作品。"),
         en=dict(grade="Junior high", subject="English", title="Color: black is the colour of nerves",
                 desc="“When classmates give their speeches they look so bright. But I left some black, because black is the colour of being nervous.” Shining outside, nervous underneath: the color says it before the words do.",
                 alt="The word speech colored yellow and orange on top and black underneath.")),
    dict(key="speech-b", img="speech-b.jpg", w=760, h=308, color=_ENG, book="book4", spots=["intro"],
         ja=dict(grade="中学校", subject="英語", title="【形】文字の中に、話す人と聞く人",
                 desc="文字の中に話し手と聞き手を描き、いろいろな気持ちがまざっているので多くの色で塗りました。スピーチを「聞き手と一緒につくるもの」ととらえていることが、形から伝わります。",
                 alt="「speech」の文字を青・ピンク・水色・赤・黄色で塗り、右上に太陽が描かれた作品。"),
         en=dict(grade="Junior high", subject="English", title="Shape: a speaker and a listener inside the word",
                 desc="She drew a speaker and a listener inside the letters and used many colors because a speech mixes so many feelings. The shapes show how she sees a speech: as something made together with the audience.",
                 alt="The word speech in blue, pink, light blue, red and yellow letters, with a sun at the top right.")),
]


def works_for(spot):
    return [w for w in WORKS if spot in w["spots"]]


def work_book(wk, lang):
    """作品の出典の本（BOOKS の dict）。日英で出典が違う作品にも対応。"""
    return book_by(wk["book"] if isinstance(wk["book"], str) else wk["book"][lang])


def book_page(b, lang):
    """出版情報ページの、その本の紹介の位置（#book-番号）。"""
    return ("/publications.html" if lang == "ja" else "/en/publications.html") + f"#book-{BOOKS.index(b) + 1}"


def work_by_img(src):
    """画像のパス（/assets/img/works/〜）から WORKS の作品を探す。ブログ本文の画像にも使う。"""
    name = src.split("?")[0].rsplit("/", 1)[-1]
    return next((w for w in WORKS if w["img"] == name), None)


def work_buy(wk, lang):
    """作品の出典の本の、そのページの言語で一番目に出す Amazon の URL（日本語ページは日本、英語ページで英語版は Amazon.com）。"""
    return amazon_links(work_book(wk, lang), lang, short=True)[0]


def _work(wk, lang, H, h="h3", cls="work", spot=None):
    t = wk[lang]
    j = H.jp if lang == "ja" else H.esc
    b = work_book(wk, lang)
    desc = t.get(f"desc_{spot}", t["desc"]) if spot else t["desc"]
    # 方針（12/4 ご依頼）：子どもの作品の画像と出典の書名は、どちらも出典の本の Amazon（買える版）へリンクする。
    #   英語版の本は、日本語ページでは Amazon.co.jp、英語ページでは Amazon.com が先。もう一方とほかの国は横・下に。
    #   どのページに作品を載せるときも、この _work() を使う。
    links = amazon_links(b, lang, short=True)
    (first_label, first_url), rest = links[0], links[1:]
    title = (f'『{H.esc(b["short_ja"])}』' if lang == "ja"
             else f'<i>{H.esc(b["gloss_en"] if b["key"] != "book4" else b["title_en"])}</i>')
    raw_name = b["short_ja"] if lang == "ja" else b["title_en"]
    name = H.esc(raw_name)
    go = f'{first_label}で見る：『{raw_name}』' if lang == "ja" else f'View on {first_label}: {raw_name}'  # go は下で H.esc するので、ここではエスケープしない（二重エスケープで「&amp;amp;」になっていた）
    ext = ' target="_blank" rel="noopener"'
    more = "".join(f'<a class="buy" href="{u}"{ext} aria-label="{lb}{"：" if lang == "ja" else ": "}{name}">{lb} ↗</a>' for lb, u in rest)
    src = (f'{"出典：" if lang == "ja" else "From "}<a class="srcbook" href="{first_url}"{ext} aria-label="{H.esc(go)}">{title}'
           f'<span class="via">{first_label} ↗</span></a>{more}')
    img = f'/assets/img/works/{wk["img"]}'
    return (f'<figure class="{cls}" style="--k:{wk.get("color", "var(--c1)")}">'
            f'<a class="wimg" href="{first_url}"{ext} aria-label="{H.esc(go)}">'
            f'<img src="{img}" alt="{H.esc(t["alt"])}" width="{wk["w"]}" height="{wk["h"]}" loading="lazy" decoding="async"></a>'
            f'<figcaption><ul class="wmeta"><li>{H.esc(t["grade"])}</li><li>{H.esc(t["subject"])}</li></ul>'
            f'<{h}>{j(t["title"])}</{h}><p>{j(desc)}</p><p class="src">{src}</p>{amazon_more_html(b, lang, compact=True)}</figcaption></figure>')


def _works_home(lang, H):
    items = works_for("home")
    if not items:
        return ""
    if lang == "ja":
        head = ('<div class="sec-head"><span class="en">Student Works</span><h2 id="works-h">子どもたちの「色と形」</h2>'
                f'<p>{H.jp("書籍に掲載した、小・中学生の作品の一部です。同じ問いでも、選ぶ色と形は一人ひとり違います。その違いから、対話が始まります。")}</p></div>')
        more = '<div class="btn-row"><a class="btn" href="/publications.html">作品が載っている本</a></div>'
    else:
        head = ('<div class="sec-head"><span class="en">Student work</span><h2 id="works-h">What students draw</h2>'
                '<p>A few of the elementary and junior-high works published in our books. Given the same question, every student picks different colors and shapes, and that is where the conversation starts.</p></div>')
        more = '<div class="btn-row"><a class="btn" href="/en/publications.html">The books</a></div>'
    return (f'<section class="band white works" aria-labelledby="works-h"><div class="wrap">{head}'
            f'<div class="wgrid">{"".join(_work(w, lang, H) for w in items)}</div>{more}</div></section>')


def _works_row(spot, lang, H, label_ja, label_en):
    items = works_for(spot)
    if not items:
        return ""
    label = H.jp(label_ja) if lang == "ja" else H.esc(label_en)
    return (f'<div class="wrow"><p class="wrow-h">{label}</p>'
            f'<div class="wgrid n{len(items)}">{"".join(_work(w, lang, H, "h4", spot=spot) for w in items)}</div></div>')


def cover(b, lang, H, w=480, h=706, eager=False):
    alt = f'『{b["plain_ja"]}』の表紙' if lang == "ja" else f'Cover of {b["title_en"]}'
    return (f'<figure class="cover" style="--cb:{b["cb"]}"><span class="fb">{H.esc(b["short_ja"])}</span>'
            f'<img data-fb src="/assets/img/{b["mid"]}" alt="{H.esc(alt)}" width="{w}" height="{h}"'
            f'{LAZY[eager]} decoding="async"></figure>')


def book_cta(lang, key, H):
    b = book_by(key)
    n = BOOKS.index(b) + 1
    if lang == "ja":
        title, lab, more, buy = b["plain_ja"], "この記事の話題をくわしく", "本の詳細", "Amazonで見る"
        sub = b["catch_ja"]
        link = f"/publications.html#book-{n}"
    else:
        title, lab, more, buy = (b["title_en"] + (f' — {b["gloss_en"]}' if key != "book4" else "")), "Go deeper in the book", "About the book", "View on Amazon"
        sub = b["desc_en"]
        link = f"/en/publications.html#book-{n}"
    return (f'<aside class="bookcta">{cover(b, lang, H, 240, 353)}<div><span class="en">{lab}</span>'
            f'<p class="bt-title">{H.T(lang, title)}</p><p class="bt-sub">{H.T(lang, sub)}</p>'
            f'<div class="btn-row">{amazon_buttons(b, lang)}'
            f'<a class="btn" href="{link}">{more}</a></div>{amazon_more_html(b, lang)}</div></aside>')


# ------------------------------------------------------------------ page art
HEAD_PATH = ("M112 446C112 386 84 352 74 300C58 220 84 128 164 92C236 60 326 76 366 138C386 168 390 194 387 220"
             "L414 270C418 278 412 284 402 285L396 288C400 300 398 310 394 316C398 324 396 334 386 338"
             "C384 360 366 370 336 368C316 368 306 380 306 400L306 446")


def head_shapes(anim=True):
    f = (lambda c: f' class="fl {c}"') if anim else (lambda c: "")
    return (f'<g{f("")}><circle cx="178" cy="178" r="50" fill="#EB5F0A" opacity=".93"/></g>'
            f'<g{f("d2")}><path d="M258 104 322 222H194Z" fill="#37790A" opacity=".9"/></g>'
            f'<g{f("d3")}><rect x="118" y="218" width="68" height="68" rx="3" transform="rotate(-14 152 252)" fill="#8B0000" opacity=".9"/></g>'
            f'<g{f("d2")}><path d="M212 292a52 52 0 0 1 104 0Z" fill="#660AAA" opacity=".9"/></g>'
            '<circle cx="302" cy="158" r="9" fill="none" stroke="#1d1915" stroke-width="2.6"/>'
            '<circle cx="240" cy="248" r="5" fill="#1d1915"/><circle cx="122" cy="150" r="4" fill="#1d1915"/>')


def hero_art(word, label):
    return f'''<svg viewBox="0 0 520 470" role="img" aria-label="{label}">
<circle cx="246" cy="250" r="206" fill="#F4E0C8"/>
<g style="mix-blend-mode:multiply">{head_shapes()}</g>
<path d="{HEAD_PATH}" fill="none" stroke="#1d1915" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M314 118C344 70 384 52 414 62" fill="none" stroke="#EB5F0A" stroke-width="4.5" stroke-linecap="round" stroke-dasharray="0.1 11"/>
<g transform="translate(408 28)"><path d="M27 0H75A27 27 0 0 1 75 54H40L22 70 26 53A27 27 0 0 1 27 0Z" fill="#fff" stroke="#1d1915" stroke-width="2.6" stroke-linejoin="round"/>
<text x="51" y="35" text-anchor="middle" font-family="Zen Old Mincho,Fraunces,Georgia,serif" font-size="{21 if word == "ことば" else 20}" font-weight="700" fill="#1d1915">{word}</text></g>
</svg>'''


UNDERLINE = ('<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path d="M3 13C40 4 72 18 106 10S168 5 197 12" '
             'fill="none" stroke="#EB5F0A" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')

SEAL = ('<svg class="seal" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="#fff" stroke="#8B0000" stroke-width="2"/>'
        '<circle cx="24" cy="24" r="16.5" fill="none" stroke="#8B0000" stroke-width="1" stroke-dasharray="2 2.6"/>'
        '<circle cx="19" cy="21" r="6" fill="#EB5F0A"/><path d="M27 14 34 27H20Z" fill="#37790A" opacity=".9"/>'
        '<path d="M17 33a7 7 0 0 1 14 0Z" fill="#660AAA"/></svg>')


# ---- 「茨城大学発ベンチャー」称号の金のメダル（トップ上部のバッジ）
GOLD_STOPS = [(0, "#8A6512"), (.2, "#E3C35E"), (.36, "#FFF1B8"), (.5, "#C9A227"), (.68, "#F4DE8E"), (.84, "#A67C1A"), (1, "#E2C46A")]


def _gold_grad(gid, x1=0, y1=0, x2=120, y2=120):
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in GOLD_STOPS)
    return f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{stops}</linearGradient>'


def medal(uid):
    """金のロゼット（菊の花びらのような縁）。トップ上部の称号バッジに使う小さなメダル（文字・リボンなし）。"""
    import math
    g, gr = f"g{uid}", f"gr{uid}"
    cx, cy, R, n = 60, 58, 46, 28
    petals = "".join(f'<circle cx="{cx + R * math.cos(2 * math.pi * i / n):.2f}" cy="{cy + R * math.sin(2 * math.pi * i / n):.2f}" r="6.4"/>'
                     for i in range(n))
    edge = f'<g fill="url(#{g})">{petals}<circle cx="{cx}" cy="{cy}" r="{R}"/></g>'
    inner = (f'<circle cx="{cx}" cy="{cy}" r="38" fill="none" stroke="#7a5a10" stroke-width="1.2" opacity=".55"/>'
             f'<circle cx="{cx}" cy="{cy}" r="34" fill="url(#{gr})"/>'
             f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#FFF6D2" stroke-width="1" stroke-dasharray="1.6 2.4" opacity=".9"/>')
    face = ('<circle cx="51" cy="54" r="8" fill="#EB5F0A"/><path d="M63 40 74 59H52Z" fill="#37790A"/>'
            '<rect x="47" y="61" width="11" height="11" fill="#8B0000" transform="rotate(-10 52 66)"/><path d="M60 74a9 9 0 0 1 18 0Z" fill="#660AAA"/>')
    defs = f'<defs>{_gold_grad(g)}{_gold_grad(gr, 120, 0, 0, 120)}</defs>'
    return f'<svg class="seal" viewBox="7 5 106 106" aria-hidden="true">{defs}{edge}{inner}{face}</svg>'


def _award_news(lang, H):
    """トップページの称号のお知らせ（生成りの帯に写真と文章）。
    12/4 に紅地・金箔・金メダルの華やかな版を試したが、ご意見で元の見た目に戻した。"""
    if lang == "ja":
        j = H.jp
        return f'''<section class="band sand news" aria-labelledby="news-h"><div class="wrap newsgrid">
<a href="/blog/{AWARD_SLUG}.html" class="newsimg"><img src="/assets/img/news/venture-2026-top.jpg" alt="称号記を手にする代表理事 打越正貴と佐川泰弘学長" width="900" height="810" loading="lazy" decoding="async"></a>
<div><span class="en">News</span><h2 id="news-h">{j("「茨城大学発ベンチャー」の称号をいただきました")}</h2>
<p>{j("2026年11月16日、国立大学法人茨城大学から、当研究所に「茨城大学発ベンチャー」の称号が授与されました。茨城大学での教育と研究から生まれた「色と形」を、これからも学校・福祉・企業の現場へ届けてまいります。")}</p>
<p class="note">写真左：代表理事 打越正貴　右：佐川泰弘学長</p>
<div class="btn-row"><a class="pill" href="/blog/{AWARD_SLUG}.html">お知らせを読む</a></div></div>
</div></section>'''
    return f'''<section class="band sand news" aria-labelledby="news-h"><div class="wrap newsgrid">
<a href="/en/blog/{AWARD_SLUG}.html" class="newsimg"><img src="/assets/img/news/venture-2026-top.jpg" alt="Representative Director Masaki Uchikoshi and Ibaraki University President Yasuhiro Sagawa holding the certificate" width="900" height="810" loading="lazy" decoding="async"></a>
<div><span class="en">News</span><h2 id="news-h">Recognized as an Ibaraki University Venture</h2>
<p>On November 16, 2026, Ibaraki University awarded our institute the title of Ibaraki University Venture. Color &amp; Shape grew out of teaching and research at the university, and we are proud to carry it into classrooms, workplaces and care settings.</p>
<p class="note">Left: Representative Director Masaki Uchikoshi. Right: Ibaraki University President Yasuhiro Sagawa.</p>
<div class="btn-row"><a class="pill" href="/en/blog/{AWARD_SLUG}.html">Read the news</a></div></div>
</div></section>'''


def banner(word, color, inner):
    return (f'<svg viewBox="0 0 480 340" role="img" aria-label="{word}"><rect width="480" height="340" fill="#FFF8F1"/>{inner}'
            f'<path d="M44 244H436M44 306H436" stroke="{color}" stroke-width="2"/>'
            f'<text x="240" y="288" text-anchor="middle" font-family="Bodoni Moda,Fraunces,Didot,Georgia,serif" font-size="38" letter-spacing="16" fill="{color}">{word}</text></svg>')


ART_KOTOBA = banner("KOTOBA", "#EB5F0A",
    '<circle cx="146" cy="96" r="48" fill="#EB5F0A" opacity=".85"/><path d="M342 34 396 136H288Z" fill="#37790A" opacity=".85"/>'
    '<rect x="306" y="120" width="58" height="58" transform="rotate(12 335 149)" fill="#8B0000" opacity=".85"/>'
    '<path d="M92 196a40 40 0 0 1 80 0Z" fill="#660AAA" opacity=".8"/>'
    '<path d="M205 46H275A55 55 0 0 1 275 156H238L208 188 214 156H205A55 55 0 0 1 205 46Z" fill="#fff" stroke="#1d1915" stroke-width="2.6" stroke-linejoin="round"/>'
    '<circle cx="210" cy="101" r="5.5" fill="#1d1915"/><circle cx="240" cy="101" r="5.5" fill="#1d1915"/><circle cx="270" cy="101" r="5.5" fill="#1d1915"/>')
_grid = "".join(f'<rect x="{62 + 40 * i}" y="{48 + 40 * j}" width="30" height="30" rx="2" fill="#cdbdab"/>' for i in range(3) for j in range(3))


def art_jidai(a, b):
    return banner("JIDAI", "#8B0000", _grid +
        '<path d="M196 104H270M256 92 270 104 256 116" fill="none" stroke="#1d1915" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="330" cy="76" r="30" fill="#EB5F0A"/><path d="M402 42 442 116H362Z" fill="#37790A"/>'
        '<rect x="300" y="118" width="50" height="50" transform="rotate(-12 325 143)" fill="#8B0000"/>'
        '<path d="M372 172a36 36 0 0 1 72 0Z" fill="#660AAA"/><circle cx="440" cy="148" r="7" fill="none" stroke="#1d1915" stroke-width="2.4"/>'
        f'<text x="122" y="214" text-anchor="middle" font-family="Zen Maru Gothic,Inter,sans-serif" font-size="15" fill="#5b4d43">{a}</text>'
        f'<text x="372" y="214" text-anchor="middle" font-family="Zen Maru Gothic,Inter,sans-serif" font-size="15" fill="#5b4d43">{b}</text>')


ART_IMAGE = banner("IMAGE", "#37790A",
    f'<circle cx="240" cy="118" r="98" fill="#F4E0C8"/><g transform="translate(148 24) scale(.42)">'
    f'<g style="mix-blend-mode:multiply">{head_shapes(False)}</g><path d="{HEAD_PATH}" fill="none" stroke="#1d1915" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'
    '<g stroke="#37790A" stroke-width="3" stroke-linecap="round"><path d="M352 54 372 40M362 92H386M352 128 372 142"/></g>')

PLAY = '<span class="play"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span>'


# ------------------------------------------------------------------ pages
def pages(lang, H):
    import sys
    import howto  # 「色と形」の使い方ページ（.github/scripts/howto.py）
    import faq  # よくある質問ページ（.github/scripts/faq.py、2026年12月5日追加）
    import research  # 研究業績・論文のつながりマップ（.github/scripts/research.py、2026年12月25日追加）
    base = PAGES_JA(H) if lang == "ja" else PAGES_EN(H)
    me = sys.modules[__name__]
    import moral_maps  # 道徳教材つながりマップ（入口と教材ごとのマップ。1つ目は「手品師」。2026年12月27日、研究業績とは別のコンテンツに）
    import youtube  # YouTube チャンネルの紹介（/videos.html。2026年12月28日）
    import workshops  # ワークショップ／研修（/workshops.html。2026年12月30日）
    import history  # 本法人の歩み（/history.html。フッターから。2026年12月30日）
    return base + howto.pages(lang, H, me) + faq.pages(lang, H, me) + why.pages(lang, H, me) + research.pages(lang, H, me) + moral_maps.pages(lang, H, me) + youtube.pages(lang, H, me) + workshops.pages(lang, H, me) + history.pages(lang, H, me)


def _officers_rows(lang, H):
    page = UI[lang]["members"]
    rows = [f'{H.esc(r)}　<a href="{page}#{m["id"]}">{H.esc(n)}</a>' if lang == "ja" else f'{H.esc(r)}: <a href="{page}#{m["id"]}">{H.esc(n)}</a>'
            for (r, n), m in zip(OFFICERS[lang], MEMBERS)]
    more = "役員紹介を見る" if lang == "ja" else "Meet the team"
    return "<br>".join(rows) + f'<br><a class="more" href="{page}">{more}</a>'


def books_ld():
    """出版情報の本（schema.org Book）の一覧。日英の出版情報ページで同じものを使う。著者は役員紹介の人（@id）とつなぐ。"""
    items = []
    for i, b in enumerate(BOOKS):
        d = {"@type": "Book", "@id": SITE_URL + f"/publications.html#book-{i + 1}", "name": b["plain_ja"],
             "author": [{"@type": "Person", "@id": SITE_URL + "/members.html#" + mid, "name": n}
                        for mid, n in (("uchikoshi", "打越正貴"), ("miyamoto", "宮本浩紀"))],
             "publisher": {"@type": "Organization", "name": b["publisher_ja"]}, "datePublished": b["iso"],
             "image": SITE_URL + "/assets/img/" + b["mid"], "inLanguage": "en" if b["key"] == "book4" else "ja", "url": b["url"],
             "about": {"@type": "Thing", "name": "色と形（Color & Shape）"},
             **({"sameAs": [b["url_intl"]] + [u for _, u in amazon_more(b)]} if b.get("url_intl") else {})}
        if b["isbn"]:
            d["isbn"] = b["isbn"].replace("-", "")
        if b.get("award_ld"):
            d["award"] = b["award_ld"]
        items.append({"@type": "ListItem", "position": i + 1, "item": d})
    return items


def _notrack_page(lang, H):
    """理事・関係者向け：開いたブラウザをアクセス解析から外すページ（/notrack.html・/en/notrack.html）。
    検索には出さない（noindex・サイトマップに入れない）。外す処理は head の analytics_tags() がこのページのパスを見て行い、
    ここでは結果を目で見てわかるように表示するだけ。元に戻すのは /?notrack=0（2026年12月27日、ご依頼）。"""
    ja = lang == "ja"
    j = H.jp if ja else (lambda s: s)
    if ja:
        cr = [("ホーム", "/"), ("アクセス数から外す", "/notrack.html")]
        body = H.phero("ja", "For our team", "アクセス数から外す",
                       j("理事・関係者向けのページです。") + "<br>" + j("このページを開いたブラウザでは、ホームページの閲覧をアクセス解析に数えません。"),
                       "c", "var(--c1)", "#EB5F0A", cr)
        msg = dict(nojs="このページは JavaScript を使います。JavaScript をオンにして、開き直してください。",
                   ok="このブラウザでは、アクセス数に数えない設定になりました。",
                   ng="このブラウザでは設定を保存できませんでした（プライベートブラウズやサイトデータの保存を止める設定のときに起こります）。")
        notes = ["スマホ・パソコン・タブレットなど、端末ごとに一度ずつ開いてください。同じ端末でも、Safari・Chrome など、ブラウザが違えば別に開きます。",
                 "ブラウザの履歴やサイトのデータを消すと、この設定も消えます。そのときは、もう一度このページを開いてください。",
                 "プライベートブラウズ（シークレットモード）では、ウィンドウを閉じると設定が消えます。",
                 "これまでのアクセスの記録は、さかのぼっては変わりません。"]
        back = '<a class="btn" href="/?notrack=0">元に戻す（ふつうに数える）</a><a class="pill" href="/">トップページへ</a>'
        title, desc = f"アクセス数から外す（理事・関係者向け）｜{ORG_JA}", "理事・関係者向け：このページを開いたブラウザでは、ホームページの閲覧をアクセス解析に数えません。"
        alt = "/en/notrack.html"
    else:
        cr = [("Home", "/en/"), ("Exclude this browser", "/en/notrack.html")]
        body = H.phero("en", "For our team", "Exclude this browser from analytics",
                       "A page for our board and staff. Once you open it, visits from this browser are no longer counted in the site’s analytics.",
                       "c", "var(--c1)", "#EB5F0A", cr)
        msg = dict(nojs="This page needs JavaScript. Please turn it on and reload.",
                   ok="Done. Visits from this browser will not be counted.",
                   ng="This browser could not save the setting (this happens in private browsing or when site data is blocked).")
        notes = ["Open this page once on each device — phone, computer, tablet — and in each browser you use (Safari, Chrome and so on).",
                 "Clearing your browser history or site data also clears this setting. If you do, open this page again.",
                 "In private or incognito windows, the setting disappears when you close the window.",
                 "Visits recorded before today stay as they are."]
        back = '<a class="btn" href="/en/?notrack=0">Undo (count this browser again)</a><a class="pill" href="/en/">Back to home</a>'
        title, desc = "Exclude this browser from analytics (for our team) | Learning Planning Institute", "For our board and staff: visits from a browser that opens this page are not counted in the site’s analytics."
        alt = "/notrack.html"
    status = (f'<div class="nt-status" id="nt-status" role="status"><p class="nt-msg">{H.esc(msg["nojs"])}</p></div>'
              '<script>(function(){var b=document.getElementById("nt-status"),ok=false;'
              'try{ok=localStorage.getItem("lpi-notrack")==="1"}catch(e){}'
              f'b.className="nt-status "+(ok?"is-ok":"is-ng");b.querySelector(".nt-msg").textContent=ok?{json.dumps(msg["ok"], ensure_ascii=False)}:{json.dumps(msg["ng"], ensure_ascii=False)};'
              '})();</script>')
    lis = "".join(f"<li>{j(H.esc(n)) if ja else H.esc(n)}</li>" for n in notes)
    body += (f'<section class="band"><div class="wrap"><div class="prose">{status}<ul class="nt-notes">{lis}</ul>'
             f'<div class="btn-row">{back}</div></div></div></section>')
    return dict(path="/notrack.html" if ja else "/en/notrack.html", alt=alt, title=title, desc=desc, body=body, crumbs=cr,
                cta=False, sitemap=False, noindex=True)


def _person_ld(m, lang):
    """役員1人分の構造化データ（schema.org Person）。名前・読み・所属で検索されたときの手がかりになる。"""
    page = UI[lang]["members"]
    alts = [m["name"][:2] + " " + m["name"][2:], m["kana"], m["en"]]
    d = {"@context": "https://schema.org", "@type": "Person", "@id": SITE_URL + "/members.html#" + m["id"],
         "name": m["name"], "alternateName": [a for a in alts if a], "url": SITE_URL + page + "#" + m["id"],
         "jobTitle": m["role_ja"] if lang == "ja" else m["role_en"],
         "description": (m["aff_ja"] + "。" + m["bio_ja"][0]) if lang == "ja" else (m["aff_en"] + ". " + m["bio_en"][0]),
         "worksFor": [{"@type": "Organization", "@id": SITE_URL + "/#org", "name": ORG_JA}] + ([m["org"]] if m["org"] else []),
         "knowsAbout": m["knows"]}
    if m["org"]:
        d["affiliation"] = m["org"]
    if m.get("alumni"):
        d["alumniOf"] = m["alumni"]
    aw = m.get("awards_ja" if lang == "ja" else "awards_en")
    if aw:
        d["award"] = [f"{t}（{y}）" if lang == "ja" else f"{t} ({y})" for y, t in aw]
    if m["links"]:
        d["sameAs"] = [u for *_, u in m["links"]]
    return d


def _members_page(lang, H):
    """役員紹介ページ（日英）。"""
    ja = lang == "ja"
    j = H.jp if ja else (lambda s: H.esc(s))
    cards = []
    for m in MEMBERS:
        k, col = m["shape"]
        role = m["role_ja"] if ja else m["role_en"]
        if ja:
            name = f'<h2>{H.esc(m["name"])}</h2>'
            sub = " ".join(f"<span>{H.esc(x)}</span>" for x in (m["kana"], m["en"]) if x)
            sub = f'<p class="yomi">{sub}</p>' if sub else ""
        elif m["en"]:
            name = f'<h2>{H.esc(m["en"])}</h2>'
            sub = f'<p class="yomi"><span lang="ja">{H.esc(m["name"])}</span></p>'
        else:
            name = f'<h2 lang="ja">{H.esc(m["name"])}</h2>'
            sub = ""
        bio = "".join(f"<p>{j(p)}</p>" for p in (m["bio_ja"] if ja else m["bio_en"]))
        # 経歴・学歴・主な受賞（12/31 ご依頼：茨城大学より前の経歴も）。年のない項目は年を出さない
        def _tl(items, cls):
            li = "".join(f'<li>{"<b>" + H.esc(y) + "</b>" if y else ""}<span>{j(t)}</span></li>' for y, t in items)
            return f'<ol class="{cls}">{li}</ol>'
        hl = ("経歴", "学歴・学位", "主な受賞") if ja else ("Career", "Education", "Selected awards")
        car, edu, aw = (m.get(k + ("_ja" if ja else "_en")) or [] for k in ("career", "edu", "awards"))
        hist = ((f'<h3>{hl[0]}</h3>' + _tl(car, "tl") if car else "")
                + (f'<h3>{hl[1]}</h3><ul class="edu">' + "".join(f"<li>{j(e)}</li>" for e in edu) + "</ul>" if edu else "")
                + (f'<h3>{hl[2]}</h3>' + _tl(aw, "tl aw") if aw else ""))
        hist = f'<div class="mhist">{hist}</div>' if hist else ""
        links = "".join(f'<a href="{u}" target="_blank" rel="noopener">{H.esc(lj if ja else le)} ↗</a>' for lj, le, u in m["links"])
        if research.member_papers(m["id"]):  # 研究業績のページに論文があれば、そこへのリンク（12/25）
            links = f'<a href="{research.PATHS[lang][0]}">{"研究業績（論文・著書）" if ja else "Research (papers & books)"}</a>' + links
        links = f'<p class="mlinks">{links}</p>' if links else ""
        cards.append(f'<article class="member" id="{m["id"]}" style="--k:{col}">'
                     f'<div class="mhead">{H.shape(k, col)}<div><p class="role">{H.esc(role)}</p>{name}{sub}</div></div>'
                     f'<p class="aff">{j(m["aff_ja"] if ja else m["aff_en"])}</p>{bio}{hist}{links}</article>')
    names = "・".join(m["name"] for m in MEMBERS)
    if ja:
        cr = [("ホーム", "/"), ("本法人設立の主旨", "/about.html"), ("役員紹介", "/members.html")]
        body = H.phero("ja", "Our Team", "役員紹介",
                       j("「色と形」の研究と授業実践を重ねてきた4人が、法人の運営にあたっています。"), "c", "var(--c1)", "#EB5F0A", cr)
        foot = (f'<p class="note members-note">{j("「色と形」は、ことばになる前の頭の中のイメージを色と形で描き、思考を見えるかたちにする学びの手法です。")}'
                f'<br><a href="/#iro-katachi">「色と形」とは</a>　<a href="/howto.html">「色と形」の使い方</a>　'
                f'<a href="/publications.html">出版情報</a>　<a href="/about.html">本法人設立の主旨・法人概要</a>　<a href="/faq.html">よくある質問</a></p>')
        title = f"役員紹介（{names}）｜{ORG_JA}"
        desc = ("一般社団法人ラーニング・プランニング研究所の役員紹介。代表理事 打越正貴（茨城大学 特命研究員）、"
                "理事 宮本浩紀（茨城大学 教育方法開発コース）、理事 成井紀英（茨城県教育庁 鹿行教育事務所）、監事 今泉友里（茨城大学 講師）。"
                "ことばになる前のイメージを「色と形」で見える化する学びの研究と実践に取り組んでいます。")
        alt = "/en/members.html"
    else:
        cr = [("Home", "/en/"), ("About us", "/en/about.html"), ("Our team", "/en/members.html")]
        body = H.phero("en", "Our team", "Meet the team",
                       "The institute is run by four researchers and teachers who have built Color &amp; Shape through research and classroom practice.",
                       "c", "var(--c1)", "#EB5F0A", cr)
        foot = ('<p class="note members-note">Color &amp; Shape is a learning method in which learners draw the image in their head in color and shape, '
                'then put it into words.<br><a href="/en/#how">How it works</a>　<a href="/en/howto.html">How to try it</a>　'
                '<a href="/en/publications.html">Books</a>　<a href="/en/about.html">About us</a>　<a href="/en/faq.html">FAQ</a></p>')
        title = "Our team: Masaki Uchikoshi, Hiroki Miyamoto and the board | Learning Planning Institute"
        desc = ("The board of the Learning Planning Institute: Representative Director Masaki Uchikoshi (Ibaraki University), "
                "Director Hiroki Miyamoto (Ibaraki University), Director Norihide Narui (Ibaraki Prefectural Board of Education) and Auditor Yuri Imaizumi (Ibaraki University). "
                "They research and teach Color & Shape, an image-first learning method from Japan.")
        alt = "/members.html"
    body += f'<section class="band"><div class="wrap"><div class="members">{"".join(cards)}</div>{foot}</div></section>'
    ld = [H.ld_org(lang)] + [_person_ld(m, lang) for m in MEMBERS]
    return dict(path=UI[lang]["members"], alt=alt, title=title, desc=desc, body=body, crumbs=cr, ld=ld)


def _hand(pts, close=False):
    """点の列を、手で描いたような、なめらかな線（Catmull-Rom を3次ベジェに）にする。"""
    P = pts + pts[:3] if close else [pts[0]] + pts + [pts[-1]]
    d = f"M{P[1][0]:.1f} {P[1][1]:.1f}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


def _hero_lines():
    """右の絵の線：ふわふわ（雲）・とげとげ（星）・ぐるぐる（うず）・ずーん（重い山）。400×300 の箱を4つに分けて置く。
    毎回同じ形になるよう、ゆらぎは決まった値。"""
    import math
    import random
    rnd = random.Random(1218)
    j = lambda a: rnd.uniform(-a, a)
    cloud = []  # ふわふわ：小さな弧をつなげた雲
    cx, cy, rx, ry, n = 100, 66, 54, 30, 8
    for i in range(n):
        a0 = math.pi * 2 * i / n
        for k in range(5):
            a = a0 + (math.pi * 2 / n) * k / 5
            bump = 1 + 0.17 * math.sin(math.pi * k / 5)
            cloud.append((cx + rx * bump * math.cos(a) + j(.6), cy + ry * bump * math.sin(a) + j(.6)))
    star = []  # とげとげ：とがった星
    for i in range(22):
        a = math.pi * 2 * i / 22 - math.pi / 2
        r = (44 if i % 2 == 0 else 19) + j(4)
        star.append((300 + r * math.cos(a), 66 + r * math.sin(a)))
    star_d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in star) + "Z"
    sp = []  # ぐるぐる：うず
    for i in range(64):
        t = i / 63 * math.pi * 2 * 2.7
        r = 2 + 2.45 * t
        sp.append((100 + r * math.cos(t) + j(.5), 190 + r * .8 * math.sin(t) + j(.5)))
    mound = [(240, 214), (247, 196), (266, 180), (300, 173), (334, 180), (353, 196), (360, 214)]  # ずーん：低く重い山と、下へのびる線
    hatch = "".join(f"M{x} 222V{236 + (i % 2) * 7}" for i, x in enumerate((262, 286, 314, 338)))
    return [("fuwa", _hand(cloud, True)), ("toge", star_d), ("guru", _hand(sp)),
            ("zun", _hand(mound) + "M234 215H366" + hatch)]


HERO_TAGS = {"ja": (("ふわふわ", 100, 128), ("とげとげ", 300, 134), ("ぐるぐる", 100, 256), ("ずーん", 300, 262), "色は気持ち、形は知識や経験"),
             "en": (("fluffy", 100, 128), ("spiky", 300, 134), ("swirly", 100, 256), ("heavy", 300, 262), "Color for feelings, shape for knowledge")}


def _hero_shapes(lang):
    """トップの最初の画面（茶色のタイル）の右側の絵。読み上げない（aria-hidden）。
    2026年12月28日ご依頼で作り直し：「意味のわからない円・三角・四角・半円と吹き出し」をやめ、
    ぼんやりした色の光（色＝気持ち）の上に、手で描いたような線の形（形＝知識や経験）とオノマトペ（ふわふわ・とげとげ・ぐるぐる・ずーん）。
    「形」を絵で見せるときはロゴの●▲■◗ではなく手描きの線とオノマトペで、というご意見（YouTube の作り方）にもそろえた。"""
    t = HERO_TAGS[lang]
    paths = "".join(f'<path class="hl hl-{k}" d="{d}" pathLength="1"/>' for k, d in _hero_lines())
    tags = "".join(f'<text class="ht ht{i}" x="{x}" y="{y}">{w}</text>' for i, (w, x, y) in enumerate(t[:4]))
    return (f'<div class="hh-art" aria-hidden="true"><div class="hh-glow"><i></i><i></i><i></i><i></i></div>'
            f'<svg viewBox="0 0 400 300">{paths}{tags}</svg><p class="hh-cap">{t[4]}</p></div>')


def _award_badge(lang, H):
    if lang == "ja":
        return (f'<a class="award" href="/blog/{AWARD_SLUG}.html">{medal("b")}<span><b>茨城大学発ベンチャー</b>'
                f'<small>国立大学法人茨城大学より称号授与（2026年11月16日）</small></span></a>')
    return (f'<a class="award" href="/en/blog/{AWARD_SLUG}.html">{medal("b")}<span><b>An Ibaraki University Venture</b>'
            f'<small>Officially recognized by Ibaraki University, Nov 16, 2026</small></span></a>')


def _badge(text, url, label):
    """書籍の受賞バッジ。出典URLがあれば、主催者の発表ページへのリンクにする。"""
    if not url:
        return f'<span class="badge">{text}</span><br>'
    return (f'<a class="badge" href="{url}" target="_blank" rel="noopener" title="{label}" aria-label="{text} — {label}">'
            f'{text}<span class="ext" aria-hidden="true"></span></a><br>')


# ---- トップページ「ピックアップ」：受賞・掲載・連載・論文。リンク先は第三者（主催者・掲載元）のページ
KYOIKU_SERIES = [  # 小学館「みんなの教育技術」【連載】「色と形」で子どものアタマとココロが見えてくる！！
    ("#01", "2024.8.1", "https://kyoiku.sho.jp/327081/", "言葉って万能じゃない！ あらゆる子どもに相互理解のさらなるチャンスを。",
     "Words aren’t everything: making children’s thinking visible"),
    ("#02", "2024.8.9", "https://kyoiku.sho.jp/319708/", "夏休み明け、教室に入るのをためらっている子にどう向き合う？",
     "After summer break: helping hesitant children share their worries"),
    ("#03", "2024.8.23", "https://kyoiku.sho.jp/319837/", "どうしても似てしまう道徳科の発表。",
     "Moral education: seeing the differences in children’s views"),
    ("#04", "2025.6.26", "https://kyoiku.sho.jp/388962/", "小学二年生国語「かさこじぞう」学び合い実践",
     "Grade 2 language arts: Kasa Jizō"),
    ("#05", "2025.7.1", "https://kyoiku.sho.jp/389176/", "国語「ごんぎつね」で気持ちの変化を学ぶための、「色と形」を使った実践",
     "Language arts: Gon, the Little Fox"),
]
PICKUP_URL = dict(
    award="https://pubfun.jp/pressrelease/20230328/",
    tosho="https://ten.tokyo-shoseki.co.jp/detail/119925/",
    rmap="https://researchmap.jp/airu",
    sokyoken="https://www.sokyoken.or.jp/business/kenkyusyou/",
    ibaraki="https://www.ibaraki.ac.jp/news/n/2025/04/30014133.html",
)


def _pickup(lang, H):
    # カードの印は意味を表す線のアイコン（12/6 ご依頼。メニューの塗りの形の印と重ならないように）
    U, x = PICKUP_URL, ' target="_blank" rel="noopener"'
    if lang == "ja":
        j = H.jp
        ser = "".join(f'<li><a href="{u}"{x}><span class="no">{n}</span><span>{j(t)}</span><time>{d}</time></a></li>'
                      for n, d, u, t, _ in KYOIKU_SERIES)
        cards = [
            ("mic", "#EB5F0A", "紹介", "2025年4月30日", "茨城大学 公式サイトの研究インタビュー",
             f'<p class="ttl">{j("カラフルな「安土桃山」の絵文字を描いて学びを深める！？―子どものイメージと言葉をつなぎ自然な対話を生み出す「色と形」実践の研究")}</p>'
             f'<p>{j("茨城大学教育学部の打越正貴・宮本浩紀による「色と形」の研究が、大学の公式ニュースでインタビュー記事として紹介されました。生まれたきっかけや、社会、算数、理科、国語、音楽、道徳などでの実践、書くことや発表へのハードルが下がり、子どもたちのあいだに自然な対話が生まれる様子が語られています。")}</p>'
             '<p class="src">茨城大学 ニュース（研究）</p>',
             f'<a class="pill" href="{U["ibaraki"]}"{x}>記事を読む ↗</a>'),
            ("trophy", "#660AAA", "受賞", "2023年3月", "ネクパブPODアワード2023 優秀賞",
             f'<p>{j("『思考が深まる！対話が生まれる！』（打越正貴・宮本浩紀 編著）が、Amazon POD（紙の本）の個人出版大賞で優秀賞に選ばれました。")}</p>'
             '<p class="src">主催：株式会社PUBFUN</p>',
             f'<a class="pill" href="{U["award"]}"{x}>主催者の発表を見る ↗</a><a class="btn" href="/publications.html#book-1">本の紹介</a>'),
            ("news", "#37790A", "掲載", "2026年1月30日", "東京書籍「東書Eネット」特集",
             f'<p class="ttl">{j("特別支援学級の授業に密着！「色と形」で心情理解を深める")}</p>'
             f'<p>{j("特別支援学級での「色と形」の授業を取材した特集記事です。開発者として打越正貴・宮本浩紀が、授業のポイントと活用の広げ方を解説しています。")}</p>',
             f'<a class="pill" href="{U["tosho"]}"{x}>記事を読む ↗</a>'),
            ("series", "#EB5F0A", "連載", "2024年8月〜2025年7月", "小学館「みんなの教育技術」連載（全5回）",
             f'<p class="ttl">{j("「色と形」で子どものアタマとココロが見えてくる！！")}</p>'
             f'<p>{j("小学校の先生向けウェブマガジンで、打越正貴・宮本浩紀が執筆。道徳や国語の授業、新学期の学級づくりでの活用例を紹介しています。")}</p>'
             f'<ol class="pk-list">{ser}</ol>', ""),
            ("cap", "#8B0000", "論文", "2025年2月", "道徳科の授業実践論文",
             f'<p class="ttl">{j("思考内容の可視化・言語化・共有化を促す指導方法（教具）の開発 ―児童が頭の中のイメージを「色と形」で表す道徳科の授業実践―")}</p>'
             f'<p>{j("成井紀英（代表、潮来市立津知小学校）・打越正貴・宮本浩紀による実践論文です。")}</p>'
             f'<p class="src">{j("道徳と特別活動の教育研究賞 敢闘賞（主催：一般財団法人 総合初等教育研究所）")}</p>',
             f'<a class="pill" href="{U["rmap"]}"{x}>研究業績（researchmap） ↗</a><a class="btn" href="{U["sokyoken"]}"{x}>研究賞について ↗</a>'),
        ]
        head = ('<div class="sec-head"><span class="en">Pick up</span><h2 id="pk-h">ピックアップ</h2>'
                f'<p>{j("大学やメディアでの紹介、受賞、研究論文。「色と形」のこれまでの歩みをご紹介します。")}</p></div>')
    else:
        e = H.esc
        ser = "".join(f'<li><a href="{u}"{x}><span class="no">{n}</span><span>{e(t)}</span><time>{d}</time></a></li>'
                      for n, d, u, _, t in KYOIKU_SERIES)
        cards = [
            ("mic", "#EB5F0A", "Interview", "April 30, 2025", "Featured by Ibaraki University",
             '<p>Ibaraki University’s official news site interviewed Masaki Uchikoshi and Hiroki Miyamoto of the Faculty of Education about their research on Color &amp; Shape: how the method began, lessons in social studies, math, science, Japanese, music and moral education, and how it lowers the hurdle of writing and speaking so that natural dialogue opens up among students.</p>'
             '<p class="src">Ibaraki University News (Research)</p>',
             f'<a class="pill" href="{U["ibaraki"]}"{x}>Read the interview (Japanese) ↗</a>'),
            ("trophy", "#660AAA", "Award", "March 2023", "NextPublishing POD Award 2023, Excellence Prize",
             '<p>Our Japanese handbook <i>Deeper Thinking, Real Dialogue</i> (eds. Masaki Uchikoshi &amp; Hiroki Miyamoto) won an Excellence Prize at Japan’s award for self-published print-on-demand books. Organizer: PUBFUN, Inc.</p>',
             f'<a class="pill" href="{U["award"]}"{x}>Official announcement (Japanese) ↗</a><a class="btn" href="/en/publications.html#book-1">About the book</a>'),
            ("news", "#37790A", "Feature", "January 30, 2026", "Tokyo Shoseki: inside a special support class",
             '<p>Tokyo Shoseki, a leading Japanese textbook publisher, followed a special support class using Color &amp; Shape to understand characters’ feelings. Uchikoshi and Miyamoto explain the key points of the lesson.</p>',
             f'<a class="pill" href="{U["tosho"]}"{x}>Read the feature (Japanese) ↗</a>'),
            ("series", "#EB5F0A", "Series", "2024–2025", "Five-part series for elementary teachers",
             '<p>Written by Uchikoshi and Miyamoto for <i>Minna no Kyōiku Gijutsu</i>, Shogakukan’s web magazine for elementary school teachers. All articles are in Japanese.</p>'
             f'<ol class="pk-list">{ser}</ol>', ""),
            ("cap", "#8B0000", "Paper", "February 2025", "Practice paper on moral education",
             '<p>A paper on Color &amp; Shape in moral education lessons, led by a teacher at an elementary school in Itako, Ibaraki, with Uchikoshi and Miyamoto. It received a commendation (Kantō-shō) in the Research Award for Moral Education and Special Activities.</p>',
             f'<a class="pill" href="{U["rmap"]}"{x}>Research record (researchmap) ↗</a>'),
        ]
        head = ('<div class="sec-head"><span class="en">Highlights</span><h2 id="pk-h">Features, awards and papers</h2>'
                '<p>Where Color &amp; Shape has been recognized and written about in Japan.</p></div>')
    cards_html = "".join(
        f'<article class="pk{" wide" if n == 0 else ""}" style="--k:{v}"><div class="pk-top">{H.icon(k, v)}'
        f'<span class="tag">{tag}</span><span class="date">{date}</span></div><h3>{h}</h3>{body}'
        + (f'<div class="btn-row">{links}</div>' if links else "") + '</article>'
        for n, (k, v, tag, date, h, body, links) in enumerate(cards))
    return f'''<section class="band white pickup" aria-labelledby="pk-h"><div class="wrap">
{head}
<div class="pk-grid">{cards_html}</div>
</div></section>'''


def _xp_constellation():
    """道徳教材つながりマップのカードの絵：資料の点（発行元の6色）と、つながりの線。毎回同じ形。"""
    import math
    import random
    rnd = random.Random(108)
    cols = ["#FFA24D", "#8FDB63", "#3FD0C4", "#5AA2FF", "#B98AFF", "#FF7A7A"]
    pts = []
    for i in range(26):
        a = rnd.uniform(0, math.pi * 2)
        r = 18 + 80 * math.sqrt(rnd.random())
        pts.append((160 + r * 1.5 * math.cos(a), 100 + r * .8 * math.sin(a), cols[i % 6], rnd.uniform(2.2, 4.6)))
    lines = []
    for i, (x, y, *_r) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda k: (pts[k][0] - x) ** 2 + (pts[k][1] - y) ** 2)[1:3]
        lines += [f'<path d="M{x:.0f} {y:.0f}L{pts[k][0]:.0f} {pts[k][1]:.0f}"/>' for k in near if k > i]
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{c}"/>' for x, y, c, r in pts)
    return (f'<svg viewBox="0 0 320 200" aria-hidden="true"><g stroke="#cfe0ff" stroke-opacity=".35" stroke-width="1">{"".join(lines)}</g>'
            f'<g>{dots}</g></svg>')


def _xp_pencils():
    """作品のカードの絵：色えんぴつで塗ったような線（作品の画像そのものは、ひらいた中の作品カードで、出典の本へリンクして見せる）。"""
    cols = ["#EB5F0A", "#D9A21B", "#37790A", "#1E9C8F", "#3B6FD8", "#660AAA", "#C8336B"]
    strokes = "".join(f'<path d="M{34 + i * 40} 178C{46 + i * 40} 124 {36 + i * 40} 84 {64 + i * 40} 26" stroke="{c}" stroke-width="14" '
                      f'stroke-linecap="round" fill="none" opacity=".88"/>' for i, c in enumerate(cols))
    return f'<svg viewBox="0 0 320 200" aria-hidden="true">{strokes}</svg>'


XP_TX = {
    "ja": dict(en="Explore", h="思考の可視化を、ひとつずつ", p="カードを回して、気になるものをひらいてください。", open="ひらく", page="ページへ",
               prev="前のカード", next="次のカード", pause="自動で回るのを止める", play="自動で回す", close="閉じる", list="コンテンツの一覧"),
    "en": dict(en="Explore", h="Making thinking visible, one card at a time", p="Turn the cards and open the one you want.", open="Open", page="Go to page",
               prev="Previous card", next="Next card", pause="Stop turning", play="Turn automatically", close="Close", list="Contents"),
}


def _xp_stars():
    """暗いタイルの星（小さな光の点）。CSS の背景に置く。毎回同じ並び。"""
    import random
    rnd = random.Random(2026)
    g = []
    for _ in range(46):
        x, y, r, a = rnd.uniform(0, 100), rnd.uniform(0, 100), rnd.choice([1, 1, 1, 1.4, 2]), rnd.uniform(.35, .9)
        g.append(f"radial-gradient({r}px {r}px at {x:.1f}% {y:.1f}%,rgba(255,244,228,{a:.2f}),transparent)")
    return "background-image:" + ",".join(g)


def _explore(lang, H, cards):
    """トップページの「Explore」（2026年12月28日ご依頼）：
    ブログ・note・X と称号のお知らせ以外の欄（なぜ、いまイメージか／ピックアップ／道徳教材つながりマップ／子どもたちの作品／「色と形」とは など）を、
    宇宙のような暗いタイルの上で、くるっと前に出てくる立体のカード（6枚）にまとめた。カードの「ひらく」で、もとの欄の中身が前に大きく出る（dialog）。
    中身はページの中にあるので、検索や AI の読み取りにもそのまま残る。JS がないときは、カードの下に中身がふつうに並ぶ。
    cards = [(id, 英字の小見出し, 見出し, 説明, 色, 絵のHTML, 中身のHTML または None, (ページのURL, ボタンの文字) または None)]"""
    t = XP_TX[lang]
    j = H.jp if lang == "ja" else H.esc
    items, panels, chips = [], [], []
    for i, (cid, en, title, desc, col, art, panel, page) in enumerate(cards):
        btns = ""
        if panel:
            btns += f'<a class="ex-open" href="#{cid}" data-ex="{cid}">{t["open"]}</a>'
            panels.append(f'<div class="ex-panel" id="{cid}" data-title="{H.esc(title)}">{panel}</div>')
        if page:
            btns += f'<a class="ex-page" href="{page[0]}">{H.esc(page[1])} →</a>'
        items.append(f'<li class="ex-card" style="--k:{col}" data-i="{i}" data-id="{cid}"><div class="ex-vis">{art}</div>'
                     f'<div class="ex-txt"><span class="ex-en">{en}</span><h3>{j(title)}</h3><p>{j(desc)}</p>'
                     f'<div class="ex-btns">{btns}</div></div></li>')
        chip = title if lang == "ja" else en.replace("&amp;", "&")  # 英語版は短い小見出しのほう（1行に収めるため）
        chips.append(f'<li><button type="button" data-i="{i}" style="--k:{col}">{H.esc(chip)}</button></li>')
    x = "\u00d7"
    return (f'<section class="band exp" aria-labelledby="exp-h"><div class="wrap ex-wrap">'
            f'<div class="ex-sky" aria-hidden="true" style="{_xp_stars()}"></div>'
            f'<div class="ex-head"><span class="en">{t["en"]}</span><h2 id="exp-h">{j(t["h"])}</h2><p>{j(t["p"])}</p></div>'
            f'<div class="ex-stage"><div class="ex-orbit" aria-hidden="true"></div><ul class="ex-ring">{"".join(items)}</ul></div>'
            f'<div class="ex-ctrl"><button type="button" class="ex-prev" aria-label="{t["prev"]}">{ICON_PREV}</button>'
            f'<ul class="ex-chips" aria-label="{t["list"]}">{"".join(chips)}</ul>'
            f'<button type="button" class="ex-next" aria-label="{t["next"]}">{ICON_NEXT}</button>'
            f'<button type="button" class="ex-auto" aria-label="{t["pause"]}" data-pause="{t["pause"]}" data-play="{t["play"]}">{ICON_PAUSE}{ICON_PLAY}</button></div>'
            f'<div class="ex-panels">{"".join(panels)}</div>'
            f'<dialog class="ex-dlg"><div class="ex-dlg-in"><button type="button" class="ex-x" aria-label="{t["close"]}">{x}</button>'
            f'<div class="ex-body"></div></div></dialog>'
            f'</div></section>')


def _maps_home(lang, H):
    """トップページの「道徳教材つながりマップ」の欄（ピックアップのあと。2026年12月27日）。
    （12/28 に YouTube の欄も置いたが、同日ご依頼で外し、メニューに「YouTube」を足した）"""
    import moral_maps
    return moral_maps.home_band(lang, H)


def _latest(lang, H, n=6):
    items = H.posts[lang][:n]
    return f'<div class="blist">{"".join(H.bitem(p, lang) for p in items)}</div>' if items else ""


HEART = ('<svg class="heart" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.6s-7.6-4.5-9.5-9.1C1 7.9 3 4.3 6.7 4.3c2.2 0 3.6 1.2 4.4 2.6.1.2.3.4.9.4s.8-.2.9-.4c.8-1.4 2.2-2.6 4.4-2.6 3.7 0 5.7 3.6 4.2 7.2-1.9 4.6-9.5 9.1-9.5 9.1z"/></svg>')
ICON_PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 6 8.5 12l6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_PAUSE = '<svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6v12M16 6v12" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
ICON_PLAY = '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 5.8v12.4L18.3 12z" fill="currentColor"/></svg>'


# メニューの形と色（ページの見出しのロゴの中央にも同じものを出す。12/5 ご依頼で、ずれをなくすため1か所にまとめた）
# 上の7つは UI の nav、残りはここ。ヘッダーのメニュー（build.py の header）・トップのページ案内（_qnav）・各ページの見出し（build.py の phero）が使う
FAQ_MARK = ("c", "var(--c4)")      # よくある質問：紫の円
CERT_MARK = ("t", "var(--c4)")  # 認定資格講座：紫の三角（2026年12月30日追加。workshops.py の cert_pages）
WORKSHOP_MARK = ("c", "var(--c2)")  # ワークショップ／研修：赤の円（2026年12月30日追加。workshops.py）
CONTACT_MARK = ("h", "var(--c1)")  # お問い合わせ：オレンジの半円（12/6：使い方のオレンジの四角と重なっていたので変更。トップのページ案内は黒いボタンなので白で表示）


def menu_mark(lang, path):
    """メニューにあるページなら、そのページの (形, 色) を返す。メニューにないページは None。"""
    L = UI[lang]
    for href, _full, _short, k, col in L["nav"]:
        if href == path:
            return k, col
    return {L["faq"]: FAQ_MARK, L["contact"]: CONTACT_MARK, L["workshops"]: WORKSHOP_MARK, L["cert"]: CERT_MARK}.get(path)


def _qnav(lang, H):
    """トップページ上部のページ案内ボタン（右上メニューと同じ行き先）。"""
    L = UI[lang]
    items = [(href, short, k, col, False) for href, full, short, k, col in L["nav"]]
    items.append((L["workshops"], L["workshops_label"], *WORKSHOP_MARK, False))  # 2026年12月30日：「ワークショップ／研修」を「よくある質問」の前に
    items.append((L["faq"], L["faq_label"], *FAQ_MARK, False))  # 2026年12月5日：スマホの3列×3行がそろうように9つ目として追加
    # 12/28：YouTube を足してメニューのページが10。12/30：ワークショップ／研修を足して、10＋ワークショップ／研修＋よくある質問＝12枠（3列×4行、どの枠も同じ大きさ）。
    # お問い合わせは13番目で、横いっぱい（3列ぶん）に大きめに表示する（CSS の .qnav li.go）
    items.append((L["contact"], L["contact_label"], CONTACT_MARK[0], "#fff", True))
    # スマホで2行になるボタンは、改行する位置を決めておく（「なぜ、/いま/イメージか」の3行にならないように。2026年12月5日）
    split = {"/why-image.html": ("なぜ、いま", "イメージか"), "/workshops.html": ("ワークショップ", "／研修")} if lang == "ja" else {}

    def label(href, t):
        if href in split:
            return "<wbr>".join(f'<span class="qh">{H.esc(x)}</span>' for x in split[href])
        return H.jp(t) if lang == "ja" else H.esc(t)
    lis = "".join(f'<li{" class=\"go\"" if go else ""}><a href="{href}"><span class="mk {k}" style="--k:{col}"></span><span class="t">{label(href, t)}</span>'
                  f'<span class="arr" aria-hidden="true">→</span></a></li>' for href, t, k, col, go in items)
    label = "ページ案内" if lang == "ja" else "Explore the site"
    return f'<nav class="qnav" aria-label="{label}"><ul>{lis}</ul></nav>'


def _img(src, w, h, eager=False):
    if not (src.startswith("https://") or src.startswith("/")):
        return ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img data-fb src="{src.replace(chr(34), "%22")}" alt="" width="{w}" height="{h}" {load} decoding="async">'


# トップの note 欄（2026年12月18日、ご依頼）：最新の記事3件（「新着」の印）を先に、そのあとスキの多い順 TOP5（新着は TOP5 と重なる記事を飛ばす）。
NOTE_TOP, NOTE_NEW = 5, 3
NOTE_TXT = {
    "ja": dict(more="noteへ ↗", empty="理事・宮本浩紀のnoteで、「色と形」の授業や考え方を発信しています。", read_btn="noteを読む ↗",
               head_rank=("note 新着・人気", "新着3件・人気TOP5"), head_new=("note 新着記事", "最新{n}件"), go="noteで読む ↗",
               likes="スキ {n}", new="新着", dot_rank="{i}位の記事を表示", dot_latest="新着{i}件目の記事を表示", dot_new="{i}件目の記事を表示",
               prev="前の記事", next="次の記事", pause="自動切り替えを停止", play="自動切り替えを再開", carousel="カルーセル", slide="スライド"),
    "en": dict(more="note ↗", empty="Board member Hiroki Miyamoto writes about Color &amp; Shape and learning on note (in Japanese).", read_btn="Read on note ↗",
               head_rank=("New &amp; popular on note", "3 latest + top 5 by likes"), head_new=("New on note", "Latest {n}"), go="Read on note (in Japanese) ↗",
               likes="{n} likes", new="New", dot_rank="Show the #{i} article", dot_latest="Show new article {i}", dot_new="Show article {i}",
               prev="Previous article", next="Next article", pause="Pause auto-rotation", play="Resume auto-rotation", carousel="carousel", slide="slide"),
}


def _rotator(cls, head_html, slides, dots, t, offset=0, counter=False):
    """トップの入れ替わり表示（カルーセル）の外枠と操作ボタン。動きは assets/main.js の [data-rotator]。
    offset（ミリ秒）だけ最初の切り替えを遅らせる（ブログと note が同時に切り替わらないように）。
    counter=True のときは、点の代わりに進み具合のバー1本と「1 / 50」の番号を出す（件数の多い X の欄、12/13）。"""
    n = len(slides)
    middle = (f'<div class="nr-count"><span class="nr-bar"><span></span></span><span class="nr-num" aria-hidden="true">1 / {n}</span></div>'
              if counter else f'<div class="nr-dots">{"".join(dots)}</div>')
    ctrl = "" if n < 2 else (
        f'<div class="nr-ctrl"><button type="button" class="nr-btn nr-prev" aria-label="{t["prev"]}">{ICON_PREV}</button>'
        f'{middle}'
        f'<button type="button" class="nr-btn nr-next" aria-label="{t["next"]}">{ICON_NEXT}</button>'
        f'<button type="button" class="nr-btn nr-pause" aria-label="{t["pause"]}" data-pause="{t["pause"]}" data-play="{t["play"]}">{ICON_PAUSE}{ICON_PLAY}</button></div>')
    off = f' data-offset="{offset}"' if offset else ""
    return (f'<section class="hp-box {cls} nr" data-rotator{off} aria-roledescription="{t["carousel"]}" aria-labelledby="{cls}-h">'
            f'{head_html}<div class="nr-track" aria-live="off">{"".join(slides)}</div>{ctrl}</section>')


def _dot(label, i):
    return f'<button type="button" aria-label="{label}"' + (' aria-current="true"' if i == 0 else "") + '><span></span></button>'


def _note_panel(H, lang="ja"):
    """note の人気記事（スキの多い順 TOP5）を入れ替わりで見せるカルーセル。記事は日本語なので、英語版では lang="ja" を付ける。
    順位のマーク（1位・2位…）は出さない（2026年12月6日、ご依頼で外した）。"""
    t = NOTE_TXT[lang]
    ranked = H.note_top_ranked
    if lang == "ja":
        top, pool = H.note_top[:NOTE_TOP], H.note_latest
    else:  # 英語版：英訳のある記事だけ、英語のタイトルで（content/note-titles-en.json）
        en = lambda its: [dict(it, title=H.note_en[H.note_key(it["url"])]) for it in its if H.note_key(it["url"]) in H.note_en]
        top, pool = en(H.note_ranked)[:NOTE_TOP], en(H.note_latest)
    # 最新の記事3件を先に、そのあと人気 TOP5（新着からは TOP5 に入っている記事を飛ばす）。スキの数が取れないときは新着5件だけ
    seen = {H.note_key(it["url"]) for it in top}
    latest = [it for it in pool if H.note_key(it["url"]) not in seen][:NOTE_NEW] if ranked else []
    items = [dict(it, kind="new") for it in latest] + [dict(it, kind="top") for it in top]
    more = f'<a class="hp-more" href="{NOTE}" target="_blank" rel="noopener">{t["more"]}</a>'
    if not items:
        empty = H.jp(t["empty"]) if lang == "ja" else t["empty"]
        return (f'<section class="hp-box hp-note" aria-labelledby="hp-note-h"><div class="hp-head"><h2 id="hp-note-h">note</h2>{more}</div>'
                f'<p class="hp-empty">{empty}</p><a class="btn" href="{NOTE}" target="_blank" rel="noopener">{t["read_btn"]}</a></section>')
    n = len(items)
    slides, dots = [], []
    for i, it in enumerate(items):
        like = (f'<span class="nr-like" aria-label="{t["likes"].format(n=it["likes"])}">{HEART}{it["likes"]}</span>'
                if ranked and it.get("likes") is not None else "")
        if it["kind"] == "new":  # 最新の記事には「新着」の印
            like = f'<b class="new">{t["new"]}</b>' + like
        dt = f'<time datetime="{it["date"].isoformat()}">{H.fmt_date(it["date"], lang)}</time>' if it.get("date") else ""
        slides.append(f'<article class="nr-slide{" is-on" if i == 0 else ""}" aria-roledescription="{t["slide"]}" aria-label="{i + 1} / {n}">'
                      f'<a href="{H.esc(it["url"])}" target="_blank" rel="noopener"{"" if it.get("image") else " class=\"noimg\""}>'
                      + (f'<span class="nr-img">{_img(it["image"], 640, 335, i == 0)}</span>' if it.get("image") else "")
                      + f'<span class="nr-txt"><span class="nr-meta">{like}{dt}</span>'
                      f'<span class="nr-title">{H.jp(it["title"]) if lang == "ja" else H.esc(it["title"])}</span><span class="nr-go">{t["go"]}</span></span></a></article>')
        if not ranked:
            label = t["dot_new"].format(i=i + 1)
        elif it["kind"] == "new":
            label = t["dot_latest"].format(i=i + 1)
        else:
            label = t["dot_rank"].format(i=i + 1 - len(latest))
        dots.append(_dot(label, i))
    head = t["head_rank"] if ranked else (t["head_new"][0], t["head_new"][1].format(n=n))
    head_html = (f'<div class="hp-head"><h2 id="hp-note-h">{H.icon("doc", "var(--c3)")}{head[0]}</h2>'
                 f'<span class="hp-sub">{head[1]}</span>{more}</div>')
    return _rotator("hp-note", head_html, slides, dots, t)


# トップのブログ（2026年12月6日、ご依頼）：note と同じく入れ替わりで見せる。全部で5本。
# 茨城大学発ベンチャーの称号の記事は、記事が何本増えても必ず1本目に出し、2本目からは新しい順。
BLOG_PINNED = "ibaraki-university-venture"
BLOG_SLIDES = 5
BLOG_TXT = {
    "ja": dict(head=("ブログ 最新記事", "毎日更新"), more="一覧へ →", go="記事を読む →", new="NEW", dot="{i}本目の記事を表示",
               prev="前の記事", next="次の記事", pause="自動切り替えを停止", play="自動切り替えを再開", carousel="カルーセル", slide="スライド"),
    "en": dict(head=("Latest from the blog", "A short read every day"), more="All posts →", go="Read the post →", new="New", dot="Show post {i}",
               prev="Previous post", next="Next post", pause="Pause auto-rotation", play="Resume auto-rotation", carousel="carousel", slide="slide"),
}


def _blog_items(lang, H, n=BLOG_SLIDES):
    posts = H.posts[lang]
    pinned = [p for p in posts if p["slug"] == BLOG_PINNED]
    return (pinned + [p for p in posts if p["slug"] != BLOG_PINNED])[:n]


def _blog_panel(lang, H):
    """ブログの記事を入れ替わりで見せるカルーセル（1本目は BLOG_PINNED、そのあと新しい順。全部で BLOG_SLIDES 本）。"""
    items = _blog_items(lang, H)
    if not items:
        return ""
    t = BLOG_TXT[lang]
    L = UI[lang]
    n = len(items)
    slides, dots = [], []
    for i, p in enumerate(items):
        label, color, kind = H.cat_of(lang, p["category"])
        new = f'<b class="new">{t["new"]}</b>' if (H.today - p["date"]).days <= 1 else ""
        slides.append(f'<article class="nr-slide{" is-on" if i == 0 else ""}" aria-roledescription="{t["slide"]}" aria-label="{i + 1} / {n}">'
                      f'<a href="{H.post_path(lang, p["slug"])}"><span class="nr-img">{H.thumb(p, lang)}</span>'
                      f'<span class="nr-txt"><span class="nr-meta"><span class="nr-cat">{H.cat_icon(p["category"], color)}{H.esc(label)}</span>'
                      f'<time datetime="{p["date"].isoformat()}">{H.fmt_date(p["date"], lang)}</time>{new}{H.naruhodo_badge(lang, p["slug"])}</span>'
                      f'<span class="nr-title">{H.T(lang, p["title"])}</span><span class="nr-go">{t["go"]}</span></span></a></article>')
        dots.append(_dot(t["dot"].format(i=i + 1), i))
    head_html = (f'<div class="hp-head"><h2 id="hp-blog-h"><span class="mk c" style="--k:#9A6B3F"></span>{t["head"][0]}</h2>'
                 f'<span class="hp-sub">{t["head"][1]}</span><a class="hp-more" href="{L["blog"]}">{t["more"]}</a></div>')
    return _rotator("hp-blog", head_html, slides, dots, t)  # note と同じ速さ・同じタイミングで切り替える（12/6 ご依頼）


# トップの X（旧Twitter）（2026年12月10日、ご依頼）：ブログ・note と同じ入れ替わり表示（カルーセル）で、その下に置く。
# 投稿は content/x-posts.json（新しい順に X_SLIDES 件）。英語版は英訳（text_en）のある投稿だけ。
# 12/13 ご依頼で、X だけ過去の投稿50件を順に見せる。50個の点は細かすぎるので、X だけは進み具合のバー1本と「3 / 50」の番号にする。
X_SLIDES = 50
X_TXT = {
    "ja": dict(head=("X（旧Twitter）投稿履歴", "新しい順に{n}件"), more="X へ ↗", go="X で見る ↗", dot="{i}件目の投稿を表示",
               prev="前の投稿", next="次の投稿", pause="自動切り替えを停止", play="自動切り替えを再開", carousel="カルーセル", slide="スライド"),
    "en": dict(head=("Posts on X", "{n} posts, newest first · Translated from Japanese"), more="X ↗", go="View on X (Japanese) ↗", dot="Show post {i}",
               prev="Previous post", next="Next post", pause="Pause auto-rotation", play="Resume auto-rotation", carousel="carousel", slide="slide"),
}
X_ACCOUNT = "@Suigoujugyo"
X_BADGE = '<span class="xp-logo" aria-hidden="true"></span>'  # 「X」の字は CSS で描く（見出しの文字が「XX（旧Twitter）…」と読まれないように）


def _x_text(text, lang):
    """投稿の本文を1つの段落に（改行は、日本語では句読点のあとならそのままつなぎ、ほかは空白でつなぐ）。"""
    out = ""
    for line in (l.strip() for l in text.strip().split("\n")):
        if not line:
            continue
        if out and not (lang == "ja" and re.search(r"[。！？!?」』）)‼︎]$", out)):
            out += " "
        out += line
    return out


def _x_panel(H, lang="ja"):
    """トップの最初の画面：X（理事 宮本浩紀の @Suigoujugyo）の最近の投稿を、ブログ・note と同じ形で入れ替わりに見せる。
    カード全体が X の投稿へのリンク。画像のない投稿は、X の印とアカウント名を画像の代わりに出す。"""
    t = X_TXT[lang]
    items = [it for it in H.x_posts if lang == "ja" or it.get("text_en")][:X_SLIDES]
    if not items:
        return ""
    n = len(items)
    slides, dots = [], []
    for i, it in enumerate(items):
        text = _x_text(it["text"] if lang == "ja" else it["text_en"], lang)
        img = (_img(it["image"], 640, 335, i == 0) if it.get("image")
               else f'<span class="xp-ph">{X_BADGE}<span>{X_ACCOUNT}</span></span>')
        if i >= 2:  # 50件の画像を一度に読み込まないよう、3件目からは表示の直前に main.js が読み込む（data-src）
            img = img.replace(' src="', ' data-src="', 1)
        slides.append(f'<article class="nr-slide{" is-on" if i == 0 else ""}" aria-roledescription="{t["slide"]}" aria-label="{i + 1} / {n}">'
                      f'<a href="{H.esc(it["url"])}" target="_blank" rel="noopener"><span class="nr-img">{img}</span>'
                      f'<span class="nr-txt"><span class="nr-meta"><span class="nr-cat">{X_ACCOUNT}</span>'
                      f'<time datetime="{it["date"].isoformat()}">{H.fmt_date(it["date"], lang)}</time></span>'
                      f'<span class="nr-title">{H.esc(text)}</span><span class="nr-go">{t["go"]}</span></span></a></article>')
    head_html = (f'<div class="hp-head"><h2 id="hp-x-h">{X_BADGE}{H.esc(t["head"][0])}</h2>'
                 f'<span class="hp-sub">{H.esc(t["head"][1].format(n=n))}</span><a class="hp-more" href="{XURL}" target="_blank" rel="noopener">{t["more"]}</a></div>')
    return _rotator("hp-x", head_html, slides, dots, t, counter=True)  # ブログ・note と同じ速さ・同じタイミングで切り替わる


def PAGES_JA(H):
    j = H.jp
    out = []
    # ---------------- index
    # 4つの姿のアイコン（12/6 ご依頼：メニューの印と同じ形・色だったので、意味を表すアイコンに）
    legend = [("pencil", "var(--c1)", "表す", "自分の思いや考えが表せた"), ("chat", "var(--c3)", "伝え合う", "思いや考えを伝え合えた"),
              ("bulb", "var(--c2)", "気づく", "新たな気づきが生まれた"), ("question", "var(--c4)", "悩む", "なぜ？　どういうこと？")]
    legend_html = "".join(f'<div><b>{H.icon(k, v)}{t}</b><p>{j(d)}</p></div>' for k, v, t, d in legend)
    intro_html = f'''<section class="band ex-intro"><div class="wrap intro">
<div class="intro-art">{hero_art("ことば", "横顔の中に、円・三角・四角・半円が色とりどりに浮かび、「ことば」の吹き出しへとつながっていくイラスト")}</div>
<div><div class="sec-head"><span class="en">Color &amp; Shape</span><h2>「色と形」とは</h2></div>
<p class="quote">【色】で感情を、<br>【形】で知識や経験を表す。</p>
<p>{j("「色と形」は、ことばになる前の頭の中のイメージを色と形で描き、表現することで、思考を見えるかたちにする学びの手法です。描いたものをことばで説明し、互いに見せ合う。ことばにするのが難しいときでも、自分の内面を表し、他者と分かち合うことができます。")}</p>
<p class="note">開発：<a href="/members.html#uchikoshi">打越正貴</a>・<a href="/members.html#miyamoto">宮本浩紀</a>（茨城大学／日本学術振興会 科学研究費による研究成果）</p>
<div class="btn-row"><a class="btn" href="/why-image.html">どうして、いまイメージなのか？</a><a class="btn" href="/faq.html">よくある質問</a></div></div>
<div class="intro-legend"><p class="quote small">{j("「色と形」の学びで生まれる、4つの姿")}</p><div class="legend">{legend_html}</div></div>
{_works_row("intro", "ja", H, "英語の授業で「speech」を描いた、中学生の作品から", "")}
</div></section>'''
    why_t = why._content("ja")["home"]["tiles"]
    xp_cards = [  # トップの「Explore」のカード（2026年12月28日）。中身は、それまでトップに並べていた欄
        ("iro-katachi", "Color &amp; Shape", "「色と形」とは", "【色】で感情を、【形】で知識や経験を。頭の中のイメージを描いて、ことばにする学びです。",
         "#EB5F0A", hero_art("ことば", "").replace('role="img" aria-label=""', 'aria-hidden="true"'), intro_html, ("/howto.html", "使い方")),
        ("now", "Why now", "なぜ、いまイメージか", "気持ちを分かち合うことが、生きる力になる。数字で見る、いまの社会と学校。",
         "#8B0000", f'<div class="ex-num"><b>{why_t[0][3]}</b><span>{j(why_t[0][4])}</span></div>', why.home_section("ja", H), ("/why-image.html", "くわしく")),
        ("works", "Student works", "子どもたちの「色と形」", "同じ問いでも、選ぶ色と形は一人ひとり違う。書籍に載った小・中学生の作品です。",
         "#1E9C8F", _xp_pencils(), _works_home("ja", H), ("/publications.html", "作品が載っている本")),
        ("moral-maps", "Moral Story Maps", "道徳教材つながりマップ", "道徳の教材（小学校「手品師」「かぼちゃのつる」、中学校「裏庭でのできごと」「二通の手紙」など）の指導案・研究を、ことばでつなぐマップです。",
         "#37790A", _xp_constellation(), _maps_home("ja", H), ("/moral-maps/", "マップを見る")),
        ("pickup", "Pick up", "ピックアップ", "大学やメディアでの紹介、受賞、研究論文。「色と形」のこれまでの歩みです。",
         "#660AAA", f'<div class="ex-icons">{"".join(H.icon(k, "#fff") for k in ("mic", "trophy", "news", "series", "cap"))}</div>', _pickup("ja", H), None),
        ("books", "Books", "「色と形」の本", "授業の実践と子どもの作品をまとめた本。英語版『Color & Shape』もあります。",
         "#D9A21B", f'<div class="ex-covers">{"".join(cover(b, "ja", H, 240, 353) for b in BOOKS[:3])}</div>', None, ("/publications.html", "出版情報")),
    ]
    # 最初の画面（2026年12月17日、ご依頼でデザイン案Cに）：茶色のタイルに見出しを横いっぱい → ブログ・note・X（PC は横に3つ、スマホは縦）→ ページ案内（3列×3行）
    body = f'''<section class="hero home"><div class="wrap">
<div class="hh">{_hero_shapes("ja")}
<div class="hero-main">{_award_badge("ja", H)}<p class="kicker en">Visualize Thoughts, Connect Minds</p>
<h1><span class="ib">ことばにならない</span><span class="ib">想いを、</span><br><span class="ib">見える<span class="u">かたち</span>に。</span></h1></div>
<p class="lead">{j("頭の中の“ぼんやりとしたイメージ”を、色と形で描いて伝える。科研費研究で実証されたこの学びの手法「色と形」を、学校・企業・福祉の現場へ届けています。")}</p>
</div>
<div class="hero-panel">{_blog_panel("ja", H)}{_note_panel(H)}{_x_panel(H)}</div>
{_qnav("ja", H)}
</div></section>

{_award_news("ja", H)}

{_explore("ja", H, xp_cards)}'''
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": ORG_JA, "url": SITE_URL + "/", "inLanguage": "ja"}
    ld_org = H.ld_org
    # 検索対策（12/5 ご依頼）：「色と形」「イメージ」で検索されたときに見つかるよう、タイトルの先頭に置く
    out.append(dict(path="/", title=f"「色と形」でイメージを見える化｜{ORG_JA}", alt="/en/",
                    desc="「色と形」は、ことばになる前の頭の中のイメージを色と形で描き、考えや想いを見えるかたちにする学びの手法です。開発は打越正貴・宮本浩紀（茨城大学）。一般社団法人ラーニング・プランニング研究所（茨城大学発ベンチャー）が、学校・企業・福祉の現場へ届けています。",
                    body=body, ld=[ld_org("ja"), site_ld], bodyclass="home"))

    # ---------------- why
    pts = [("c", "var(--c1)", "Kotoba", "ことばの限界", ART_KOTOBA, "「うまく言えない」――その奥には、いつも豊かな世界があります。",
            "子どもの「べつに」「楽しかった」、新入社員の戸惑い、高齢の方の口ごもり。心の中に何もないわけではありません。ことばより先に、ぼんやりとしたイメージが、たしかにそこにあります。"),
           ("s", "var(--c2)", "Jidai", "時代の変化", art_jidai("正解を言う", "自分を語る"), "「正解を言える力」から、「自分を語る力」へ。",
            "学校では「主体的・対話的で深い学び」が、社会では多様性の理解が求められています。共通するのは、自分の考えを持ち、対話のなかで深めていく力。ことば一本ではすくえない場面が、いま広がっています。"
            "2026年10月の次期学習指導要領の「審議まとめ」では、表に出にくい内面の「情意・感性」が、学びを方向づけるものとして位置づけられました（<a href=\"/why-image-feelings.html\">くわしく</a>）。"),
           ("t", "var(--c3)", "Image", "イメージの力", ART_IMAGE, "人はことばより先に、イメージで考えています。",
            "心理学・認知科学は、思考の入り口にいつもイメージがあることを示してきました。それを「色と形」で取り出すと、ぼんやりしていた考えに輪郭が生まれます。私たちの研究でも、子どもから高齢の方まで、深い考えを語り始める姿が繰り返し確認されてきました。")]
    spots = ["kotoba", "jidai", "image"]
    pts_html = "".join(f'<article class="point" style="--k:{v}"><div class="art">{art}</div><div><span class="en">{en}</span>'
                       f'<h2>{H.icon(("speech", "clock", "picture")[i], v)}{j(t)}</h2><p class="lead2">{j(lead)}</p><p>{d}</p>'
                       f'{_works_row(spots[i], "ja", H, "子どもの作品から", "")}</div></article>'
                       for i, (k, v, en, t, art, lead, d) in enumerate(pts))
    cr = [("ホーム", "/"), ("どうして、いまイメージなのか？", "/why-image.html")]
    body = H.phero("ja", "Why Image, Now", "どうして、いま<br>イメージなのか？",
                   j("ことばの前に、いつもイメージがある。") + "<br>" + j("その理由を3つの視点でお伝えします。次期学習指導要領が大切にする気持ちと感性、研究、世界の実践、子ども・大人・高齢の方それぞれの理由は、くわしいページでご紹介しています。"),
                   "c", "var(--c1)", "#EB5F0A", cr)
    body += why.hub_chips("ja", H)
    body += f'''<section class="band" id="points"><div class="wrap">{pts_html}</div></section>
{why.hub_section("ja", H)}
<section class="band white"><div class="wrap"><div class="videos">
<div><a class="vid" href="{VIDEO}" target="_blank" rel="noopener" style="--vb:#EB5F0A" aria-label="YouTubeで「色と形」の紹介動画を見る"><span class="fb">「色と形」紹介動画<small>YouTubeで見る</small></span>
<img data-fb src="/assets/img/movie-1.jpg" alt="" width="960" height="540" loading="lazy" decoding="async">{PLAY}</a>
<p class="vcap">{j("ことばとイメージの関係を、動画でも紹介しています。")}</p></div>
<div class="card" style="--k:var(--c2);justify-content:center"><span class="en">Next</span><h3>{j("この想いから、法人が生まれました")}</h3><p>{j("研究の成果を、教育・福祉・企業の現場へ。設立の主旨と、大切にしている3つの価値をご紹介します。")}</p><a class="more" href="/about.html">本法人設立の主旨へ</a></div>
</div></div></section>'''
    wdesc = ("「ことばの限界」「時代の変化」「イメージの力」の3つの視点から、ことばになる前のイメージを「色と形」で表すことが、いま必要とされる理由をお伝えします。"
             "次期学習指導要領の審議まとめ（2026年10月）が重視する「情意・感性」、研究（描画効果など）、世界の実践（ハーバード大学・イェール大学・WHO）、子ども・大人・高齢の方それぞれの理由も、出典つきのページで紹介しています。")
    out.append(dict(path="/why-image.html", alt="/en/why-image.html", title=f"どうして、いまイメージなのか？｜{ORG_JA}",
                    desc=wdesc, body=body, crumbs=cr,
                    ld=[ld_org("ja"), {"@context": "https://schema.org", "@type": "WebPage", "name": "どうして、いまイメージなのか？",
                                       "url": SITE_URL + "/why-image.html", "inLanguage": "ja", "description": wdesc,
                                       "hasPart": [{"@type": "WebPage", "url": SITE_URL + u} for u in why.hub_parts("ja")]}]))

    # ---------------- about
    sq = H.shape("s", "#8B0000")
    vals = [("c", "#EB5F0A", "言語化の壁を越える", "ことばにしにくい思いも、イメージとして色と形で表現できます。"),
            ("t", "#37790A", "自己理解を深める", "自分の内面を見つめ直し、自分らしさへの気づきが生まれます。"),
            ("h", "#660AAA", "他者との対話を生む", "互いのイメージを見せ合い、深いコミュニケーションが生まれます。")]
    vals_html = "".join(f'<div>{H.shape(k, c)}<h3>{j(t)}</h3><p>{j(d)}</p></div>' for k, c, t, d in vals)
    biz = [("s", "#8B0000", "学校教育の支援"), ("c", "#EB5F0A", "ワークショップの運営"), ("t", "#37790A", "認定資格講座")]
    biz_html = "".join(f'<div>{H.shape(k, c)}<h3>{j(t)}</h3></div>' for k, c, t in biz)
    cr = [("ホーム", "/"), ("本法人設立の主旨", "/about.html")]
    body = H.phero("ja", "Our Mission", "本法人設立の主旨", j("「アカデミアの知」を、教育へ、福祉へ、企業へ。") + "<br>" + j("研究と現場を歩んできた私たちが、この法人を立ち上げた理由をお話しします。"),
                   "s", "var(--c2)", "#8B0000", cr)
    body += f'''<section class="band"><div class="wrap"><div class="prose">
<h2>{sq}ストーリー</h2>
<p class="quote">{j("一生懸命考えているのに、それをことばにできない。")}<br>{j("胸のなかにたしかな想いがあるのに、うまく伝えられない――。")}</p>
<p>けれど、ことばにならないからといって、そこに考えや感情がないわけではない。むしろ、ことばになる前の“ぼんやりとしたイメージ”の中にこそ、その人らしさは宿っている。</p>
<p>「色と形」は、そのイメージを色と形で描き、表現することで、頭の中の思考を見えるかたちにする学びの手法です。ことばにするのが難しいときでも、自分の内面を表し、他者と分かち合うことができます。</p>
<p>けれど、研究の成果は、ともすれば論文や学会のなかにとどまりがちです。</p>
<p class="quote">{j("「アカデミアの知」を、教育へ、福祉へ、企業へ。")}</p>
<p>その願いから、私たちは一般社団法人ラーニング・プランニング研究所を設立しました。</p>
<h2>{sq}{j("大切にする3つの価値")}</h2>
<div class="values">{vals_html}</div>
<h2>{sq}{j("社会的背景 ― なぜ今、“思いを表すこと”が必要なのか")}</h2>
<p>自分の考えや気持ちをことばにすることは、子どもも大人も、決してやさしいことではありません。ことばにできないだけで、豊かな想いはたしかにそこにあります。</p>
<p>その想いをすくい上げ、見えるかたちにする手立てが、いま広く求められています。私たちは「色と形」を通じて、その担い手でありたいと考えています。</p>
<h2>{sq}{j("組織の性格 ― 研究成果を社会へ")}</h2>
<p>本法人は、日本学術振興会 科学研究費による研究成果を社会に還元する組織です。学術研究で実証された知見を基盤に、次の3つの事業を通じて貢献します。</p>
<div class="values">{biz_html}</div>
<p style="margin-top:1.2em">確かなエビデンスに裏付けられた実践を、現場の一人ひとりにお届けします。2026年11月には、国立大学法人茨城大学から「茨城大学発ベンチャー」の称号を授与されました。</p>
<h2>{sq}{j("結びのメッセージ")}</h2>
<p class="quote">{j("ことばにならない想いが、色と形を通じて見えてくる。")}</p>
<p>その瞬間に立ち会うたびに、私たちはこの活動の意味を確信します。一人ひとりの「わかった」「伝わった」を、これからもともに。どうぞお気軽にお声がけください。</p>
<h2 id="overview">{sq}法人概要</h2>
<table class="tbl"><tbody>
<tr><th scope="row">名称</th><td>一般社団法人 ラーニング・プランニング研究所</td></tr>
<tr><th scope="row">役員</th><td>{_officers_rows("ja", H)}</td></tr>
<tr><th scope="row">所在地</th><td>茨城県潮来市</td></tr>
<tr><th scope="row">設立</th><td>2026年4月18日</td></tr>
<tr><th scope="row">称号</th><td>茨城大学発ベンチャー（国立大学法人茨城大学、2026年11月16日授与）<br><a href="/blog/{AWARD_SLUG}.html">お知らせを読む</a></td></tr>
<tr><th scope="row">「色と形」の開発</th><td><a href="/members.html#uchikoshi">打越正貴</a>・<a href="/members.html#miyamoto">宮本浩紀</a></td></tr>
<tr><th scope="row">事業内容</th><td>学校教育の支援／ワークショップの運営／認定資格講座</td></tr>
<tr><th scope="row">研究の基盤</th><td>日本学術振興会 科学研究費（科研費）による研究成果</td></tr>
<tr><th scope="row">お問い合わせ</th><td><a href="/contact.html">お問い合わせページ</a></td></tr>
<tr><th scope="row">メール</th><td>{MAIL_HTML}<br><span class="note">迷惑メール対策のため「@」を「★」にしています。送信の際は「★」を「@」に置き換えてください。</span></td></tr>
<tr><th scope="row">SNS・発信</th><td><a href="{YT}" target="_blank" rel="noopener">YouTube ↗</a>　<a href="{XURL}" target="_blank" rel="noopener">X（旧Twitter） ↗</a>　<a href="{NOTE}" target="_blank" rel="noopener">note（理事 宮本浩紀） ↗</a></td></tr>
</tbody></table>
</div></div></section>'''
    out.append(dict(path="/about.html", alt="/en/about.html", title=f"本法人設立の主旨・法人概要｜{ORG_JA}",
                    desc="一般社団法人ラーニング・プランニング研究所の設立の主旨と法人概要。代表理事 打越正貴、理事 宮本浩紀・成井紀英、監事 今泉友里。茨城県潮来市、2026年4月設立。茨城大学発ベンチャー。「色と形」の研究成果（科研費）を学校教育の支援・ワークショップ・認定資格講座で社会へ還元します。",
                    body=body, crumbs=cr, ld=[ld_org("ja")]))

    # ---------------- members（役員紹介）
    out.append(_members_page("ja", H))
    out.append(_notrack_page("ja", H))  # 理事・関係者向け（検索には出さない）

    # ---------------- projects
    def rec(title, k, v, rows):
        dl = "".join(f'<dt>{s}</dt><dd>{"".join(f"<span class=chip>{x}</span>" for x in items)}</dd>' for s, items in rows)
        return f'<div class="rec" style="--k:{v}"><h3>{H.icon("school", v)}{title}</h3><dl>{dl}</dl></div>'
    elem = [("国語", ["かさこじぞう", "ごんぎつね"]), ("算数", ["比例・反比例"]), ("理科", ["生命の誕生"]),
            ("社会", ["工業", "江戸時代"]), ("道徳", ["たん生日", "たまちゃん、大すき"]), ("音楽", ["ミッキーマウスマーチ", "ほか"])]
    jhs = [("国語", ["百科事典少女"]), ("社会", ["鎌倉", "安土桃山"]), ("道徳", ["百万石の実り"]), ("特別活動", ["キャリア教育"])]
    cr = [("ホーム", "/"), ("プロジェクト・社会貢献活動", "/projects.html")]
    body = H.phero("ja", "Project &amp; Social Contribution", "プロジェクト・<br>社会貢献活動",
                   j("学校・企業・福祉施設でのワークショップや支援活動を通じて、「色と形」の輪を広げています。"), "t", "var(--c3)", "#37790A", cr)
    body += f'''<section class="band"><div class="wrap">
<div class="sec-head" style="--k:var(--c3)"><span class="en">Image Visualize Project</span><h2>{j("イメージでアタマの中が見える化プロジェクト")}</h2><p>「色と形」with 水郷授業研究会</p></div>
<div class="proj">
<div style="--k:var(--c3)"><span class="en">Project</span><h3>{j("プロジェクト ― 小・中学校の授業での活用")}</h3><p>{j("小・中学校の先生方に協力いただき、各教科の授業で「色と形」を活用した学習を行っています。")}</p></div>
<div style="--k:var(--c2)"><span class="en">Social Contribution</span><h3>{j("社会貢献活動 ― 小・中学校の学校改革のアドバイス")}</h3><p>{j("研究と実践で得られた知見をもとに、小・中学校の学校改革に向けたアドバイスを行っています。")}</p></div>
</div>
<div class="sec-head" style="--k:var(--c3)"><span class="en">Track Record</span><h2>これまでの活用実績</h2></div>
{rec("小学校", "c", "var(--c1)", elem)}
{rec("中学校", "t", "var(--c3)", jhs)}
<p class="note">※以上は、その一例です。</p>
{__import__("workshops").project_section("ja", H)}
</div></section>
<section class="band white"><div class="wrap">
<div class="sec-head" style="--k:var(--c1)"><span class="en">Movie</span><h2>{j("動画で見る「色と形」")}</h2></div>
<div class="videos">
<div><a class="vid" href="{VIDEO}" target="_blank" rel="noopener" style="--vb:#EB5F0A" aria-label="YouTubeで動画を見る"><span class="fb">「心情メーター」の一歩先へ<small>YouTubeで見る</small></span>
<img data-fb src="/assets/img/movie-1.jpg" alt="" width="960" height="540" loading="lazy" decoding="async">{PLAY}</a>
<p class="vcap">{j("「心情メーター」の一歩先へ ― 子どもの“こだわり”が見える思考ツール")}</p></div>
<div><a class="vid" href="{YT}" target="_blank" rel="noopener" style="--vb:#37790A"><span class="fb">{j("イメージでアタマの中が見える化プロジェクト")}<small>YouTube チャンネルを見る</small></span>{PLAY}</a>
<p class="vcap">{j("授業での活用例などを、YouTubeチャンネルで公開しています。")}</p></div>
</div></div></section>'''
    out.append(dict(path="/projects.html", alt="/en/projects.html", title=f"プロジェクト・社会貢献活動｜{ORG_JA}",
                    desc="「イメージでアタマの中が見える化プロジェクト」の活動紹介。小・中学校の国語・算数・理科・社会・道徳・音楽などの授業での「色と形」の活用実績と、学校改革へのアドバイスなどの社会貢献活動。",
                    body=body, crumbs=cr, ld=[ld_org("ja")]))

    # ---------------- publications
    def book_html(i, b):
        desc = "".join(f"<p>{j(d)}</p>" for d in b["desc_ja"])
        badge = _badge(b["badge_ja"], b.get("badge_url"), "主催者（株式会社PUBFUN）の受賞発表を開く") if b["badge_ja"] else ""
        isbn = f'<dt>ISBN</dt><dd>{b["isbn"]}</dd>' if b["isbn"] else ""
        lang_attr = ' lang="en"' if b["key"] == "book4" else ""
        return f'''<article class="book" id="book-{i}">{cover(b, "ja", H, eager=(i == 1))}
<div>{badge}<p class="catch">{j(b["catch_ja"])}</p><h2{lang_attr}>{b["title_ja"]}</h2><p class="sub"{lang_attr}>{j(b["sub_ja"]) if not lang_attr else b["sub_ja"]}</p><p class="by"{lang_attr}>{b["by_ja"]}</p>
<div class="desc">{desc}</div>
<dl class="meta"><dt>出版社</dt><dd>{b["publisher_ja"]}</dd><dt>出版日</dt><dd>{b["date_ja"]}</dd>{isbn}<dt>価格</dt><dd>{b["price_ja"]}</dd></dl>
<div class="btn-row">{amazon_buttons(b, "ja")}</div>{amazon_more_html(b, "ja")}</div></article>'''
    items = books_ld()
    cr = [("ホーム", "/"), ("出版情報", "/publications.html")]
    body = H.phero("ja", "Publications", "出版情報", j("「色と形」シリーズの授業実践書から理論編、英語版まで。表紙をクリックすると販売ページへ移動します。"),
                   "h", "var(--c4)", "#660AAA", cr)
    body += f'<section class="band"><div class="wrap">{"".join(book_html(i + 1, b) for i, b in enumerate(BOOKS))}</div></section>'
    out.append(dict(path="/publications.html", alt="/en/publications.html", title=f"出版情報｜「色と形」シリーズの書籍｜{ORG_JA}",
                    desc="打越正貴・宮本浩紀による「色と形」シリーズの書籍。『思考が深まる！対話が生まれる！』『ことばをひきだす授業論［改訂版］』『イメージで広がる学習論 改訂版』、英語版『Color & Shape』。",
                    body=body, crumbs=cr, ld=[ld_org("ja"), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}]))

    # ---------------- contact
    cr = [("ホーム", "/"), ("お問い合わせ", "/contact.html")]
    form = (f'<h2 id="form">フォームでのお問い合わせ</h2><p>{j("下のフォームに入力して送信してください。内容を確認のうえ、ご入力のメールアドレスにご返信します。")}</p>'
            f'<div class="formwrap"><iframe src="{FORM_URL}?embedded=true" title="お問い合わせフォーム" loading="lazy">読み込んでいます…</iframe></div>'
            f'<p class="note"><a href="{FORM_URL}" target="_blank" rel="noopener">フォームを新しいタブで開く ↗</a></p>') if FORM_URL else ""
    body = H.phero("ja", "Contact", "お問い合わせ", j("授業づくり、校内研修、ワークショップ、講演、書籍についてなど、どうぞお気軽にご相談ください。"), "s", "var(--c1)", "#EB5F0A", cr)
    body += f'''<section class="band"><div class="wrap contact">
<div class="prose">
<h2>{j("こんなご相談をお受けしています")}</h2>
<ul><li>「色と形」を使った授業づくり・校内研修</li><li>学校・企業・福祉施設でのワークショップ</li><li>講演・研修講師のご依頼</li><li>書籍（「色と形」シリーズ、英語版『Color &amp; Shape』）について</li><li>取材・共同研究のご相談</li></ul>
{form}
<h2>メールでのお問い合わせ</h2>
<p class="mailbox">{MAIL_HTML}</p>
<p class="note">迷惑メール対策のため「@」を「★」にしています。送信の際は「★」を「@」に置き換えてください。お名前・ご所属・ご用件をお書き添えください。</p>
</div></div></section>'''
    out.append(dict(path="/contact.html", alt="/en/contact.html", title=f"お問い合わせ｜{ORG_JA}",
                    desc="一般社団法人ラーニング・プランニング研究所へのお問い合わせ。「色と形」を使った授業づくり・校内研修・ワークショップ・講演・書籍についてのご相談を受け付けています。",
                    body=body, crumbs=cr, cta=False))

    # ---------------- policy
    cr = [("ホーム", "/"), ("サイトポリシー", "/policy.html")]
    body = H.phero("ja", "Site Policy", "サイトポリシー", j("本サイトのご利用にあたっての考え方と、個人情報の取り扱いについてご案内します。"), "s", "var(--ink)", "#5b4d43", cr)
    body += f'''<section class="band"><div class="wrap"><div class="prose">
<h2>個人情報の取り扱い（プライバシーポリシー）</h2>
<p>{ORG_JA}（以下「本法人」）は、お問い合わせ等を通じてお預かりする個人情報を、個人情報の保護に関する法律その他の関係法令を遵守して、適切に取り扱います。</p>
<h3>1. 取得する情報と利用目的</h3>
<p>お問い合わせフォームやメールでお知らせいただいたお名前・ご所属・メールアドレス・お問い合わせ内容などは、お問い合わせへの回答、ご依頼いただいた研修・ワークショップ等の連絡調整のためにのみ利用します。</p>
<h3>2. お問い合わせフォームについて</h3>
<p>お問い合わせフォームには、Google LLC が提供する Google フォームを利用しています。入力された情報は同社のサービス上に保存されます。</p>
<h3>3. 第三者への提供</h3>
<p>法令に基づく場合を除き、ご本人の同意なく個人情報を第三者に提供することはありません。</p>
<h3>4. 開示・訂正・削除のご依頼</h3>
<p>ご本人から個人情報の開示・訂正・削除等のご依頼があった場合は、ご本人であることを確認のうえ、速やかに対応します。<a href="/contact.html">お問い合わせページ</a>よりご連絡ください。</p>
{analytics_policy("ja")}
{send_color_policy("ja")}
{__import__("youtube").policy("ja")}
<h2>著作権について</h2>
<p>本サイトに掲載している文章・画像・図などの著作権は、本法人または正当な権利を有する第三者に帰属します。私的利用など法令で認められた範囲を超えて、無断で転載・複製することはご遠慮ください。授業や研修での活用をご希望の場合は、お問い合わせください。</p>
<h2>リンクについて</h2>
<p>本サイトへのリンクは、原則として自由です。ただし、本サイトの内容を誤解させるような方法でのリンクはお断りします。</p>
<h2>免責事項</h2>
<p>本サイトの情報の正確性には十分注意していますが、その内容を保証するものではありません。本サイトの利用によって生じたいかなる損害についても、本法人は責任を負いかねます。掲載内容は予告なく変更することがあります。</p>
<p class="note">制定：2026年12月／改定：2026年12月9日（アクセス解析と「なるほど」ボタンについて追記）</p>
</div></div></section>'''
    out.append(dict(path="/policy.html", alt="/en/policy.html", title=f"サイトポリシー・プライバシーポリシー｜{ORG_JA}",
                    desc=f"{ORG_JA}のサイトポリシー（個人情報の取り扱い、著作権、リンク、免責事項）です。", body=body, crumbs=cr))
    return out


def PAGES_EN(H):
    e = H.esc
    out = []
    ld_org = H.ld_org
    steps = [("c", "#EB5F0A", "1", "Draw", "Learners draw the image in their head: a word, an idea, a feeling. Color carries feeling; shape carries knowledge and experience."),
             ("t", "#37790A", "2", "Explain", "They put the drawing into words. Because the idea is already on paper, the words come more easily for every student in the room."),
             ("h", "#660AAA", "3", "Share", "Pictures are compared side by side. Overlaps and differences spark real questions: why did you choose that color?")]
    steps_html = "".join(f'<li>{H.shape(k, c, "ic")}<span class="num">Step {n}</span><h3>{t}</h3><p>{d}</p></li>' for k, c, n, t, d in steps)
    who = [("Teachers", "Any subject, any grade: history, language arts, science, music, ethics, English as a foreign language."),
           ("Schools", "In-school training and lesson-study support to build student-centered, dialogue-rich classrooms."),
           ("Companies", "Workshops that help teams surface ideas and feelings that are hard to put into words."),
           ("Care settings", "A gentle way for older adults, and for anyone at a moment when words are hard to find, to express what is inside.")]
    who_html = "".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in who)
    b4 = book_by("book4")
    how_html = f'''<section class="band ex-intro"><div class="wrap">
<div class="sec-head center"><span class="en">How it works</span><h2>Three simple steps</h2><p>Ten minutes, a word, and a box of colored pencils. That is all you need to start.</p></div>
<ol class="steps">{steps_html}</ol>
{_works_row("intro", "en", H, "", "What it looks like: junior-high students draw the English word speech")}
<div class="btn-row center"><a class="btn" href="/en/howto.html">How to try it</a><a class="btn" href="/en/faq.html">FAQ</a></div>
</div></section>
<section class="band"><div class="wrap split">
<div><div class="sec-head"><span class="en">Who it’s for</span><h2>Made for classrooms, useful everywhere</h2><p>Developed by <a href="/en/members.html#uchikoshi">Masaki Uchikoshi</a> and <a href="/en/members.html#miyamoto">Hiroki Miyamoto</a> at Ibaraki University and validated through JSPS KAKENHI research, Color &amp; Shape needs no shared first language: the picture is the bridge.</p></div>
<div class="split-art">{hero_art("words", "A profile of a head filled with colorful circles, triangles, squares and half-circles, linked to a speech bubble that says words")}</div></div>
<div class="who">{who_html}</div>
</div></section>'''
    book_html = f'''<section class="band sand" style="--k:var(--c4)"><div class="wrap feature">
<a href="/en/publications.html#book-4">{cover(b4, "en", H, 366, 538)}</a>
<div><span class="en">The English edition</span><h2>Color &amp; Shape: Making Images Visible to Find the Words</h2>
<p>{e(b4["desc_en"])}</p>
<p class="by">Edited by Masaki Uchikoshi &amp; Hiroki Miyamoto · Suigo Lesson Study Network, Japan · 2026 · ISBN {b4["isbn"]}</p>
<div class="btn-row">{amazon_buttons(b4, "en")}<a class="btn" href="/en/publications.html">All books</a></div>{amazon_more_html(b4, "en")}</div>
</div></section>'''
    why_t = why._content("en")["home"]["tiles"]
    xp_cards = [  # トップの「Explore」のカード（2026年12月28日）。日本語版とそろえる（6枚目は英語版の本）
        ("how", "How it works", "Three simple steps", "Draw the image in your head, explain it in words, then share. Color carries feeling; shape carries knowledge.",
         "#EB5F0A", hero_art("words", "").replace('role="img" aria-label=""', 'aria-hidden="true"'), how_html, ("/en/howto.html", "How to try it")),
        ("now", "Why now", "Why images, why now", "Sharing what we feel helps us live well. The numbers behind it, in society and in schools.",
         "#8B0000", f'<div class="ex-num"><b>{why_t[0][3]}</b><span>{e(why_t[0][4])}</span></div>', why.home_section("en", H), ("/en/why-image.html", "Read more")),
        ("works", "Student work", "What students draw", "Given the same question, every student picks different colors and shapes. Works from our books.",
         "#1E9C8F", _xp_pencils(), _works_home("en", H), ("/en/publications.html", "The books")),
        ("moral-maps", "Moral Story Maps", "Moral Story Maps", "Lesson plans and studies on Japanese moral stories, such as “The Magician” and “Two Letters,” linked by shared words.",
         "#37790A", _xp_constellation(), _maps_home("en", H), ("/en/moral-maps/", "See the maps")),
        ("pickup", "Highlights", "Features, awards and papers", "Where Color & Shape has been recognized and written about in Japan.",
         "#660AAA", f'<div class="ex-icons">{"".join(H.icon(k, "#fff") for k in ("mic", "trophy", "news", "series", "cap"))}</div>', _pickup("en", H), None),
        ("book", "The English edition", "Color & Shape, the book", "Making Images Visible to Find the Words: lessons and student work, in English.",
         "#D9A21B", f'<div class="ex-covers one">{cover(b4, "en", H, 240, 353)}</div>', book_html, ("/en/publications.html", "All books")),
    ]
    body = f'''<section class="hero home"><div class="wrap">
<div class="hh">{_hero_shapes("en")}
<div class="hero-main">{_award_badge("en", H)}<p class="kicker en">Visualize thoughts, connect minds</p>
<h1>Help every learner show what’s in their <span class="u">head</span>.</h1></div>
<p class="lead">Color &amp; Shape is a research-based learning method from Japan. Students draw their thinking in color and shape first, then explain it in words. Ideas that were stuck become visible.</p>
</div>
<div class="hero-panel">{_blog_panel("en", H)}{_note_panel(H, "en")}{_x_panel(H, "en")}</div>
{_qnav("en", H)}
</div></section>

{_award_news("en", H)}

{_explore("en", H, xp_cards)}'''
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": ORG_EN, "url": SITE_URL + "/en/", "inLanguage": "en"}
    out.append(dict(path="/en/", alt="/", title="Learning Planning Institute | Color & Shape, an image-first learning method from Japan",
                    desc="Color & Shape helps students draw what is in their heads, then put it into words. A research-based learning method from Japan for any subject and any grade. An Ibaraki University Venture.",
                    body=body, ld=[ld_org("en"), site_ld], bodyclass="home"))

    # ---------------- why
    pts = [("c", "var(--c1)", "Kotoba · words", "The limits of words", ART_KOTOBA, "Behind “I can’t really say” there is always a rich world.",
            "A child’s “it was fine,” a new employee’s hesitation, an older person’s pause. None of these means there is nothing inside. Before words, there is already an image, vague but real."),
           ("s", "var(--c2)", "Jidai · the times", "A changing world", art_jidai("giving the answer", "voicing my view"), "From giving the right answer to voicing your own view.",
            "Japanese schools now ask for proactive, interactive and deep learning; society asks us to understand diversity. Both need people who hold their own ideas and deepen them through dialogue. More and more, words alone are not enough. "
            "Japan’s October 2026 summary toward the next national curriculum goes further, placing feelings and sensibility, the inner side that rarely shows, at the heart of learning (<a href=\"/en/why-image-feelings.html\">read more</a>)."),
           ("t", "var(--c3)", "Image", "The power of images", ART_IMAGE, "We think in images before we think in words.",
            "Psychology and cognitive science show that images sit at the doorway of thought. When we draw them out in color and shape, a vague idea gains an outline. In our research, learners from young children to older adults begin to talk about their ideas in depth.")]
    spots = ["kotoba", "jidai", "image"]
    pts_html = "".join(f'<article class="point" style="--k:{v}"><div class="art">{art}</div><div><span class="en">{en}</span>'
                       f'<h2>{H.icon(("speech", "clock", "picture")[i], v)}{t}</h2><p class="lead2">{lead}</p><p>{d}</p>'
                       f'{_works_row(spots[i], "en", H, "", "From a student")}</div></article>'
                       for i, (k, v, en, t, art, lead, d) in enumerate(pts))
    cr = [("Home", "/en/"), ("Why images", "/en/why-image.html")]
    body = H.phero("en", "Why images, now", "Why start with images?", "Images always come before words. Here are three reasons. Japan’s next curriculum and its focus on feelings, the research, practices from around the world, and why images matter at every age each have their own page.", "c", "var(--c1)", "#EB5F0A", cr)
    body += why.hub_chips("en", H)
    body += f'''<section class="band" id="points"><div class="wrap">{pts_html}</div></section>
{why.hub_section("en", H)}
<section class="band white"><div class="wrap"><div class="videos">
<div><a class="vid" href="{VIDEO}" target="_blank" rel="noopener" style="--vb:#EB5F0A" aria-label="Watch the introduction video on YouTube (Japanese)"><span class="fb">Color &amp; Shape video<small>Watch on YouTube (Japanese)</small></span>
<img data-fb src="/assets/img/movie-1.jpg" alt="" width="960" height="540" loading="lazy" decoding="async">{PLAY}</a>
<p class="vcap">A short introduction from a Japanese classroom (in Japanese).</p></div>
<div class="card" style="--k:var(--c2);justify-content:center"><span class="en">Next</span><h3>Why we founded the institute</h3><p>Taking research to schools, workplaces and care settings, and the three values we hold.</p><a class="more" href="/en/about.html">Read our mission</a></div>
</div></div></section>'''
    wdesc = ("The limits of words, a changing world and the power of images: three reasons to let learners draw their thinking in color and shape first. "
             "With pages on Japan’s next national curriculum and its focus on feelings and sensibility (October 2026), the research, practices from around the world (Harvard, Yale, WHO) and why images matter for children, adults and older adults.")
    out.append(dict(path="/en/why-image.html", alt="/why-image.html", title="Why start with images? | Learning Planning Institute",
                    desc=wdesc, body=body, crumbs=cr,
                    ld=[ld_org("en"), {"@context": "https://schema.org", "@type": "WebPage", "name": "Why start with images?",
                                       "url": SITE_URL + "/en/why-image.html", "inLanguage": "en", "description": wdesc,
                                       "hasPart": [{"@type": "WebPage", "url": SITE_URL + u} for u in why.hub_parts("en")]}]))

    # ---------------- about
    sq = H.shape("s", "#8B0000")
    vals = [("c", "#EB5F0A", "Get past the language barrier", "When words are hard to find, anyone can still express their images in color and shape."),
            ("t", "#37790A", "Deepen self-understanding", "Looking again at what is inside leads to new insight into who we are."),
            ("h", "#660AAA", "Spark real dialogue", "Showing each other our images opens up deeper conversation.")]
    vals_html = "".join(f'<div>{H.shape(k, c)}<h3>{t}</h3><p>{d}</p></div>' for k, c, t, d in vals)
    biz = [("s", "#8B0000", "Support for schools"), ("c", "#EB5F0A", "Workshops"), ("t", "#37790A", "Certification courses")]
    biz_html = "".join(f'<div>{H.shape(k, c)}<h3>{t}</h3></div>' for k, c, t in biz)
    cr = [("Home", "/en/"), ("About us", "/en/about.html")]
    body = H.phero("en", "Our mission", "About the institute", "Research belongs in classrooms, care settings and workplaces, not only in journals. This is why we started.", "s", "var(--c2)", "#8B0000", cr)
    body += f'''<section class="band"><div class="wrap"><div class="prose">
<h2>{sq}Our story</h2>
<p class="quote">You are thinking hard, but you cannot find the words. You know what you feel, but it will not come out.</p>
<p>Not having the words does not mean there are no thoughts or feelings. If anything, a person’s individuality lives in the vague image that comes before words.</p>
<p>Color &amp; Shape is a learning method that makes thinking visible by drawing that image in color and shape. Even when words are hard to find, anyone can express what is inside and share it with others.</p>
<p>Too often, though, research stays inside papers and conferences. We want academic knowledge to reach schools, care settings and companies. That is why we founded the Learning Planning Institute, a general incorporated association based in Ibaraki, Japan.</p>
<h2>{sq}Three values we hold</h2>
<div class="values">{vals_html}</div>
<h2>{sq}Why now</h2>
<p>Putting thoughts and feelings into words is hard for children and adults alike. There is still a great deal inside; it just has not found its words yet. Ways to draw those feelings out and make them visible are needed everywhere, and we want Color &amp; Shape to be one of them.</p>
<h2>{sq}From research to practice</h2>
<p>The institute exists to give back the results of research funded by JSPS KAKENHI (Grants-in-Aid for Scientific Research). Building on that evidence, we work in three areas:</p>
<div class="values">{biz_html}</div>
<p style="margin-top:1.2em">In November 2026, Ibaraki University awarded us the title of <a href="/en/blog/{AWARD_SLUG}.html">Ibaraki University Venture</a>.</p>
<h2 id="overview">{sq}At a glance</h2>
<table class="tbl"><tbody>
<tr><th scope="row">Name</th><td>Learning Planning Institute (一般社団法人ラーニング・プランニング研究所), a general incorporated association</td></tr>
<tr><th scope="row">Officers</th><td>{_officers_rows("en", H)}</td></tr>
<tr><th scope="row">Location</th><td>Itako, Ibaraki Prefecture, Japan</td></tr>
<tr><th scope="row">Founded</th><td>April 18, 2026</td></tr>
<tr><th scope="row">Recognition</th><td>Ibaraki University Venture (awarded by Ibaraki University, November 16, 2026)</td></tr>
<tr><th scope="row">Method</th><td>Color &amp; Shape (iro to katachi), developed by <a href="/en/members.html#uchikoshi">Masaki Uchikoshi</a> and <a href="/en/members.html#miyamoto">Hiroki Miyamoto</a></td></tr>
<tr><th scope="row">Activities</th><td>Support for schools · Workshops · Certification courses</td></tr>
<tr><th scope="row">Research base</th><td>JSPS KAKENHI-funded research</td></tr>
<tr><th scope="row">Contact</th><td><a href="/en/contact.html">Contact page</a> · {MAIL_HTML} <span class="note">(replace ★ with @)</span></td></tr>
</tbody></table>
</div></div></section>'''
    out.append(dict(path="/en/about.html", alt="/about.html", title="About us | Learning Planning Institute",
                    desc="Learning Planning Institute is a general incorporated association in Itako, Ibaraki, Japan, founded in 2026 to bring the research-based Color & Shape learning method to schools, workplaces and care settings. An Ibaraki University Venture.",
                    body=body, crumbs=cr, ld=[ld_org("en")]))

    # ---------------- members (Our team)
    out.append(_members_page("en", H))
    out.append(_notrack_page("en", H))  # for our team (not indexed)

    # ---------------- projects
    def rec(title, k, v, rows):
        dl = "".join(f'<dt>{s}</dt><dd>{"".join(f"<span class=chip>{x}</span>" for x in items)}</dd>' for s, items in rows)
        return f'<div class="rec" style="--k:{v}"><h3>{H.icon("school", v)}{title}</h3><dl>{dl}</dl></div>'
    elem = [("Language arts", ["Kasajizo (folk tale)", "Gongitsune (Gon, the Little Fox)"]), ("Math", ["Proportion and inverse proportion"]),
            ("Science", ["The birth of life"]), ("Social studies", ["Industry", "The Edo period"]),
            ("Moral education", ["Birthdays", "Tama-chan, I love you"]), ("Music", ["Mickey Mouse March", "and more"])]
    jhs = [("Language arts", ["Hyakka jiten shōjo (a short story)"]), ("Social studies", ["The Kamakura period", "The Azuchi-Momoyama period"]),
           ("Moral education", ["Hyakumangoku no minori"]), ("Special activities", ["Career education"])]
    cr = [("Home", "/en/"), ("Projects", "/en/projects.html")]
    body = H.phero("en", "Projects", "Color &amp; Shape in Japanese schools", "We work with teachers in elementary and junior-high schools, and run workshops for schools, companies and care facilities.", "t", "var(--c3)", "#37790A", cr)
    body += f'''<section class="band"><div class="wrap">
<div class="sec-head" style="--k:var(--c3)"><span class="en">Image Visualize Project</span><h2>Making what’s in our heads visible</h2><p>With the Suigo Lesson Study Network (水郷授業研究会), a teacher group in Ibaraki.</p></div>
<div class="proj">
<div style="--k:var(--c3)"><span class="en">Project</span><h3>Lessons in elementary and junior-high schools</h3><p>Partner teachers use Color &amp; Shape across subjects, from history to music.</p></div>
<div style="--k:var(--c2)"><span class="en">Social contribution</span><h3>Advice for school reform</h3><p>We share what research and practice have taught us with schools working to put students at the center.</p></div>
</div>
<div class="sec-head" style="--k:var(--c3)"><span class="en">Track record</span><h2>Where it has been used</h2><p>A sample of lessons taught with Color &amp; Shape. Titles are Japanese textbook units.</p></div>
{rec("Elementary school", "c", "var(--c1)", elem)}
{rec("Junior high school", "t", "var(--c3)", jhs)}
{__import__("workshops").project_section("en", H)}
</div></section>
<section class="band white"><div class="wrap">
<div class="sec-head" style="--k:var(--c1)"><span class="en">Video</span><h2>See it in action</h2></div>
<div class="videos">
<div><a class="vid" href="{VIDEO}" target="_blank" rel="noopener" style="--vb:#EB5F0A" aria-label="Watch on YouTube (Japanese)"><span class="fb">Beyond the feelings meter<small>Watch on YouTube (Japanese)</small></span>
<img data-fb src="/assets/img/movie-1.jpg" alt="" width="960" height="540" loading="lazy" decoding="async">{PLAY}</a>
<p class="vcap">Beyond the “feelings meter”: a thinking tool that reveals what children care about (Japanese).</p></div>
<div><a class="vid" href="{YT}" target="_blank" rel="noopener" style="--vb:#37790A"><span class="fb">Our YouTube channel<small>Classroom examples (Japanese)</small></span>{PLAY}</a>
<p class="vcap">More classroom examples on our YouTube channel.</p></div>
</div></div></section>'''
    out.append(dict(path="/en/projects.html", alt="/projects.html", title="Projects: Color & Shape in Japanese schools | Learning Planning Institute",
                    desc="How Japanese elementary and junior-high teachers use Color & Shape in language arts, math, science, social studies, moral education and music, plus our support for school reform.",
                    body=body, crumbs=cr, ld=[ld_org("en")]))

    # ---------------- books
    order = [3, 0, 1, 2]

    def book_html(idx):
        b = BOOKS[idx]
        n = idx + 1
        is_en = b["key"] == "book4"
        badge = _badge(b["badge_en"], b.get("badge_url"), "Open the official announcement by the organizer, PUBFUN (in Japanese)") if b["badge_en"] else ""
        label = '<span class="badge alt">English edition</span><br>' if is_en else '<span class="badge soft">Japanese edition</span><br>'
        isbn = f'<dt>ISBN</dt><dd>{b["isbn"]}</dd>' if b["isbn"] else ""
        title = b["title_en"] if is_en else f'{b["gloss_en"]}'
        sub = "" if is_en else f'<p class="sub"><i>{e(b["title_en"])}</i> · <span lang="ja">{b["short_ja"]}</span></p>'
        return f'''<article class="book" id="book-{n}">{cover(b, "en", H, eager=is_en)}
<div>{label}{badge}<h2>{e(title)}</h2>{sub}<p class="by">Masaki Uchikoshi &amp; Hiroki Miyamoto</p>
<div class="desc"><p>{e(b["desc_en"])}</p></div>
<dl class="meta"><dt>Publisher</dt><dd>{e(b["publisher_en"])}</dd><dt>Published</dt><dd>{b["year"]}</dd>{isbn}</dl>
<div class="btn-row">{amazon_buttons(b, "en")}</div>{amazon_more_html(b, "en")}</div></article>'''
    cr = [("Home", "/en/"), ("Books", "/en/publications.html")]
    body = H.phero("en", "Books", "Books", "Start with the English edition, Color &amp; Shape. The Japanese series it grew from is listed below for reference.", "h", "var(--c4)", "#660AAA", cr)
    body += f'<section class="band"><div class="wrap">{"".join(book_html(i) for i in order)}</div></section>'
    out.append(dict(path="/en/publications.html", alt="/publications.html", title="Books: Color & Shape (English edition) | Learning Planning Institute",
                    desc="Color & Shape: Making Images Visible to Find the Words, edited by Masaki Uchikoshi and Hiroki Miyamoto (2026, ISBN 978-4-9913617-2-2), plus the Japanese Color & Shape series.",
                    body=body, crumbs=cr, ld=[ld_org("en"), {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": books_ld()}]))

    # ---------------- contact
    cr = [("Home", "/en/"), ("Contact", "/en/contact.html")]
    form = (f'<h2 id="form">Send us a message</h2><p>Fill in the form below (in English or Japanese) and we will reply to the email address you give us.</p>'
            f'<div class="formwrap"><iframe src="{FORM_URL}?embedded=true" title="Contact form" loading="lazy">Loading…</iframe></div>'
            f'<p class="note"><a href="{FORM_URL}" target="_blank" rel="noopener">Open the form in a new tab ↗</a></p>') if FORM_URL else ""
    body = H.phero("en", "Get in touch", "Contact us", "Questions about the method, training, workshops, talks or the book? We reply in English or Japanese.", "s", "var(--c1)", "#EB5F0A", cr)
    body += f'''<section class="band"><div class="wrap contact"><div class="prose">
<h2>How we can help</h2>
<ul><li>Teacher training and lesson design with Color &amp; Shape</li><li>Workshops for schools, companies and care settings</li><li>Talks and lectures (online or in person)</li><li>Questions about <i>Color &amp; Shape</i> and our Japanese books</li><li>Media and research collaboration</li></ul>
{form}
<h2>Email</h2>
<p class="mailbox">{MAIL_HTML}</p>
<p class="note">To reduce spam we write “★” instead of “@”. Please replace it before sending, and tell us your name, organization and what you would like to discuss. We are based in Japan (JST, UTC+9).</p>
</div></div></section>'''
    out.append(dict(path="/en/contact.html", alt="/contact.html", title="Contact | Learning Planning Institute",
                    desc="Contact the Learning Planning Institute about Color & Shape teacher training, workshops, talks, or the English edition of the book.",
                    body=body, crumbs=cr, cta=False))

    # ---------------- policy
    cr = [("Home", "/en/"), ("Privacy & site policy", "/en/policy.html")]
    body = H.phero("en", "Policy", "Privacy &amp; site policy", "How we handle personal information, and the terms for using this website.", "s", "var(--ink)", "#5b4d43", cr)
    body += '''<section class="band"><div class="wrap"><div class="prose">
<h2>Privacy</h2>
<p>The Learning Planning Institute (“we”) handles personal information in line with Japan’s Act on the Protection of Personal Information and related laws.</p>
<h3>What we collect and why</h3>
<p>Information you send through our contact form or by email (such as your name, organization, email address and message) is used only to reply to you and to arrange any training or workshop you ask about.</p>
<h3>Contact form</h3>
<p>Our contact form uses Google Forms, provided by Google LLC. Your answers are stored on Google’s service.</p>
<h3>Sharing</h3>
<p>We do not share personal information with third parties without your consent, except where required by law.</p>
<h3>Access, correction and deletion</h3>
<p>To ask us to show, correct or delete your information, please <a href="/en/contact.html">contact us</a>. We will confirm your identity and respond promptly.</p>
''' + analytics_policy("en") + '''
''' + send_color_policy("en") + '''
''' + __import__("youtube").policy("en") + '''
<h2>Copyright</h2>
<p>Text, images and figures on this site belong to the Learning Planning Institute or to their rightful owners. Please do not copy or republish them beyond what the law allows. If you would like to use them for teaching or training, just ask.</p>
<h2>Links</h2>
<p>You are welcome to link to this site, as long as the link does not misrepresent our content.</p>
<h2>Disclaimer</h2>
<p>We take care to keep information accurate but cannot guarantee it. We are not liable for any loss arising from use of this site. Content may change without notice.</p>
<p class="note">Last updated: December 9, 2026. If the English and Japanese versions differ, the Japanese version prevails.</p>
</div></div></section>'''
    out.append(dict(path="/en/policy.html", alt="/policy.html", title="Privacy & site policy | Learning Planning Institute",
                    desc="Privacy policy and site terms of the Learning Planning Institute.", body=body, crumbs=cr))
    return out
