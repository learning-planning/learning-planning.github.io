"""教材「二通の手紙」つながりマップのデータ（2027年1月2日に収集）。中学校の教材の1つ目。
資料の本文は入れていない（題名・発行元・URL・研究所が読み取った特徴と要点だけ）。nitsuu_map.py が使う。書き方は tejina_data.py と同じ。

集めた方法（どの教材にも共通の方針）：ウェブ検索＋CiNii Research（「二通の手紙」49件のうち道徳教育のもの。図書は入れない）＋J-STAGE（本文検索83件のうち道徳教育のもの6件）。
f: 読み取った特徴（2=中心的に扱う、1=触れている）。src: 本文／抜粋／題名。bulk=True は本文検索で足した論文（集計に入れない）。

外した資料・まだ入れていない資料：
- 東京書籍「東書Eネット」の指導案（2024年4月、飛田仁・齋藤孝）：年末年始の休止中で開けない（1/5 10:00 再開予定）。再開したら確かめて足す。
- 愛知県教育委員会「モラルBOX」の指導案：同じく年末年始の休止中（503）。再開したら確かめて足す。
- 岩手県立総合教育センターの指導案データベース（3件）、埼玉県東部（春日部市立緑中 2016）：ページがなくなっている（404）。
- 2027/1/2 に外したもの：札幌市立清田中の指導案（ページがなくなった）、戸上 2023「道徳科教育」（ウェブに書誌しかない）。
- 滋賀県総合教育センター「評価とフィードバックの充実を図る取組」：画像だけの PDF で、中身を確かめられない。
- 石狩教育研修センターの指導案目録（江別市の4件）：目録だけで、指導案が公開されていない。
- 新潟市立総合教育センターの指導案（Google ドライブ）：中身を確かめられていない。
- 川口市立八幡木中の発問シート：同じ授業の指導案を入れたので、重ねて数えない。
- EDUPEDIA・note・個人のブログ、学校だより（渋谷区立代々木中など）、動画だけの実践（文部科学省「道徳教育アーカイブ」の授業映像）：資料の方針により入れない。
"""
TYPES = {  # 中学校の教材の色（小学校＝「手品師」の色とは、ひとつも重ねない。2027/1/2 ご依頼。moral_maps.LEVELS）
    "board":   ("文部科学省・教育委員会・教育センター", "#F4F04A"),
    "school":  ("公立学校", "#FF3DC8"),
    "fuzoku":  ("大学の附属学校", "#FF2E63"),
    "company": ("教科書会社・教育出版社など", "#00C8FF"),
    "univ":    ("大学・研究者・学会", "#6A63FF"),
}
VOCAB = [  # code, label, category（観点。nitsuu_map.GROUPS と同じ）
    ("shinjou", "元さんの心情を追う", "view"), ("giron", "考え、議論する道徳", "view"), ("mondai", "問題解決的な学習", "view"),
    ("jiga", "自我関与（自分との関わりで考える）", "view"), ("toi", "生徒が問いをつくる", "view"), ("fukusuu", "2時間扱い・複数時間", "view"),
    ("nyuen", "なぜ入園させたのか", "method"), ("zehi", "元さんの判断に賛成か反対か", "method"), ("jibun", "自分だったら入園させるか", "method"),
    ("naraberu", "二通の手紙を見比べる", "method"), ("hajimete", "「初めて考えさせられたこと」", "method"), ("hare", "「晴れ晴れとした顔」の意味", "method"),
    ("yameru", "なぜ自ら職を辞したのか", "method"), ("shobun", "懲戒処分に納得できるか", "method"), ("nannotame", "きまりは何のためにあるのか", "method"),
    ("tsukutta", "きまりをつくった人の思い", "method"), ("tachiba", "同僚・上司など別の立場から", "method"), ("hoka", "ほかにできたことをさがす", "method"),
    ("reigai", "例外を認めてよいか", "method"), ("bunkatsu", "途中まで読む（分割提示）", "method"), ("yusaburi", "問い返し・ゆさぶり", "method"),
    ("yakuwari", "役割演技・場面再現", "act"), ("suuchoku", "数直線・色カード・心情円盤", "act"), ("name", "ネームプレート", "act"),
    ("hanashiai", "ペア・グループの話合い", "act"), ("ict", "タブレット・ICT", "act"), ("sheet", "ワークシート・道徳ノート", "act"),
    ("bansho", "構造的な板書", "act"), ("furikaeri", "自分の生活をふり返る", "act"), ("setsuwa", "教師の説話", "act"),
    ("anketo", "事前アンケート", "act"), ("hyouka", "評価の観点", "act"),
    ("anzen", "姉弟の安全・命を守る", "value"), ("omoiyari", "思いやりときまりのあいだ", "value"), ("sekinin", "責任・義務", "value"),
    ("meiwaku", "秩序・まわりへの迷惑", "value"), ("kenri", "自他の権利", "value"), ("yasashisa", "きまりの中にあるやさしさ", "value"),
    ("kaeru", "きまりをよりよく変える", "value"), ("tamen", "多面的・多角的", "value"),
    ("jirenma", "二項対立にしない", "study"), ("hihan", "教材・結末への疑問", "study"), ("sakusha", "教材の成り立ちと作者", "study"),
    ("henkou", "「解雇」から「停職」への書きかえ", "study"), ("kyokasho", "副読本・教科書での扱い", "study"), ("kyouka", "教科化の前と後", "study"),
]
ALL_DOCS = []


def D(id, type, short, title, org, url, year=None, grade="", tb="", kind="指導案", q="", f="", src="本文", author="", **kw):
    """f は "giron2 jiga1" のように書く。"""
    fd = {x[:-1]: int(x[-1]) for x in f.split()}
    assert all(k in {c for c, _l, _g in VOCAB} for k in fd), (id, fd)
    ALL_DOCS.append(dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind,
                         q=q, f=fd, src=src, author=author, **kw))


WT = "私たちの道徳"
# ---------------- 文部科学省・教育委員会・教育センター
D("mext-wg", "board", "文科省 道徳WG 2026", "「考え、議論する道徳」の実装に向けた学びの在り方について⑵（道徳ワーキンググループ 資料1）", "文部科学省 中央教育審議会",
  "https://www.mext.go.jp/content/20260227-mxt_kyoiku01-000047714_3.pdf", 2026, "3年", kind="解説・コラム",
  q="元さんの行動に賛成か反対かを3回判断し、あいだに法やきまりの役割を調べる、複数時間の授業の例",
  f="giron2 mondai2 fukusuu2 zehi2 omoiyari2 tsukutta2 anketo1 hanashiai2 furikaeri1 kenri1 yasashisa1")
D("mext-watashi", "board", "文科省 私たちの道徳 2014", "「私たちの道徳」活用のための指導資料（中学校）：「二通の手紙」の活用例", "文部科学省",
  "https://dl.ndl.go.jp/pid/11338795/1/9", 2014, "中学校", kind="指導資料集", src="抜粋",
  q="法やきまりを守る意義を考えてから「二通の手紙」を読み、話し合う",
  f="nannotame2 hanashiai2 omoiyari1")
D("gunma-h17", "board", "群馬県 総合教育C 2005", "長期研修員研究報告書（平成17年度）規範意識をはぐくむ「道徳プログラム」：「法やきまりの意義」", "群馬県総合教育センター",
  "https://dl.ndl.go.jp/pid/11549969/1/3", 2005, "2年", src="抜粋", author="高橋充",
  q="母親の手紙を受け取り、元さんが職場を去ったときの気持ちから、きまりの意義を考える",
  f="yameru2 omoiyari2 hanashiai2 sheet2 furikaeri2 nannotame1")
D("gunma-h30", "board", "群馬県 総合教育C 2018", "長期研修員研究報告書（平成30年度）「こころのマップ」を活用した道徳科の授業", "群馬県総合教育センター",
  "https://dl.ndl.go.jp/pid/15111984/1/1", 2018, "3年", tb="あかつき", kind="実践報告", src="抜粋", author="髙橋千夏・田島晃代・髙草木元浩",
  q="考えを「こころのマップ」に表し、他者と対話しながら深める",
  f="hanashiai2 tamen2")
D("sendai-2011", "board", "仙台市 教育C 2011", "教育はいま 18：言語活動の充実（中学校 道徳）「きまり」を守ることの意義", "仙台市教育センター",
  "https://dl.ndl.go.jp/pid/11505167/1/4", 2011, "3年", src="抜粋",
  q="あなたが元さんだったら、幼い姉弟を入園させたか。それはなぜか",
  f="jibun2 nyuen1 hanashiai2 nannotame2 meiwaku1 shinjou1")
D("sendai-2017", "board", "仙台市 教育C 2017", "教育はいま：教育研究紀要 23「きまりを守る」（元さんと二通の手紙）", "仙台市教育センター",
  "https://dl.ndl.go.jp/pid/11505172/1/1", 2017, "3年", tb="あかつき", kind="実践報告", src="抜粋",
  q="元さんが「この年になって初めて考えさせられたこと」とは何だったのだろう",
  f="jiga2 hajimete2 jibun2 anzen2 omoiyari2 kenri1")
D("studx", "board", "文科省 StuDX（川崎 渡田中）", "意見が対立する事例を考える際に、自分の考えを端末上で可視化し、考えを深める（StuDX Style）", "文部科学省（実践：川崎市立渡田中学校）",
  "https://www.mext.go.jp/StuDXStyle/20250620-mxt_kyoiku01-000015517_4.pdf", 2025, "3年", "学研", kind="実践報告",
  q="きまりの中に、やさしさはないのか",
  f="jibun2 yasashisa2 omoiyari2 suuchoku2 ict2 sheet1 anketo2 furikaeri1 anzen1 sekinin1 giron2 jiga2 hanashiai1")
D("nits", "board", "NITS（安曇野 三郷中）", "アクティブ・ラーニング授業実践事例 中2道徳「きまりを守ることの大切さ」", "教職員支援機構（NITS）（実践：安曇野市立三郷中学校）",
  "https://www.nits.go.jp/jisedai/achievement/jirei/jirei27.html", 2016, "2年", WT, kind="実践報告",
  q="自分だったら、幼い姉弟を入園させるか",
  f="jibun2 hajimete2 naraberu2 suuchoku2 name2 hanashiai2 bansho1 furikaeri1 anzen1 omoiyari1 meiwaku1 tachiba2 giron1 jiga1 shinjou1 tamen2")
D("akita", "board", "秋田 南教育事務所", "南の要覧（令和8年度）「二通の手紙」多面的・多角的に考える学習の例", "秋田県教育庁 南教育事務所",
  "https://www.pref.akita.lg.jp/uploads/public/archive_0000095041_00/R8_%E5%8D%97%E3%81%AE%E8%A6%81%E8%A6%A7%E7%B5%B1%E5%90%88%E7%89%88%EF%BC%88Web%E7%94%A8_%EF%BC%89.pdf", 2026, "3年", kind="指導資料集",
  q="元さんが「この年になって初めて考えさせられ」たのは、どんなことか",
  f="nyuen2 nannotame2 hajimete2 yusaburi2 yameru1 anketo2 ict1 furikaeri2 sheet1 hyouka2 tamen2 jiga2 shinjou1 bansho1 hanashiai1")
D("miyagi", "board", "宮城県 総合教育C", "授業づくりシート 第1学年道徳科学習指導案「規則やきまりの意義」", "宮城県総合教育センター",
  "https://www.edu-c.pref.miyagi.jp/midori/doutoku/hattatu/img/%E4%B8%AD%EF%BC%91%E3%80%8C%E9%81%B5%E6%B3%95%E7%B2%BE%E7%A5%9E%EF%BC%8C%E5%85%AC%E5%BE%B3%E5%BF%83%E3%80%8D%E6%8C%87%E5%B0%8E%E6%A1%88.pdf", None, "1年", WT,
  q="規則の例外を認めることを、どう考えるか",
  f="yameru2 reigai2 nannotame1 hanashiai2 sheet2 bansho2 suuchoku1 furikaeri2 hyouka1 anzen1 omoiyari2 meiwaku1 kenri1 jiga1 shinjou1 giron1 tamen1")
D("ibaraki", "board", "茨城県 研修C", "道徳科学習指導案「きまりを守る」考えを可視化したり、交流したりして、視野を広げる活動（第9学年）", "茨城県教育研修センター",
  "https://www.center.ibk.ed.jp/wysiwyg/file/download/1/1379", None, "3年", "東京書籍",
  q="二通の手紙を見比べながら、元さんは何を考えていたか",
  f="nyuen2 naraberu2 suuchoku2 bansho2 hanashiai2 bunkatsu1 sheet1 furikaeri2 setsuwa1 hyouka1 tachiba2 anzen1 omoiyari1 sekinin1 meiwaku1 kenri1 hare1 yameru1 shinjou1 giron1 tamen2 nannotame1")
D("tochigi", "board", "栃木県 総合教育C", "「考え、議論する道徳」の授業づくり（中学校段階）", "栃木県総合教育センター",
  "https://www.tochigi-edu.ed.jp/center/cyosa/cyosakenkyu/r01_dotoku/R01_dotoku_all.pdf", 2020, "中学校", WT, kind="指導資料集",
  q="あなたが元さんの立場だったら、どのように対応するか",
  f="jibun2 zehi2 yusaburi2 hoka2 name2 anketo1 bansho1 jiga2 giron2 mondai1 omoiyari1 sekinin1 meiwaku1")
D("gunma", "board", "群馬県教委", "道徳科学習指導案「法やきまりの意義」", "群馬県教育委員会",
  "https://gunma-boe.gsn.ed.jp/wysiwyg/file/download/506/5176", None, "3年", WT,
  q="晴れ晴れとした顔で職場を去る元さんは、どんなことを考えていたか",
  f="hare2 yameru2 yusaburi1 jibun1 nannotame2 hanashiai2 ict1 sheet1 bansho2 anketo2 furikaeri1 hyouka1 anzen2 omoiyari2 meiwaku1 kenri1 giron1 mondai1 jiga1 shinjou2 tamen2")
D("saitama", "board", "埼玉 東部（前原中）", "参考となる学習指導案集（中学校・道徳）宮代町立前原中学校（令和元年度）", "埼玉県 東部教育事務所",
  "https://www.pref.saitama.lg.jp/documents/50412/h31shido-mae3.pdf", 2019, "3年", "学研",
  q="元さんの行動は何が問題だったのか。なぜ、きまりを守ることは大切なのか",
  f="nyuen2 zehi1 nannotame2 hanashiai1 sheet1 bansho1 bunkatsu2 furikaeri1 setsuwa1 hyouka1 anzen1 omoiyari1 sekinin1 meiwaku1 kenri2 jiga1 shinjou1 giron1 tamen1")
D("chiba", "board", "千葉（館山 第一中）", "3年1組 道徳学習指導案「きまりの意義」（令和4年）", "千葉県教育委員会（館山市立第一中学校）",
  "https://www.pref.chiba.lg.jp/kyouiku/shidou/doutoku/documents/11tateyama1tyu.pdf", 2022, "3年", "教育出版",
  q="元さんへの懲戒処分をどう思うか",
  f="giron2 zehi2 shobun2 hare2 nannotame2 ict1 sheet2 bansho2 anketo1 furikaeri1 hyouka1 anzen1 omoiyari1 meiwaku1 jiga1 shinjou1 tachiba1")
D("tokyo-h26", "board", "東京都 教育研究員", "教育研究員研究報告書 中学校・道徳（平成26年度）第2学年「二通の手紙」検証授業", "東京都教育委員会",
  "https://www.kyoiku-kensyu.metro.tokyo.lg.jp/09seika/reports/files/kenkyuin/chu/dou/h26chu-dou.pdf", 2014, "2年", WT, kind="実践報告",
  q="きまりは何のためにあるのだろうか",
  f="zehi2 hajimete2 nannotame2 tachiba2 hanashiai2 sheet2 naraberu2 furikaeri1 anzen1 sekinin1 meiwaku2 yameru2 hare1 omoiyari1 shinjou1 hoka1")
D("yamanashi", "board", "山梨県教委", "中学校道徳事例1 個別最適な学びと協働的な学びの一体的な充実に向けて「社会の秩序と規律を守る」", "山梨県教育委員会",
  "https://www.pref.yamanashi.jp/documents/124557/r4-11doutoku-jirei03.pdf", 2022, "3年", kind="実践報告",
  q="世の中にはなぜきまりがあり、どんな思いがこめられているか",
  f="jiga1 shinjou1 nyuen1 shobun2 yakuwari2 nannotame2 tsukutta2 hanashiai2 ict2 sheet1 furikaeri2 bansho1 anketo2 hyouka1 anzen2 omoiyari1 sekinin1 meiwaku1 kaeru1 giron1")
D("shiga", "board", "滋賀県 総合教育C", "道徳科授業づくりプロジェクト研究（令和2年度）「二通の手紙」学習指導案", "滋賀県総合教育センター",
  "https://www.spec.shiga-ec.ed.jp/cmsfiles/contents/0000000/110/11.pdf", 2020, "3年", "日本文教出版",
  q="職を辞すと決めたとき、元さんは何に気付いたのか",
  f="giron2 jiga2 shinjou1 jibun2 shobun2 yameru2 hare2 yusaburi2 tsukutta2 nannotame1 suuchoku2 name2 sheet2 bansho2 anketo2 furikaeri2 hyouka2 anzen1 omoiyari2 sekinin1 meiwaku1 kaeru1 yasashisa2")
D("mie", "board", "三重県教委", "道徳科の指導資料集 事例編（中学校「二通の手紙」）", "三重県教育委員会",
  "https://www.pref.mie.lg.jp/common/content/000877212.pdf", None, "中学校", WT, kind="指導資料集",
  q="やめなくてもよいのに、元さんはなぜ自らやめたのか",
  f="nyuen2 naraberu2 hajimete2 yameru2 yusaburi1 name2 sheet1 bansho2 furikaeri2 omoiyari1 jirenma2 sekinin2 meiwaku1 giron1 jiga1 shinjou2 tamen1")
D("kyoto", "board", "京都府 総合教育C", "道徳教育の進め方 京都式ハンドブック「二通の手紙」指導案", "京都府総合教育センター",
  "https://www.kyoto-be.ne.jp/ed-center/cms/wp-content/uploads/2026/12/doc_dotoku_2018_22.pdf", 2018, "2・3年", WT,
  q="元さんが「この年になって初めて考えさせられたこと」とは、どんなことか",
  f="nyuen2 hajimete2 nannotame2 jirenma2 anzen2 omoiyari2 yasashisa1 meiwaku1 kenri1 sekinin1 shobun1 tachiba1 yusaburi1 bansho2 hyouka1 furikaeri1 shinjou2 hanashiai1 tamen1")
D("osaka", "board", "大阪府教委", "中学校3年「二通の手紙」規則の遵守（道徳の時間 No.10）", "大阪府教育委員会",
  "https://www.pref.osaka.lg.jp/documents/35569/tyugaku2-3.pdf", None, "3年", "文部省資料", kind="指導資料集",
  q="母親からの手紙を、元さんはどんな気持ちで佐々木さんに見せたのか",
  f="nyuen2 hajimete2 hare1 yusaburi2 bansho1 anzen2 omoiyari1 sekinin1 meiwaku2 shinjou2 nannotame1")
D("hiroshima-pref", "board", "広島県教委", "道徳科学習指導案「規則の意義とは」（令和元年）", "広島県教育委員会",
  "https://www.pref.hiroshima.lg.jp/uploaded/attachment/377781.pdf", 2019, "3年", WT, author="福原栄治・森憂馬",
  q="元さんが「はればれとした顔」で職場を去ったのはなぜか",
  f="giron1 jiga1 shinjou2 zehi2 name2 hare2 shobun1 yusaburi2 tsukutta1 hanashiai2 sheet1 furikaeri2 hyouka1 anzen2 omoiyari1 sekinin2 meiwaku1 kenri1 kaeru1 tamen2 nannotame1")
D("hiroshima-city", "board", "広島市 教育C", "第2学年 道徳学習指導案「きまりを守る」（平成19年）", "広島市教育センター",
  "https://www.center.edu.city.hiroshima.jp/assets/hce-center/shidou_shidouan_chuu2_26dou_h19.pdf", 2007, "2年", "文部省資料",
  q="自分が園長だったら、元さんにどう言うか",
  f="giron1 jibun2 nyuen1 zehi2 tachiba2 naraberu1 hajimete2 suuchoku2 sheet1 bunkatsu2 anketo2 furikaeri1 hyouka1 anzen1 omoiyari1 sekinin1 meiwaku1 kenri1 jiga1 shinjou2 yasashisa1")
D("yamaguchi", "board", "山口（岩国中・室積中）", "実践事例集（令和3年度）岩国市立岩国中学校・光市立室積中学校「二通の手紙」", "山口県教育委員会",
  "https://www.pref.yamaguchi.lg.jp/uploaded/attachment/144990.pdf", 2021, "3年", "日本文教出版", kind="実践報告",
  q="動物園の規則には、どんな思いが込められているか。処分は重いか、軽いか",
  f="giron2 zehi2 shobun2 naraberu2 hajimete2 nannotame2 tsukutta2 hanashiai2 ict2 sheet1 furikaeri1 hyouka1 anzen1 omoiyari1 kaeru1 yasashisa2 jiga1 shinjou1 tamen1")
D("kochi", "board", "高知 中部（日高中）", "授業づくり講座の記録「法やきまりの意義」（令和4年3月）", "高知県教育委員会 中部教育事務所（日高村立日高中学校）",
  "https://www.pref.kochi.lg.jp/doc/2021080200126/file_contents/file_20223174175742_1.pdf", 2022, "3年", "日本文教出版", kind="実践報告", author="森澤美佑貴",
  q="きまりを守る人は、優しくないのか",
  f="jibun2 hajimete2 nannotame2 tsukutta2 yusaburi2 name2 ict2 sheet1 furikaeri1 hyouka2 anzen1 omoiyari2 sekinin1 meiwaku1 kenri1 yasashisa2 suuchoku1 jiga1 giron1")
D("oita", "board", "大分県教委", "道徳科における問題解決的な学習（第8章）", "大分県教育委員会",
  "https://www.pref.oita.jp/uploaded/attachment/2241252.pdf", None, "中学校", kind="解説・コラム",
  q="「二通の手紙」の道徳的な問題を、遵法精神の理解が十分でなかったことから起こった、姉弟の生命の危機ととらえる",
  f="mondai2 anzen2 jirenma1")
# ---------------- 公立学校
D("hachimangi", "school", "川口市 八幡木中", "3年5組 道徳科学習指導案「規則を守ることとは」（令和8年）", "川口市立八幡木中学校",
  "https://hachimanngi-jh.edumap.jp/files/download/2351", 2026, "3年", "東京書籍", author="成井健佑",
  q="お礼の手紙と懲戒処分の通知を何度も読んだ元さんの心の中は、どうだったか",
  f="naraberu2 hare2 shobun1 hanashiai2 bansho2 furikaeri1 setsuwa1 hyouka1 omoiyari2 sekinin1 meiwaku1 kenri1 jiga1 shinjou2 giron2")
D("miyoshi", "school", "三次市 中学校", "第3学年 道徳学習指導案（令和2年）", "三次市の公立中学校",
  "https://www.school.miyoshi.hiroshima.jp/user/filer_public/63/71/6371a263-d2b7-445c-979a-97aa0933331b/3nenndoutoku.pdf", 2020, "3年", "日本文教出版", author="宮田浩和・宮部英巳",
  q="元さんが「二通の手紙」から初めて考えさせられたことは何か",
  f="nyuen2 naraberu2 jibun2 hajimete2 hare1 nannotame1 name2 hanashiai2 sheet2 bansho2 bunkatsu1 furikaeri2 hyouka2 anzen1 omoiyari1 sekinin1 meiwaku1 kenri1 kaeru1 jiga1 shinjou1 giron1 toi1")
D("kasai", "school", "加西市 泉中", "「元さんと二通の手紙」授業資料", "加西市立泉中学校",
  "https://www.kasai.ed.jp/izumi-jhs/wp-content/uploads/sites/16/2020/10/14080db1c8d5741cd33cf7366d93d3e3.pdf", 2020, "3年", "あかつき",
  q="元さんは、二通の手紙を並べて何を考えたのか（後悔していない／している）",
  f="naraberu2 nannotame2 anzen2 omoiyari1 sekinin1 meiwaku1 kenri1 kaeru1 hare1 henkou1 hihan1 shinjou1")
# ---------------- 大学の附属学校
D("sugisaka2021", "fuzoku", "学芸大 附属竹早中 杉坂 2021", "多様性の視点から構成する道徳授業：「二通の手紙」の実践を通して", "東京学芸大学附属竹早中学校 研究紀要 59",
  "https://u-gakugei.repo.nii.ac.jp/records/49920", 2021, kind="研究論文", author="杉坂洋嗣", f="tamen2 shinjou1", src="題名")
# ---------------- 教科書会社・教育出版社など
D("shimura2024", "company", "光村図書 志村（豊玉中）", "道徳科授業レポート（中学校）第14回 中学3年「二通の手紙」", "光村図書",
  "https://www.mitsumura-tosho.co.jp/webmaga/jugyou/c-dotoku-jissen-report/c-dotoku14", 2024, "3年", "光村図書", kind="実践報告", author="志村修",
  q="例外を認めるか、規則を守るか。規則には、どんな思いが込められているか",
  f="reigai2 nyuen2 zehi1 tsukutta2 suuchoku2 name2 hanashiai2 sheet1 furikaeri1 setsuwa1 anzen1 omoiyari1 sekinin1 meiwaku1 kaeru1 yasashisa2 tachiba1 jiga1 shinjou1 giron1 nannotame1")
D("momozaki2023", "company", "教育出版 桃﨑 2023", "ICT活用による道徳授業改善：対話的な学びと思考の見える化『二通の手紙』を使って", "教育出版",
  "https://www.kyoiku-shuppan.co.jp/textbook/chuu/dotoku/files/ict-apply2023.pdf", 2023, "中学校", WT, kind="指導資料集", author="桃﨑剛寿",
  q="五つの価値ごとに、「入れない」と「入れる」のどちらが強いか",
  f="nyuen2 zehi1 fukusuu2 ict2 suuchoku2 hanashiai2 sheet1 bansho2 furikaeri1 anzen2 omoiyari2 jibun1 kaeru1 tamen2 giron1")
D("hirano2021", "company", "光村図書 平野（鎌倉二中）", "道徳科授業レポート（中学校）第1回 中学3年「二通の手紙」", "光村図書",
  "https://www.mitsumura-tosho.co.jp/webmaga/jugyou/c-dotoku-jissen-report/c-dotoku01", 2021, "3年", WT, kind="実践報告", author="平野桜子",
  q="教材を読んで生まれた問いを出し合い、クラスで考えたい問いを決める",
  f="toi2 giron2 mondai2 jiga1 hoka2 reigai2 omoiyari2 sekinin1 furikaeri1 anzen1 meiwaku1 kaeru2 hanashiai2 jibun1")
D("araki-zine", "company", "明治図書 荒木 2018", "定番教材「二通の手紙」を用いた道徳の授業づくり（道徳授業づくり実践講座 5）", "明治図書「教育zine」",
  "https://www.meijitosho.co.jp/eduzine/q4um/?id=20180926", 2018, "中学校", kind="解説・コラム", author="荒木寿友",
  q="上司が処分の文書に手紙を添えるなら、どんなことを書くか",
  f="naraberu1 hajimete1 tachiba2 hihan2 anzen1 omoiyari1 sekinin1 kenri1 hare1 yameru1")
D("togami-r", "company", "日本文教出版 戸上理子", "「中学道徳 お悩み解決ラボ」対話で考えが深まる！ 授業解説「二通の手紙」", "日本文教出版",
  "https://www.nichibun-g.co.jp/textbooks/c-doutoku/ok-labo/", None, "中学校", "日本文教出版", kind="実践報告", author="戸上理子", src="抜粋",
  q="生徒どうしの対話を通して、きまりの意義や規則を守る理由を考える（授業と解説の動画）",
  f="nannotame2 yusaburi2 giron1")
# ---------------- 大学・研究者・学会
D("takano2026", "univ", "高野孝男 2026 福島学院大", "道徳科の本質に根ざした「考え、議論する道徳」の探究：価値の押し付けを超え、自己の生き方を問い直す指導の在り方", "福島学院大学 研究紀要 70",
  "https://fgu.repo.nii.ac.jp/records/2000071", 2026, kind="研究論文", author="高野孝男",
  q="「二通の手紙」の「法」と「情」を例に、問いを重ねて価値をとらえ直す授業を考える",
  f="giron2 omoiyari2 ict1 bansho2 tamen1 yusaburi1")
D("suginaka2023", "univ", "杉中 2023 道徳教育論叢", "「二通の手紙」を通して考える道徳科教材論（授業論）：「生き方」についての考えを深める道徳科授業を目指して", "道徳教育論叢 1（日本道徳教育方法学会）",
  "https://jamme.sakura.ne.jp/journal/001_SUGINAKA_43-52.pdf", 2023, kind="研究論文", author="杉中康平",
  q="自我関与・問題解決・「規則そのもの」を問う3つの授業を比べ、規則のもつやさしさ・あたたかさに気づく授業を提案",
  f="jiga2 mondai2 nannotame2 sakusha1 kyokasho1 shobun1 yameru1 hare1 omoiyari2 zehi2 jirenma2 anzen1 yakuwari2 yasashisa2 yusaburi1")
D("sakai2023", "univ", "堺 2023 道徳教育論叢", "中学校段階で求められる「遵法精神」の学習内容：教材「二通の手紙」終盤の解釈と指導をめぐって", "道徳教育論叢 1（日本道徳教育方法学会）",
  "https://jamme.sakura.ne.jp/journal/001_SAKAI_63-69.pdf", 2023, kind="研究論文", author="堺正之",
  q="「晴れ晴れとした顔」の場面をどう読むか。教科書4社の発問も比べ、授業での扱い方を考える",
  f="hare2 yameru2 shobun1 sekinin1 nannotame1 kyokasho2 sakusha1 hihan1 mondai1 omoiyari1")
D("yata2023", "univ", "谷田 2023 道徳教育論叢", "道徳（科）における教材論と授業論のこれまでとこれから", "道徳教育論叢 1（日本道徳教育方法学会）",
  "https://jamme.sakura.ne.jp/journal/001_Moral%20Education%20Studies.pdf", 2023, kind="研究論文", author="谷田増幸",
  q="「二通の手紙」をめぐる発表を整理し、なぜこの教材が長く使われてきたかを考える",
  f="sakusha2 henkou2 hare1 mondai1 omoiyari1 anzen1 kyokasho1")
D("baba2023", "univ", "馬場 2023 道徳教育論叢", "道徳教材における授業論および教材論の位相", "道徳教育論叢 1（日本道徳教育方法学会）",
  "https://jamme.sakura.ne.jp/journal/001_Moral%20Education%20Studies.pdf", 2023, kind="研究論文", author="馬場勝",
  q="「二通の手紙」に付けられた問いを、「私たちの道徳」・副読本・はじめの道徳科教科書で比べる",
  f="kyokasho2")
D("mitsuda2020", "univ", "光田 2020 近畿大", "道徳科の教材研究に関する試論：「二通の手紙」の分析", "近畿大学教育論叢 32(1)",
  "https://kindai.repo.nii.ac.jp/records/21238", 2020, kind="研究論文", author="光田尚美",
  q="「思いやりのある規則違反」と「非情な規則遵守」という対置は妥当かを問い、教材の問題状況を分析する",
  f="giron2 omoiyari2 anzen2 sekinin2 kenri1 jirenma2 hihan1 shobun1 hare1 tamen1")
D("adachi2018", "univ", "足立 2018 朝日大", "「考え、議論する道徳」の実現に向けた学習指導案作成指導の試み：読物資料「二通の手紙」の批判的検討を中心に", "朝日大学教職課程センター研究報告 20",
  "https://asahi-u.repo.nii.ac.jp/records/9276", 2018, kind="研究論文", author="足立淳", f="giron2 hihan2", src="題名")
D("yoshida2017", "univ", "吉田 2017 山形大", "道徳科におけるコンピテンシー・ベースの授業づくり：知識構成型ジグソー法を用いた「二通の手紙」の授業の提案", "山形大学教職・教育実践研究 12",
  "https://yamagata.repo.nii.ac.jp/records/4153", 2017, kind="研究論文", author="吉田誠", src="抜粋",
  q="「自分が元さんの立場なら」を課題に、3つの見方を持ち寄って考えるジグソー法の授業を提案",
  f="jibun2 mondai2 hanashiai2 sekinin1 anzen1")
D("takahashi2016", "univ", "高橋 2016 立教大", "道徳の教科化と問題解決的な授業方法の一考察：中学校道徳資料「二通の手紙」を例に", "立教大学 教職研究 28",
  "https://rikkyo.repo.nii.ac.jp/records/12247", 2016, kind="研究論文", author="高橋喜代治",
  q="姉弟の願いをかなえる場合、元さんにはどんな解決方法があるか",
  f="kyouka2 mondai2 hihan2 hoka2 tachiba1 hajimete1 hare1 sekinin1 kenri1 kyokasho1 giron1")
D("to2016", "univ", "藤 2016 九州国際大", "道徳の指導法に関する研究：「二通の手紙」についての考察（上）", "九州国際大学教養研究 22(3)",
  "https://kiu.repo.nii.ac.jp/records/581", 2016, kind="研究論文", author="藤勝宣", src="題名")


def M(id, short, title, org, path, year, author, f="", kind="研究論文"):
    """J-STAGE の本文検索で見つかった、本文で「二通の手紙」に触れている道徳教育の論文。"""
    D(id, "univ", short, title, org, "https://www.jstage.jst.go.jp/article/" + path + "/_article/-char/ja/", year, kind=kind, author=author,
      f=f, src="題名", bulk=True, hit="text", via="J-STAGE")


DK = "道徳と教育（日本道徳教育学会）"
M("hayashi2025", "林 2025 教科内容学会誌", "道徳科における教科内容についての再検討", "日本教科内容学会誌", "jsssce/11/1/11_3", 2025, "林泰成")
M("asami2022", "浅見 2022 道徳と教育", "道徳の授業の基盤となる学級経営", DK, "doutokutokyouiku/341/0/341_23", 2022, "浅見哲也")
M("tomioka2020", "富岡 2020 道徳と教育", "道徳科における指導と評価の一体化を目指して", DK, "doutokutokyouiku/338/0/338_99", 2020, "富岡栄", "hyouka2")
M("ueji2020", "上地 2020 九州教育学会", "道徳授業を「学びの場」へ", "九州教育学会研究紀要", "kyukyo/47/0/47_25", 2020, "上地完治")
M("araki2018", "荒木 2018 道徳と教育", "これからの道徳教材の方向性：資質・能力を育成するための道徳教材開発", DK, "doutokutokyouiku/336/0/336_119", 2018, "荒木寿友")
M("takano2018", "高野成彦 2018 人間生活文化研究", "「考える道徳」「議論する道徳」のコンステレーション", "人間生活文化研究", "hcs/2018/28/2018_731", 2018, "高野成彦", "giron2")
