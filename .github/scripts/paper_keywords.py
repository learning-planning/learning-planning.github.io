"""論文の本文から、つながりマップのキーワード（research.py の VOCAB）が出てくる回数を数える（2026年12月25日）。

使い方：
    python3 .github/scripts/paper_keywords.py <本文の .txt があるフォルダ>

- フォルダには、論文ごとに「<論文の id>.txt」（id は research.py の PAPERS）を置く。
  PDF は pdfplumber などで文字にしておく（例：python3 -c "import pdfplumber; ..."）。
- 本文（とくに学会誌の論文）はリポジトリに入れない。数えた結果だけを content/research-keywords.json に書く。
- 数え方：本文を NFKC で整え、空白・改行を取り、英字は小文字にしてから、各キーワードの言い方（正規表現）が出てくる回数を合計する。
  キーワードごとの min 回以上出てきたときだけ「その論文のことば」とする（参考文献でたまたま1回出た、などを除くため）。
- あわせて、VOCAB にはないが2本以上の論文に出てくることばの候補を表示する（キーワードを足すときの参考）。
"""
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import research  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "content" / "research-keywords.json"


def norm(text):
    t = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", "", t).lower()


def count(text, least=None):
    t = norm(text)
    out = {}
    for kw in research.VOCAB:
        n = sum(len(re.findall(p, t)) for p in kw["pat"])
        if n >= (least or kw.get("min", 2)):
            out[kw["id"]] = n
    return out


def candidates(texts, known):
    pat = re.compile(r"[ァ-ヴー・]{3,}|[一-龥々]{2,8}|[a-z][a-z\-]{4,}")
    per = collections.defaultdict(dict)
    for pid, t in texts.items():
        for w, n in collections.Counter(pat.findall(norm(t))).items():
            if n >= 3:
                per[w][pid] = n
    rows = [(len(d), sum(d.values()), w) for w, d in per.items() if len(d) >= 2 and not any(re.search(p, w) for p in known)]
    rows.sort(key=lambda r: (-r[0], -r[1]))
    return rows[:60]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    texts, titles = {}, {}
    for p in research.PAPERS:
        f = src / f'{p["id"]}.txt'
        if f.exists():
            texts[p["id"]] = f.read_text(encoding="utf-8")
        elif p.get("src") == "題名":  # 本文がオンラインで公開されていない論文：題名と副題のことばだけで数える（1回でよい。12/27）
            titles[p["id"]] = p["title_ja"] + " " + p.get("sub_ja", "")
        else:
            print(f"本文がありません（前回の結果を残します）: {f}")
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    res = {p["id"]: (count(texts[p["id"]]) if p["id"] in texts else count(titles[p["id"]], 1) if p["id"] in titles else old.get(p["id"], {}))
           for p in research.PAPERS}
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # 確認用の表：キーワードごとに、出てくる論文
    for kw in research.VOCAB:
        hit = {pid: c[kw["id"]] for pid, c in res.items() if kw["id"] in c}
        mark = "  " if len(hit) >= 2 else "× "  # × = 1本だけ（つながりにならない）
        print(f'{mark}{kw["ja"]}: ' + ", ".join(f"{pid.rsplit('-', 1)[0][:18]}={n}" for pid, n in hit.items()))
    print("\nVOCAB にない、2本以上に出てくることばの候補（論文数, 回数, ことば）:")
    known = [p for kw in research.VOCAB for p in kw["pat"]]
    for n, s, w in candidates(texts, known):
        print(f"  {n} {s} {w}")
    print(f"\n書きました: {OUT}")


if __name__ == "__main__":
    main()
