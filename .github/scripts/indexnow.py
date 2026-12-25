"""IndexNow：新しく公開・更新したブログ記事の URL を、検索エンジン（Bing など。IndexNow に参加している検索エンジンに共有される）に知らせる。
（2026年12月8日、ご依頼による検索対策。Google は IndexNow を使わないので、Google には sitemap.xml と Search Console で知らせる）

GitHub Actions の公開のあとに実行する。build.py が書いた .build/posts.json（公開中の記事の一覧）を使う。
・定期実行（schedule）：日本時間 0〜2 時台の回（その日の最初の回）だけ、その日に公開・更新した記事を知らせる（同じ URL を何度も送らないため）
・push：その push で変わった記事のうち、公開中のものを知らせる
失敗しても公開には影響しない（workflow 側で continue-on-error）。
"""
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://learning-planning.github.io"
JST = timezone(timedelta(hours=9))


def key():
    keys = [p.stem for p in (ROOT / "static").glob("*.txt") if len(p.stem) == 32 and p.read_text().strip() == p.stem]
    return keys[0] if keys else None


def changed_files(before, sha):
    if not before or set(before) == {"0"}:
        return []
    try:
        out = subprocess.run(["git", "diff", "--name-only", before, sha, "--", "content/blog"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
        return [l.strip() for l in out.splitlines() if l.strip()]
    except Exception as e:
        print("git diff failed:", e)
        return []


def commit_message():
    try:
        return subprocess.run(["git", "log", "-1", "--format=%B", os.environ.get("GITHUB_SHA", "HEAD")], cwd=ROOT,
                              capture_output=True, text=True, check=True).stdout
    except Exception:
        return ""


def all_urls():
    """公開したサイトの sitemap.xml にある全ページ（日英）と、AI 向けの案内ファイル。"""
    import re
    sm = (ROOT / "_site" / "sitemap.xml").read_text(encoding="utf-8")
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    return urls + [SITE + "/llms.txt", SITE + "/llms-full.txt", SITE + "/en/llms-full.txt"]


def main():
    k = key()
    posts = json.loads((ROOT / ".build" / "posts.json").read_text(encoding="utf-8"))
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    now = datetime.now(JST)
    today = now.date().isoformat()
    urls = []
    if event == "push" and "[indexnow:all]" in commit_message():  # サイト全体を直したとき：全ページを知らせる（2026年12月26日〜）
        urls = all_urls()
    elif event == "push":
        changed = set(changed_files(os.environ.get("BEFORE_SHA", ""), os.environ.get("GITHUB_SHA", "HEAD")))
        urls = [p["url"] for p in posts if p["src"] in changed]
    elif event in ("schedule", "workflow_dispatch") and (now.hour < 3 or event == "workflow_dispatch"):
        urls = [p["url"] for p in posts if today in (p["date"], p["updated"])]
    if urls and len(urls) < 50:
        urls += [SITE + "/blog/", SITE + "/en/blog/"]
    urls = sorted(set(urls))
    print(f"IndexNow: event={event} jst={now:%Y-%m-%d %H:%M} urls={len(urls)}")
    if not urls or not k:
        if not k:
            print("IndexNow key file not found in static/")
        return
    body = json.dumps({"host": "learning-planning.github.io", "key": k, "keyLocation": f"{SITE}/{k}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow:", r.status, *urls, sep="\n  ")
    except urllib.error.HTTPError as e:
        print("IndexNow HTTP error:", e.code, e.read()[:300])
    except Exception as e:
        print("IndexNow failed:", e)


if __name__ == "__main__":
    sys.exit(main())
