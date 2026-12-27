"""ホームページの毎日チェック（2026年12月28日、ご依頼）。

前回チェックしたあとに「変わったところ・増えたところ」だけを洗い出して、確かめる人（毎日の予定のタスクで動く Claude）に渡す。
一度チェックして変わっていない文は、もう一度は出さない。

    python3 .github/scripts/site_check.py report   # サイトを作り、前回からの差分と自動チェックの結果を .build/site-check/report.md に書く
    python3 .github/scripts/site_check.py mark     # いまの中身を「チェック済み」として、site-check ブランチに記録する

しくみ
- サイトは build.py で作る（GitHub Actions と同じ。ただし note の記事一覧と「なるほど」の回数はネットから読めないので比べない）。
- 各ページの本文を、段落・見出し・箇条書き・表のマスなどの「ブロック」に分け、文字のハッシュ（12けた）で前回と比べる。
  ヘッダー・メニュー・フッター・スクリプト・note の入れ替わり表示（.hp-note）・「なるほど」の回数（.nh-n）は比べない。
- 記録は site-check ブランチ（公開には使わないブランチ）に置く：checked.txt（チェック済みのブロックのハッシュ）、
  links.txt（確かめた外部リンクと、はじめて確かめた日）、state.json（最後にチェックしたコミットと日時）。
  main に記録を置かないのは、毎日の記録のたびにサイトの公開（GitHub Actions）が動かないようにするため。
- 自動で見るもの：サイト内のリンク切れ、英語版のない日本語ページ、構造化データ（JSON-LD）の壊れ、
  日付と曜日の食い違い、CLAUDE.md の「ことば選び」で使わないことば、日本語だけ／英語だけ変わったページ、
  変わったページの横はみ出し・スクリプトのエラー（Playwright があるとき）。
- 人（Claude）が見るもの：変わった・増えたブロックの誤字脱字、数字（件数・日付・合計）の食い違い、日英の内容のずれ、
  新しい外部リンクの行き先と、書いてある事実がリンク先と合っているか。
"""
import hashlib
import html.parser
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.parse
from datetime import date, datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = ROOT / "_site"
OUT = ROOT / ".build" / "site-check"
BRANCH = "site-check"
SITE_URL = "https://learning-planning.github.io"
JST = timezone(timedelta(hours=9))

BLOCK_TAGS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd", "td", "th", "figcaption", "caption",
              "blockquote", "summary", "pre", "div", "section", "article", "ul", "ol", "table", "tr", "br", "label", "button", "a"}
SKIP_TAGS = {"script", "style", "noscript", "svg", "template", "header", "footer", "nav", "iframe", "head", "select"}
SKIP_CLASS = re.compile(r"(^|\s)(hp-note|nh-n|nh-mark|skip|sr-only|visually-hidden)(\s|$)")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

# CLAUDE.md「ことば選び」「なるほどボタン」で使わないことば（見つかったら知らせる。外部の題名・引用のこともあるので、直すかは人が決める）
AVOID = ["つたない", "苦手な子", "苦手な人", "苦手な生徒", "勉強が苦手", "得意でない", "育ちきっていない", "ことばが苦手",
         "struggling learner", "struggle with words", "much younger child", "words were plain", "disliked history",
         "色をおくる", "色がとどき", "祈り", "祈る"]


def git(*a, check=True, cwd=ROOT):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"git {' '.join(a)} failed: {r.stderr.strip()}")
    return r.stdout


# ---------------------------------------------------------------- 本文をブロックに分ける
class Blocks(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []      # (tag, skip)
        self.buf = []
        self.blocks = []
        self.links = []      # (href, 文字)
        self.a = None        # いま読んでいるリンク [href, 文字の配列]

    def skipping(self):
        return any(s for _t, s in self.stack)

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if t and re.search(r"\w", t):
            self.blocks.append(t)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        skip = tag in SKIP_TAGS or bool(SKIP_CLASS.search(d.get("class") or "")) or "hidden" in d and tag != "input"
        if tag in BLOCK_TAGS and tag != "a":
            self.flush()
        if tag == "a" and not self.skipping() and not skip:
            self.a = [d.get("href") or "", []]
        if tag == "img" and not self.skipping() and d.get("alt"):
            self.blocks.append("［画像の説明］" + re.sub(r"\s+", " ", d["alt"]).strip())
        if tag not in VOID:
            self.stack.append((tag, skip))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):  # 閉じ忘れがあっても、対応する開きタグまで戻る
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag == "a" and self.a:
            self.links.append((self.a[0], re.sub(r"\s+", " ", "".join(self.a[1])).strip()))
            self.a = None
        if tag in BLOCK_TAGS and tag != "a":
            self.flush()

    def handle_data(self, data):
        if self.skipping():
            return
        self.buf.append(data)
        if self.a is not None:
            self.a[1].append(data)


def h12(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def pages():
    out = []
    for p in sorted(SITE.rglob("*.html")):
        rel = "/" + str(p.relative_to(SITE))
        if rel.startswith("/assets/") or re.search(r"/google[0-9a-f]+\.html$", rel):
            continue
        s = p.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s:  # 転送のためだけのページ
            continue
        out.append((rel, s))
    return out


def page_url(rel):
    return SITE_URL + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)


def scan():
    """ページごとのブロックとリンク。"""
    res = {}
    for rel, s in pages():
        b = Blocks()
        body = s.split("<body", 1)[-1]
        b.feed("<body" + body)
        b.flush()
        title = re.search(r"<title>(.*?)</title>", s, re.S)
        alt_en = re.search(r'hreflang="en" href="' + re.escape(SITE_URL) + r'([^"]+)"', s)
        alt_ja = re.search(r'hreflang="ja" href="' + re.escape(SITE_URL) + r'([^"]+)"', s)
        res[rel] = dict(title=html.unescape(title.group(1)) if title else rel, blocks=b.blocks, links=b.links, html=s,
                        alt_en=alt_en.group(1) if alt_en else None, alt_ja=alt_ja.group(1) if alt_ja else None)
    return res


# ---------------------------------------------------------------- 記録（site-check ブランチ）
def load_state():
    git("fetch", "-q", "origin", BRANCH, check=False)
    ref = "FETCH_HEAD" if git("rev-parse", "-q", "--verify", "FETCH_HEAD", check=False).strip() else None

    def show(name):
        if not ref:
            return None
        r = subprocess.run(["git", "show", f"{ref}:{name}"], cwd=ROOT, capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None
    checked = show("checked.txt")
    if checked is None:
        return None
    links = {}
    for line in (show("links.txt") or "").splitlines():
        if line.strip() and not line.startswith("#"):
            u, _, d = line.partition("\t")
            links[u] = d
    state = json.loads(show("state.json") or "{}")
    return dict(checked=set(checked.split()), links=links, state=state, parent=git("rev-parse", ref).strip())


def save_state(checked, links, state, parent):
    def blob(text):
        p = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=ROOT, input=text, capture_output=True, text=True, check=True)
        return p.stdout.strip()
    readme = ("# ホームページの毎日チェックの記録\n\n.github/scripts/site_check.py が書く記録です（公開には使いません）。\n"
              "- checked.txt：チェック済みの本文のブロックのハッシュ\n- links.txt：確かめた外部リンク（URL と、はじめて確かめた日）\n"
              "- state.json：最後にチェックしたコミットと日時\n")
    files = {"README.md": readme, "checked.txt": "\n".join(sorted(checked)) + "\n",
             "links.txt": "# URL<TAB>はじめて確かめた日\n" + "".join(f"{u}\t{d}\n" for u, d in sorted(links.items())),
             "state.json": json.dumps(state, ensure_ascii=False, indent=1) + "\n"}
    tree_in = "".join(f"100644 blob {blob(t)}\t{n}\n" for n, t in files.items())
    tree = subprocess.run(["git", "mktree"], cwd=ROOT, input=tree_in, capture_output=True, text=True, check=True).stdout.strip()
    msg = f"毎日チェックの記録（{state['checked_at']}、{state['commit'][:7]} まで）"
    args = ["git", "-c", "user.name=learning-planning", "-c", "user.email=learning-planning@users.noreply.github.com", "commit-tree", tree, "-m", msg]
    if parent:
        args[-2:-2] = ["-p", parent]
    commit = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    r = subprocess.run(["git", "-c", "push.negotiate=true", "push", "-q", "origin", f"{commit}:refs/heads/{BRANCH}"], cwd=ROOT,
                       capture_output=True, text=True, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    if r.returncode:
        raise SystemExit("記録を push できませんでした：" + r.stderr.strip())
    return commit


# ---------------------------------------------------------------- 自動チェック
def internal_exists(path):
    path = urllib.parse.unquote(path.split("#")[0].split("?")[0])
    if not path.startswith("/"):
        return True
    f = SITE / path.lstrip("/")
    if path.endswith("/"):
        f = f / "index.html"
    return f.exists()


def auto_checks(res, new_blocks, changed):
    issues = []
    for rel, r in res.items():
        for href, _t in r["links"]:
            if href.startswith(SITE_URL):
                href = href[len(SITE_URL):] or "/"
            if href.startswith("/") and not href.startswith("//") and not internal_exists(href):
                issues.append(("リンク切れ（サイト内）", rel, href))
        if not rel.startswith("/en/") and rel not in ("/404.html",) and 'content="noindex' not in r["html"]:
            if not r["alt_en"] or not internal_exists(r["alt_en"]):
                issues.append(("英語版のないページ", rel, r["alt_en"] or "hreflang=en なし"))
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', r["html"], re.S):
            try:
                json.loads(raw)
            except ValueError as e:
                issues.append(("構造化データ（JSON-LD）が壊れている", rel, str(e)[:80]))
    wd = "月火水木金土日"
    for rel, bl in new_blocks.items():
        for t in bl:
            for y, m, d, w in re.findall(r"(\d{4})年(\d{1,2})月(\d{1,2})日[（(]([月火水木金土日])[）)]", t):
                try:
                    real = wd[date(int(y), int(m), int(d)).weekday()]
                except ValueError:
                    issues.append(("ありえない日付", rel, f"{y}年{m}月{d}日"))
                    continue
                if real != w:
                    issues.append(("日付と曜日が合わない", rel, f"{y}年{m}月{d}日（{w}）→ 正しくは（{real}）"))
            for word in AVOID:
                if word.lower() in t.lower():
                    issues.append(("CLAUDE.md で使わないことば", rel, f"「{word}」：{t[:60]}"))
    # 日本語だけ・英語だけ変わったページ（片方に反映し忘れていないか）
    for rel in sorted(changed):
        r = res[rel]
        other = r["alt_en"] if not rel.startswith("/en/") else r["alt_ja"]
        if not other:
            continue
        orel = other + ("index.html" if other.endswith("/") else "")
        if orel in res and orel not in changed:
            issues.append(("片方の言語だけ変わったページ", rel, f"{orel} は変わっていません（反映し忘れでないか確かめる）"))
    return issues


def render_checks(paths):
    """変わったページを PC・スマホの幅で開き、横はみ出しとスクリプトのエラーを見る（Playwright があるとき）。"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None, "Playwright がないので、表示のチェックはしていません。"
    import functools
    import http.server
    import threading
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))
    handler.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    found = []
    try:
        with sync_playwright() as pw:
            exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
            b = pw.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else pw.chromium.launch(args=["--no-sandbox"])
            for w, h in ((1366, 657), (390, 664)):
                ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 600, has_touch=w < 600)
                pg = ctx.new_page()
                pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())  # 外のサイト・アクセス解析は読まない
                cur, errs = {"rel": None}, []
                pg.on("pageerror", lambda e: errs.append((cur["rel"], str(e))))
                for rel in paths:
                    cur["rel"] = rel
                    path = rel[:-len("index.html")] if rel.endswith("index.html") else rel
                    try:
                        pg.goto(base + path, wait_until="load", timeout=30000)
                        pg.wait_for_timeout(300)
                        over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
                    except Exception as e:  # 開けなかったページも知らせる
                        found.append((f"{w}px で開けない", rel, str(e)[:80]))
                        continue
                    if over > 1:
                        found.append((f"{w}px で横にはみ出す", rel, f"{over}px"))
                for rel, e in errs[:6]:
                    found.append((f"{w}px でスクリプトのエラー", rel or "?", e[:120]))
                ctx.close()
            b.close()
    finally:
        srv.shutdown()
    return found, None


# ---------------------------------------------------------------- report / mark
def build():
    env = dict(os.environ)
    env.pop("BUILD_DATE", None)  # 今日（日本時間）の日付で作る
    r = subprocess.run([sys.executable, str(ROOT / ".github/scripts/build.py")], cwd=ROOT, env=env, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("build.py が失敗しました：\n" + r.stderr[-3000:])


def ext_links(res):
    out = {}
    for rel, r in res.items():
        for href, text in r["links"]:
            if re.match(r"https?://", href) and not href.startswith(SITE_URL):
                out.setdefault(href, []).append((rel, text))
    return out


def ikey(issue):
    return h12("|".join(issue))


def report(args):
    if "--no-build" not in args:
        build()
    res = scan()
    st = load_state()
    OUT.mkdir(parents=True, exist_ok=True)
    head = git("rev-parse", "HEAD").strip()
    now = datetime.now(JST).strftime("%Y-%m-%d %H:%M")
    if st is None:
        (OUT / "report.md").write_text("# ホームページの毎日チェック\n\nまだ記録（site-check ブランチ）がありません。"
                                       "はじめに `python3 .github/scripts/site_check.py mark` で、いまの中身を基準として記録してください。\n", encoding="utf-8")
        print("no state yet; run mark first")
        return
    checked, seen_links, last = st["checked"], st["links"], st["state"]
    known = set(last.get("known_issues", []))
    new_blocks, new_pages = {}, []
    for rel, r in res.items():
        nb, seen = [], set()
        for t in r["blocks"]:
            k = h12(t)
            if k not in checked and k not in seen:
                nb.append(t)
                seen.add(k)
        if nb:
            new_blocks[rel] = nb
            if not any(h12(t) in checked for t in r["blocks"]):
                new_pages.append(rel)
    links = ext_links(res)
    new_links = {u: v for u, v in links.items() if u not in seen_links}
    changed = set(new_blocks)
    issues_all = auto_checks(res, new_blocks, changed)
    issues = [i for i in issues_all if ikey(i) not in known]  # 前に知らせて、まだ直していないもの（記録ずみ）は、くり返さない
    n_known = len(issues_all) - len(issues)
    rend, rend_note = render_checks(sorted(changed)) if changed else ([], None)
    commits = git("log", "--format=%h %ad %s", "--date=format:%m/%d %H:%M", f"{last.get('commit', head)}..HEAD", check=False).strip() if last.get("commit") else ""

    L = [f"# ホームページの毎日チェック（{now}）", "",
         f"- 前回のチェック：{last.get('checked_at', '—')}（コミット {last.get('commit', '')[:7]}）。今回：コミット {head[:7]}",
         f"- 変わった・増えたブロックのあるページ：{len(changed)}（うち新しいページ {len(new_pages)}）。新しい外部リンク：{len(new_links)}",
         f"- 自動チェックで見つかったこと：{len(issues) + len(rend or [])}", ""]
    if commits:
        L += ["## 前回からのコミット", "", "```", commits[:4000], "```", ""]
    L += ["## 自動チェック", ""]
    if issues or rend:
        L += [f"- **{k}**：`{p}` … {d}" for k, p, d in issues + (rend or [])]
    else:
        L.append("- 問題は見つかりませんでした。")
    if n_known:
        L.append(f"- （前に知らせて記録ずみのもの {n_known} 件は省略。state.json の known_issues）")
    if rend_note:
        L.append(f"- {rend_note}")
    L.append("")
    if new_links:
        L += ["## 新しい外部リンク（行き先と、書いてあることが合っているか確かめる）", ""]
        for u, where in sorted(new_links.items()):
            rel, text = where[0]
            more = f"（ほか {len(where) - 1} か所）" if len(where) > 1 else ""
            L.append(f"- {u}\n  - リンクの文字：「{text[:80]}」／ページ：`{rel}`{more}")
        L.append("")
    L += ["## 変わった・増えたブロック（誤字脱字・数字・日英のずれ・事実を確かめる）", ""]
    for rel in sorted(new_blocks, key=lambda r: (r.startswith("/en/"), r)):
        r = res[rel]
        bl = new_blocks[rel]
        L.append(f"### `{rel}` {'【新しいページ】' if rel in new_pages else ''}")
        L.append(f"{r['title']}　{page_url(rel)}")
        L.append("")
        for t in bl[:150]:
            L.append(f"- {t}")
        if len(bl) > 150:
            L.append(f"- …ほか {len(bl) - 150} ブロック（同じページの残りは、ページを開いて確かめる）")
        L.append("")
    (OUT / "report.md").write_text("\n".join(L), encoding="utf-8")
    (OUT / "report.json").write_text(json.dumps(dict(changed=sorted(changed), new_pages=new_pages, new_links=sorted(new_links),
                                                     issues=issues + (rend or []), head=head), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"pages changed {len(changed)} (new {len(new_pages)}), new external links {len(new_links)}, issues {len(issues) + len(rend or [])}")
    print("report:", OUT / "report.md")


def mark(args):
    if "--no-build" not in args:
        build()
    res = scan()
    st = load_state() or dict(checked=set(), links={}, state={}, parent=None)
    checked = {h12(t) for r in res.values() for t in r["blocks"]}
    today = datetime.now(JST).date().isoformat()
    links = {u: st["links"].get(u, today) for u in ext_links(res)}
    known = sorted({ikey(i) for i in auto_checks(res, {}, set())})  # いまある自動チェックの指摘（知らせたもの）は、次からくり返さない
    state = dict(commit=git("rev-parse", "HEAD").strip(), checked_at=datetime.now(JST).strftime("%Y-%m-%d %H:%M"),
                 pages=len(res), blocks=len(checked), links=len(links), known_issues=known)
    c = save_state(checked, links, state, st.get("parent"))
    print(f"recorded {len(checked)} blocks / {len(links)} links on {BRANCH} ({c[:7]})")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"report": report, "mark": mark}.get(cmd, lambda a: print(__doc__))(sys.argv[2:])
