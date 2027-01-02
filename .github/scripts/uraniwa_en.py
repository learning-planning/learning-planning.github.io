"""教材「裏庭でのできごと」つながりマップの英語版の訳（2027年1月2日）。資料の題名などは研究所の訳。"""

TYPE_EN = {"board": "Ministry, boards of education & education centers", "school": "Public schools",
           "company": "Textbook & education publishers", "univ": "Universities, researchers & societies"}
KIND_EN = {"実践報告": "Practice report", "指導案": "Lesson plan", "指導資料集": "Collection of teaching guides", "研究論文": "Research paper", "解説・コラム": "Commentary or column", "雑誌記事": "Magazine article"}
GRADE_EN = {"": "", "1年": "Grade 7", "中学校": "Junior high"}
TB_EN = {"光村図書": "Mitsumura Tosho", "日本文教出版": "Nihon Bunkyo Shuppan", "学研": "Gakken", "教育出版": "Kyoiku Shuppan", "あかつき": "Akatsuki", "文部省資料": "Ministry of Education material (1991)"}
LAB_EN = {
    "shinjou": "Following Kenji’s feelings", "giron": "Moral education that thinks and discusses", "mondai": "Problem-solving learning", "jiga": "Relating it to oneself",
    "sannin": "Comparing what the three boys did", "jibun": "Could I go and tell the teacher?", "nayamu": "The scenes where he is troubled", "tomeru": "When Daisuke stops him",
    "kagami": "Himself in the mirror", "shokuin": "What led him to the staff room", "seijitsu": "What is a sincere way to live?", "yosa": "What honesty brings",
    "gojitsu": "Scenes not written & what came after", "keiken": "Starting from times I failed", "yusaburi": "Follow-up questions that probe",
    "yakuwari": "Role-play & reenactment", "suuchoku": "Number lines, axes & color cards", "fusen": "Sticky notes, strips & magnets", "hanashiai": "Pair & group discussion",
    "ict": "Tablets & ICT", "eizou": "Watching the story on film", "sheet": "Worksheets & moral notebooks", "bansho": "Structured board writing", "furikaeri": "Looking back on one’s own life",
    "setsuwa": "The teacher’s closing talk", "anketo": "Pre-lesson survey", "hyouka": "Assessment points",
    "yowasa": "Weakness & not running away", "yuujou": "Torn between friendship & honesty", "jiritsu": "Deciding for oneself", "sekinin": "Responsibility for what one did",
    "koukai": "Regret & unease", "hokori": "Self-respect", "hare": "A clear heart & trust", "tamen": "From many angles",
    "naritachi": "How the story was written (Ministry)", "toikata": "Which boy to focus on",
}
GROUP_EN = {
    "view": ("How lessons are framed", "Whether a lesson follows Kenji’s feelings, asks students to think and discuss, or solves a problem."),
    "method": ("Lesson methods (questions & scenes)", "Which scene is taken up, what is asked, and how the story is presented."),
    "act": ("Activities & tools", "Role-play, number lines, sticky notes, ICT and other activities and tools."),
    "value": ("How the value is understood", "Not the value item itself (autonomy, freedom and responsibility) but how it is understood."),
    "study": ("Studies of the story & research issues", "How the story was written, and which of the three boys lessons focus on."),
}
ORG_EN = {
    "文部科学省": "Ministry of Education", "埼玉県立総合教育センター": "Saitama Prefectural Comprehensive Education Center",
    "文部科学省 中央教育審議会": "Ministry of Education, Central Council for Education", "埼玉県 西部教育事務所": "Saitama Prefecture, Western Education Office",
    "岩手県立総合教育センター": "Iwate Prefectural Comprehensive Education Center", "岩手県立総合教育センター（大迫町立大迫中学校）": "Iwate Prefectural Comprehensive Education Center (Ohasama Junior High School)",
    "東京都教職員研修センター": "Tokyo Metropolitan School Personnel In-Service Training Center", "渋谷区立広尾中学校": "Hiroo Junior High School, Shibuya (Tokyo)",
    "新座市立新座中学校": "Niiza Junior High School, Niiza (Saitama)", "三次市立吉舎中学校": "Kisa Junior High School, Miyoshi (Hiroshima)",
    "光村図書": "Mitsumura Tosho", "ロイロノート・スクール（越谷市立大相模中学校）": "LoiLoNote School (Osagami Junior High School, Koshigaya)", "日本文教出版": "Nihon Bunkyo Shuppan", "教育出版": "Kyoiku Shuppan",
    "道徳教育 2016年1月号（明治図書）": "Dōtoku Kyōiku, January 2016 (Meiji Tosho)", "道徳教育 2015年2月号（明治図書）": "Dōtoku Kyōiku, February 2015 (Meiji Tosho)", "道徳教育 2013年12月号（明治図書）": "Dōtoku Kyōiku, December 2013 (Meiji Tosho)",
    "名城大学 教職センター紀要 22": "Meijo University, Bulletin of the Teacher Education Center 22", "東京学芸大学 教職大学院 年報（小金井市立緑中学校）": "Tokyo Gakugei University, Graduate School of Teacher Education (Midori Junior High School, Koganei)",
}
DOC_EN = {
    "mext-watashi": ("Ministry: Our Morality 2014", "Teaching guide for “Our Morality” (junior high): sample year plan", "A plan that opens with a page of “Our Morality” and uses the story to think about responsible action"),
    "saitama-h29": ("Saitama Education Center 2017", "Research report FY2017, moral education: lesson plan and design sheet", "Why did Kenji decide to go and honestly tell the truth?"),
    "mext-wg": ("Ministry of Education working group 2026", "Ways of learning for putting “thinking and discussing” moral education into practice (2): Moral Education Working Group, document 1", "Why did Kenji go to the staff room alone? An example of problem-solving learning about being torn between friends and honesty"),
    "saitama": ("Saitama, Western Office", "Grade 7 lesson plan: a sincere way to live", "Who seems sincere to you in this story? If you were Kenji, could you go and tell the teacher?"),
    "iwate2016": ("Iwate Education Center 2016", "Moral lessons that think and discuss in junior high school: lesson plan and worksheet", "What do you think of Kenji, who wants to tell the teacher but cannot: not good, or understandable?"),
    "iwate2004": ("Iwate Education Center 2004", "Iwate education research meeting 2004: a lesson at Ohasama Junior High School", "Why was Kenji so troubled? Does being troubled mean taking responsibility?"),
    "tokyo-h27": ("Tokyo Training Center 2015", "Research bulletin 2015: ten recommended stories for junior high schools", "What good comes from apologizing for one’s own mistake?"),
    "hiroo": ("Hiroo JHS, Shibuya", "Open moral lesson, short lesson plan: judging and acting for oneself (July 2026)", "With what thoughts did Kenji say he would go to the teacher after all?"),
    "niiza": ("Niiza JHS, Niiza", "Lesson study and discussion notes (February 2024)", "What led Kenji to the staff room? If Daisuke asked why you told the teacher, how would you answer?"),
    "kisa": ("Kisa JHS, Miyoshi", "Lesson plan: a sincere way to live (October 2019)", "What was Kenji thinking when he saw himself in the mirror?"),
    "chikano2025": ("Mitsumura: Chikano (Ritsumeikan Keisho JHS)", "Moral lesson report (junior high): Grade 7", "In pairs, reenact Ken lying awake before sleep. What was he thinking?"),
    "loilo": ("LoiLoNote: Ueno (Osagami JHS)", "Grade 7 moral education: what does it mean to live sincerely?", "What led Kenji to the staff room? What would you do? (asked early and again at the end)"),
    "togami-r": ("Nihon Bunkyo Shuppan: R. Togami", "Role-play that deepens thinking: a guided lesson", "Students consider what a sincere life means through role-play (video of a lesson with commentary)"),
    "kyoiku2021": ("Kyoiku Shuppan 2021", "Grade 7 textbook: year plan and assessment points (draft)", "What can we gain by apologizing for our own mistake?"),
    "matsukawa2016": ("Meiji Tosho: Matsukawa 2016", "Well-known stories can build moral judgment, too (junior high)", "The 1991 Ministry material the story comes from, and the use of its film version"),
    "motoyashiki2015": ("Meiji Tosho: Motoyashiki 2015", "Teaching a standard story with role-play (junior high)", "Students live through the story in role-play and see it as a problem close to them"),
    "kan2013": ("Meiji Tosho: Kan 2013", "Plans for standard stories: a lesson built on group discussion", "Kenji, Daisuke or Yuichi: whose words and actions should we look at?"),
    "hirayama2025": ("Hirayama 2025, Meijo Univ.", "Issues and methods in designing moral lessons, based on junior high practice", "The story in a year plan: noticing what sincere action brings"),
    "tanaka2017": ("K. Tanaka 2017, Tokyo Gakugei Univ.", "Problem-solving learning in moral lessons: a table of students’ concerns and many-sided approaches", "What was good, and what could be better, in what each of the three boys did?"),
}
