"""資料1件を書くための関数（stories/<slug>.py で使う）。題名などの日本語と英語を同じ行に書く。"""
from ._papers import papers  # noqa: F401


def D(id, type, short, title, org, url, year=None, grade="", tb="", kind="指導案", q="", f="", src="本文", author="", en=("", "", ""), **kw):
    """org は「発行元|英語」。f は "ushiro2 yakuwari1"（2=中心に扱う、1=触れている）。en は（短い名, 題名, 問い・要点）の英語。"""
    return dict(id=id, type=type, short=short, title=title, org=org, url=url, year=year, grade=grade, tb=tb, kind=kind, q=q, f=f, src=src, author=author, en=en, **kw)


def ndl(pid, no=1):
    """国立国会図書館デジタルコレクション（ログインなしで読めるもの）"""
    return f"https://dl.ndl.go.jp/pid/{pid}/1/{no}"


SAITAMA = "埼玉県教育委員会|Saitama Prefectural Board of Education"
SAITAMA_C = "埼玉県立総合教育センター|Saitama Prefectural Comprehensive Education Center"
GUNMA_C = "群馬県総合教育センター|Gunma Prefectural Comprehensive Education Center"
IWATE_C = "岩手県立総合教育センター|Iwate Prefectural Comprehensive Education Center"
MEXT = "文部科学省|Ministry of Education"
HIROSHIMA = "広島県教育委員会|Hiroshima Prefectural Board of Education"
MIE = "三重県教育委員会|Mie Prefectural Board of Education"
SHOGAKUKAN = "みんなの教育技術（小学館）|Minna no Kyōiku Gijutsu (Shogakukan)"
NICHIBUN = "日本文教出版|Nihon Bunkyo Shuppan"
MEIJI = "明治図書"


def mj(code, author, author_en, ym, title, title_en, q, q_en, f, grade="", tb="", mag="道徳教育"):
    """明治図書「教育記事データベース」で、本文の抜粋をだれでも読める雑誌記事。ym は "2024-01"。"""
    y, m = ym.split("-")
    en_mag = {"道徳教育": "Dōtoku Kyōiku", "授業力＆学級経営力": "Jugyōryoku & Gakkyū Keieiryoku", "授業研究21": "Jugyō Kenkyū 21", "道徳教育 臨時増刊": "Dōtoku Kyōiku, special issue", "心を育てる学級経営": "Kokoro o Sodateru Gakkyū Keiei"}[mag]
    mon = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][int(m) - 1]
    return D("mj" + code.replace("_", "-"), "company", f"明治図書 {author.split('・')[0]} {y}", title, f"{mag} {y}年{int(m)}月号（明治図書）|{en_mag}, {mon} {y} (Meiji Tosho)",
             f"https://www.meijitosho.co.jp/edudb/detail.asp?code={code}", int(y), grade, tb, "雑誌記事", q, f, "抜粋", author, en=(f"Meiji Tosho: {author_en} {y}", title_en, q_en))
