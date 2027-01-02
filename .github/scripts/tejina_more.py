"""教材「手品師」：CiNii Research と J-STAGE を「手品師」で検索して足した論文（2026年12月27日、ご依頼）。

道徳教材つながりマップの資料の集め方（どの教材にも共通）：道徳の時間が特設された1958年以降のすべてを対象に、
CiNii Research（論文・紀要・その他の成果）と J-STAGE（題名・抄録・キーワード・本文）を教材名で検索する。
- 題名・抄録・キーワードに教材名があるもの（hit="meta"）と、本文で教材名に触れているもののうち、
  題名・掲載誌から道徳教育の論文とわかるもの（hit="text"）を入れる。
- 教材と関係のないもの（同じ名前の小説・詩、手品やマジシャンの研究・記事など）は外す。図書は入れない。
- 2026年12月27日の検索：CiNii Research の論文 74件・その他 5件、J-STAGE は題名 4件・抄録 4件・キーワード 1件・本文 263件。
  すでにマップにあった24件を除き、ここに21件を足した。いちばん古いのは1991年（教材「手品師」の初出は1976年の文部省資料）。
- 読んだのは題名・掲載誌・キーワード（あれば抄録）だけ（src="題名"、抄録があるものは "抜粋"）。bulk=True の資料は、
  前提のことばの割合（7割の目安）と「読み取りから見えること」の集計には入れない（読み取りの深さが違うため）。
- 英訳は DOC_EN_MORE（tejina_en.py が読み込む）。
"""

C = "https://cir.nii.ac.jp/crid/"
MORE = []


def M(id, type, short, title, org, url, year, kind="研究論文", author="", f=None, src="題名", q="", hit="text", via="J-STAGE"):
    MORE.append(dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade="", tb="", kind=kind, q=q,
                     f=f or {}, src=src, author=author, bulk=True, hit=hit, via=via))


# 題名・抄録・キーワードに「手品師」（CiNii Research）
M("kodera1991", "univ", "小寺・森川 1991 京都教育大", "小学校道徳授業の研究：「誠実」について", "京都教育大学教育実践研究年報 7",
  "http://hdl.handle.net/20.500.12176/5983", 1991, author="小寺正一・森川浩伸", hit="meta", via="CiNii Research")
M("diot2016", "univ", "ディオ 2016 立教大", "学校道徳教育随想", "立教大学教育学科研究年報", "https://rikkyo.repo.nii.ac.jp/records/12141", 2016,
  author="ディオ ロドルフ", hit="meta", via="CiNii Research")
M("itabashi2017", "univ", "板橋 2017 教育実践学研究", "道徳授業における道徳的判断力育成のための指導方法の開発", "教育実践学研究（教育実践学会）",
  "https://www.jstage.jst.go.jp/article/kyoikujissen/20/0/20_47/_article/-char/ja/", 2017, author="板橋雅則", hit="meta", via="CiNii Research", src="抜粋",
  q="道徳の時間の「手品師」の授業の発問を分析し、心情を問う中心発問が多いことを指摘。特別の教科道徳で、問題解決的な学習と行動・実践を問う発問を提案",
  f={"shinjou": 2, "mondai": 2, "kyoukaka": 2})
M("bunkei2021", "company", "文溪堂 高学年 2021", "高学年 教材「手品師」", "道徳と特別活動（文溪堂）", C + "1523669555972182400", 2021,
  kind="雑誌記事", hit="meta", via="CiNii Research")

# 本文で「手品師」に触れている道徳教育の論文（J-STAGE の本文検索）
J = "https://www.jstage.jst.go.jp/article/"
M("yamagishi2024", "univ", "山岸 2024 道徳と教育", "行動科学の時代の道徳教育", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/343/0/343_15/_article/-char/ja/", 2024, author="山岸賢一郎")
M("shinkawa2018", "univ", "新川 2018 道徳と教育", "道徳授業における子どもによる意味の発見と思考の視点の明確化", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/336/0/336_29/_article/-char/ja/", 2018, author="新川靖")
M("fujioka2018", "univ", "藤岡 2018 心理科学", "特別の教科「道徳」", "心理科学（心理科学研究会）",
  J + "jraps/39/2/39_22/_article/-char/ja/", 2018, author="藤岡秀樹", f={"kyoukaka": 1})
M("taniguchi2021", "univ", "谷口 2021 道徳と教育", "児童生徒を体験することが教員の道徳科の授業づくりにもたらすもの", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/339/0/339_15/_article/-char/ja/", 2021, author="谷口雄一")
M("yahagi2018", "univ", "矢作 2018 教材学研究", "多様な思考形態を取り入れた、創造的な道徳授業の探究", "教材学研究（日本教材学会）",
  J + "kyozai/29/0/29_15/_article/-char/ja/", 2018, author="矢作信行")
M("asami2022b", "group", "浅見 2022 教育セミナー研究紀要", "道徳科における「深い学び」", "教育セミナー研究紀要（総合初等教育研究所）",
  J + "kenkyukiyou/25/1/25_22/_article/-char/ja/", 2022, author="浅見哲也")
M("ushida2019", "univ", "牛田 2019 書評 教育學雑誌", "書評：小笠原喜康・朝倉徹編著『哲学する道徳―現実社会を捉え直す授業づくりの新提案』", "教育學雑誌（日本大学教育学会）",
  J + "nihondaigakukyouikugakkai/55/0/55_71/_article/-char/ja/", 2019, kind="書評", author="牛田伸一")
M("sonehara2025", "univ", "曽根原 2025 教育実践学研究", "学習者の道徳体験を基盤とした道徳科授業に関する研究の動向と課題", "教育実践学研究（日本教育実践学会）",
  J + "jsep/26/2/26_59/_article/-char/ja/", 2025, author="曽根原和明")
M("matsuoka2014", "univ", "松岡 2014 教育學雑誌", "道徳教育における「実体験」による「道徳的実践」の実質化：「読み物」資料の批判的検討を通じて", "教育學雑誌（日本大学教育学会）",
  J + "nihondaigakukyouikugakkai/50/0/50_KJ00009780912/_article/-char/ja/", 2014, author="松岡侑介", f={"kyoukaka": 2})
M("hikosaka2019", "univ", "彦阪 2019 道徳と教育", "道徳科の授業を要として学級目標をかなえる：4つの指導の重点と3つの豊かな体験を響かせる", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/337/0/337_51/_article/-char/ja/", 2019, kind="実践報告", author="彦阪聖子")
M("zadankai2024", "univ", "座談会 2024 道徳と教育", "特別企画 座談会 コロナ禍の先の道徳教育をいかに拓くか", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/343/0/343_65/_article/-char/ja/", 2024, kind="座談会", author="永田繁雄・押谷由夫・西野真由美・木下美紀・荒木寿友・関根明伸")
M("akahori2018", "univ", "赤堀 2018 道徳と教育", "道徳授業における教材活用に関わる一考察", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/336/0/336_107/_article/-char/ja/", 2018, author="赤堀博行")
M("yaginuma2019", "univ", "柳沼 2019 道徳と教育", "道徳科で「主体的・対話的で深い学び」をどう実現するか：問題解決的な学習を通した「深い学び」を中心に", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/337/0/337_121/_article/-char/ja/", 2019, author="柳沼良太", f={"mondai": 2})
M("miwa2017", "univ", "三輪 2017 読書科学", "児童による登場人物の動機の把握が道徳の時間における物語解釈に与える影響", "読書科学（日本読書学会）",
  J + "sor/59/3/59_149/_article/-char/ja/", 2017, author="三輪聡子", f={"shinjou": 1})
M("tsukano2022", "univ", "塚野 2022 教育学研究", "道徳教育の教材を「秩序ある未確定の場」として捉える視点", "教育学研究（日本教育学会）",
  J + "kyoiku/89/2/89_195/_article/-char/ja/", 2022, author="塚野慧星")
M("araki2018", "univ", "荒木 2018 道徳と教育", "これからの道徳教材の方向性：資質・能力を育成するための道徳教材開発", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/336/0/336_119/_article/-char/ja/", 2018, author="荒木寿友")
M("nomura2018b", "univ", "野村 2018 道徳と教育", "主体的・対話的で深い学びの実現を志向した2年間の実践", "道徳と教育（日本道徳教育学会）",
  J + "doutokutokyouiku/336/0/336_89/_article/-char/ja/", 2018, kind="実践報告", author="野村宏行")
M("kyukyo2019", "univ", "九州教育学会 2019", "「特別の教科 道徳」という不安/希望：「考え，議論する道徳」の行方", "九州教育学会研究紀要",
  J + "kyukyo/46/0/46_3/_article/-char/ja/", 2019, f={"giron": 2, "kyoukaka": 2})

# 2027年1月2日に追加（大学のリポジトリ。本文で「手品師」に触れている）
M("kuwashima2024", "univ", "桑嶋 2024 日本女子大", "戦後日本の道徳教育における「誠実・正直」の位置づけと変遷：学習指導要領および指導書・学習指導要領解説の検討", "人間研究（日本女子大学）60",
  "https://jwu.repo.nii.ac.jp/records/2000232", 2024, author="桑嶋晋平", f={"matsushita": 1}, via="大学リポジトリ")

DOC_EN_MORE = {
    "kuwashima2024": ("Kuwashima 2024, Japan Women’s Univ.", "The place of “sincerity and honesty” in postwar Japanese moral education: the Courses of Study and their guides", ""),
    "kodera1991": ("Kodera & Morikawa 1991, Kyoto Univ. of Educ.", "A study of moral lessons in elementary school: on sincerity", ""),
    "diot2016": ("Diot 2016, Rikkyo Univ.", "Reflections on moral education in schools", ""),
    "itabashi2017": ("Itabashi 2017, Kyōiku Jissengaku Kenkyū", "Developing teaching methods for cultivating moral judgment in moral lessons",
                     "Analyzes the questions used in “The Magician” lessons, finds most central questions ask about feelings, and proposes problem-solving learning and questions about action for the new subject"),
    "bunkei2021": ("Bunkeido, upper grades 2021", "Upper grades: the material “The Magician”", ""),
    "yamagishi2024": ("Yamagishi 2024, Dōtoku to Kyōiku", "Moral education in the age of behavioral science", ""),
    "shinkawa2018": ("Shinkawa 2018, Dōtoku to Kyōiku", "Children discovering meaning and clarifying viewpoints in moral lessons", ""),
    "fujioka2018": ("Fujioka 2018, Shinri Kagaku", "Moral education as a special subject", ""),
    "taniguchi2021": ("Taniguchi 2021, Dōtoku to Kyōiku", "What experiencing lessons as a student brings to teachers’ planning of moral lessons", ""),
    "yahagi2018": ("Yahagi 2018, Kyōzaigaku Kenkyū", "Exploring creative moral lessons with varied ways of thinking", ""),
    "asami2022b": ("Asami 2022, Inst. of Elementary Education", "“Deep learning” in moral education", ""),
    "ushida2019": ("Ushida 2019, review, Kyōikugaku Zasshi", "Review: Ogasawara & Asakura (eds.), Moral Education as Philosophy", ""),
    "sonehara2025": ("Sonehara 2025, Kyōiku Jissengaku Kenkyū", "Trends and issues in research on moral lessons built on learners’ moral experiences", ""),
    "matsuoka2014": ("Matsuoka 2014, Kyōikugaku Zasshi", "Making moral practice real through lived experience: a critical look at reading materials", ""),
    "hikosaka2019": ("Hikosaka 2019, Dōtoku to Kyōiku", "Moral lessons at the core of reaching class goals", ""),
    "zadankai2024": ("Round-table 2024, Dōtoku to Kyōiku", "Round-table: opening moral education beyond the pandemic", ""),
    "akahori2018": ("Akahori 2018, Dōtoku to Kyōiku", "A study of how materials are used in moral lessons", ""),
    "yaginuma2019": ("Yaginuma 2019, Dōtoku to Kyōiku", "Realizing active, dialogic and deep learning in moral education through problem-solving learning", ""),
    "miwa2017": ("Miwa 2017, Dokusho Kagaku", "How children’s grasp of a character’s motives affects their reading of stories in moral lessons", ""),
    "tsukano2022": ("Tsukano 2022, Kyōikugaku Kenkyū", "Seeing moral education materials as “an ordered yet open field”", ""),
    "araki2018": ("Araki 2018, Dōtoku to Kyōiku", "Directions for moral materials: developing materials that build competencies", ""),
    "nomura2018b": ("Nomura 2018, Dōtoku to Kyōiku", "Two years of practice aiming at active, dialogic and deep learning", ""),
    "kyukyo2019": ("Kyushu Educational Research Assoc. 2019", "Moral education as a special subject: anxiety and hope for “thinking and discussing” moral education", ""),
}

ORG_EN_MORE = {
    "人間研究（日本女子大学）60": "Ningen Kenkyū 60 (Japan Women’s University)",
    "京都教育大学教育実践研究年報 7": "Annual Report of Educational Practice, Kyoto Univ. of Education, no. 7",
    "立教大学教育学科研究年報": "Annual Report, Dept. of Education, Rikkyo Univ.",
    "教育実践学研究（教育実践学会）": "Kyōiku Jissengaku Kenkyū (Society for Educational Practice)",
    "道徳と教育（日本道徳教育学会）": "Dōtoku to Kyōiku (Japanese Society for Moral Education)",
    "心理科学（心理科学研究会）": "Shinri Kagaku (Association for Psychological Science)",
    "教材学研究（日本教材学会）": "Kyōzaigaku Kenkyū (Japan Society for the Study of Teaching Materials)",
    "教育セミナー研究紀要（総合初等教育研究所）": "Kyōiku Seminā Kenkyū Kiyō (Institute of Elementary Education)",
    "教育學雑誌（日本大学教育学会）": "Kyōikugaku Zasshi (Nihon University Educational Society)",
    "教育実践学研究（日本教育実践学会）": "Kyōiku Jissengaku Kenkyū (Japan Society of Educational Practice)",
    "読書科学（日本読書学会）": "Dokusho Kagaku (Japan Reading Association)",
    "教育学研究（日本教育学会）": "Kyōikugaku Kenkyū (Japan Educational Research Association)",
    "九州教育学会研究紀要": "Bulletin of the Kyushu Educational Research Association",
}
KIND_EN_MORE = {"書評": "Book review", "座談会": "Round-table"}

# 12/27 ご依頼で外した資料（どの教材にも適用する方針）
# ・指導案・授業の流れ（発問や展開）が載っていないページは入れない。学校のサイトの「授業をしました」という紹介
#   （学校日記・校長ブログ・学校だより）、手品師の授業の中身が確かめられない資料は外す。
# ・開くと「Not Found」になるページ、だれでも開けるところにないページは外す（12/27 に全部の「資料を開く」を確かめた）。
REMOVED = {
    # 学校のサイトの授業の紹介（指導案・授業の流れがない）
    "ota-shimoda": "学校の記録", "setagaya-hama": "学校の記録", "kokuto": "学校の記録", "futto": "学校の記録",
    "ajika": "学校の記録", "obara": "学校の記録", "nakagane": "学校の記録", "senri3": "学校の記録",
    "matsue-ikuma": "学校の記録", "kajikazawa": "学校の記録", "sakuragi": "学校の記録",
    # 中身を確かめられない（文字の読めないPDFで、手品師の授業の内容がわからない）
    "akita-pref": "内容を確かめられない",
    # 開けない（12/27 確認）
    "tokyo-ojt": "Not Found（東京都教職員研修センター。いまの指導案のページに手品師はない）",
    "kure": "Not Found（呉市立広南小。令和5年度のファイルがなくなった）",
    "okazaki": "開けない（岡崎市の教育サイト。外から接続できない）",
    # 開けない（2027/1/2 確認。新しい場所もさがしたが見つからない）
    "saitama-2016": "Not Found", "saitama-kokoro": "Not Found", "sho-video": "Not Found", "sayama": "Not Found",
    "toyama-2023": "Not Found", "nagano-chushin": "Not Found",
    # ウェブに題名などの書誌しかなく、本文を読めない（2027/1/2 ご依頼：だれでもウェブから取れるものに限る）
    "obuchi2020": "書誌だけ", "kamiyama2020": "書誌だけ", "yamagishi2018": "書誌だけ", "isobe2020": "書誌だけ", "yamanashia2021": "書誌だけ",
    "kubo2003": "書誌だけ", "kakuta2017": "書誌だけ", "kakuta2018": "書誌だけ", "nomura2018": "書誌だけ", "nakashio2021": "書誌だけ",
    "asami2022": "書誌だけ", "bunkei2021": "書誌だけ",
}
