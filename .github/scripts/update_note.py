#!/usr/bin/env python3
"""noteの新着記事（RSS）を取り込み、index.html の「noteの新着」欄を書き換えます。

GitHub Actions から数時間おきに実行されます。取り込みに失敗したときは、
今の表示をそのまま残します（サイトが壊れることはありません）。

使い方:
  python3 .github/scripts/update_note.py              # note.com から取得
  python3 .github/scripts/update_note.py --file x.xml # 手元のRSSファイルで試す
"""
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

RSS_URL = "https://note.com/mild_rue1780/rss"
COUNT = 3  # トップページに表示する記事の数
INDEX = Path(__file__).resolve().parents[2] / "index.html"
START, END = "<!--NOTE:START-->", "<!--NOTE:END-->"
NS = {"media": "http://search.yahoo.com/mrss/"}

FALLBACK_ART = ('<svg class="fbart" viewBox="0 0 100 100" aria-hidden="true" fill="#37790A">'
                '<path d="M50 8 94 88H6Z"/></svg>')


def load_rss(argv):
    if len(argv) > 2 and argv[1] == "--file":
        return Path(argv[2]).read_bytes()
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "Mozilla/5.0 (site updater)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def card(item):
    title = (item.findtext("title") or "").strip()
    link = (item.findtext("link") or "").strip()
    thumb = (item.findtext("media:thumbnail", default="", namespaces=NS) or "").strip()
    if not title or not link.startswith("https://note.com/"):
        return ""
    try:
        d = parsedate_to_datetime(item.findtext("pubDate"))
        date_html = f'<time datetime="{d.date().isoformat()}">{d.year}年{d.month}月{d.day}日</time>'
    except Exception:
        date_html = ""
    img = ""
    if thumb.startswith("https://"):
        img = (f'<img data-fb src="{html.escape(thumb, quote=True)}" alt="" width="800" height="419" '
               f'loading="lazy" decoding="async">')
    return (f'<a class="post" href="{html.escape(link, quote=True)}" target="_blank" rel="noopener">'
            f'<div class="thumb wide">{FALLBACK_ART}{img}</div>'
            f'<div class="body">{date_html}<h3>{html.escape(title)}</h3>'
            f'<span class="more" style="--k:var(--c3)">noteで読む</span></div></a>')


def main():
    try:
        root = ET.fromstring(load_rss(sys.argv))
    except Exception as e:  # 取得や解析に失敗したら、今の表示を残す
        print(f"noteのRSSを取得できませんでした（表示は変更しません）: {e}")
        return 0
    cards = [c for c in (card(i) for i in root.iter("item")) if c][:COUNT]
    if not cards:
        print("記事が見つかりませんでした（表示は変更しません）")
        return 0
    page = INDEX.read_text(encoding="utf-8")
    if START not in page or END not in page:
        print("index.html に差し込み位置の目印がありません")
        return 1
    new = re.sub(re.escape(START) + r".*?" + re.escape(END),
                 lambda m: START + '<div class="posts">' + "".join(cards) + "</div>" + END,
                 page, count=1, flags=re.S)
    if new != page:
        INDEX.write_text(new, encoding="utf-8")
        print(f"noteの新着 {len(cards)} 件を反映しました")
    else:
        print("新着の変更はありません")
    return 0


if __name__ == "__main__":
    sys.exit(main())
