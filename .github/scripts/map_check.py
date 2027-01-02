"""道徳教材つながりマップの毎日チェック（2027年1月2日、ご依頼）：載せている全部のリンクがたどれるか、まだ入れていない資料がないか。

    python3 .github/scripts/map_check.py run                  # 機械の確認（GitHub Actions の map-check.yml が毎日動かす。外のサイトにつながる所で）
    python3 .github/scripts/map_check.py report               # 結果を .build/map-check/report.md に書いて、そのまま表示する
    python3 .github/scripts/map_check.py decide 決めたこと.json  # 人（Claude）が確かめた結果を記録する

- 対象は公開しているページと同じ資料の一覧（moral_maps.files() の CSV）。教材を足せば、自動で対象に入る。
- 休止中・なくなった資料（stories/_hold.py の HOLD と、下の WATCH）も毎日開いて、戻ってきたら知らせる。
- まだ入れていない論文は、CiNii Research と J-STAGE（本文検索）を教材名で探し、前に見たことのないものだけを知らせる。
- 記録は map-check ブランチ（公開には使わない）：links.json・cands.json・state.json。
- サイト側への負担を小さくするため、同じサイトには1件ずつ、間をあけて開く。
- 自動の確認でつながらなくても、ふつうのブラウザでは開けることがある（外国や機械からの接続を断るサイト）。切れたと決めるのは、ブラウザで確かめてから。

決めたこと.json の形：{"links": {"<URL>": {"s": "ok"か"dead", "note": "…"}}, "cands": {"<キー>": {"d": "候補"か"入れない", "note": "…", "t": "題名", "maps": ["slug"]}}}
"""
import concurrent.futures as cf
import csv
import io
import json
import pathlib
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timedelta, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / ".build" / "map-check"
BRANCH = "map-check"
JST = timezone(timedelta(hours=9))
UA = "Mozilla/5.0 (compatible; LPI-MapCheck/1.0; +https://learning-planning.github.io/moral-maps/)"
GONE = re.compile(r"見つかりません|見つけることができません|公開停止|存在しません|移動または削除|404 ?not found|page not found", re.I)

# 教材名の書き方（CiNii・J-STAGE で探すことば）。教材を足したら、ここにも足す（ないときは知らせる）
NAMES = {
    "tejina": ["手品師"], "kabocha": ["かぼちゃのつる"], "uraniwa": ["裏庭でのできごと"], "nitsuu": ["二通の手紙"],
    "hashi": ["はしのうえのおおかみ", "はしの上のおおかみ"], "niwa": ["二わのことり", "二わの小とり"],
    "akaoni": ["ないた赤おに", "泣いた赤おに", "泣いた赤鬼"], "ehagaki": ["絵はがきと切手", "大きな絵はがき"], "hana": ["花さき山"],
    "ame": ["雨のバスていりゅう所で", "雨のバス停留所で"], "okaasan": ["お母さんのせいきゅう書", "ブラッドレーのせいきゅう書", "ブラッドレーの請求書"],
    "lorenzo": ["ロレンゾの友だち", "ロレンゾの友達"], "gin": ["銀のしょく台", "銀の燭台"], "ao": ["青の洞門"],
    "imouto": ["わたしのいもうと"], "tabi": ["足袋の季節"], "curtain": ["カーテンの向こう", "カーテンのむこう"],
}
# まだ載せていない資料で、サイトが年末年始の休止中だったもの（戻ったら中身を読んで、入れるかを決める）
_SW = "https://asp.schoolweb.ne.jp/2340010/download/document/"
_TK = "https://www.kyoiku-kensyu.metro.tokyo.lg.jp/08ojt/helpdesk/plans/sho/files/"
WATCH = {
    _SW + "456957": "lorenzo", _SW + "457237": "lorenzo", _SW + "10700424": "lorenzo", _SW + "456940": "gin",
    "https://edogawa.schoolweb.ne.jp/1310054/download/document/31499": "gin", _SW + "457234": "curtain", _SW + "456912": "curtain",
    _SW + "10810215": "hashi", _TK + "dou_h29_sho03_2.pdf": "akaoni",
}


def today():
    return datetime.now(JST).strftime("%Y-%m-%d")


# ---------------------------------------------------------------- 対象の資料
def documents():
    """公開しているページと同じ資料の一覧：{URL: [(slug, 番号, 題名)]} と、{slug: 題名の集まり}"""
    import moral_maps as MM
    urls, titles = defaultdict(list), defaultdict(set)
    for path, body in _files(MM):
        m = re.search(r"([\w-]+)-documents\.csv$", str(path))
        if not m:
            continue
        for r in csv.DictReader(io.StringIO((body.decode("utf-8") if isinstance(body, bytes) else body).lstrip("\ufeff"))):
            titles[m[1]].add(norm(r["題名"]))
            if r["URL"]:
                urls[r["URL"]].append((m[1], r["番号"], r["題名"]))
    return dict(urls), dict(titles)


def _files(MM):
    for f in MM.files("ja"):
        yield f[0], f[1]


def holds():
    """いまは開けないのでページに出していない資料：{URL: (slug, 題名)}"""
    import importlib
    from stories._hold import HOLD
    out = {}
    for k in HOLD:
        slug, _, i = k.partition(":")
        d = next((d for d in importlib.import_module("stories." + slug).DOCS if d["id"] == i), None)
        if d:
            out[d["url"]] = (slug, d["title"])
    return out


def norm(t):
    return re.sub(r"[\W_]+", "", t or "").lower()


# ---------------------------------------------------------------- 開いて確かめる
def _open(url, timeout=40, limit=60000, strict=True):
    p = urllib.parse.urlsplit(url)
    url = urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path, safe="/%:@!$&'()*+,;=~-._"), p.query, ""))
    ctx = ssl.create_default_context()
    if not strict:  # 古い暗号の設定のサイト（証明書は確かめる）
        ctx.set_ciphers("DEFAULT@SECLEVEL=1")
        ctx.options |= getattr(ssl, "OP_LEGACY_SERVER_CONNECT", 0x4)
    q = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*", "Accept-Language": "ja,en;q=0.5"})
    with urllib.request.urlopen(q, timeout=timeout, context=ctx) as r:
        return r.status, r.headers.get("Content-Type", ""), r.read(limit), r.geturl()


def probe(url):
    """(ok / dead / unsure, 理由)"""
    why = ""
    for n in range(2):
        try:
            code, ctype, body, final = _open(url, strict=n == 0)
            if code != 200:  # 202 などは、機械からの接続に確認を求めているだけで、中身は開けていない
                return "unsure", f"HTTP {code}（中身を確かめられない）"
            if "html" in ctype.lower():
                enc = re.search(rb"charset=[\"']?([\w-]+)", body[:3000])
                try:
                    text = body.decode(enc[1].decode() if enc else "utf-8", "replace")
                except LookupError:
                    text = body.decode("utf-8", "replace")
                t = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
                t = re.sub(r"\s+", " ", t[1]).strip() if t else ""
                if GONE.search(t):
                    return "dead", "ページの題が「" + t[:60] + "」"
                if re.search(r"\.pdf$", urllib.parse.urlsplit(url).path, re.I):
                    return "unsure", "PDF のはずが、ふつうのページが開く（" + t[:50] + "）"
            return "ok", str(code)
        except urllib.error.HTTPError as e:
            why = f"HTTP {e.code}"
            if e.code in (404, 410):
                return "dead", why
        except Exception as e:  # noqa: BLE001
            why = type(e).__name__ + " " + str(e)[:80]
        time.sleep(5)
    return "unsure", why


def probe_all(urls):
    by = defaultdict(list)
    for u in urls:
        by[urllib.parse.urlsplit(u).netloc].append(u)

    def host(us):
        out = {}
        for u in us:
            out[u] = probe(u)
            time.sleep(4 if "jst.go.jp" in u or "doi.org" in u or "meijitosho" in u else 1.5)
        return out
    res = {}
    with cf.ThreadPoolExecutor(16) as ex:
        for r in ex.map(host, by.values()):
            res.update(r)
    return res


# ---------------------------------------------------------------- まだ入れていない論文
def search(name):
    """[(キー, 題名, URL, 年, 掲載誌, どこで)]。つながらなかったら例外"""
    q = urllib.parse.quote(name)
    out = []
    for start in (1, 201):
        j = json.loads(_open(f"https://cir.nii.ac.jp/opensearch/all?q={q}&format=json&count=200&start={start}&lang=ja", limit=-1)[2])
        items = j.get("items") or []
        for x in items:
            u = x.get("@id") or (x.get("link") or {}).get("@id", "")
            out.append((u, x.get("title", ""), u, str(x.get("prism:publicationDate", ""))[:10], x.get("prism:publicationName", ""), "CiNii"))
        if len(items) < 200:
            break
        time.sleep(3)
    time.sleep(3)
    for field in ("article", "text"):
        xml = _open(f"https://api.jstage.jst.go.jp/searchapi/do?service=3&{field}={q}&count=1000", limit=-1)[2]
        root = ET.fromstring(xml)
        for e in root.iter():
            if not e.tag.endswith("}entry"):
                continue

            def g(tag, sub="ja"):
                for c in e:
                    if c.tag.endswith("}" + tag):
                        k = next((s for s in c if s.tag.endswith("}" + sub)), None)
                        return ((k.text if k is not None else c.text) or "").strip()
                return ""
            doi = g("doi")
            u = g("article_link") or ("https://doi.org/" + doi if doi else "")
            out.append((("doi:" + doi.lower()) if doi else u, g("article_title"), u, g("pubyear"), g("material_title"), "J-STAGE"))
        time.sleep(3)
    return [x for x in out if x[0] and x[1]]


# ---------------------------------------------------------------- 記録（map-check ブランチ）
def git(*a, **k):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, **k)


def load():
    git("fetch", "-q", "--depth=1", "origin", f"+refs/heads/{BRANCH}:refs/map-check/last")
    ref = git("rev-parse", "-q", "--verify", "refs/map-check/last").stdout.strip()

    def show(n):
        r = git("show", f"{ref}:{n}") if ref else None
        return json.loads(r.stdout) if r and r.returncode == 0 else {}
    return dict(links=show("links.json"), cands=show("cands.json"), state=show("state.json"), parent=ref)


def save(d, msg):
    def blob(t):
        return git("hash-object", "-w", "--stdin", input=t, check=True).stdout.strip()
    J = lambda x: json.dumps(x, ensure_ascii=False, indent=0, sort_keys=True) + "\n"  # noqa: E731
    fs = {"README.md": "# 道徳教材つながりマップの毎日チェックの記録\n\n.github/scripts/map_check.py が書く記録です（公開には使いません）。\n",
          "links.json": J(d["links"]), "cands.json": J(d["cands"]), "state.json": J(d["state"])}
    tree = git("mktree", input="".join(f"100644 blob {blob(t)}\t{n}\n" for n, t in fs.items()), check=True).stdout.strip()
    a = ["-c", "user.name=learning-planning", "-c", "user.email=learning-planning@users.noreply.github.com", "commit-tree", tree]
    if d["parent"]:
        a += ["-p", d["parent"]]
    c = git(*a, "-m", msg, check=True).stdout.strip()
    r = git("push", "-q", "origin", f"{c}:refs/heads/{BRANCH}")
    if r.returncode:
        raise SystemExit("記録を push できませんでした：" + r.stderr.strip())


# ---------------------------------------------------------------- 3つの動き
def run():
    d, now = load(), today()
    urls, titles = documents()
    hold = holds()
    res = probe_all(list(dict.fromkeys([*urls, *hold, *WATCH])))
    time.sleep(90)  # 混みあって断られただけのことがあるので、間をあけてもう一度
    res.update(probe_all([u for u, (s, _) in res.items() if s == "unsure"]))
    links = {}
    for u, (s, why) in res.items():
        old = d["links"].get(u, {})
        links[u] = dict(s=s, why=why, since=old.get("since", now) if old.get("s") == s else now, **({"man": old["man"]} if "man" in old else {}))
    cands, first, fails = d["cands"], not d["cands"], []
    known = {u.rstrip("/") for u in [*urls, *hold, *WATCH]}
    for slug, names in NAMES.items():
        for n in names:
            try:
                for key, title, u, year, mag, src in search(n):
                    if u.rstrip("/") in known or norm(title) in titles.get(slug, ()):
                        continue
                    c = cands.setdefault(key, dict(t=title, u=u, y=year, m=mag, src=src, maps=[], first=now, d="基準" if first else ""))
                    if slug not in c["maps"]:
                        c["maps"].append(slug)
            except Exception as e:  # noqa: BLE001
                fails.append(f"{n}：{type(e).__name__} {str(e)[:80]}")
    d.update(links=links, cands=cands)
    d["state"].update(checked_at=datetime.now(JST).strftime("%Y-%m-%d %H:%M"), search_fails=fails, docs=sum(map(len, urls.values())), urls=len(urls))
    save(d, f"自動の確認（{d['state']['checked_at']}）")
    report(d)


def report(d=None):
    d = d or load()
    if not d["state"]:
        return print("まだ記録がありません")
    urls, _ = documents()
    hold, L, now = holds(), d["links"], datetime.now(JST).date()
    o = [f"# 道徳教材つながりマップの毎日チェック（自動の確認：{d['state'].get('checked_at')}）", ""]

    def fresh(x, days=7):  # ブラウザで確かめた記録が新しく、自動の結果もそのときから変わっていない
        m = x.get("man")
        return m and m["auto"] == x["s"] and (now - datetime.strptime(m["at"], "%Y-%m-%d").date()).days < days
    ok = sum(L.get(u, {}).get("s") == "ok" for u in urls)
    man = [u for u in urls if L.get(u, {}).get("s") not in ("ok", None) and fresh(L[u]) and L[u]["man"]["s"] == "ok"]
    dead = [u for u in urls if L.get(u, {}).get("s") not in ("ok", None) and fresh(L[u]) and L[u]["man"]["s"] == "dead"]
    todo = [u for u in urls if u not in man and u not in dead and L.get(u, {}).get("s") != "ok"]
    o += [f"- 載せている資料 のべ{sum(map(len, urls.values()))}件・リンク{len(urls)}本：自動で開けた {ok}、7日以内にブラウザで確かめた {len(man)}、切れている（確かめ済み）{len(dead)}、ブラウザでの確認が必要 {len(todo)}", ""]

    def line(u):
        x = L.get(u, {})
        who = "／".join(f"{s} No.{n}「{t[:40]}」" for s, n, t in urls.get(u, []))
        m = x.get("man")
        return f"- {who}\n  {u}\n  自動：{x.get('s', 'まだ見ていない')} {x.get('why', '')}（{x.get('since', '')}から）" + (f"／前の確認 {m['at']}：{m['s']} {m.get('note', '')}" if m else "")
    o += ["## ブラウザで確かめるリンク", *(map(line, todo) if todo else ["なし"]), ""]
    o += ["## 切れている（ブラウザで確かめ済み・判断待ち）", *(map(line, dead) if dead else ["なし"]), ""]
    back = [(u, *hold[u]) for u in hold if L.get(u, {}).get("s") == "ok"] + [(u, s, "まだ載せていない資料") for u, s in WATCH.items() if L.get(u, {}).get("s") == "ok"]
    back = [b for b in back if not (L[b[0]].get("man") or {}).get("note")]
    o += ["## 開けるようになった資料（ページにまだ出していない）", *([f"- {s}「{t[:50]}」 {u}" for u, s, t in back] or ["なし"]), ""]
    new = [(k, c) for k, c in d["cands"].items() if not c.get("d")]
    o += ["## 新しく見つかった論文（まだ見ていない）", *([f"- [{k}] {'・'.join(c['maps'])}「{c['t']}」{c.get('m', '')} {c.get('y', '')}（{c.get('src', '')}） {c['u']}" for k, c in new] or ["なし"]), ""]
    o += ["## 入れる候補（知らせ済み・お返事待ち）", *([f"- [{k}] {'・'.join(c['maps'])}「{c['t']}」{c.get('note', '')} {c.get('u', '')}" for k, c in d["cands"].items() if c.get("d") == "候補"] or ["なし"]), ""]
    import moral_maps as MM
    miss = {re.search(r"([\w-]+)-documents", str(p))[1] for p, _ in _files(MM) if "-documents" in str(p)} - set(NAMES)
    if miss:
        o += [f"- NAMES に教材名がない：{sorted(miss)}", ""]
    if d["state"].get("search_fails"):
        o += ["## 検索できなかったことば", *("- " + x for x in d["state"]["search_fails"]), ""]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.md").write_text("\n".join(o), encoding="utf-8")
    print("\n".join(o))


def decide(path):
    d, j, now = load(), json.loads(pathlib.Path(path).read_text(encoding="utf-8")), today()
    for u, v in j.get("links", {}).items():
        x = d["links"].setdefault(u, dict(s="unsure", why="", since=now))
        x["man"] = dict(at=now, auto=x["s"], s=v["s"], note=v.get("note", ""))
    for k, v in j.get("cands", {}).items():
        c = d["cands"].setdefault(k, dict(t=v.get("t", ""), u=k, src="ウェブ検索", maps=v.get("maps", []), first=now))
        c.update(d=v["d"], note=v.get("note", ""), at=now)
    save(d, f"確かめた結果（{now}）")
    print("記録しました")


if __name__ == "__main__":
    a = sys.argv[1:]
    {"run": run, "report": report, "decide": lambda: decide(a[1])}[a[0]]()
