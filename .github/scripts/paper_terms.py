"""論文の本文から「ことばの索引」（語と出てくる回数）を作る。
つながりマップの「ことばを入れる」モードで、入れたことばが各論文に何回出てくるかを数えるのに使う。
本文そのものはリポジトリに入れない（学会誌の本文を公開しないため）。出すのは語と回数だけ（2回以上出てくる語）。

使い方: python3 .github/scripts/paper_terms.py <本文txtのフォルダ>
  → assets/research-terms.json（{"論文id": {"語": 回数, ...}, ...}。マップのページが「ことばを入れる」ときに読み込む）
"""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KANJI = r"\u4e00-\u9fff\u3005\u3006\u30f6"          # 漢字と「々」「〆」「ヶ」
KATA = r"\u30a0-\u30ff\u31f0-\u31ff\uff66-\uff9f"   # カタカナ（・ー を含む）
HIRA = r"\u3041-\u309f"


# ひらがなで書く内容語（後ろに漢字が続くときは1語にまとめる。例：いじめ防止）
HIRA_WORDS = ["いじめ", "おもいやり", "思いやり", "しつけ", "ゆとり", "きまり", "まなび", "いのち", "つながり", "ふるさと",
              "ねらい", "めあて", "ふり返り", "ふりかえり", "やくそく", "ルール"]


def norm(s):
    """本文と、入れたことばの両方に同じ整え方をする（ブラウザ側の research.js の norm() と同じ）"""
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"\(cid:\d+\)", " ", s)
    s = re.sub(r"(?<=[" + KANJI + KATA + HIRA + r"])\s+(?=[" + KANJI + KATA + HIRA + r"])", "", s)  # PDF の改行で切れた語をつなぐ
    s = s.replace("子ども", "子供").replace("こども", "子供")
    return s


TOKEN = re.compile(
    r"(?P<hk>(?:" + "|".join(HIRA_WORDS) + r")[" + KANJI + KATA + r"]{1,14})"
    r"|(?P<kk>[" + KANJI + KATA + r"]{2,16})"
    r"|(?P<h>(?:" + "|".join(HIRA_WORDS) + r"))"
    r"|(?P<en>[A-Za-z][A-Za-z\-']{2,})")


def tokens(text):
    """重ならない語の並び。1か所に出てきたことばは1回だけ数える"""
    for m in TOKEN.finditer(norm(text)):
        w = m.group().strip("・ー")
        if m.group("en"):
            w = w.lower()
        if len(w) >= 2:
            yield w


def terms(text):
    c = Counter(tokens(text))
    return {w: n for w, n in c.items() if n >= 2}


def main(folder):
    out = {}
    for p in sorted(Path(folder).glob("*.txt")):
        tm = terms(p.read_text(errors="ignore"))
        out[p.stem] = dict(sorted(tm.items(), key=lambda kv: (-kv[1], kv[0])))
        print(p.stem, len(out[p.stem]), "語")
    dst = ROOT / "assets" / "research-terms.json"
    dst.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print(dst, dst.stat().st_size, "bytes")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/papers-text")
