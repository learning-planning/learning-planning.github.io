"""ブログ記事の「検索で見つけてもらうための書き方」チェック（content/blog/PLAN.md の同名の節に対応）。
（2026年12月8日、ご依頼により追加。週次のブログ作成タスクが、記事を書いたあとに実行して直す）

使い方:
  python3 .github/scripts/seo_check.py                 … 今日（日本時間）以降の日付の記事を調べる
  python3 .github/scripts/seo_check.py --all           … すべての記事
  python3 .github/scripts/seo_check.py slug1 slug2 …   … 指定した記事（日英とも）
「要修正」が1つでもあれば終了コード 1。「確認」は目安（直さなくてもよい）。
"""
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
import content as C  # noqa: E402

JST = timezone(timedelta(hours=9))
SITE_PATHS = None


def site_paths():
    """サイト内に実在するページのパス（内部リンクの行き先チェック用）。"""
    global SITE_PATHS
    if SITE_PATHS is None:
        out = ROOT / "_site"
        SITE_PATHS = {"/" + str(p.relative_to(out)).replace("index.html", "") for p in out.rglob("*.html")} if out.exists() else set()
    return SITE_PATHS


def parse(f):
    raw = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def check(lang, f, all_titles):
    meta, body = parse(f)
    must, warn = [], []
    title, desc = meta.get("title", ""), meta.get("description", "")
    tl, dl = len(title), len(desc)
    if lang == "ja":
        if not 20 <= tl <= 42:
            (must if tl > 60 or tl < 10 else warn).append(f"title が {tl} 字（目安 25〜40 字。検索語は前半 30 字以内に）")
        if not 70 <= dl <= 120:
            (must if dl > 160 or dl < 40 else warn).append(f"description が {dl} 字（目安 80〜120 字）")
    else:
        if not 30 <= tl <= 75:
            (must if tl > 110 or tl < 15 else warn).append(f"title is {tl} chars (aim for 40-70; key words first)")
        if not 110 <= dl <= 160:
            (must if dl > 220 or dl < 60 else warn).append(f"description is {dl} chars (aim for 120-160)")
    if all_titles.get(title, 0) > 1:
        must.append("同じ title の記事がほかにもある")
    links = re.findall(r"\]\((/[^)\s]*)\)", body)
    if len(links) < 2:
        must.append(f"本文のサイト内リンクが {len(links)} 個（2 個以上。関連ページ・関連記事へ）")
    paths = site_paths()
    for u in links:
        u0 = u.split("#")[0]
        if paths and u0 not in paths and not u0.startswith("/assets/"):
            must.append(f"サイト内リンクの行き先がない: {u}")
    if re.search(r"\[(こちら|ここ|here|click here|this)\]\(", body, re.I):
        must.append("リンクの文字が「こちら」「here」になっている（内容がわかることばに）")
    h2 = len(re.findall(r"^## ", body, re.M))
    if not 2 <= h2 <= 4:
        warn.append(f"見出し（##）が {h2} 個（目安 2〜4）")
    if not meta.get("image_alt"):
        must.append("image_alt がない")
    kw = [k for k in meta.get("keywords", "").split(",") if k.strip()]
    if not 4 <= len(kw) <= 8:
        warn.append(f"keywords が {len(kw)} 語（目安 5〜7）")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+){0,6}", f.stem):
        must.append("slug は英小文字・数字・ハイフンで、内容がわかる 2〜6 語に")
    if meta.get("series") and meta["series"] not in C.SERIES:
        must.append(f"series: {meta['series']} は content.py の SERIES にない")
    if meta.get("updated"):
        try:
            if date.fromisoformat(meta["updated"]) < date.fromisoformat(meta["date"]):
                must.append("updated が date より前")
        except ValueError:
            must.append("updated の日付の形式（YYYY-MM-DD）")
    first = next((b for b in re.split(r"\n\s*\n", body.strip()) if b and not b.startswith(("#", "!", ">"))), "")
    if len(first) < 40:
        warn.append("書き出しの段落が短い（最初の 2〜3 文で、だれに・何がわかる記事かを示す）")
    return must, warn


def main(args):
    today = datetime.now(JST).date()
    files = []
    for lang in ("ja", "en"):
        for f in sorted((ROOT / "content" / "blog" / lang).glob("*.md")):
            meta, _ = parse(f)
            if "--all" in args or (args and f.stem in args) or (not args and date.fromisoformat(meta["date"]) >= today):
                files.append((lang, f))
    titles = {}
    for lang in ("ja", "en"):
        for f in (ROOT / "content" / "blog" / lang).glob("*.md"):
            t = parse(f)[0].get("title", "")
            titles[t] = titles.get(t, 0) + 1
    n_must = 0
    for lang, f in files:
        must, warn = check(lang, f, titles)
        n_must += len(must)
        mark = "要修正" if must else ("確認" if warn else "OK")
        print(f"[{mark}] {lang}/{f.name}")
        for m in must:
            print("    要修正:", m)
        for w in warn:
            print("    確認:", w)
    print(f"\n{len(files)} 本を調べました。要修正 {n_must} 件。")
    return 1 if n_must else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
