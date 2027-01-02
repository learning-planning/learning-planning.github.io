"""教材「裏庭でのできごと」つながりマップのデータ（2027年1月2日に収集）。中学校の教材の2つ目。
資料の本文は入れていない（題名・発行元・URL・研究所が読み取った特徴と要点だけ）。uraniwa_map.py が使う。書き方は nitsuu_data.py と同じ。

教材名の書き方は教科書によって「裏庭でのできごと」「裏庭での出来事」「裏庭のできごと」がある（主人公の名前も、健二／健）。どの書き方でも検索した。
集めた方法（どの教材にも共通の方針）：ウェブ検索＋CiNii Research＋J-STAGE。CiNii Research は図書だけ、J-STAGE の本文検索は道徳教育の該当なし（国際政治の論文1件だけ）だった。
f: 読み取った特徴（2=中心的に扱う、1=触れている）。src: 本文／抜粋／題名。

外した資料・まだ入れていない資料：
- 東京書籍「東書Eネット」の指導案（2024年4月、飛田仁・齋藤孝）、愛知県教育委員会「モラルBOX」の指導案（光村図書）：年末年始の休止中で確かめられない。再開したら足す。
- 文部科学省「道徳教育アーカイブ」の授業映像（2024年12月収録）：動画の実践なので入れない（二通の手紙と同じ）。
- 大阪市立中学校教育研究会の模擬授業の記事、鬼北町立広見中の道徳通信、小笠原中の学校日記：授業紹介・学校だよりなので入れない。
- note・個人のブログ：資料の方針により入れない。
"""
TYPES = {  # 中学校の教材の色（moral_maps.LEVELS の "jhs"。小学校の教材の色とは、ひとつも重ねない）
    "board":   ("文部科学省・教育委員会・教育センター", "#F4F04A"),
    "school":  ("公立学校", "#FF3DC8"),
    "company": ("教科書会社・教育出版社など", "#00C8FF"),
    "univ":    ("大学・研究者・学会", "#6A63FF"),
}
VOCAB = [  # code, label, category（観点。uraniwa_map.GROUPS と同じ）
    ("shinjou", "健二の心情を追う", "view"), ("giron", "考え、議論する道徳", "view"), ("mondai", "問題解決的な学習", "view"),
    ("jiga", "自我関与（自分との関わりで考える）", "view"),
    ("sannin", "3人の行動を比べる", "method"), ("jibun", "自分だったら言いに行けるか", "method"), ("nayamu", "思い悩む場面", "method"),
    ("tomeru", "大輔に止められる場面", "method"), ("kagami", "鏡に映る自分", "method"), ("shokuin", "職員室へ向かわせたもの", "method"),
    ("seijitsu", "誠実な生き方とは何か", "method"), ("yosa", "正直に話すことで得られるもの", "method"), ("gojitsu", "書かれていない場面・その後", "method"),
    ("keiken", "失敗したときの経験から入る", "method"), ("yusaburi", "問い返し・ゆさぶり", "method"),
    ("yakuwari", "役割演技・場面再現", "act"), ("suuchoku", "数直線・座標軸・色カード", "act"), ("fusen", "付箋・短冊・磁石で見えるように", "act"),
    ("hanashiai", "ペア・グループの話合い", "act"), ("ict", "タブレット・ICT", "act"), ("eizou", "映像で教材を見る", "act"),
    ("sheet", "ワークシート・道徳ノート", "act"), ("bansho", "構造的な板書", "act"), ("furikaeri", "自分の生活をふり返る", "act"),
    ("setsuwa", "教師の説話", "act"), ("anketo", "事前アンケート", "act"), ("hyouka", "評価の観点", "act"),
    ("yowasa", "心の弱さ・逃げない心", "value"), ("yuujou", "友情との板ばさみ", "value"), ("jiritsu", "流されずに自分で決める", "value"),
    ("sekinin", "自分のしたことへの責任", "value"), ("koukai", "後悔・もやもや", "value"), ("hokori", "自分の誇り", "value"),
    ("hare", "晴れやかな気持ち・信頼", "value"), ("tamen", "多面的・多角的", "value"),
    ("naritachi", "教材の成り立ち（文部省資料）", "study"), ("toikata", "どの人物に目を向けるか", "study"),
]
ALL_DOCS = []


def D(id, type, short, title, org, url, year=None, grade="1年", tb="", kind="指導案", q="", f="", src="本文", author="", **kw):
    """f は "giron2 jiga1" のように書く。"""
    fd = {x[:-1]: int(x[-1]) for x in f.split()}
    assert all(k in {c for c, _l, _g in VOCAB} for k in fd), (id, fd)
    ALL_DOCS.append(dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind,
                         q=q, f=fd, src=src, author=author, **kw))


# ---------------- 文部科学省・教育委員会・教育センター
D("mext-wg", "board", "文科省 道徳WG 2026", "「考え、議論する道徳」の実装に向けた学びの在り方について⑵（道徳ワーキンググループ 資料1）", "文部科学省 中央教育審議会",
  "https://www.mext.go.jp/content/20260227-mxt_kyoiku01-000047714_3.pdf", 2026, kind="解説・コラム",
  q="なぜ健二は一人で職員室に行ったのか。友人関係と正直さの板ばさみを、問題解決的な学習で考える例",
  f="giron2 mondai2 jiga2 jibun2 shokuin2 seijitsu1 anketo2 hanashiai2 yuujou2 yowasa1 hokori1 tamen1")
D("mext-watashi", "board", "文科省 私たちの道徳 2014", "「私たちの道徳」活用のための指導資料（中学校）：年間指導計画の例", "文部科学省",
  "https://dl.ndl.go.jp/pid/11338795/1/6", 2014, "中学校", "文部省資料", kind="指導資料集", src="抜粋",
  q="「私たちの道徳」のページを導入に使い、「裏庭での出来事」で責任ある行動を考える計画の例",
  f="sekinin2 jiritsu2")
D("saitama-h29", "board", "埼玉県 総合教育C 2017", "研究報告書（平成29年度）小・中学校道徳：「裏庭での出来事」の指導案と授業づくりシート", "埼玉県立総合教育センター",
  "https://dl.ndl.go.jp/pid/15110577/1/3", 2017, "中学校", "文部省資料", src="抜粋",
  q="健二が、正直に本当のことを言いに行こうと決心したのはなぜだろう",
  f="giron1 sannin2 shokuin2 seijitsu2 keiken2 yusaburi2 hanashiai2 bansho1 hyouka1 sekinin2 jiritsu2 hare2")
D("saitama", "board", "埼玉 西部教育事務所", "第1学年 道徳科学習指導案「誠実な生き方」", "埼玉県 西部教育事務所",
  "https://www.pref.saitama.lg.jp/documents/173691/uraniwadenodekigoto.pdf", None, tb="日本文教出版",
  q="この話を読んで、誠実だと感じられるのは誰か。あなたが健二なら、先生の所に言いに行けるか",
  f="giron2 jiga2 shinjou1 sannin2 jibun2 kagami2 shokuin1 seijitsu2 yosa2 yusaburi2 suuchoku2 sheet2 bansho2 furikaeri2 setsuwa1 anketo2 hyouka1 yowasa1 yuujou2 jiritsu1 sekinin1 koukai1 hare2")
D("iwate2016", "board", "岩手県 総合教育C 2016", "中学校における「考え、議論する」道徳科授業の在り方に関する研究：「裏庭のできごと」の指導案とワークシート", "岩手県立総合教育センター",
  "https://www1.iwate-ed.jp/04kenkyu/01kyouka/111dou/h28_1104_2.pdf", 2016, tb="学研",
  q="先生に言いに行こうとするが行けない健二を、どう思うか（良くない／仕方ない）",
  f="giron2 mondai2 jiga2 shinjou1 jibun2 nayamu2 keiken1 suuchoku1 hanashiai2 sheet2 furikaeri2 setsuwa1 bansho1 anketo1 yuujou2 jiritsu1 sekinin1 tamen2")
D("iwate2004", "board", "岩手県 総合教育C 2004", "岩手県教育研究発表会 発表資料（平成16年度）：指導実践「裏庭でのできごと」大迫町立大迫中学校", "岩手県立総合教育センター（大迫町立大迫中学校）",
  "https://www1.iwate-ed.jp/04kenkyu/01kyouka/111dou/h16_10c06.pdf", 2005, tb="文部省資料", kind="実践報告", author="堀村克利",
  q="どうして健二は必死に悩んだのか。悩めば、責任をとったことになるのか",
  f="shinjou1 sannin2 nayamu2 keiken2 yusaburi2 hanashiai2 eizou2 sheet2 furikaeri1 anketo2 sekinin2 yuujou1 jiritsu1")
D("tokyo-h27", "board", "東京都 研修C 2015", "研究紀要（平成27年度）お薦め10選 中学校「裏庭でのできごと」", "東京都教職員研修センター",
  "https://www.kyoiku-kensyu.metro.tokyo.lg.jp/09seika/reports/files/bulletin/h27/materials/h27_doutoku_12.pdf", 2015, "中学校", "文部省資料", kind="指導資料集",
  q="自分の過失を謝ることで得られるよさには、どのようなことがあるのか",
  f="giron2 yosa2 nayamu2 fusen2 hanashiai2 furikaeri1 sekinin1 jiga1 naritachi1")
# ---------------- 公立学校
D("hiroo", "school", "渋谷区 広尾中", "道徳授業地区公開講座 学習指導案（略案）「自分で判断し行動するために」（令和8年7月）", "渋谷区立広尾中学校",
  "https://shibuya.schoolweb.ne.jp/1320118/download/blog/attached/3374", 2026, author="伊藤郷・田中広輝",
  q="健二は、どのような思いで「やっぱり先生のところに行ってくるよ」と言ったのか",
  f="shinjou2 jiga1 shokuin2 nayamu1 yusaburi1 sheet2 furikaeri2 jiritsu2 sekinin2")
D("niiza", "school", "新座市 新座中", "道徳科の授業研究「裏庭でのできごと」と協議の記録（令和6年2月）", "新座市立新座中学校",
  "https://j-niiza-c-niiza.edumap.jp/files/download/1967", 2024, tb="日本文教出版", author="秋山和也",
  q="健二を職員室へ向かわせたものは何か。大輔に「なんで先生に言ったんだよ」と言われたら、どう答えるか",
  f="jiga1 jibun1 nayamu2 shokuin2 gojitsu2 yakuwari2 hanashiai2 ict2 sheet1 furikaeri2 hyouka2 yowasa2 hokori2 sekinin2 yuujou1")
D("kisa", "school", "三次市 吉舎中", "道徳科学習指導案「誠実な生き方」（令和元年10月）", "三次市立吉舎中学校",
  "https://www.school.miyoshi.hiroshima.jp/user/filer_public/1c/94/1c949ff2-d5a8-4162-916a-7f039e2623f6/h31_1nenndoutoku.pdf", 2019, tb="日本文教出版", author="宮部英巳・安平亮介",
  q="鏡に映った自分を見たとき、健二はどんなことを考えていたか",
  f="shinjou2 jiga1 keiken2 nayamu2 tomeru2 kagami2 hanashiai2 sheet1 bansho1 furikaeri2 setsuwa2 hyouka1 yowasa2 yuujou2 jiritsu1 sekinin2 koukai2 hokori1")
# ---------------- 教科書会社・教育出版社など
D("chikano2025", "company", "光村図書 近野（立命館慶祥中）", "道徳科授業レポート（中学校）中学1年「裏庭での出来事」", "光村図書",
  "https://www.mitsumura-tosho.co.jp/webmaga/jugyou/c-dotoku-jissen-report/c-dotoku07", 2026, tb="光村図書", kind="実践報告", author="近野秀樹",
  q="寝る前にいろいろと考える健を、ペアで再現しよう。健は何を考えていたか",
  f="jiga2 giron2 nayamu2 gojitsu2 yusaburi2 yakuwari2 fusen2 hanashiai2 ict1 bansho2 furikaeri1 yowasa2 sekinin1 koukai2")
D("loilo", "company", "ロイロノート 上野（大相模中）", "中1 道徳「誠実に生きるってどういうこと？」裏庭での出来事 授業案", "ロイロノート・スクール（越谷市立大相模中学校）",
  "https://help.loilonote.app/--69b8b5095b975940997d2735", 2026, tb="学研", author="上野歩美",
  q="何が健二を職員室に向かわせたのか。自分が健二だったらどうするか（授業の前半と後半で2回考える）",
  f="jiga2 jibun2 shokuin2 seijitsu2 sannin1 suuchoku2 ict2 hanashiai2 furikaeri1")
D("togami-r", "company", "日本文教出版 戸上理子", "「中学道徳 お悩み解決ラボ」役割演技で考えが深まる！ 授業解説「裏庭での出来事」", "日本文教出版",
  "https://www.nichibun-g.co.jp/textbooks/c-doutoku/ok-labo/", None, tb="日本文教出版", kind="実践報告", author="戸上理子", src="抜粋",
  q="役割演技を通して、「誠実な生き方」の意義を考える（授業と解説の動画）",
  f="yakuwari2 seijitsu2 yusaburi1")
D("kyoiku2021", "company", "教育出版 2021", "「中学道徳 とびだそう未来へ」1年 年間指導計画・評価の視点（案）「裏庭でのできごと」", "教育出版",
  "https://www.kyoiku-shuppan.co.jp/r3chuu/dotoku/files/r3chudo1_nenkeihyouka.pdf", 2021, tb="教育出版", kind="指導資料集",
  q="自分の間違いを謝ることで、どんなことが得られるか",
  f="shinjou1 keiken2 nayamu2 shokuin2 yosa2 sannin1 hyouka2 jiritsu2 sekinin2 tamen1 jiga1")
D("matsukawa2016", "company", "明治図書 松川 2016", "有名資料でもできる！ 道徳的判断力の授業〔中学校〕裏庭でのできごと", "道徳教育 2016年1月号（明治図書）",
  "https://www.meijitosho.co.jp/edudb/detail.asp?code=07691_044", 2016, "中学校", "文部省資料", kind="雑誌記事", author="松川義信", src="抜粋",
  q="教材のもとになった1991年の文部省の資料と、映像の活用",
  f="naritachi2 eizou2")
D("motoyashiki2015", "company", "明治図書 本屋敷 2015", "役割演技を取り入れた定番資料の授業〔中学校〕「裏庭でのできごと」を役割演技で", "道徳教育 2015年2月号（明治図書）",
  "https://www.meijitosho.co.jp/edudb/detail.asp?code=07680_066", 2015, kind="雑誌記事", author="本屋敷耕三", src="抜粋",
  q="役割演技で話を疑似体験し、身近な問題として考える",
  f="yakuwari2 jiga2 jiritsu1")
D("kan2013", "company", "明治図書 菅 2013", "定番資料の指導案：グループディスカッションをメインにした「裏庭でのできごと」の指導案", "道徳教育 2013年12月号（明治図書）",
  "https://www.meijitosho.co.jp/edudb/detail.asp?code=07666_032", 2013, "中学校", kind="雑誌記事", author="菅明男", src="抜粋",
  q="健二・大輔・雄一のうち、誰の行動や発言に着目するか",
  f="toikata2 sannin1 hanashiai2 giron1")
# ---------------- 大学・研究者・学会
D("hirayama2025", "univ", "平山 2025 名城大", "中学校の授業実践に基づく道徳科の授業づくりの課題と方法", "名城大学 教職センター紀要 22",
  "https://mylib.meijo-u.ac.jp/iwjs0028opc/bdyview.do?bodyid=TC05327450&elmid=Body&fname=24-2-60.pdf&loginflg=on&once=true", 2025, kind="研究論文", author="平山幸代",
  q="年間計画の中の「裏庭でのできごと」：誠実に行動することで得られるものに気づく",
  f="giron1 yosa2 sannin1 hyouka2 sekinin1 jiga1 tamen1")
D("tanaka2017", "univ", "田中歓 2017 東京学芸大", "道徳授業における問題解決的な学習の探究：問題意識一覧表と多面的・多角的アプローチの活用を通して", "東京学芸大学 教職大学院 年報（小金井市立緑中学校）",
  "https://www.u-gakugei.ac.jp/graduate/professional/upload/a_report_2017_09.pdf", 2017, "中学校", "あかつき", kind="研究論文", author="田中歓",
  q="3人の登場人物の行動で、良かった点と課題は何か",
  f="mondai2 giron1 sannin2 toikata2 fusen2 hanashiai2 sheet1 bansho1 tamen2 jiritsu1")
