"""「カーテンの向こう」（中3・思いやり、感謝／よりよく生きる喜び）。表では「カーテンのむこう」。2027年1月2日に収集。
外した資料：スクールWebアシスト（schoolweb.ne.jp）の愛知県の指導案2件（年末年始で停止中。再開したら足す）、岩手県の指導案データベース（なくなっていた）、note・個人のブログ。
雑誌『道徳教育』の記事は、明治図書の教育記事データベースでだれでも本文の抜粋が読めるもの。"""
from ._base import D, GUNMA_C, mj, ndl, papers

S = dict(
    slug="curtain", level="jhs", grades=(3,), ja="カーテンの向こう", en="Beyond the Curtain", ro="Kāten no Mukō", papers=False,
    school="中学校", school_en="junior high school", names="（「カーテンの向こう」「カーテンのむこう」の2通り）", author=("Organization", "立石喜男ほかの再話", "retold by Yoshio Tateishi and others"),
    item_ja="思いやり、感謝", item_en="consideration and gratitude", item_eg="minikui",
    plot="「私」・ヤコブ・ニコル、病室の窓とカーテン、レンガの壁", plot_en="the narrator, Jacob, Nicol, the sickroom window, the curtain and the brick wall",
    intro_en="is a well-known reading in junior high moral education. In a dim sickroom, only Jacob, by the single window, can look past the thick curtain, and he tells the others of the world outside. He refuses to change beds even for a dying man. The narrator, who comes to wish him dead, at last gets the bed by the window, and behind the curtain finds a brick wall.",
    card="窓辺のヤコブだけが語る外の景色を、ほかの患者たちが聞いて暮らす病室で、「私」がカーテンの向こうを見る話",
    card_en="In a sickroom where only Jacob can see outside and tell of it, the narrator finally looks beyond the curtain",
    ph="例：ヤコブ、レンガの壁、うそ、役割演技", ph_en="e.g. Jacob, brick wall, lie, role-play",
    found="CiNii Research で教材名に当たる論文は0件でした。J-STAGE の本文検索から道徳教育の論文とわかるもの{js}件と、雑誌『道徳教育』の記事のうち、明治図書のデータベースで本文の抜粋をだれでも読めるものを入れました。",
    found_en="CiNii Research has no paper with this title. We included {js} paper from J-STAGE’s full-text search, and articles from the magazine Dōtoku Kyōiku whose excerpts anyone can read in the publisher’s database.",
    ndl="そこで見つけた2件（どちらも群馬県総合教育センター）を足しました。", ndl_en="Two documents found there (both from Gunma Prefecture) were added.")
WORDS = {
    "shinjou": ("view", "「私」の心情を追う", "Following the narrator’s feelings", "気持ち"),
    "hanasu": ("method", "ヤコブが外の様子を話す場面", "Jacob tells of the world outside", "外の様子"),
    "nicol": ("method", "ニコルの願いをことわる場面", "When Jacob refuses Nicol’s wish", "ニコル、場所をかわる"),
    "shinegau": ("method", "「私」がヤコブの死を願う場面", "When the narrator wishes Jacob dead", "死を願う"),
    "kabe": ("method", "レンガの壁を見た場面", "Seeing the brick wall", "レンガの壁"),
    "naze": ("method", "ヤコブは、なぜ本当のことを言わなかったか", "Why did Jacob not tell the truth?", "嘘、作り話"),
    "sonogo": ("method", "「私」は、このあと何と話すか", "What will the narrator say next?", "その後、みんなに話す"),
    "onaji": ("method", "ヤコブと同じようにするか、本当のことを話すか", "Do as Jacob did, or tell the truth?", "判断"),
    "tachiba": ("method", "3人の立場で考える", "Thinking from three positions", "立場"),
    "taiken": ("act", "病室の暮らしを体で想像する", "Imagining life in the sickroom with one’s body", "天井を見つめる"),
    "omoiyari": ("value", "見えない思いやり", "Kindness that is not seen", "思いやり"),
    "kibou": ("value", "生きる希望", "Hope to live", "希望"),
    "minikui": ("value", "ねたみ・みにくさ・弱さ", "Envy & weakness", "弱さ、醜さ"),
    "kedaka": ("value", "気高さ・誇り", "Nobility & pride", "気高さ、良心"),
    "hatsumon": ("study", "発問・板書の研究", "Studies of questions & board writing", "発問、板書"),
}
DOCS = [
    D("gunma-group", "board", "群馬県 総合教育C 土屋ほか", "道徳的実践力を高める道徳の時間の工夫：諸行事や日常生活と道徳の授業を関連付けた授業構想の工夫を通して", GUNMA_C, ndl(11535283, 1), 2010, "中学校", "", "実践報告",
      "主人公は、なぜそのような行動を取るのか。何がそうさせるのか", "tunagi2 shinjou1 naze2 yakuwari1 fukidashi1 hanashiai1 anketo1 sheet1 furikaeri1", "抜粋", "土屋靖・小倉正人・小林豊",
      en=("Gunma Education Center: Tsuchiya et al.", "Linking moral lessons with school events and daily life", "Why does the character act as he does? What makes him do so?")),
    D("shimizu2014", "board", "群馬県 総合教育C 清水", "いじめ防止の心を育てる道徳の授業：グループ間での意見交換と振り返り活動の工夫を通して", GUNMA_C, ndl(11379408, 1), 2014, "中学校", "", "実践報告",
      "「ヤコブと同じようにする」か、「本当のことを話す」か", "giron1 onaji2 sonogo1 hanashiai2 yakuwari1 fukidashi1 sheet1 furikaeri2 omoiyari2 tunagi1", "抜粋", "清水誠",
      en=("Gunma Education Center: Shimizu", "Moral lessons that nurture hearts against bullying: exchange between groups and reflection", "Do as Jacob did, or tell the truth?")),
    D("akohigashi", "school", "赤穂市 赤穂東中", "第1学年 道徳学習指導案「思いやりの心」カーテンの向こう（人権教育）", "赤穂市立赤穂東中学校|Ako Higashi Junior High School, Ako (Hyogo)", "http://www.ako-hyg.ed.jp/~akohigashi-j/new/d_t.pdf", None, "中1", "教育出版", "指導案",
      "冷たいレンガの壁を見た「私」は、どんな気持ちだったか", "shinjou2 kabe2 shinegau2 taiken2 kamishibai1 sheet1 omoiyari2 kibou1 minikui2 tunagi1", "本文", "河原陽祐",
      en=("Ako Higashi JHS", "Grade 7 lesson plan: a caring heart (human rights education)", "How did the narrator feel when he saw the cold brick wall?")),
    D("mikawa2015", "group", "三河教育研究会 2015", "第2学年 道徳学習指導案「弱さや醜さを克服し、生きる喜びを」カーテンの向こう（平成27年12月）", "三河教育研究会|Mikawa Education Research Association (Aichi)", "https://www.sankyouken.jp/articles/download/208", 2015, "中2", "教育委員会の資料", "指導案",
      "壁だったと知った「私」は今、どんな気持ちだろう。なぜヤコブは嘘をついたのか", "shinjou2 kabe2 naze2 sonogo2 kamishibai1 minikui2 kedaka2 hanashiai1 keiken1 hatsuwa1",
      en=("Mikawa Education Research Association 2015", "Grade 8 lesson plan: overcoming weakness, the joy of living (December 2015)", "How does the narrator feel now? Why did Jacob lie?")),
    mj("07533_112", "吉野榮子", "Yoshino", "2003-03", "授業を決める切り返しの発問：カーテンの向こう", "The follow-up question that makes the lesson", "切り返しの発問で、考えをもう一歩深める", "A follow-up question takes thinking one step deeper", "yusaburi2 hatsumon2 hanasu1", "中学校"),
    mj("07570_038", "甫康徳", "Hajime", "2006-02", "資料分析 中学校：カーテンの向こう", "Analysis of the story (junior high)", "登場人物の思いを、場面ごとに読み解く", "Reading the characters scene by scene", "bunseki2 hanasu1 kabe1", "中学校"),
    mj("07631_008", "服部志信", "Hattori", "2011-01", "心にガツンと響く資料提示：板書「カーテンの向こう」", "Presenting a story that hits home: board writing", "自分中心に見えた行動が、実は相手を思うものだった", "What looked selfish was done for others", "bansho2 kamishibai1 omoiyari2 hatsumon1"),
    mj("07660_046", "内田十詩哉", "Uchida", "2013-06", "「カーテンの向こう」を最大限に活かすヒント：Ａパターン・Ｂパターン", "Hints for making the most of this story: patterns A and B", "「ヤコブが死ねばいい」と考えた「私」に共感させ、最後の場面でゆさぶる", "Feeling with the narrator’s dark wish, then being shaken by the ending", "shinegau2 kabe2 shinjou1 yusaburi1 hatsumon1", "中学校"),
    mj("07690_078", "田丸陛子", "Tamaru", "2015-12", "板書でわかる！今月の授業例：三人の立場で考え、価値に迫る カーテンの向こう", "Board writing: thinking from three positions", "三人の立場で考え、思いやりに迫る", "Approaching kindness from three positions", "tachiba2 bansho2 omoiyari2", "中学校", "教育出版"),
    mj("07696_046", "星美由紀", "Hoshi", "2016-06", "超有名教材ワークシート集：カーテンの向こう「判断で終わらない！」", "Worksheets for famous stories: not ending with a judgment", "自分の成長と変容に気づくワークシート", "A worksheet that shows students their own growth", "sheet2 onaji1 furikaeri2 gensaku1", "中学校", "教育出版"),
    mj("07718_066", "石川和義", "K. Ishikawa", "2018-04", "板書例で1時間の流れが見える授業開き：カーテンの向こう", "A first lesson of the year, seen through board writing", "生徒が意欲的に取り組み、しっかり考える展開", "A lesson where students take part and think hard", "bansho2 hanasu1 hatsumon1", "中3", "教育委員会の資料"),
    mj("07759_057", "辰巳裕介", "Tatsumi", "2021-09", "教材別アイテム20：椅子二脚 カーテンの向こう", "Twenty classroom items: two chairs", "椅子を並べ、真隣に座って本気で演じる", "Two chairs side by side, and acting in earnest", "yakuwari2 taiken2 nicol2 shinegau1", "中学校"),
    mj("07760_078", "北川沙織", "Kitagawa", "2021-10", "イチからわかる役割演技：教材「カーテンの向こう」", "Role-play from the start, for junior high, too", "中学生にも役割演技を", "Role-play for junior high students, too", "yakuwari2 sonogo1", "中学校"),
    mj("07792_056", "松原好広", "Matsubara", "2024-06", "超有名教材の教材研究ノート：［思いやり，感謝］カーテンの向こう", "Notes on studying famous stories", "ヤコブの話は、仲間に何をもたらしたか", "What did Jacob’s stories bring to the others?", "bunseki2 hanasu2 kibou2", "中3", "教育出版"),
] + papers("hagino2017 hyouka2")
