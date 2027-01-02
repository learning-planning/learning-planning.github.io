"""教材「かぼちゃのつる」つながりマップのデータ（2027年1月2日に収集）。小学校の教材の2つ目。
資料の本文は入れていない（題名・発行元・URL・研究所が読み取った特徴と要点だけ）。kabocha_map.py が使う。書き方は nitsuu_data.py と同じ。

集めた方法（どの教材にも共通の方針）：ウェブ検索＋CiNii Research（「かぼちゃのつる」13件のうち道徳教育のもの6件。図書は入れない）＋J-STAGE（本文検索11件のうち道徳教育のもの）＋井谷（2023）の文献表からたどったもの。
f: 読み取った特徴（2=中心的に扱う、1=触れている）。src: 本文／抜粋／題名。bulk=True は本文検索で足した論文（集計に入れない）。

外した資料・まだ入れていない資料：
- 東京書籍「東書Eネット」の指導案（4件以上）、愛知県教育委員会「モラルBOX」の実践（長久手市立北小）：年末年始の休止中で確かめられない。再開したら足す。
- 宮城県総合教育センターの略案（sho1_kabocha_R1.pdf など）：同じ授業の指導案を入れたので、重ねて数えない。
- 調布市立多摩川小の研究紀要：内容項目の例として教材名が出るだけ。
- 昭島市立武蔵野小（2015）の指導案：個人のサイトに載っているもの。
- 「いんふぉめーしょん」No.164（2020）：発行元を確かめられない。
- EDUPEDIA・note・個人のブログ・一般の雑誌の記事、柏市などの授業紹介：資料の方針により入れない。
- 詩「かぼちゃのつるが」（国語）の実践や、野菜の病気の記事：別のもの。
"""
TYPES = {  # 小学校の教材の色（手品師と同じ。moral_maps.LEVELS の "es"）
    "board":   ("文部科学省・教育委員会・教育センター", "#FFA24D"),
    "school":  ("公立学校", "#8FDB63"),
    "fuzoku":  ("大学の附属学校", "#3FD0C4"),
    "company": ("教科書会社・教育出版社など", "#5AA2FF"),
    "univ":    ("大学・研究者・学会", "#B98AFF"),
    "group":   ("研究会・研究所", "#FF7A7A"),
}
VOCAB = [  # code, label, category（観点。kabocha_map.GROUPS と同じ）
    ("shinjou", "かぼちゃの気持ちを追う", "view"), ("giron", "考え、議論する道徳", "view"), ("mondai", "問題解決的な学習", "view"),
    ("jiga", "自我関与（自分との関わりで考える）", "view"),
    ("nobasu", "つるをのばしているときの気持ち", "method"), ("chuui", "注意されたときの気持ち", "method"), ("naze", "なぜ注意を聞かなかったのか", "method"),
    ("namida", "涙をこぼす場面", "method"), ("mawari", "注意した生きものの側から", "method"), ("warui", "つるをのばすのは悪いことか", "method"),
    ("dokode", "どこでやめるか・どうすればよかったか", "method"), ("kotoba", "かぼちゃに言ってあげたいこと", "method"),
    ("boku", "自分がかぼちゃだったら", "method"), ("dou", "かぼちゃのことをどう思うか", "method"), ("yusaburi", "問い返し・ゆさぶり", "method"),
    ("yakuwari", "役割演技・動作化", "act"), ("kamishibai", "紙芝居・ペープサート・場面絵", "act"), ("fukidashi", "吹き出しに書く", "act"),
    ("asagao", "朝顔や本物のかぼちゃとつなぐ", "act"), ("hanashiai", "ペア・グループの話合い", "act"), ("ict", "タブレット・ICT", "act"),
    ("sheet", "ワークシート・道徳ノート", "act"), ("bansho", "構造的な板書", "act"), ("furikaeri", "自分の生活をふり返る", "act"),
    ("setsuwa", "教師の説話", "act"), ("anketo", "事前アンケート", "act"), ("hyouka", "評価の観点", "act"), ("kanren", "ほかの教科・行事とつなぐ", "act"),
    ("meiwaku", "まわりへの迷惑", "value"), ("jibunmo", "自分も困る・つらい", "value"), ("chuukoku", "忠告を聞く", "value"),
    ("kimochi", "自分もまわりも気持ちよく", "value"), ("yarisugi", "やりすぎ・ほどよさ", "value"), ("negai", "のびたい願い・成長", "value"),
    ("koukai", "後悔", "value"), ("tamen", "多面的・多角的", "value"),
    ("hihan", "教材・結末への疑問", "study"), ("gensaku", "原作と教材の成り立ち", "study"), ("kakikae", "教科書による書きかえ", "study"),
    ("shitsumon", "教科書の問いの比較", "study"), ("bungaku", "文学・国語の教材として読む", "study"), ("jinken", "人権・子どもの権利の視点", "study"),
]
ALL_DOCS = []


def D(id, type, short, title, org, url, year=None, grade="1年", tb="", kind="指導案", q="", f="", src="本文", author="", **kw):
    """f は "giron2 jiga1" のように書く。"""
    fd = {x[:-1]: int(x[-1]) for x in f.split()}
    assert all(k in {c for c, _l, _g in VOCAB} for k in fd), (id, fd)
    ALL_DOCS.append(dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind,
                         q=q, f=fd, src=src, author=author, **kw))


# ---------------- 文部科学省・教育委員会・教育センター
D("mext", "board", "文科省 言語活動事例", "言語活動の充実に関する指導事例：道徳－1（第1学年）自己の振り返りで考えを整理して、学び合う楽しさを味わわせる事例", "文部科学省",
  "https://www.mext.go.jp/component/a_menu/education/micro_detail/__icsFiles/afieldfile/2011/01/12/1300872_1.pdf", 2011, "1年", "文部省資料", kind="指導資料集",
  q="つるを切られて涙をこぼすかぼちゃの気持ちを3つに整理し、みんなはどの考えかを話し合う（主題「どこでやめるか」）",
  f="shinjou2 chuui2 namida2 dokode2 yusaburi1 furikaeri2 setsuwa1 yarisugi2 meiwaku1 jibunmo1 chuukoku1 negai1 koukai1 kimochi1")
D("saitama-w", "board", "埼玉 西部教育事務所", "第1学年 道徳科学習指導案「わがままな行い」", "埼玉県 西部教育事務所",
  "https://www.pref.saitama.lg.jp/documents/173691/kabochanoturu.pdf", None, "1年", "東京書籍",
  q="朝顔のつるがぐんぐん伸びたとき、どんな気持ちだったか。わがままをせず気持ちよく生活するには、どうしたらよいか",
  f="shinjou2 giron1 jiga2 nobasu2 chuui2 namida2 yakuwari2 kamishibai2 asagao2 sheet2 bansho1 furikaeri2 setsuwa2 hyouka2 kanren2 meiwaku1 jibunmo1 chuukoku2 kimochi1 koukai1 negai2")
D("saitama-k", "board", "埼玉県 指導方法の工夫", "道徳の時間に生かす指導方法の工夫（役割演技）", "埼玉県",
  "https://www.pref.saitama.lg.jp/documents/26969/615504.pdf", None, "1年", "文部省資料", kind="指導資料集",
  q="泣いているかぼちゃを演じた人には「どんな気持ちで演じたか」、見ていた人には「どんなことを考えたか」をたずねる",
  f="yakuwari2 namida2 mawari2 kotoba1 giron1 shinjou1")
D("gunma", "board", "群馬県教委", "道徳科学習指導案「わがままばかりしていると」（小学校1年生）", "群馬県教育委員会",
  "https://gunma-boe.gsn.ed.jp/wysiwyg/file/download/506/1905", None, "1年", "日本文教出版",
  q="車につるを切られたかぼちゃは、ぽろぽろ涙をこぼしながら、どんなことを思ったか",
  f="shinjou2 giron1 mondai1 jiga2 nobasu2 chuui2 mawari2 namida2 dokode1 yakuwari2 kamishibai2 fukidashi2 hanashiai2 sheet2 bansho2 anketo2 furikaeri2 hyouka1 kanren1 meiwaku2 jibunmo1 chuukoku1 koukai1 negai1")
D("miyagi", "board", "宮城県 総合教育C", "第1学年 道徳科学習指導案「わがままな行い」", "宮城県総合教育センター",
  "https://www.edu-c.pref.miyagi.jp/midori/doutoku/sbook/img/sho1_kabocha_S2.pdf", None, "1年", "東京書籍",
  q="つるを切られたとき、かぼちゃは何を思ったか。かぼちゃは、つるをのばしてはいけないのか",
  f="shinjou2 jiga2 giron1 nobasu2 chuui2 naze2 namida2 mawari2 warui2 dokode2 boku2 yusaburi2 yakuwari2 kamishibai2 fukidashi2 asagao1 sheet2 bansho2 furikaeri2 hyouka2 kanren2 meiwaku2 jibunmo1 chuukoku1 koukai1 negai2 tamen2")
D("mie", "board", "三重県教委", "道徳科の展開例（低学年）「わがままばかりしていると」", "三重県教育委員会",
  "https://www.pref.mie.lg.jp/common/content/000919321.pdf", None, "低学年", kind="指導資料集",
  q="つるをのばすことはだめなのか。どこで、どうすればよかったのだろう",
  f="shinjou2 jiga2 nobasu2 chuui2 namida2 mawari1 warui2 dokode2 yusaburi2 kamishibai2 bansho2 furikaeri2 setsuwa1 yarisugi2 meiwaku2 jibunmo2 chuukoku1 negai2 koukai1")
D("akita", "board", "秋田 北教育事務所", "北の教育要覧（令和2年度）明確な指導観に基づく発問の工夫", "秋田県教育庁 北教育事務所",
  "https://www.pref.akita.lg.jp/uploads/public/archive_0000048804_00/R2_%E5%8C%97%E3%81%AE%E6%95%99%E8%82%B2%E8%A6%81%E8%A6%A7_14.pdf", 2020, "1年", "文部省資料", kind="指導資料集",
  q="それぞれの発問で、わがままをしているとき・注意されたとき・失敗したときの、どの気持ちを考えさせたいのか",
  f="shinjou2 nobasu2 chuui2 namida2 jiga2 koukai1", src="抜粋")
D("fukuoka", "board", "福岡県教委", "道徳教育実践ハンドブック vol.2「かぼちゃのつる」の発問と意図", "福岡県教育委員会",
  "https://gimu.fku.ed.jp/wp-content/uploads/gimu/2024/01/24105324/%E9%81%93%E5%BE%B3%E6%95%99%E8%82%B2%E5%AE%9F%E8%B7%B5%E3%83%8F%E3%83%B3%E3%83%89%E3%83%96%E3%83%83%E3%82%AFvol.2.pdf", 2018, "1年", kind="指導資料集",
  q="注意されてもつるをのばしているときのかぼちゃは、どんな気持ちか",
  f="shinjou2 jiga2 chuui2 namida2 koukai1 hanashiai1")
D("hiroshima", "board", "広島（安芸高田 可愛小）", "問題解決的な学習を取り入れた道徳の時間について（平成27年度 道徳教育パワーアップフォーラム）", "広島県教育委員会（安芸高田市立可愛小学校）",
  "https://www.pref.hiroshima.lg.jp/uploaded/attachment/183132.pdf", 2015, "1年", kind="実践報告", author="児玉克恵",
  q="わがままは、どうしていけないのか。自分がかぼちゃだったら、この後どうするか",
  f="mondai2 jiga2 nobasu2 dou2 warui2 boku2 yusaburi2 furikaeri2 chuukoku2 meiwaku1 kimochi1 giron1")
D("iwate", "board", "岩手県 指導案DB 2023", "第1学年 道徳科指導案「かぼちゃのつる」（令和5年）", "岩手県立総合教育センター（学習指導案データベース）",
  "https://www1.iwate-ed.jp/05sien/db/db2/sid_data/es/doutoku/r05/esdo2023101.pdf", 2023, "1年", "学研", author="渕向大輝",
  q="かぼちゃは、どんな気持ちで涙を流しているのか。痛いから泣いているのか",
  f="shinjou2 jiga2 nobasu2 dou2 chuui2 naze1 namida2 warui2 yusaburi2 yakuwari2 asagao2 kamishibai1 bansho2 furikaeri2 setsuwa2 hyouka2 kanren2 meiwaku2 jibunmo1 chuukoku2 kimochi2 koukai1 negai1 dokode1")
# ---------------- 公立学校
D("koganei", "school", "小金井市 第一小", "1年 道徳科学習指導案「かぼちゃの つる」（令和4年1月）", "小金井市立小金井第一小学校",
  "https://dai1-es.koganei.ed.jp/wp-content/uploads/2022/09/1nen_r03.pdf", 2022, "1年", "東京書籍", author="渡部順子・宮坂真緒・鈴木優・永山愛実",
  q="注意されたかぼちゃは、どう思ったか。注意したみんなは、どう思ったか",
  f="shinjou2 nobasu2 chuui2 mawari2 namida2 yakuwari2 kamishibai2 asagao2 furikaeri2 setsuwa2 hyouka1 meiwaku1 chuukoku1 jibunmo1 koukai1 yarisugi1")
D("kawanishi", "school", "三次市 川西小", "第1学年 道徳科学習指導案「わがままばかりしていると」（令和2年）", "三次市立川西小学校",
  "https://www.school.miyoshi.hiroshima.jp/user/filer_public/ca/a0/caa0b1be-c47d-407d-9611-0a07ee96d6d8/dao-de-zhi-dao-an-1nian-kabochiyanotsuru.pdf", 2020, "1年", "日本文教出版", author="藤井由里枝",
  q="つるを切られたかぼちゃに、言ってあげたいことは何か",
  f="shinjou2 jiga2 nobasu2 chuui2 mawari2 namida2 dou1 kotoba2 kamishibai2 sheet2 bansho2 furikaeri2 hyouka2 meiwaku1 jibunmo2 chuukoku2 kimochi2 koukai1 negai2 warui1")
# ---------------- 大学の附属学校
D("hokkyodai-f", "fuzoku", "北海道教育大 附属小", "道徳科学習指導案「わがままをしないで」（第1学年）", "北海道教育大学の附属小学校",
  "https://www.hokkyodai.ac.jp/files/00004800/00004843/20190731121829.pdf", 2019, "1年", "教育出版",
  q="かぼちゃは、つるをのばしてはいけないのか。みんなが笑顔になれる方法はあるか",
  f="giron1 jiga2 warui2 dokode2 boku1 mawari2 namida1 yusaburi2 yakuwari2 sheet2 furikaeri1 kanren1 meiwaku2 jibunmo1 chuukoku1 kimochi2 negai1 tamen2 hyouka1")
D("kanazawa", "fuzoku", "金沢大附属小 2019", "研究実践（2019年度）1年 道徳科「かぼちゃのつる」", "金沢大学附属小学校",
  "https://kfz.w3.kanazawa-u.ac.jp/fusho/research/jissen2019/detailsdoutoku/entry-7446.html", 2019, "1年", kind="実践報告",
  q="やりつづけたくなるこころについて考える。太陽になって、かぼちゃに言ってあげたいことは何か",
  f="shinjou2 jiga1 chuui2 namida2 mawari1 kotoba2 yakuwari2 sheet2 furikaeri2 jibunmo2 meiwaku1 kimochi2 tamen1")
# ---------------- 教科書会社・教育出版社など
D("kyoiku", "company", "教育出版 2024", "学習者用デジタル教材を活用した展開例「わがままをしないで」", "教育出版",
  "https://www.kyoiku-shuppan.co.jp/r6shou/files/9_R6TG_dotoku.pdf", 2024, "1年", "教育出版", kind="指導資料集",
  q="注意を聞かずに、かぼちゃがつるをのばし続けたのはなぜか。どうすればよかったか、かぼちゃに教えてあげよう",
  f="jiga1 naze2 dokode2 kotoba2 ict2 sheet2 hanashiai2 bansho1 furikaeri2 meiwaku1 chuukoku1 jibunmo1")
D("asami2022", "company", "文溪堂 浅見 2022", "よさを生かし共に学ぶ道徳教材活用術（第4回）かぼちゃのつる 小学校低学年", "道徳と特別活動（文溪堂）",
  "https://cir.nii.ac.jp/crid/1520856583427168768", 2022, "低学年", kind="雑誌記事", author="浅見哲也", src="題名")
D("kaya2017", "company", "文溪堂 萱 2017", "「かぼちゃのつる」を活用した日々の暮らしと価値をつなぐ授業：役割演技の効果的な導入", "道徳と特別活動（文溪堂）",
  "https://cir.nii.ac.jp/crid/1520010380978876416", 2017, "1年", kind="雑誌記事", author="萱信子", f="yakuwari2 furikaeri1", src="題名")
# ---------------- 大学・研究者・学会
D("niizuma2026", "univ", "新妻・戸田 2026 埼玉大", "道徳の教材研究における価値討議の必要性に関する一考察：道徳教材「かぼちゃのつる」・国語科教材「ごんぎつね」に共通する価値観の理解的解明を手がかりに", "埼玉大学紀要 教育学部 75(2)",
  "https://sucra.repo.nii.ac.jp/records/2001481", 2026, "", kind="研究論文", author="新妻千紘・戸田功",
  q="なぜこの教材は長く支持されてきたのか。否定する側と肯定する側、それぞれの価値観を明らかにする",
  f="hihan2 bungaku2 jinken2 negai2 tamen1 giron1 gensaku1")
D("niizuma2026b", "univ", "新妻 2026 国語教育学会", "道徳科教材と国語科教材の比較に基づく「世間」概念に関する一考察：「かぼちゃのつる」「ごんぎつね」を対象として", "全国大学国語教育学会 国語科教育研究 大会研究発表要旨集 150",
  "https://www.jstage.jst.go.jp/article/jtsjs/150/0/150_349/_article/-char/ja/", 2026, "", kind="研究論文", author="新妻千紘", f="bungaku2", src="題名")
D("itani2023", "univ", "井谷 2023 武庫川女子大", "童話「かぼちゃのつる」原作と道徳教科書各版の比較検証", "武庫川女子大学 学校教育センター紀要 8",
  "https://mukogawa.repo.nii.ac.jp/records/2496", 2023, "", kind="研究論文", author="井谷信彦",
  q="原作と8社の教科書など11の版を比べ、主語・太陽の描写・言葉の違いが、読み方にどう影響するかを考える",
  f="kakikae2 gensaku2 hihan2 bungaku1 negai1 shitsumon1 mawari1")
D("shimamura2021", "univ", "島村 2021 東京大", "「道徳教材」にされた或る戦後児童文学", "Language, Information, Text 28（東京大学）",
  "https://repository.dl.itc.u-tokyo.ac.jp/records/2002992", 2021, "", kind="研究論文", author="島村輝", src="抜粋",
  q="雑誌に載った1954年の社会の状況から、この童話のもとの意味を読み直す",
  f="gensaku2 bungaku2 hihan1")
D("scj2020", "univ", "日本学術会議 2020", "報告 道徳科において「考え、議論する」教育を推進するために", "日本学術会議 哲学委員会 哲学・倫理・宗教教育分科会",
  "https://www.scj.go.jp/ja/info/kohyo/pdf/kohyo-24-h200609.pdf", 2020, "", kind="解説・コラム",
  q="場合によっては、かぼちゃの発言や態度にも正しさがあるかもしれない。さまざまな見方をうながす使い方を提案",
  f="hihan2 giron2 jinken1 negai2 tamen2")
D("uehara2019", "univ", "上原 2019 宇都宮大", "「道徳科」授業において〈問題解決〉とは何か", "宇都宮大学教育学部研究紀要 69",
  "https://uuair.repo.nii.ac.jp/records/11933", 2019, "", kind="研究論文", author="上原秀一",
  q="涙をこぼすのは「つる」か「実」か。1966年の文部省資料と8社の教科書の文と絵を比べ、問題解決とは何かを考える",
  f="mondai2 gensaku2 kakikae2 bungaku1")
D("yamada2019", "univ", "山田・根岸 2019 北海道教育大", "道徳科授業における読み物教材の活用方法に関する一考察：教材の「読み聞かせ」活動を通して", "北海道教育大学紀要 教育科学編 70(1)",
  "https://hokkyodai.repo.nii.ac.jp/record/6805/files/70-1-kyoiku-07.pdf", 2019, "", kind="研究論文", author="山田真由美・根岸良久",
  q="節度だけでなく、思いやりや個性など、物語がもついくつもの価値に目を向ける",
  f="bungaku2 hihan2 negai1 tamen1")
D("sugai2019", "univ", "須貝 2019 法政大", "小学校1年生、〈困った質問〉に向き合い続けて：文学教育を拓く、今日の「国語科」の課題", "法政大学教職課程年報 18",
  "https://www.hosei.ac.jp/application/files/4115/9219/1084/2019_09.pdf", 2019, "", kind="研究論文", author="須貝千里",
  q="「かぼちゃさんがかわいそう」という声を、授業はどう受けとめるか。原作と教科書の語り方を比べる",
  f="bungaku2 hihan2 gensaku1 kakikae2 negai2")
D("hiura2018", "univ", "樋浦 2018 子どもと読書", "「かぼちゃのつる」の謎", "子どもと読書 429（親子読書地域文庫全国連絡会）",
  "https://cir.nii.ac.jp/crid/1523388080544697856", 2018, "", kind="解説・コラム", author="樋浦敬子", src="抜粋",
  q="原作が書かれた時代や挿絵に目を向け、この童話の意味と、教科書に載ったときの結末への疑問を紹介する",
  f="gensaku2 hihan2")
# ---------------- 研究会・研究所
D("jinken", "group", "人権の道徳研究会", "小学校 道徳教科書の教材「かぼちゃのつる」の検討（日本文教出版 ほか）", "人権を大切にする道徳教育研究会",
  "https://www.doutoku.info/plan/view/467", 2018, "1年", "日本文教出版", kind="解説・コラム",
  q="だれかがわがままを言うと、まわりの人はどう感じるか。車に切られる以外の解決を考える",
  f="hihan2 jinken2 gensaku2 shitsumon2 kakikae1 mawari2 dokode2")


def M(id, short, title, org, path, year, author, f="", kind="研究論文"):
    """J-STAGE の本文検索で見つかった、本文で「かぼちゃのつる」に触れている道徳教育の論文。"""
    D(id, "univ", short, title, org, "https://www.jstage.jst.go.jp/article/" + path + "/_article/-char/ja/", year, grade="", kind=kind, author=author,
      f=f, src="題名", bulk=True, hit="text", via="J-STAGE")


DK = "道徳と教育（日本道徳教育学会）"
M("hayashi2025", "林 2025 教科内容学会誌", "道徳科における教科内容についての再検討", "日本教科内容学会誌", "jsssce/11/1/11_3", 2025, "林泰成")
M("mori2023", "森 2023 社会学評論", "一斉授業における熟議の構成技法：「考え、議論する道徳」授業の定式化実践を事例に", "社会学評論", "jsr/74/2/74_280", 2023, "森一平", "giron2")
M("okura2020", "大藏 2020 道徳と教育", "小学校道徳科における指導と評価の一体化：授業の質的転換を図り、学びのプロセスが見える評価", DK, "doutokutokyouiku/338/0/338_89", 2020, "大藏純子", "hyouka2")
M("ushida2019", "牛田 2019 教育學雑誌", "書評：小笠原喜康・朝倉徹編著『哲学する道徳：現実社会を捉え直す授業づくりの新提案』", "教育學雑誌（日本大学教育学会）", "nihondaigakukyouikugakkai/55/0/55_71", 2019, "牛田伸一", kind="書評")
M("akahori2018", "赤堀 2018 道徳と教育", "道徳授業における教材活用に関わる一考察", DK, "doutokutokyouiku/336/0/336_107", 2018, "赤堀博行")
M("araki2018", "荒木 2018 道徳と教育", "これからの道徳教材の方向性：資質・能力を育成するための道徳教材開発", DK, "doutokutokyouiku/336/0/336_119", 2018, "荒木寿友")
