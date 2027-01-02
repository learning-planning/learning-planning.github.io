"""教材「手品師」つながりマップのデータ（2026年12月26〜27日に収集。試作 /home/claude/tejina の data.py と new_docs.py をまとめたもの）。
資料の本文は入れていない（題名・発行元・URL・研究所が読み取った特徴と要点だけ）。tejina_map.py が使う。"""
# 教材「手品師」つながりマップ（試作）のデータ。2026年12月26日に収集。
# f: 読み取った特徴（2=中心的に扱う、1=触れている）。src: "本文"=資料を開いて読み取り、"抜粋"=資料を開けず、紹介文や検索結果の抜粋から読み取り
TYPES = {
    "board":   ("教育委員会・教育センター", "#FFA24D"),
    "school":  ("公立学校", "#8FDB63"),
    "fuzoku":  ("大学の附属学校", "#3FD0C4"),
    "company": ("教科書会社・教育出版社など", "#5AA2FF"),
    "univ":    ("大学・研究者", "#B98AFF"),
    "group":   ("研究会・研究所", "#FF7A7A"),
}
CATS = {
    "method":  ("発問・展開", "#FFB547"),
    "act":     ("活動・道具", "#3FD0C4"),
    "value":   ("価値のとらえ方", "#FF6B5E"),
    "research": ("研究・批判の論点", "#B07CFF"),
    "tb":      ("教材の出典", "#C5E35A"),
}
VOCAB = [  # code, label, category
    ("jiga", "自分が手品師だったら", "method"), ("nisha", "大劇場か男の子か（立場を選ぶ）", "method"),
    ("kattou", "迷い・葛藤の場面", "method"), ("riyuu", "約束を選んだ理由を問う", "method"),
    ("yokujitsu", "翌日、一人の前で演じる場面", "method"), ("bunkatsu", "途中まで読む（分割提示）", "method"),
    ("mondai", "問題解決的な学習", "method"), ("daisan", "第三の道・両方を生かす方法", "method"),
    ("yakuwari", "役割演技", "act"), ("monosashi", "心のものさし・数直線", "act"), ("hanashiai", "ペア・グループの話合い", "act"),
    ("ict", "タブレット・ICT", "act"), ("sheet", "ワークシート・道徳ノート", "act"), ("bansho", "構造的な板書", "act"),
    ("tegami", "手紙を書く", "act"), ("furikaeri", "自分の生活をふり返る", "act"), ("setsuwa", "教師の説話", "act"),
    ("anketo", "事前アンケート", "act"), ("hyouka", "評価の観点", "act"),
    ("jibun", "自分自身への誠実", "value"), ("tasha", "約束を守る誠実", "value"), ("yume", "夢・チャンス", "value"),
    ("ryoushin", "良心", "value"), ("koukai", "後悔", "value"), ("tamen", "多面的・多角的", "value"),
    ("giron", "考え、議論する道徳", "value"), ("shinjou", "心情理解型の授業", "value"),
    ("usami", "宇佐美寛の批判", "research"), ("matsushita", "松下良平の議論", "research"), ("tokumoku", "徳目主義", "research"),
    ("ebashi", "原作者・文部省資料（1976）", "research"), ("kyoukaka", "教科化の前と後", "research"),
    ("yabura", "約束を破られた側の視点", "research"), ("jinken", "人権の視点", "research"),
    ("tb_mitsumura", "光村図書", "tb"), ("tb_tosho", "東京書籍", "tb"), ("tb_nichibun", "日本文教出版", "tb"),
    ("tb_gakken", "学研", "tb"), ("tb_kyoiku", "教育出版", "tb"), ("tb_kobun", "光文書院", "tb"),
    ("tb_gakuto", "学校図書", "tb"), ("tb_bunkei", "文溪堂", "tb"),
]

def D(id, type, short, title, org, url, year=None, grade="", tb="", kind="指導案", q="", f=None, src="本文", author=""):
    return dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind,
                q=q, f=f or {}, src=src, author=author)

DOCS = [
  # ---------------- 教育委員会・教育センター
  D("tokyo-ojt", "board", "東京都 研修センター", "OJTヘルプデスク 学習指導案例（第5学年「手品師」）", "東京都教職員研修センター",
    "https://www.kyoiku-kensyu.metro.tokyo.lg.jp/08ojt/helpdesk/plans/sho/files/dou_5_1_plan.pdf", None, "5年", "",
    q="誘いをきっぱり断るまでに、手品師は何を考えたか",
    f=dict(kattou=2, riyuu=1, yokujitsu=2, shinjou=2, tasha=1, yume=1, jibun=1), src="抜粋"),
  D("tokyo-h29", "board", "東京都 研修C 紀要", "研究紀要（平成29年度）「道徳科」の指導と評価【実践】", "東京都教職員研修センター",
    "https://www.kyoiku-kensyu.metro.tokyo.lg.jp/09seika/reports/files/bulletin/h29/materials/h29_jissen_03.pdf", 2017, "5年", "文部省資料",
    kind="実践報告", q="大劇場と男の子との約束、手品師が大切にしたものは何か",
    f=dict(kattou=2, nisha=2, riyuu=2, yokujitsu=1, hanashiai=2, sheet=2, tamen=2, furikaeri=2, tegami=1, setsuwa=1, tasha=2, jibun=2,
           yume=2, koukai=1, yabura=1, hyouka=2, anketo=2, shinjou=2, ebashi=2)),
  D("saitama-shinwa", "board", "埼玉 東部（新和小）", "参考となる学習指導案集（小学校・道徳）三郷市立新和小学校（平成30年度）", "埼玉県 東部教育事務所",
    "https://www.pref.saitama.lg.jp/documents/232237/tejina5nen-30shinwa.pdf", 2018, "5年", "学研",
    q="「誠実な人」とはどんな人か",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, yokujitsu=1, yakuwari=2, monosashi=2, bunkatsu=2, mondai=1, hanashiai=2, sheet=1, bansho=1,
           furikaeri=1, setsuwa=1, jibun=2, tasha=2, yume=2, ryoushin=1, koukai=2, tamen=2, giron=2, shinjou=2, hyouka=2, anketo=2)),
  D("saitama-w1", "board", "埼玉 西部①", "学習指導案「手品師」", "埼玉県 西部教育事務所",
    "https://www.pref.saitama.lg.jp/documents/173691/tejinasi.pdf", None, "6年", "東京書籍",
    q="大劇場と男の子、二つに向かう手品師の心に共通するもの",
    f=dict(nisha=2, kattou=2, riyuu=2, yokujitsu=1, hanashiai=2, bansho=1, furikaeri=2, setsuwa=1, jibun=2, tasha=2, yume=1, giron=2,
           shinjou=2, tamen=2, hyouka=2)),
  D("saitama-w2", "board", "埼玉 西部②", "学習指導案「手品師」2（授業づくりシートつき）", "埼玉県 西部教育事務所",
    "https://www.pref.saitama.lg.jp/documents/173691/tejinasi2.pdf", None, "6年", "東京書籍",
    q="手品師は誠実な人か。本当に誠実な生き方とは",
    f=dict(nisha=1, kattou=1, riyuu=1, yokujitsu=1, monosashi=2, hanashiai=2, ict=2, bansho=1, jibun=2, tasha=2, yume=2, tamen=2,
           giron=2, shinjou=1, hyouka=2, anketo=2, jiga=1)),
  D("saitama-w3", "board", "埼玉 西部③", "学習指導案「手品師」3「向き合い、見つける自分の気持ち」", "埼玉県 西部教育事務所",
    "https://www.pref.saitama.lg.jp/documents/173691/tejinasi3.pdf", None, "6年", "東京書籍",
    q="迷った末に男の子のもとへ行った手品師は、誠実といえるか",
    f=dict(kattou=2, riyuu=2, hanashiai=2, sheet=1, bansho=1, furikaeri=1, setsuwa=1, jibun=2, tasha=2, yume=2, koukai=1, tamen=2,
           giron=2, shinjou=2, hyouka=2)),
  D("saitama-jinken", "board", "埼玉 人権教育課", "人権教育学習指導案集（平成29年度の実践）", "埼玉県教育局 人権教育課",
    "https://www.pref.saitama.lg.jp/documents/126093/h29sidouansyu.pdf", 2018, "5年", "学研", kind="指導資料集",
    q="なぜ手品師は男の子との約束を守ったのか",
    f=dict(nisha=1, kattou=2, riyuu=2, bunkatsu=2, yokujitsu=1, hanashiai=1, sheet=1, jibun=2, tasha=2, yume=1, tamen=2, giron=1,
           shinjou=2, hyouka=1, anketo=1, jinken=2)),
  D("chiba", "board", "千葉 八重原小", "道徳 授業実践例（君津市立八重原小学校、平成29年）", "千葉県教育委員会",
    "https://www.pref.chiba.lg.jp/kyouiku/shidou/doutoku/documents/10yaeharasho.pdf", 2017, "5年", "文溪堂", kind="実践報告",
    q="自分が手品師ならどうするか。その理由は",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, yokujitsu=1, bunkatsu=2, mondai=1, daisan=2, hanashiai=2, sheet=2, bansho=2, furikaeri=2,
           jibun=2, tasha=2, yume=2, tamen=1, giron=1, shinjou=1, hyouka=2, anketo=1), author="井上佑季子"),
  D("aichi-2025", "board", "愛知 モラルBOX①", "道徳教育総合推進サイト「モラルBOX」第6学年 道徳科学習指導案（令和7年）", "愛知県教育委員会",
    "https://asp.schoolweb.ne.jp/2340010/download/document/18242451?tm=20260220132540", 2025, "6年", "",
    q="手品師は誠実だといえるか",
    f=dict(jiga=2, nisha=2, kattou=1, bunkatsu=2, monosashi=2, ict=2, bansho=2, jibun=2, tasha=2, hanashiai=1, sheet=1, hyouka=1), src="抜粋"),
  D("aichi-old", "board", "愛知 モラルBOX②", "道徳教育総合推進サイト「モラルBOX」第6学年 道徳学習指導案（愛知県教育振興会「明るい心」）", "愛知県教育委員会",
    "https://asp.schoolweb.ne.jp/2340010/download/document/456893", None, "6年", "",
    q="手品師は誠実だといえるか、それはなぜか",
    f=dict(jiga=1, nisha=2, kattou=2, riyuu=1, hanashiai=2, sheet=1, bansho=2, furikaeri=1, jibun=2, tasha=2, yume=2, giron=2, hyouka=2)),
  D("fukushima", "board", "福島県教委", "道徳教育推進校 授業の実際と考察（令和2年度）", "福島県教育委員会",
    "https://www.pref.fukushima.lg.jp/uploaded/attachment/437299.pdf", 2020, "5年", "光文書院", kind="実践報告",
    q="自分が手品師なら、約束と大劇場のどちらを選ぶか",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, monosashi=2, hanashiai=2, sheet=1, furikaeri=1, jibun=2, tasha=2, yume=2, ryoushin=2,
           tamen=2, shinjou=1, anketo=1, hyouka=1)),
  D("takikawa", "board", "滝川市教委", "道徳教育推進事業 実践報告書（令和2年度）", "滝川市教育委員会・滝川市道徳教育研究会議",
    "https://www.city.takikawa.lg.jp/uploaded/attachment/7829.pdf", 2021, "6年", "教育出版", kind="実践報告",
    q="夢と男の子との約束、どちらを選ぶか",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=1, yokujitsu=1, monosashi=1, bunkatsu=2, hanashiai=2, sheet=2, bansho=1, furikaeri=2,
           tasha=2, yume=2, tamen=2, giron=2, hyouka=2)),
  D("gifu", "board", "岐阜県", "道徳「手品師」の指導過程（研究資料）", "岐阜県（教育委員会）",
    "https://www.pref.gifu.lg.jp/uploaded/attachment/391941.pdf", None, "", "",
    q="夢がかなう誘いを、なぜきっぱり断れたのか",
    f=dict(kattou=2, riyuu=2, hanashiai=2, bansho=1, furikaeri=2, setsuwa=1, jibun=2, tasha=2, yume=2, koukai=2, giron=2, shinjou=1,
           hyouka=2)),
  D("mie", "board", "三重県教委", "道徳科の指導資料集 事例編（高学年「手品師」）", "三重県教育委員会",
    "https://www.pref.mie.lg.jp/common/content/000877201.pdf", None, "高学年", "", kind="指導資料集",
    q="迷っていた手品師が、誘いをきっぱり断ったのはなぜか",
    f=dict(kattou=2, riyuu=2, yokujitsu=2, yakuwari=2, hanashiai=2, bansho=2, furikaeri=2, setsuwa=1, jibun=2, tasha=2, yume=1, sheet=2,
           shinjou=1)),
  # ---------------- 公立学校
  D("miyazaki", "school", "宮崎 小学校", "第6学年 道徳学習指導案「自分の心に誠実に」（令和5年）", "宮崎県の公立小学校",
    "https://cms.miyazaki-c.ed.jp/ssc083/wysiwyg/file/download/1/43", 2023, "6年", "光村図書",
    q="友人から電話が来たとき、手品師は何を考えたか",
    f=dict(nisha=2, kattou=2, riyuu=2, yakuwari=2, yokujitsu=1, monosashi=2, hanashiai=2, ict=1, sheet=1, bansho=2, furikaeri=1,
           jibun=2, tasha=2, yume=2, koukai=2, tamen=1, giron=1, shinjou=2, hyouka=2)),
  D("kure", "school", "呉市 広南小", "研究だより 第6学年 道徳学習指導案（令和5年）", "呉市立広南小学校",
    "https://www.kure-city.ed.jp/~hirms/reiwa5/kenkyuudayori/050911gakusyuusidouan6nensei.pdf", 2023, "6年", "東京書籍",
    q="迷いに迷って男の子を選んだ手品師が、大切にした思い",
    f=dict(kattou=2, riyuu=2, nisha=2, ict=2, hanashiai=2, ryoushin=2, jibun=2, tasha=1, furikaeri=1), src="抜粋"),
  D("sayama", "school", "狭山市 小学校", "道徳研究 第6学年 道徳科学習指導案（平成30年）", "狭山市の公立小学校",
    "https://www.sayama-stm.ed.jp/e_kasi/index/doutokuken/06siryou/1nenme_6nen_sidouan.pdf", 2018, "6年", "東京書籍",
    q="誠実に行動するとはどういうことか",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, yokujitsu=2, mondai=2, hanashiai=1, sheet=1, bansho=1, furikaeri=1, setsuwa=1, jibun=2,
           tasha=2, yume=2, ryoushin=1, koukai=1, tamen=2, giron=2, hyouka=2, anketo=2)),
  D("shobara", "school", "庄原市 庄原小", "第6学年 道徳科学習指導案「手品師」", "庄原市立庄原小学校",
    "https://www.shobara-shobara-e.hiroshima-c.ed.jp/doutokusidouann.pdf", None, "6年", "",
    q="手品師は誠実か、誠実ではないか",
    f=dict(nisha=2, jibun=2, tasha=2, kattou=1, tamen=1, yume=1), src="抜粋"),
  D("obihiro", "school", "帯広市 栄小", "ICT学習指導案 第6学年 道徳「手品師」", "帯広市立栄小学校",
    "http://www.sakae.obihiro.ed.jp/_userdata/6%E5%B9%B4%E9%81%93%E5%BE%B3%E3%80%80%E7%A5%9E%E8%B0%B7.pdf", None, "6年", "",
    q="誠実とは何かを、友達の考えと比べて表す",
    f=dict(ict=2, hanashiai=1, tamen=1, hyouka=2, jibun=1), src="抜粋"),
  # ---------------- 大学の附属学校
  D("hirosaki", "fuzoku", "弘前大 附属小", "道徳教育研究部 研究のまとめ（第5学年「手品師」）", "弘前大学教育学部附属小学校",
    "https://home.hirosaki-u.ac.jp/fushou/wp-content/uploads/sites/46/%E9%81%93%E5%BE%B3%E3%81%BE%E3%81%A8%E3%82%81.pdf", None, "5年", "学研",
    kind="実践報告", q="3人の手品師（大劇場・男の子・迷う）のうち、どれを支持するか",
    f=dict(jiga=1, nisha=2, kattou=2, riyuu=2, yokujitsu=2, hanashiai=2, sheet=1, bansho=1, jibun=2, tasha=2, yume=2, koukai=1, tamen=2,
           giron=1, shinjou=1, hyouka=1)),
  D("saga", "fuzoku", "佐賀大 附属小", "研究発表会 第5学年 道徳科学習指導案（令和6年）", "佐賀大学教育学部附属小学校",
    "http://fusho.pd.saga-u.ac.jp/research/meeting/file/2024/11-1.pdf", 2024, "5年", "学研",
    q="手品師の葛藤と決断から、誠実の意味を広げる",
    f=dict(jiga=2, kattou=2, riyuu=1, yume=2, jibun=2, tasha=2, tamen=1, hyouka=1), src="抜粋"),
  D("akita", "fuzoku", "秋田大 附属小", "研究（令和5年度）道徳科教材「手品師」を題材とした授業の道徳科教育法的特質", "秋田大学教育文化学部附属小学校",
    "https://www.aes.akita-u.ac.jp/kenkyu/r5/leaflet/kk/r5_doutoku_k.pdf", 2023, "", "", kind="実践報告",
    q="結論を伏せ、演劇的な手法で葛藤を扱う授業の意味",
    f=dict(nisha=1, kattou=2, yakuwari=2, bunkatsu=2, hanashiai=1, furikaeri=1, tamen=2, giron=1, shinjou=1, hyouka=1), author="成田龍一朗"),
  # ---------------- 教科書会社・教育出版社など
  D("tosho-2008", "company", "東書Eネット 2008", "第6学年道徳学習指導案「手品師」（福島県南相馬市立福浦小学校）", "東京書籍「東書Eネット」",
    "https://ten.tokyo-shoseki.co.jp/detail/44565/", 2008, "6年", "", q="葛藤場面でワークシートと役割演技を使い考えを深める",
    f=dict(kattou=2, sheet=2, yakuwari=2, tasha=1), src="抜粋"),
  D("tosho-2019", "company", "東書Eネット 2019", "（指導案）6年 手品師", "東京書籍「東書Eネット」（道徳編集部）",
    "https://ten.tokyo-shoseki.co.jp/detail/112810/", 2019, "6年", "東京書籍", q="約束と大劇場で迷う手品師の気持ちを考える",
    f=dict(nisha=1, kattou=2, jibun=1, shinjou=1), src="抜粋"),
  D("tosho-mondai", "company", "東書Eネット 問題解決", "（指導案）問題解決的な学習を取り入れた道徳の授業の展開（2021年・2023年）", "東京書籍「東書Eネット」",
    "https://ten.tokyo-shoseki.co.jp/detail/117150/", 2023, "6年", "東京書籍", q="子どもの問題意識から学習課題をつくり、考えを確かめ合う",
    f=dict(mondai=2, furikaeri=1, tasha=1), src="抜粋"),
  D("tosho-tsuikyu", "company", "東書Eネット 追求型", "実践事例⑦ 第6学年「手品師」追求意欲重視型の道徳学習（2021年）", "東京書籍「東書Eネット」",
    "https://ten.tokyo-shoseki.co.jp/detail/114917/", 2021, "6年", "東京書籍", kind="実践報告", q="立場をはっきりさせて、考えを磨き合う",
    f=dict(nisha=2, mondai=1, hanashiai=2), src="抜粋"),
  D("tosho-bansho", "company", "東書Eネット 板書例", "（板書例）手品師①②（2024年）ほか", "東京書籍「東書Eネット」（道徳編集部）",
    "https://ten.tokyo-shoseki.co.jp/tangenl/shou/10676/20896/", 2024, "6年", "東京書籍", kind="指導資料集",
    q="約束を選んだ手品師の心情を板書で整理する", f=dict(bansho=2, riyuu=1, jibun=1, tasha=1), src="抜粋"),
  D("tosho-wa", "company", "東書「どうとくのわ」", "そのお悩み、アツコにお任せ！ 手品師（方法論になってしまった）", "東京書籍「どうとくのわ」",
    "https://sites.google.com/tokyo-shoseki.co.jp/doutokunowa/%E9%81%93%E5%BE%B3%E8%B3%87%E6%96%99%E5%AE%A4/%E3%81%A9%E3%81%86%E3%81%A8%E3%81%8Fqa/%E6%89%8B%E5%93%81%E5%B8%AB",
    None, "6年", "東京書籍", kind="解説・コラム", q="話合いが方法論に流れたら、誠実の観点に引き戻す",
    f=dict(kattou=2, riyuu=2, daisan=2, shinjou=2, tasha=1), author="森川敦子"),
  D("nichibun-my", "company", "日文 my実践事例", "わたしのおすすめ教材（2）「手品師」（第6学年）", "日本文教出版",
    "https://www.nichibun-g.co.jp/data/case-study/cs_s-doutoku/cs_s-doutoku015/", 2017, "6年", "日本文教出版", kind="実践報告",
    q="大劇場へ行かないと決めさせたのは、どんな思いか",
    f=dict(nisha=2, kattou=2, riyuu=2, yokujitsu=1, yakuwari=1, bunkatsu=1, hanashiai=1, sheet=1, bansho=2, furikaeri=2, setsuwa=1,
           jibun=1, tasha=2, yume=2, ryoushin=1, koukai=1, shinjou=2, hyouka=1, yabura=1), author="中野学"),
  D("nichibun-shido", "company", "日文 教師用指導書", "教師用指導書 見本（令和6年度版）6年「20 手品師」", "日本文教出版",
    "https://www.nichibun-g.co.jp/textbooks/s-doutoku/download/r6/r6_s-doutoku_shidousho.pdf", 2024, "6年", "日本文教出版", kind="教師用指導書",
    q="どんな思いから男の子との約束を選んだのか",
    f=dict(jiga=1, nisha=2, kattou=2, riyuu=2, yokujitsu=2, yakuwari=2, hanashiai=2, ict=1, sheet=1, bansho=2, setsuwa=1, jibun=2, tasha=2,
           yume=2, ryoushin=1, koukai=1, tamen=2, giron=1, shinjou=2, ebashi=1, hyouka=2)),
  D("nichibun-mag", "company", "日文 学び!と道徳", "Webマガジン「学び！と道徳」アクティブ・ラーニング、それは「議論する」道徳授業！？", "日本文教出版",
    "https://www.nichibun-g.co.jp/data/web-magazine/manabito/doutoku/doutoku003/", 2016, "", "", kind="解説・コラム",
    q="結論を伏せて議論させる授業は、方法論の議論に流れやすいと問題提起",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=1, yokujitsu=1, bunkatsu=2, mondai=2, daisan=1, hanashiai=2, tegami=1, giron=2, shinjou=1,
           jibun=1, tasha=1), author="大原龍一"),
  D("sho-chosakan", "company", "小学館 調査官監修", "みんなの教育技術「小6道徳科 誠実とは何か『手品師』」（文部科学省教科調査官監修）", "小学館「みんなの教育技術」",
    "https://kyoiku.sho.jp/433086/", 2026, "6年", "日本文教出版", q="誘いを断り約束を守ったのはなぜか（心のものさしで表す）",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, yokujitsu=1, monosashi=2, mondai=1, hanashiai=2, ict=2, furikaeri=2, shinjou=1, jibun=2,
           tasha=2, yume=2, tamen=2, anketo=1), author="下川恭子（監修 堀田竜次）"),
  D("sho-kim", "company", "小学館 合意形成", "みんなの教育技術「小6道徳『手品師』誠実な生き方について合意形成を目指す」", "小学館「みんなの教育技術」",
    "https://kyoiku.sho.jp/66990/", 2020, "6年", "日本文教出版", kind="実践報告", q="自分と違う選択も、誠実な行動だといえるか",
    f=dict(jiga=2, kattou=1, riyuu=1, daisan=1, hanashiai=2, sheet=1, bansho=1, tegami=1, furikaeri=1, jibun=2, tasha=2, yume=2, tamen=1,
           giron=2, hyouka=2), author="金大竜"),
  D("sho-video", "company", "小学館 授業動画", "教育技術「道徳科の授業レポート」授業動画（広島県福山市立御幸小学校）", "小学館「教育技術」",
    "https://kyoiku.sho.jp/38631/", 2020, "6年", "", kind="実践報告", q="なぜ男の子との約束を守ろうとしたのか",
    f=dict(jiga=1, riyuu=2, sheet=1, furikaeri=1, jibun=2, tasha=1, shinjou=1)),
  D("mitsumura", "company", "光村 年間計画", "道徳 年間指導計画・評価計画（6年）", "光村図書",
    "https://assets.mitsumura-tosho.co.jp/5817/4400/8856/07cd_nenkei3.pdf", None, "6年", "光村図書", kind="教師用指導書",
    q="手品師は本当に誠実といえるか（約束したときの気持ちも問う）",
    f=dict(jiga=1, nisha=1, kattou=2, riyuu=2, yokujitsu=1, jibun=2, tasha=2, yume=1, shinjou=2, furikaeri=2)),
  D("loilo", "company", "ロイロノート授業案", "小6 道徳科 手品師「明るく生きる」【授業案】（四国中央市立三島小学校）", "LoiLo「ロイロノート・スクール」",
    "https://help.loilonote.app/--6274bee7e3a71f001f9ad2ed",
    None, "6年", "東京書籍", q="座標軸で自分ならどうするかを示し、誠実を話し合う",
    f=dict(anketo=1, kattou=2, monosashi=2, bunkatsu=2, hanashiai=2, tasha=2, jiga=2, ict=2, tamen=1, furikaeri=1), author="石村哲也"),
  # ---------------- 大学・研究者
  D("inoue2019", "univ", "井上 2019 東京都市大", "「登場人物の心情理解」と「考え、議論する道徳」―教師たちは定番教材「手品師」をどのように扱うのか―",
    "東京都市大学共通教育部紀要 12", "https://www.tcu.ac.jp/tcucms/wp-content/uploads/2019/10/tcu_2019_01_inoue.pdf", 2019, "", "", kind="研究論文",
    q="教科化の前後で、教師の「手品師」の扱い方がどう変わったかを比べる",
    f=dict(jiga=2, nisha=1, kattou=2, riyuu=2, yokujitsu=1, yakuwari=1, monosashi=1, bunkatsu=2, mondai=2, daisan=2, hanashiai=2, tegami=1,
           jibun=2, tasha=2, yume=2, tamen=2, giron=2, shinjou=2, usami=2, matsushita=2, ebashi=2, kyoukaka=2, yabura=1), author="井上健"),
  D("yahata2016", "univ", "八幡 2016 東北学院大", "道徳の教科化と指導法", "東北学院大学教養学部論集 174",
    "https://www.tohoku-gakuin.ac.jp/research/journal/bk2016/pdf/no07_05.pdf", 2016, "", "", kind="研究論文",
    q="ネットで集めた指導案24本のうち23本が心情把握型だったと分析",
    f=dict(nisha=1, kattou=2, riyuu=2, yokujitsu=1, mondai=2, daisan=2, hanashiai=2, jibun=1, tasha=2, yume=1, tamen=2, giron=2, shinjou=2,
           usami=2, ebashi=1, kyoukaka=2, hyouka=1), author="八幡恵"),
  D("tanaka2021", "univ", "田中 2021 京都教育大", "「特別の教科 道徳」の課題―読み物資料を使った授業から―", "京都教育大学 教職キャリア高度化センター 教育実践研究紀要 3",
    "https://www.kyokyo-u.ac.jp/Cece/3-19.pdf", 2021, "6年", "", kind="研究論文",
    q="二者択一の発問は有効だが、論点を整理する工夫が要る",
    f=dict(nisha=2, kattou=1, riyuu=2, yokujitsu=1, bunkatsu=1, daisan=1, hanashiai=2, tegami=1, jibun=1, tasha=1, yume=2, koukai=1, giron=2,
           shinjou=2, usami=2, tokumoku=1, ebashi=1, kyoukaka=2, hyouka=1), author="田中曜次"),
  D("nakayama2016", "univ", "中山 2016 山梨大", "「自己－他者－自己」との対話により自己を見つめ直す道徳授業の実践―「手品師」の事例による対話を中心とした学習過程を通して―",
    "山梨大学 教育実践学研究 21", "https://yamanashi.repo.nii.ac.jp/records/465", 2016, "6年", "", kind="実践報告",
    q="自分→他者→自分と対話を重ね、価値観を見つめ直す学習過程",
    f=dict(hanashiai=2, furikaeri=2, sheet=1, tamen=2, giron=2, kyoukaka=1, jibun=1, tasha=1), src="抜粋", author="中山裕之"),
  D("tsutsumi2013", "univ", "堤 2013 育英短大（前編）", "道徳教育において物語の背景設定を漸次的に開示することのメリットについて―「誠実さ」を教えるための教材とされる「手品師」の話を例に―（前編）",
    "育英短期大学研究紀要 30", "https://ikuei.repo.nii.ac.jp/records/373", 2013, "", "", kind="研究論文",
    q="物語の背景を少しずつ明かしながら読む方法の利点",
    f=dict(bunkatsu=2, tasha=1, kattou=1), src="抜粋", author="堤大輔"),
  D("yamaguchi", "univ", "山口 玉川大", "道徳教材『手品師』再考（玉川大学 通信教育課程 コラム）", "玉川大学",
    "https://www.tamagawa.jp/correspondence/about/column/detail_17911.html", 2020, "6年", "光村図書", kind="解説・コラム",
    q="約束を守る誠実さは、破られた側の立場からも考えるべき",
    f=dict(jiga=1, nisha=2, kattou=2, riyuu=2, yokujitsu=2, daisan=2, hanashiai=1, jibun=1, tasha=2, yume=1, koukai=2, giron=2, shinjou=2,
           usami=2, matsushita=1, kyoukaka=1, yabura=2), author="山口意友"),
  D("miyamoto2020", "univ", "宮本 2020 茨城大", "改めて道徳教育における「徳目主義」批判とは何だったのか―宇佐美・藤田論争の分析を通じて―", "茨城大学教育実践研究 39",
    "https://center.edu.ibaraki.ac.jp/doc/kiyou/39_2020/2020-333-345.pdf", 2020, "", "", kind="研究論文",
    q="「手品師」をめぐる宇佐美・藤田の論争から、徳目主義批判の意味を問い直す",
    f=dict(giron=1, shinjou=1, usami=2, tokumoku=2, ebashi=1, kyoukaka=2), author="宮本浩紀"),
  D("yamagishi2023", "univ", "山岸ほか 2023 九州大", "「答えが一つではない道徳的な課題」に向き合う道徳教育とは何でありうるか：道徳授業の「ねらい」の設定の仕方に注目して",
    "九州大学 教育基礎学研究 20", "https://catalog.lib.kyushu-u.ac.jp/opac_download_md/6786354/20_p035.pdf", 2023, "", "", kind="研究論文",
    q="手品師の選択を批判する自由が守られるなら、ねらいを置く授業もありうる",
    f=dict(kattou=2, daisan=2, hanashiai=2, giron=2, shinjou=2, usami=2, kyoukaka=2, ebashi=1, tamen=1), author="山岸賢一郎・塚野慧星・齋藤圭祐"),
  D("kawano2017", "univ", "川野 2017 山口学芸大", "読み物資料に基づく道徳授業の考察（1）価値「誠実」に焦点を当てて", "山口学芸研究 8",
    "https://ypir.lib.yamaguchi-u.ac.jp/yg/139/files/143361", 2017, "", "", kind="研究論文",
    q="二者択一ではなく、第三の案を考えさせるべきと論じる",
    f=dict(jiga=2, nisha=2, kattou=2, riyuu=2, yokujitsu=1, daisan=2, hanashiai=2, jibun=2, tasha=2, yume=2, ryoushin=1, koukai=1, tamen=2,
           giron=2, shinjou=2, usami=2, matsushita=2, tokumoku=2, ebashi=2, kyoukaka=2, yabura=1), author="川野哲也"),
  D("miyamoto2021", "univ", "宮本 2021 倫理道徳", "認知言語学にもとづく読み物教材読解モデルの構築―道徳科における仮説的推論の活用可能性に着目して―", "倫理道徳教育研究 4",
    "https://learning-planning.github.io/research.html#reading-model-2021", 2021, "", "", kind="研究論文",
    q="「手品師」を例に、読み物教材を推論で読み解くモデルを示す（研究所の研究業績）",
    f=dict(usami=2, shinjou=1, giron=1, riyuu=1), author="宮本浩紀"),
  # ---------------- 研究会・研究所
  D("seminar", "group", "小杉 2023 教育セミナー研究紀要", "児童が主体的に学習問題を解決することで、心の経験値を高められる道徳科授業（第6学年）", "一般財団法人 総合初等教育研究所",
    "https://www.jstage.jst.go.jp/article/kenkyukiyou/26/1/26_38/_pdf/-char/ja", 2023, "6年", "", kind="実践報告",
    q="誘いの電話のとき、手品師は何を考えていたか",
    f=dict(jiga=2, kattou=2, ict=2, bansho=2, yokujitsu=2, setsuwa=1, jibun=2, tasha=1, yume=1, furikaeri=2), src="抜粋", author="小杉純平"),
  D("jinken-kai", "group", "人権を大切にする道徳教育研究会", "光村図書 6年「手品師」の検討", "人権を大切にする道徳教育研究会",
    "https://www.doutoku.info/plan/view/404", 2018, "6年", "光村図書", kind="解説・コラム",
    q="自己実現か自己犠牲かの二択にせず、ほかの行動も考える",
    f=dict(nisha=2, kattou=2, daisan=2, hanashiai=2, jibun=1, yume=2, tamen=2, giron=1, jinken=2)),
]
TB = {"光村図書": "tb_mitsumura", "東京書籍": "tb_tosho", "日本文教出版": "tb_nichibun", "学研": "tb_gakken", "教育出版": "tb_kyoiku",
      "光文書院": "tb_kobun", "学校図書": "tb_gakuto", "文溪堂": "tb_bunkei", "文部省資料": "ebashi"}

# 2026年12月27日に追加した資料（都道府県ごとの検索・CiNii Research）。WebFetch で読み取った結果
NEW = []
def N(id, type, short, title, org, url, year=None, grade="", tb="", kind="指導案", q="", f=None, src="本文", author=""):
    NEW.append(dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind, q=q, f=f or {}, src=src, author=author))

N("saitama-2016", "board", "埼玉 指導案 2016", "第5学年 道徳学習指導案「自分の心に誠実に」（資料名「手品師」）", "埼玉県（教育委員会の公開資料）",
  "https://www.pref.saitama.lg.jp/documents/69973/sidou5kuro.pdf", 2016, "5年", "学研", q="手品師はどうすれば気持ちよく過ごせるか",
  f={"jiga":2,"nisha":2,"kattou":2,"riyuu":2,"yokujitsu":1,"bunkatsu":2,"daisan":1,"monosashi":2,"hanashiai":2,"sheet":2,"bansho":1,"furikaeri":2,"anketo":2,"hyouka":2,"jibun":2,"tasha":2,"yume":2,"koukai":2,"giron":2,"shinjou":2,"yabura":1})
N("saitama-kokoro", "board", "埼玉 心の数直線", "第5学年 道徳科 教材名「手品師」（正直、誠実）", "埼玉県（教育委員会の公開資料）",
  "https://www.pref.saitama.lg.jp/documents/148640/12khmsekizawa5doutoku.pdf", None, "5年", "", kind="実践報告", q="約束を選んだ手品師は後悔していないのか",
  f={"nisha":2,"kattou":2,"riyuu":1,"mondai":1,"monosashi":2,"hanashiai":2,"sheet":2,"furikaeri":1,"jibun":2,"tasha":2,"yume":2,"koukai":2,"giron":1,"shinjou":2})
N("toyama-2023", "board", "富山 教員応援 2023", "第5学年 道徳科指導案「誠実に生きる」（教材名「手品師」）", "富山県（教員応援サイト）",
  "https://www.kyoinouen.tym.ed.jp/wp-content/uploads/2023/10/R51024_nakataikoyama_dotoku.pdf", 2023, "5年", "", q="手品師の選択と迷いを多面的に考える",
  f={"nisha":2,"kattou":2,"riyuu":2,"hanashiai":2,"ict":1,"sheet":1,"bansho":1,"hyouka":1,"jibun":2,"tasha":2,"yume":2,"ryoushin":2,"koukai":1,"tamen":2,"giron":2,"shinjou":2})
N("akita-r3", "fuzoku", "秋田大附属 2021", "第6学年B組 道徳科学習指導案「誠実であるということ」", "秋田大学教育文化学部附属小学校",
  "https://www.aes.akita-u.ac.jp/koukai/r3/siryou/doutoku/sidouan.pdf", 2021, "6年", "東京書籍", q="手品師を決断させたものは何か",
  f={"nisha":2,"kattou":2,"riyuu":2,"mondai":2,"yokujitsu":1,"yakuwari":1,"hanashiai":2,"sheet":1,"furikaeri":2,"hyouka":1,"jibun":2,"tasha":2,"yume":2,"ryoushin":2,"tamen":2,"giron":2,"shinjou":2,"yabura":1})
N("iwakuni-2017", "board", "岩国市教委 2017", "第5学年 道徳科学習指導案（教材「手品師」）", "岩国市教育委員会",
  "https://www.edu.city.iwakuni.yamaguchi.jp/uploaded/attachment/1974.pdf", 2017, "5年", "文溪堂", q="手品師はなぜ男の子との約束を選んだのか",
  f={"jiga":2,"nisha":2,"kattou":2,"riyuu":2,"hanashiai":2,"sheet":2,"bansho":1,"furikaeri":2,"anketo":1,"hyouka":1,"jibun":2,"tasha":2,"yume":2,"ryoushin":1,"koukai":1,"shinjou":1})
N("nagano-chushin", "board", "長野 中信教育事務所", "中信教育事務所だより（道徳の授業づくり・A小学校の取組）", "長野県 中信教育事務所",
  "https://www.pref.nagano.lg.jp/chushinkyo/tayori/documents/2tomo08.pdf", 2020, "6年", "", kind="実践報告", q="手品師はなぜ男の子との約束を選んだのか",
  f={"jiga":1,"nisha":2,"kattou":2,"riyuu":2,"hanashiai":2,"sheet":2,"hyouka":2,"koukai":2,"shinjou":1,"tasha":2,"jibun":2,"tamen":2})
N("yamanashi-ict", "board", "山梨県 ICT活用事例", "ICT活用事例【小学校・5年・道徳科・「手品師」】", "山梨県教育委員会",
  "https://www.pref.yamanashi.jp/documents/124560/r3-11doutoku-jirei01.pdf", 2021, "5年", "学研", q="迷う手品師が大切にしたことは何か",
  f={"jiga":2,"nisha":2,"kattou":2,"riyuu":1,"bunkatsu":2,"hanashiai":1,"ict":2,"sheet":1,"bansho":1,"furikaeri":1,"anketo":1,"hyouka":1,"jibun":2,"tasha":1,"yume":1,"ryoushin":1,"koukai":1,"tamen":2,"giron":1,"shinjou":1})
N("miyagi-center", "board", "宮城県総合教育C", "研究成果物（道徳教育研究グループ）小6「正直，誠実」指導案", "宮城県総合教育センター",
  "https://www.edu-c.pref.miyagi.jp/midori/doutoku/hattatu/img/%E5%B0%8F%EF%BC%96%E3%80%8C%E6%AD%A3%E7%9B%B4%EF%BC%8C%E8%AA%A0%E5%AE%9F%E3%80%8D%E6%8C%87%E5%B0%8E%E6%A1%88.pdf",
  2021, "6年", "東京書籍", q="誠実にするとはどうすることか",
  f={"jiga":1,"nisha":1,"kattou":2,"riyuu":1,"hanashiai":1,"sheet":1,"bansho":1,"setsuwa":1,"hyouka":2,"jibun":2,"tasha":2,"yume":2,"koukai":1,"tamen":2,"giron":1,"shinjou":1})
N("niigata-kiyosato", "school", "上越市 清里小 2022", "実践のまとめ（第6学年 道徳科）", "上越市立清里小学校（新潟県 教育センター掲載）",
  "https://niigata-educ.nein.ed.jp/05study/11/04_21_es_mor_ota.pdf", 2022, "6年", "教育出版", kind="実践報告", q="誠実とはどういうことかを対話で考える",
  f={"nisha":2,"kattou":2,"bunkatsu":2,"daisan":2,"hanashiai":2,"sheet":2,"hyouka":2,"jibun":2,"tasha":2,"yume":2,"ryoushin":2,"giron":2,"jiga":1,"bansho":1,"furikaeri":1,"koukai":1,"shinjou":1,"yabura":1})
N("gunma-boe", "board", "群馬県教委 ICT", "【道徳・小6・「せいじつに明るい心で」（教材名「手品師」）】", "群馬県教育委員会",
  "https://gunma-boe.gsn.ed.jp/wysiwyg/file/download/506/1955", None, "6年", "", kind="実践報告", q="大劇場と男の子との約束、どちらを選ぶか",
  f={"jiga":2,"nisha":2,"riyuu":2,"mondai":1,"hanashiai":1,"ict":2,"sheet":1,"furikaeri":1,"anketo":2,"jibun":2,"tasha":2,"yume":1,"tamen":2,"giron":1})
N("yamaguchi-fuzoku", "fuzoku", "山口大附属山口小 2017", "第6学年 道徳「手品師」（授業紹介）", "山口大学教育学部附属山口小学校",
  "https://ds.cc.yamaguchi-u.ac.jp/~yamasyo/04-kennkyuu/02-jugyou-syoukai/jugyougazou/171201morisige.pdf", 2017, "6年", "", kind="実践報告",
  q="約束を守ることと大劇場に行くことの違いは何か", f={"kattou":2,"giron":2,"hanashiai":1,"tasha":1,"nisha":1})
N("kunitachi", "school", "国立市立小", "道徳 学習指導案（第6学年「手品師」）", "国立市立小学校",
  "http://www.kunitachi.ed.jp/el03/vcms_lf/doutoku/doutoku6.pdf", None, "6年", "", q="約束か大劇場か、迷う手品師の葛藤を考える",
  f={"kattou":2,"nisha":1,"yokujitsu":1,"hanashiai":2,"sheet":2,"jibun":1,"tasha":2,"shinjou":2,"riyuu":1})
N("koto-tosen", "school", "江東区 東川小", "道徳学習指導略案（第6学年「手品師」）", "江東区立東川小学校",
  "https://tosen-sho.koto.ed.jp/modules/hp_jmenu/attachfile/file61f3a52d53416.pdf", None, "6年", "日本文教出版", q="大劇場か男の子か、悩んだ手品師の考え",
  f={"nisha":2,"kattou":2,"riyuu":1,"yokujitsu":2,"daisan":1,"hanashiai":1,"furikaeri":2,"setsuwa":2,"hyouka":1,"jibun":2,"tasha":2,"yume":1,"koukai":1,"tamen":1,"giron":1,"shinjou":2})
# ---- 学校のホームページの記録（授業の様子）
N("ota-shimoda", "school", "大田区 志茂田小 2025", "手品師（6年生）R7校長ブログ", "大田区立志茂田小学校", "https://www.ota-school.ed.jp/shimoda-es/life/R7principalblog/250620moral62.html",
  2025, "6年", "", kind="学校の記録", q="約束とチャンスで悩む手品師の心情に寄り添い誠実さを考える", f={"kattou":2,"shinjou":2,"furikaeri":1,"tasha":1,"yume":1,"hanashiai":1})
N("setagaya-hama", "school", "世田谷区 八幡山小 2026", "6年生道徳「手品師」（学校日記）", "世田谷区立八幡山小学校", "https://school.setagaya.ed.jp/hama/weblog/136121899",
  2026, "6年", "", kind="学校の記録", q="葛藤する手品師の気持ちから誠実に生きることを考える", f={"kattou":2,"furikaeri":2,"tasha":1,"jibun":1})
N("kokuto", "school", "入善町 黒東小 2023", "手品師【5年】（学校の日記）", "入善町立黒東小学校（富山県）", "https://www.kokuto-e.tym.ed.jp/?p=17346",
  2023, "5年", "", kind="学校の記録", q="「誠実」とは何かを考える", f={"jibun":1})
N("futto", "school", "美浜町 布土小 2020", "手品師（布土小日記・研究授業）", "美浜町立布土小学校（愛知県）", "https://aichi-mihama.ed.jp/futtoes/?p=3549",
  2020, "6年", "", kind="学校の記録", q="大劇場の夢か男の子との約束か、自分の考えをもって話し合う", f={"nisha":2,"hanashiai":2,"yume":1})
N("ajika", "school", "羽島市 足近小 2026", "手品師 自分の心に誠実に（足近小BLOG）", "羽島市立足近小学校（岐阜県）", "https://www.hashima-gifu.ed.jp/ajika-el/blog/20260122172105.html",
  2026, "6年", "", kind="学校の記録", q="誠実に生きるとはどういうことかを仲間と考える", f={"hanashiai":1,"jibun":1})
N("obara", "school", "豊田市 小原中部小 2026", "10/26 6年道徳「手品師」（新着情報）", "豊田市立小原中部小学校（愛知県）", "https://www2.toyota.ed.jp/s_obarachubu/weblog/136335061",
  2026, "6年", "", kind="学校の記録", q="夢と目の前の人との約束、どちらを優先するか（テーマは葛藤）", f={"kattou":2,"hanashiai":2,"nisha":1,"daisan":1,"yume":1,"tasha":1})
N("nakagane", "school", "豊田市 中金小 2026", "6年生との道徳の授業（職員も参加）", "豊田市立中金小学校（愛知県）", "https://www2.toyota.ed.jp/s_nakagane/weblog/134609445",
  2026, "6年", "", kind="学校の記録", q="どちらを選んだか・なぜそう考えたかを児童と職員で交流", f={"nisha":2,"riyuu":1,"hanashiai":2})
N("senri3", "school", "吹田市 千里第三小 2020", "11月5日 手品師 5年道徳（学校ブログ）", "吹田市立千里第三小学校（大阪府）", "http://blog.suita.ed.jp/es/09-senri3/2020/2020/11/1155.html",
  2020, "5年", "", kind="学校の記録", q="約束を守ったのは男の子のためでも自分のためでもある", f={"riyuu":2,"jibun":2,"tasha":1,"hanashiai":1})
N("osaka-kenkyukai", "group", "大阪市小学校教育研究会", "6年 道徳「手品師」研究授業会について（道徳部）", "大阪市小学校教育研究会 道徳部", "https://swa.city-osaka.ed.jp/eskenkyukai/weblog/117246485",
  2023, "6年", "", kind="実践報告", q="ポジショニングと思考ツールで手品師の両方の気持ちを考える", f={"kattou":2,"monosashi":2,"ict":2,"tamen":2,"yume":1,"tasha":1})
N("matsue-ikuma", "school", "松江市 生馬小 2026", "6年生 道徳「手品師」（研究授業）", "松江市立生馬小学校（島根県）", "https://www.city.matsue.ed.jp/ikuma-e/content/cat344/6-346.html",
  2026, "6年", "", kind="学校の記録", q="自分を見つめながら「誠実」について考える", f={"tamen":1,"furikaeri":1})
# ---- 開けなかった資料（検索結果の題名・抜粋だけ）
N("sorachi", "board", "北海道 空知教育局", "道徳科 学習指導案（「手品師」）", "北海道教育庁 空知教育局", "http://www.sorachi-ed.jp/sec-cms/wp-content/uploads/efc33e4804e0f0eb836bef9f803f32e5.pdf", src="抜粋")
N("hiroshima-pref", "board", "広島県教委 指導資料", "第5学年 道徳 学習指導案（「手品師」）", "広島県教育委員会", "https://www.pref.hiroshima.lg.jp/uploaded/attachment/103560.pdf", grade="5年", src="抜粋")
N("akita-pref", "board", "秋田県教委 R7", "令和7年度 学校教育の指針（道徳）", "秋田県教育委員会", "https://www.pref.akita.lg.jp/uploads/public/archive_0000087205_00/R07_p23_%E9%81%93%E5%BE%B3.pdf", 2025, kind="指導資料", src="抜粋")
N("akita-r5", "fuzoku", "秋田大附属 2023", "第6学年A組 道徳科学習指導案「誠実であるということ」", "秋田大学教育文化学部附属小学校", "https://www.aes.akita-u.ac.jp/open/r5/r5_doutoku_si.pdf",
  2023, "6年", "東京書籍", q="手品師を決断させたものは何かを仲間と議論する（演劇的な手法）", f={"yakuwari":2,"kattou":2,"riyuu":2,"giron":2,"tamen":1}, src="抜粋")
N("kajikazawa", "school", "富士川町 鰍沢中", "学校だより No.14（研究授業「手品師」）", "富士川町立鰍沢中学校（山梨県）", "http://www.kajikazawa-chu.ed.jp/MJ45.pdf", kind="学校の記録", src="抜粋")
N("sakuragi", "school", "熊本市 桜木東小", "6年生の取組み（道徳）", "熊本市立桜木東小学校", "https://www.kumamoto-kmm.ed.jp/sch/e/sakuragies/files/items/60775/File/06doutoku.pdf", grade="6年", kind="学校の記録", src="抜粋")
N("okazaki", "group", "岡崎市現職研修委員会", "手品師（道徳の授業資料）", "岡崎市現職研修委員会（愛知県）", "https://cms.oklab.ed.jp/gensyokukensyu/index.cfm/1,635,29,286,html", src="抜粋")
# ---- CiNii Research で見つかった論文・記事（題名などの論文情報から読み取り）
C = "https://cir.nii.ac.jp/crid/"
N("obuchi2020", "univ", "小渕 2020 道徳科教育", "教材「手品師」で児童と考えたい道徳の内容", "道徳科教育（日本道徳科教育学会）", C+"1520025177118243712", 2020, kind="研究論文", author="小渕雄司", src="題名")
N("yanagisawa2018", "univ", "柳沢 2018 奈良女子大", "「手品師のように生きること」の意味：道徳教材「手品師」の考察", "奈良女子大学文学部研究教育年報 15, 55-65", "https://nara-wu.repo.nii.ac.jp/records/2001697", 2018, kind="研究論文", author="柳沢有吾",
  q="「手品師みたいに誠実に生きようね」という言葉の解釈を手がかりに、約束を守ることを善とする読み方を問い直す",
  f={"tasha":2, "yume":2, "jibun":2, "kattou":2, "giron":2, "daisan":2, "matsushita":1, "nisha":1, "riyuu":1, "usami":1, "ebashi":1, "kyoukaka":1}, src="本文")  # 12/27 リポジトリの本文から読み取り
N("matsushitay2009", "univ", "松下行 2009 福島大", "「道徳的に考える」とはどういうことか(1)：資料「手品師」における「最善の解」", "福島大学人間発達文化学類論集 10, 51-64", "https://hdl.handle.net/10270/3336", 2009, kind="研究論文", author="松下行則", src="題名")  # 12/27 本文は画像のPDFで読み取れなかった
N("kamiyama2020", "univ", "神山 2020 東京純心大", "「特別の教科 道徳」の質的な向上：道徳授業地区公開講座の実践『手品師』を通して", "東京純心大学紀要 現代文化学部", C+"1520290883158365184", 2020, kind="研究論文", author="神山直子", f={"kyoukaka":1}, src="題名")
N("yamagishi2018", "univ", "山岸ほか 2018 教育哲学研究", "研究状況報告 道徳授業は道徳的でありうるか？：教材「手品師」から考える", "教育哲学研究（教育哲学会）", C+"1520009410548989056", 2018, kind="研究論文", author="山岸賢一郎・鈴木篤・山口裕毅", src="題名")
N("isobe2020", "univ", "磯部ほか 2020 常葉大", "自分と友達の善さに気づく道徳の授業をつくる：「手品師」の実践を例に", "常葉大学教職大学院研究紀要", C+"1520290884199439744", 2020, kind="研究論文", author="磯部真代ほか", src="題名")
N("yamanashia2021", "univ", "山梨ほか 2021 常葉大", "道徳の授業における学習評価と授業評価のための授業研究：5つの「手品師」の実践をもとに", "常葉大学教職大学院研究紀要", C+"1520290885295205760", 2021, kind="研究論文", author="山梨あづさほか", f={"hyouka":2}, src="題名")
N("takahashi2018", "univ", "高橋 2018 関東学院大", "「自己をみつめ、生き方を考える」道徳教育の問題：読み物教材「手品師」をめぐって", "関東学院大学人文学会紀要", C+"1050282813269814784", 2018, kind="研究論文", author="高橋美恵子", src="題名")
N("tsutsumi2017", "univ", "堤 2017 育英短大（後編）", "道徳教育において物語の背景設定を漸次的に開示することのメリットについて（後編）", "育英短期大学研究紀要", "https://ikuei.repo.nii.ac.jp/records/399", 2017, kind="研究論文", author="堤大輔",
  q="物語の背景を少しずつ明かし、新しい情報で判断が変わることを学ぶ授業を「手品師」で考える（原作者への取材もふまえて）",
  f={"bunkatsu":2, "giron":2, "ebashi":2, "kattou":2, "tokumoku":2, "riyuu":1, "nisha":1, "tamen":1, "matsushita":1, "tasha":1, "yokujitsu":1, "yume":1, "daisan":1, "jibun":1, "kyoukaka":1}, src="本文")  # 12/27 リポジトリの本文から読み取り
N("tokumoto2015", "univ", "徳本 2015 広島文教", "道徳教育指導考：「手品師」を例に", "広島文教女子大学教職センター年報 3, 51-", "https://h-bunkyo.repo.nii.ac.jp/records/946", 2015, kind="研究論文", author="徳本達夫",
  q="「手品師」を使った模擬授業の記録と、受けた学生の意見から、授業の工夫を考える",
  f={"kattou":2, "giron":2, "riyuu":2, "yume":2, "hyouka":2, "tasha":2, "ebashi":2, "kyoukaka":2, "daisan":2, "setsuwa":2, "furikaeri":2, "hanashiai":2, "tokumoku":2, "nisha":2, "koukai":2, "yokujitsu":2, "tegami":2, "bansho":1, "jibun":1, "tamen":1, "jiga":1, "shinjou":1, "usami":1, "bunkatsu":1}, src="本文")  # 12/27 リポジトリの本文から読み取り
N("shirao2018", "univ", "白尾 2018 琉球大", "「特別の教科 道徳」の実践的課題についての検討：定番教材「手品師」分析を中心に", "琉球大学大学院教育学研究科 高度教職実践専攻（教職大学院）紀要 2, 79-91", "https://u-ryukyu.repo.nii.ac.jp/records/2009731", 2018, kind="研究論文", author="白尾裕志",
  q="各社教科書の「手品師」の学習展開を比べ、「考え、議論する道徳」への授業改善を検討",
  f={"giron":2, "kyoukaka":2, "kattou":2, "tasha":2, "jiga":2, "tamen":1, "tokumoku":1, "shinjou":1, "jibun":1, "nisha":1, "riyuu":1, "yokujitsu":1, "yume":1, "hanashiai":1, "sheet":1, "furikaeri":1, "hyouka":1, "ict":1, "ebashi":1}, src="本文")  # 12/27 琉球大学リポジトリの本文から読み取り
N("uezono2015", "univ", "上薗・畑島 2015 長崎総科大", "国際道徳授業「老いの形」の意義と学習案：資料「手品師」批判を介して", "長崎総合科学大学紀要 55(1), 1-16", "https://nias.repo.nii.ac.jp/records/760", 2015, kind="研究論文", author="上薗恒太郎・畑島英史",
  q="宇佐美寛・松下良平らの「手品師」批判を検討し、別の授業「老いの形」の学習案を示す",
  f={"usami":2, "matsushita":2, "tokumoku":1, "yume":1, "riyuu":1, "kattou":1, "tasha":1, "ebashi":1, "kyoukaka":1, "tamen":1}, src="本文")  # 12/27 リポジトリの本文から読み取り（話合い・手紙などは別の授業のものなので数えない）
N("ezoe2026", "univ", "江添ほか 2026 教育システム情報学会誌", "道徳科の授業におけるAI意見提示が児童の多面的・多角的思考の促進に与える影響：小学校5年生「手品師」の実践を通して", "教育システム情報学会誌 43(2)", "https://doi.org/10.14926/jsise.43.125", 2026, "5年", kind="研究論文", author="江添光城・後藤正樹・高木正則",
  q="AIが作った意見を示すと、児童の多面的・多角的な考えが広がるかを、記述の分析とアンケートで確かめる",
  f={"ict":2, "tamen":2, "anketo":1}, src="抜粋")  # 12/27 J-STAGE の抄録から（本文は購読者向け）
N("uehara2026", "univ", "上原ほか 2026 宇都宮大", "感情移入を促す道徳科読み物教材から価値をめぐる討議をいかに導くか：読み物教材「手品師」をめぐって", "宇都宮大学共同教育学部研究紀要 76", "https://uuair.repo.nii.ac.jp/records/2001829", 2026, kind="研究論文", author="上原秀一・政二亮介・ソニア シルヴァ・グザヴィエ メレ・阿部弘・坂倉裕治",
  q="日本の大学生とフランスの高校生（リセ）の受けとめ方を比べ、感情移入を促す教材から価値をめぐる討議へ導く道を考える",
  f={"kattou":2, "yume":2, "giron":2, "tamen":2, "tasha":2, "nisha":2, "bansho":2, "sheet":2, "shinjou":2, "usami":2, "yokujitsu":2, "riyuu":1, "ebashi":1, "jiga":1, "kyoukaka":1, "jinken":1, "yakuwari":1, "koukai":1, "tegami":1}, src="本文")  # 12/27 リポジトリの本文から読み取り
N("amada2015", "univ", "雨田 2015 東京女子大", "「特別の教科 道徳」導入をめぐる現今の問題", "東京女子大学紀要論集", "https://twcu.repo.nii.ac.jp/records/25092", 2015, kind="研究論文", author="雨田英一", f={"kyoukaka":2}, src="題名")
N("fukuda", "univ", "福田 2013 兵庫教育大", "読み物資料を用いた道徳授業の一考察：資料「手品師」を通して", "兵庫教育大学 教職大学院の研究報告書（要旨）", "https://hyogo-u.repo.nii.ac.jp/records/4454", 2013, kind="研究報告書の要旨", author="福田知紘",
  q="「手品師」の指導案43編を分析し、共感的な発問が多いことを確かめたうえで、批判的な発問を入れた授業を試す",
  f={"shinjou":2, "riyuu":2, "nisha":1, "jibun":1}, src="抜粋")  # 12/27 リポジトリの要旨（画像のPDF・2ページ）を読んで読み取り
N("suzuki2022", "univ", "鈴木 2022 道徳と教育", "共有のその先へ：1人1台端末を活用して主体的・対話的で深い学びの実現を目指すために", "道徳と教育（日本道徳教育学会）340, 87-", "https://doi.org/10.34346/doutokutokyouiku.340.0_87", 2022, kind="研究論文", author="鈴木賢一",
  q="1人1台端末で考えを共有した先に、子どもが自ら問いを立て、協働で探究する授業を「手品師」で提案",
  f={"ict":2, "hanashiai":2, "anketo":2, "mondai":1, "giron":1}, src="抜粋")  # 12/27 J-STAGE の抄録から（PDFの本文は文字として取り出せなかった）
N("kubo2003", "company", "文溪堂 道徳資料工房 2003", "道徳資料工房(14) 話合いを深める 手品師", "道徳と特別活動（文溪堂）", C+"1521417755357292544", 2003, kind="雑誌記事", author="久保雅子", f={"hanashiai":2}, src="題名")
N("kakuta2017", "company", "文溪堂 赫多 2017", "教材「手品師」を活用した授業実践：自分の立場を明確にした話合いを通して", "道徳と特別活動（文溪堂）", C+"1520854805870362496", 2017, kind="雑誌記事", author="赫多藍", f={"nisha":2,"hanashiai":2}, src="題名")
N("kakuta2018", "company", "文溪堂 赫多 2018", "高学年 共感的活用 手品師：立場を明確にし、役割を交替することで、多角的な考えに触れる話合い活動", "道徳と特別活動（文溪堂）", C+"1522262180637874944", 2018, kind="雑誌記事", author="赫多藍", f={"nisha":2,"yakuwari":1,"tamen":2,"hanashiai":2}, src="題名")
N("nomura2018", "company", "文溪堂 野村 2018", "高学年 感動的活用 手品師：感動を共有し、中心的な発問で集約する授業", "道徳と特別活動（文溪堂）", C+"1521136280071035520", 2018, kind="雑誌記事", author="野村宏行", src="題名")
N("nakashio2021", "company", "文溪堂 中塩 2021", "自己を見つめ、生き方についての考えを深める道徳授業：「手品師」の葛藤を通して", "道徳と特別活動（文溪堂）", C+"1520010381329902848", 2021, kind="雑誌記事", author="中塩絵美", f={"kattou":2}, src="題名")
N("asami2022", "company", "文溪堂 浅見 2022", "よさを生かし共に学ぶ道徳教材活用術(第3回) 手品師 小学校高学年", "道徳と特別活動（文溪堂）", C+"1520011563874418304", 2022, kind="雑誌記事", author="浅見哲也", src="題名")

# 12/27：CiNii Research と J-STAGE を「手品師」で検索して足した論文（tejina_more.py）
# 2027年1月2日に追加した資料（だれでもウェブで読めるものだけ。国立国会図書館デジタルコレクションの「ログインなしで閲覧可能」と、県・大学のサイト）
N("saitama-h18", "board", "埼玉県 総合教育C 2006", "研究報告書（平成18年度）小・中・高の「誠実」についての指導法系統図：第5学年 道徳学習指導案「自分の中にある誠実な心」", "埼玉県立総合教育センター",
  "https://dl.ndl.go.jp/pid/11040301/1/248", 2006, "5年", "学研", q="約束する・迷う・断る・一人の前で演じる、の4つの場面を話合いの視点にする",
  f={"kattou":2,"hanashiai":2,"yokujitsu":2,"riyuu":1,"jibun":2,"tasha":1,"yume":1}, src="抜粋")
N("saitama-h21", "board", "埼玉県 総合教育C 2009", "研究報告書（平成21年度）言語活動の充実を図る学習指導の在り方：小学校道徳 事例2「自分に誠実に」", "埼玉県立総合教育センター",
  "https://dl.ndl.go.jp/pid/11040304/1/26", 2009, "5年", "文部省資料", kind="実践報告", q="「約束」と「大劇場」のどちらの気持ちが強いか。帽子の色で立場を分けて話し合う",
  f={"nisha":2,"kattou":2,"hanashiai":2,"sheet":2,"furikaeri":2,"yokujitsu":1,"bansho":1,"jibun":2,"tasha":2,"yume":2,"koukai":1,"hyouka":1}, src="抜粋")
N("kumamoto", "board", "熊本県教委 2020", "第6学年 道徳科 学習構想案「自分の中にある誠実な心」（令和2年）", "熊本県教育委員会",
  "https://www.pref.kumamoto.jp/uploaded/attachment/125973.pdf", 2020, "6年", "", q="「男の子」と「大劇場」の両方に共通する、大切な心とは何か",
  f={"nisha":2,"kattou":2,"riyuu":1,"monosashi":2,"hanashiai":1,"sheet":2,"bansho":1,"ict":1,"furikaeri":2,"anketo":2,"hyouka":2,"jibun":2,"tasha":2,"yume":2,"tamen":2,"shinjou":1})
N("yamagishi2023b", "univ", "山岸 2023 福岡大", "処世術を学ぶ道徳授業に対する批判を再考する", "福岡大学研究部論集 B：社会科学編 14, 89-95", "https://fukuoka-u.repo.nii.ac.jp/records/2000112", 2023, kind="研究論文", author="山岸賢一郎",
  q="「手品師はどうすればよかったか」と考える授業は、ほんとうに「処世術」にすぎないのかを問い直す",
  f={"daisan":2,"usami":2,"matsushita":2,"mondai":1,"shinjou":2,"nisha":1}, src="抜粋")
N("harimoto2019", "univ", "播本 2019 明治学院大", "新しい教科書から考える道徳教育", "人間の発達と教育（明治学院大学教職課程論叢）16, 109-122", "https://meigaku.repo.nii.ac.jp/records/3280", 2019, kind="研究論文", author="播本秀史",
  q="新旧の教科書の「手品師」と発問を比べ、正解は一つとは限らないのではないかと問う",
  f={"kyoukaka":2,"usami":2,"nisha":2,"shinjou":1,"daisan":1}, src="抜粋")
N("shirota2016", "univ", "城田 2016 愛知教育大", "道徳教育の現状とオルタナティブの検討：ドイツの倫理科教育を参考にして", "探究（愛知教育大学社会科教育学会）27, 33-40", "https://aue.repo.nii.ac.jp/records/3843", 2016, kind="研究論文", author="城田純平",
  q="「手品師」に向けられてきた批判を三つに整理し、ドイツの倫理科を手がかりに別のあり方をさぐる",
  f={"tokumoku":2}, src="抜粋")

from tejina_more import MORE, REMOVED  # REMOVED：12/27 ご依頼で外した資料（学校の授業紹介・開けないページ）
ALL_DOCS = [d for d in DOCS + NEW + MORE if d["id"] not in REMOVED]
