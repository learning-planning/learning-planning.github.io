"""AI の検索・回答サービス（Google の AI による概要・AI モード、ChatGPT 検索、Claude、Perplexity、Copilot など）に、
サイトの中身を正しく読み取ってもらうためのしくみ（2026年12月26日、ご依頼）。ページの見た目は変えない。

1) enrich()：各ページの構造化データ（JSON-LD）に「このページ自身」の情報（WebPage など）を足し、
   サイト（WebSite）・研究所（Organization）・パンくず・日英の翻訳ページ・ページの主題（記事・人・FAQ など）を @id でつなぐ。
2) write_files()：
   - /llms.txt …… サイトの案内（研究所の概要と、全ページの一覧・説明）。日英。
   - /llms-full.txt（日本語）・/en/llms-full.txt（英語）…… 全ページの本文を、そのまま文字（Markdown）にしたもの。
     論文のつながりマップのように、絵（canvas）で見せている中身も文字にして入れる。
   - /robots.txt …… 検索エンジンと AI の検索・回答サービスを、すべてのページで歓迎する。
注意：検索のためだけの「隠しテキスト」は Google などの規約違反になる。ここで足すものは、すべてページに見えている内容から作り、
ページに書いていないことは書かない。
"""
import json
import re

try:  # 全文ファイル（llms-full.txt）を作る部品。GitHub Actions では workflow で入れる。入っていないときは全文ファイルだけ作らない
    from bs4 import BeautifulSoup
    from markdownify import markdownify
except ImportError:  # pragma: no cover
    BeautifulSoup = markdownify = None

SITE = "https://learning-planning.github.io"
ORG_ID = SITE + "/#org"
WEBSITE_ID = SITE + "/#website"
WEBPAGE_TYPES = {"WebPage", "CollectionPage", "FAQPage", "AboutPage", "ContactPage", "ProfilePage", "ItemPage"}
PAGES = []  # llms-full.txt 用：(lang, path, title, desc, body, alt)


def _url(path):
    return SITE + path


def _page_type(path, lds):
    p = path.replace("/en/", "/")
    if p in ("/about.html", "/members.html"):
        return "AboutPage"
    if p == "/contact.html":
        return "ContactPage"
    if p.startswith("/blog/category/") or p in ("/blog/", "/publications.html"):
        return "CollectionPage"
    return "WebPage"


def _types(d):
    t = d.get("@type")
    return set(t) if isinstance(t, list) else {t}


def enrich(lang, path, title, desc, alt, crumbs, image_url, lds):
    """page() から呼ぶ。lds（そのページの構造化データのリスト）を、その場で書き足す。"""
    page_url = _url(path)
    pid = page_url + "#webpage"
    main = None
    persons, article, howto = [], None, None
    for d in lds:
        ts = _types(d)
        if "WebSite" in ts:  # サイト全体（トップページ）。日英で同じひとつのサイトとして扱う
            d.update({"@id": WEBSITE_ID, "url": SITE + "/", "inLanguage": ["ja", "en"], "publisher": {"@id": ORG_ID}})
            d.setdefault("alternateName", ["Learning Planning Institute", "ラーニング・プランニング研究所"])
        elif "BreadcrumbList" in ts:
            d["@id"] = page_url + "#breadcrumb"
        elif "BlogPosting" in ts:
            d["@id"] = page_url + "#article"
            d["mainEntityOfPage"] = {"@id": pid}
            article = d
        elif "HowTo" in ts:
            d.setdefault("@id", page_url + "#howto")
            howto = d
        elif "Person" in ts:
            persons.append(d)
        elif ts & WEBPAGE_TYPES and main is None and d.get("url", page_url) == page_url:
            main = d
    if main is None:
        main = {"@context": "https://schema.org", "@type": _page_type(path, lds)}
        lds.insert(0, main)
    main["@id"] = pid
    main.setdefault("url", page_url)
    main.setdefault("name", title)
    if desc:
        main.setdefault("description", desc)
    main.setdefault("inLanguage", lang)
    part = main.get("isPartOf")
    if not part:
        main["isPartOf"] = {"@id": WEBSITE_ID}
    elif part != {"@id": WEBSITE_ID}:
        main["isPartOf"] = [part, {"@id": WEBSITE_ID}]
    main.setdefault("publisher", {"@id": ORG_ID})
    p = path.replace("/en/", "/")
    if p in ("/", "/about.html", "/members.html", "/contact.html", "/projects.html", "/policy.html"):
        main.setdefault("about", {"@id": ORG_ID})
    if image_url:
        main.setdefault("primaryImageOfPage", {"@type": "ImageObject", "url": image_url})
    if crumbs:
        main["breadcrumb"] = {"@id": page_url + "#breadcrumb"}
    if alt:  # 日本語版と英語版は、同じ中身の翻訳どうし
        main["workTranslation" if lang == "ja" else "translationOfWork"] = {"@id": _url(alt) + "#webpage"}
    if p == "/":
        main.setdefault("mainEntity", {"@id": ORG_ID})
    elif article is not None:
        main.setdefault("mainEntity", {"@id": article["@id"]})
    elif howto is not None:
        main.setdefault("mainEntity", {"@id": howto["@id"]})
    elif persons:
        main.setdefault("mainEntity", [{"@id": x["@id"]} for x in persons if x.get("@id")])
    return lds


def register(lang, path, title, desc, body, alt):
    PAGES.append((lang, path, title, desc, body, alt))


# ------------------------------------------------------------------ llms.txt / llms-full.txt
DROP = ["script", "style", "noscript", "svg", "button", "form", "iframe", "template", "canvas", "input", "select", "textarea"]
DROP_CSS = [".ph-logo", "nav.crumb", ".skip", '[aria-hidden="true"]', ".nr-dots", ".nr-count", ".nr-bar", ".hero-shapes",
            ".rmap-ctrl", ".rmap-legend", ".rmap-toast", ".rmap-go", ".rs-views", ".sendc", ".share",
            ".hp-box", ".rmap", ".rmap-below"]  # トップのブログ・note・X の入れ替わり表示（ブログの記事は全文をあとに入れる。note・X は外部の投稿）
BLOCKS = ["div", "section", "article", "aside", "header", "footer", "figure", "figcaption", "dl", "dt", "dd", "nav", "main"]
BR = "\u2063BR\u2063"  # ブロックの区切りの目印（あとで空行にする）


def _short_title(title):
    """「出版情報｜一般社団法人…」→「出版情報」。法人名だけのページ（トップ）はそのまま。"""
    for sep in ("｜", " | "):
        if sep in title:
            head, tail = title.rsplit(sep, 1)
            if ("研究所" in tail or "Institute" in tail) and head.strip():
                return head.strip()
    return title


def _md(body, extra=""):
    soup = BeautifulSoup(body, "html.parser")
    for tag in soup(DROP):
        tag.decompose()
    for sel in DROP_CSS:
        for tag in soup.select(sel):
            tag.decompose()
    for sp in soup.select("span.en"):  # 見出しの上の小さな英字（飾り）
        nxt = sp.find_next_sibling()
        if nxt is not None and nxt.name in ("h1", "h2", "h3"):
            sp.decompose()
    for img in soup.find_all("img"):
        a = (img.get("alt") or "").strip()
        img.replace_with(f"（画像：{a}）" if a and re.search(r"[ぁ-んァ-ン一-龥]", a) else (f"(Image: {a})" if a else ""))
    for a in soup.find_all("a", href=True):
        h = a["href"]
        if h.startswith("/"):
            a["href"] = h = SITE + h
        if h.startswith("#"):
            a.unwrap()
        elif a.find(BLOCKS + ["p", "h2", "h3", "h4", "ul", "ol", "li"]):  # カード全体がリンクのとき：中身を出し、最後にリンクを1行
            a.name = "div"
            del a["href"]
            link = soup.new_tag("p")
            inner = soup.new_tag("a", href=h)
            inner.string = "→ " + h
            link.append(inner)
            a.append(link)
    for h in soup.find_all(["h1", "h2", "h3", "h4", "h5"]):  # ページの題を # にするので、本文の見出しは1段下げる
        h.name = "h" + str(int(h.name[1]) + 1)
    for b in soup.find_all(BLOCKS):
        b.insert_before(BR)
        b.insert_after(BR)
    text = markdownify(str(soup), heading_style="ATX", bullets="-", strip=["span", "div", "section", "article", "aside", "header",
                                                                         "figure", "figcaption", "small", "time", "dl"])
    text = text.replace(BR, "\n\n")
    text = re.sub(r"\n[ \t]+", "\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text + (("\n\n" + extra) if extra else "")


def _map_text(lang, research):
    """論文のつながりマップ（canvas の絵）の中身を、文字にする。2本以上の論文に出てくるキーワードと、その論文。"""
    data = research.map_data(lang)
    papers = {p["id"]: p for p in data["papers"]}
    rows = []
    for k, kw in data["keywords"].items():
        ps = sorted([p for p in data["papers"] if p["kw"].get(k)], key=lambda p: -p["kw"][k])
        if len(ps) < 2:
            continue
        if lang == "ja":
            rows.append(f'- 「{kw["label"]}」：' + "、".join(f'{p["short"]}（{p["year"]}年、{p["kw"][k]}回）' for p in ps))
        else:
            rows.append(f'- "{kw["label"]}": ' + "; ".join(f'{p["short"]} ({p["year"]}, {p["kw"][k]}×)' for p in ps))
    head = ("## マップに描かれているつながり（キーワードと、そのことばが出てくる論文・回数）" if lang == "ja"
            else "## The links drawn on the map (each keyword, the papers that use it, and how often)")
    plist = "\n".join(f'- {p["short"]}：{p["title"]}（{p["journal"]}、{p["year"]}年）' if lang == "ja"
                      else f'- {p["short"]}: {p["title"]} ({p["journal"]}, {p["year"]})' for p in papers.values())
    phead = "## マップの論文" if lang == "ja" else "## Papers on the map"
    return f"{phead}\n\n{plist}\n\n{head}\n\n" + "\n".join(rows)


ORDER = ["/", "/why-image", "/about.html", "/members.html", "/projects.html", "/howto.html", "/publications.html",
         "/research.html", "/research-map.html", "/blog/", "/faq.html", "/contact.html", "/policy.html"]


def _rank(path):
    p = path.replace("/en/", "/") if path.startswith("/en/") else path
    if p == "/en/":
        p = "/"
    for i, o in enumerate(ORDER):
        if p == o or (o.endswith("/") and o != "/" and p.startswith(o)) or (not o.endswith((".html", "/")) and p.startswith(o)):
            return i
    return len(ORDER)


def _sorted(lang):
    ps = [x for x in PAGES if x[0] == lang and "/blog/category/" not in x[1]]
    return sorted(ps, key=lambda x: (_rank(x[1]), x[1].count("/"), PAGES.index(x)))


def write_files(OUT, C, research):
    UI = C.UI
    full = {}
    for lang in (("ja", "en") if BeautifulSoup else ()):
        L = UI[lang]
        parts = []
        if lang == "ja":
            parts.append(f"# {C.ORG_JA}（{C.ORG_EN}）— 全ページの本文\n\n"
                         f"> {L['org_desc']}\n\n"
                         f"このファイルは、{SITE}/ の日本語の全ページの本文を、そのまま文字（Markdown）にしたものです。"
                         "絵で見せている「論文のつながりマップ」の中身も文字にしています。英語版は " + SITE + "/en/llms-full.txt 。")
        else:
            parts.append(f"# {C.ORG_EN} ({C.ORG_JA}) — full text of every page\n\n"
                         f"> {L['org_desc']}\n\n"
                         f"This file holds the text of every English page of {SITE}/en/ as plain Markdown, including the contents of the "
                         "Research Map, which the site shows as a drawing. The Japanese version is " + SITE + "/llms-full.txt.")
        for _, path, title, desc, body, alt in _sorted(lang):
            extra = _map_text(lang, research) if path.endswith("research-map.html") else ""
            parts.append(f"---\n\n# {_short_title(title)}\n\nURL: {_url(path)}\n\n{desc}\n\n{_md(body, extra)}")
        full[lang] = "\n\n".join(parts) + "\n"
    if full:
        (OUT / "llms-full.txt").write_text(full["ja"], encoding="utf-8")
        (OUT / "en").mkdir(exist_ok=True)
        (OUT / "en" / "llms-full.txt").write_text(full["en"], encoding="utf-8")
    else:
        print("llms-full.txt: skipped (beautifulsoup4 / markdownify not installed)")

    # llms.txt：サイトの案内（https://llmstxt.org/ の形）
    def lines(lang, blog):
        out = []
        for _, path, title, desc, body, alt in _sorted(lang):
            is_post = "/blog/" in path and not path.endswith("/blog/")
            if is_post != blog:
                continue
            out.append(f"- [{_short_title(title)}]({_url(path)}): {desc}")
        return "\n".join(out)

    n_books, n_papers = len(C.BOOKS), len(research.PAPERS)
    fulltext = (f"- 全ページの本文 ／ Full text: [日本語]({SITE}/llms-full.txt) ・ [English]({SITE}/en/llms-full.txt)\n" if full else "")
    txt = f"""# {C.ORG_JA}（{C.ORG_EN}）

> {UI["ja"]["org_desc"]}
> {UI["en"]["org_desc"]}

- 所在地：茨城県潮来市 ／ Location: Itako, Ibaraki, Japan
- 設立：2026年4月18日 ／ Founded: 18 April 2026
- 「茨城大学発ベンチャー」称号（国立大学法人茨城大学、2026年11月16日）／ Awarded the title "Ibaraki University Venture" (16 Nov 2026)
- 「色と形」：ことばになる前の頭の中のイメージを、色（気持ち・感情）と形（知識・経験）で描き、ことばで説明する学びの手法。打越正貴・宮本浩紀（茨城大学）が開発。
  Color & Shape: a learning method in which people draw the images in their minds with colors (feelings) and shapes (knowledge and experience), then put them into words. Developed by Masaki Uchikoshi and Hiroki Miyamoto (Ibaraki University).
- 書籍 {n_books} 冊（英語版『Color & Shape』を含む）、理事の論文 {n_papers} 本を紹介 ／ {n_books} books (including the English edition, Color & Shape) and {n_papers} research papers by our board members
{fulltext}- お問い合わせ ／ Contact: {SITE}/contact.html ・ {SITE}/en/contact.html

## 日本語のページ

{lines("ja", False)}

## English pages

{lines("en", False)}

## ブログ（日本語）

{lines("ja", True)}

## Blog (English)

{lines("en", True)}
"""
    (OUT / "llms.txt").write_text(txt, encoding="utf-8")
    return {k: len(v) for k, v in full.items()} | {"llms": len(txt)}


ROBOTS = """# {org}
# Search engines and AI search / answer services are welcome on every page.
# Guide for AI: {site}/llms.txt (full text: {site}/llms-full.txt, {site}/en/llms-full.txt)

User-agent: *
Allow: /

# AI search and answer services (listed so that they are explicitly allowed)
User-agent: Googlebot
User-agent: Bingbot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: DuckAssistBot
User-agent: Applebot
Allow: /

Sitemap: {site}/sitemap.xml
"""


def robots(org_en):
    return ROBOTS.format(org=org_en, site=SITE)
