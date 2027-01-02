#!/usr/bin/env python3
"""一般社団法人ラーニング・プランニング研究所 公式サイトの生成スクリプト。

GitHub Actions が公開のたびに実行し、_site/ に完成したサイトを書き出します。
  - 日本語ページ（/）と英語ページ（/en/）
  - ブログ（content/blog/ja, content/blog/en の .md ファイル）
      * 日付が「今日（日本時間）」以前の記事だけを公開します。未来の日付の記事は、その日になると自動で公開されます。
  - note の新着記事、RSSフィード、サイトマップ、robots.txt
ページの文章は content.py、記事は content/blog/ にあります。
手元で試すとき: python3 .github/scripts/build.py   （BUILD_DATE=2026-12-31 で日付を指定可）
"""
import html
import json
import math
import os
import re
import shutil
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime, parsedate_to_datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402
import ai_ready as AI  # noqa: E402  AI の検索・回答サービス向けのしくみ（2026年12月26日）
import hashlib  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "_site"
SITE = C.SITE_URL
JST = timezone(timedelta(hours=9))
TODAY = date.fromisoformat(os.environ["BUILD_DATE"]) if os.environ.get("BUILD_DATE") else datetime.now(JST).date()
PER_PAGE = 30

# ------------------------------------------------------------------ text helpers
def esc(s):
    return html.escape(str(s), quote=True)

HIRA = re.compile(r"[ぁ-ゟ]")
KATA = re.compile(r"[゠-ヿｦ-ﾟ]")
KANJI = re.compile(r"[一-鿿々〆]")
OPEN = "「『（〈《【〔(“"
CLOSE = "、。，．・：！？!?）」』】〕〉》”"
NOSTART = "、。，．・：！？!?）」』】〕〉》”―—…‥ー々"
PARTICLE = "のをにがはでとへもやかてなるうたば"  # 漢字＋ひらがな1字＋漢字で、このひらがなのときだけ区切る（ほかは送りがな：「使い方」「受け取り」「問い合わせ」を切らない。12/31）
BRACKET_CLOSE = "）」』】〕〉》”"
PREFIX = "おご"  # ていねいの「お」「ご」（サイトの文では、漢字の前の「お」「ご」はすべてこの使い方。2026年12月31日に確かめた）
PROTECT = ["一般社団法人", "ラーニング・プランニング研究所", "茨城大学発ベンチャー", "茨大発ベンチャー", "色と形",
           "打越正貴", "宮本浩紀", "成井紀英", "今泉友里", "佐川泰弘", "見える化", "主体的・対話的で深い学び",
           "国立大学法人", "茨城大学", "安土桃山", "代表理事", "授業づくり", "思い描く", "思い起こ"]


def jp(s):
    """日本語の文を、自然な位置（文節の切れ目）でだけ改行されるように <wbr> を入れて返す。"""
    s = str(s)
    marks = {}
    for i, w in enumerate(PROTECT):
        if w in s:
            key = chr(0xE000 + i)
            marks[key] = w
            s = s.replace(w, key)
    out = []
    for i, ch in enumerate(s):
        if i:
            a = s[i - 1]
            brk = False
            if a in BRACKET_CLOSE and HIRA.match(ch):
                brk = False  # 「表す」へ・「色と形」の：閉じかっこと、続く助詞の間では改行しない（2026年12月31日）
            elif a in CLOSE and ch not in CLOSE:
                brk = True
            elif ch in OPEN and a not in OPEN:
                brk = True
            elif a == "を" and (HIRA.match(ch) or KATA.match(ch) or KANJI.match(ch)):
                brk = True   # 「ことばを｜ひきだす」：「を」のあとはいつも区切れる（2026年12月31日）
            elif a == "は" and HIRA.match(ch) and i >= 2 and KANJI.match(s[i - 2]):
                brk = True   # 「命は｜いろんな」：漢字＋「は」のあとのひらがなの前で区切る（2027年1月1日）
            elif a in "―—" and ch not in "―—" and ch not in NOSTART and not ch.isspace():
                brk = True   # 「――｜丸い形」：ダッシュのあとで区切れる（2027年1月1日）
                # 空白の前には入れない（「― 」の空白の前に <wbr> を入れると、Chrome 158 で見出しの text-wrap:balance がページごと落ちた）
            elif a in PREFIX and KANJI.match(ch):
                brk = False  # 「お気軽」「ご相談」：ていねいの「お」「ご」と、続く漢字の間では改行しない（2026年12月31日、ご依頼「お｜気軽に」）
            elif HIRA.match(a) and ch in PREFIX and i + 1 < len(s) and KANJI.match(s[i + 1]):
                brk = True   # 「どうぞ｜お気軽に」「に｜ご相談」：助詞などのひらがなと「お」「ご」の間で区切る
            elif HIRA.match(a) and KANJI.match(ch) and i >= 2 and KANJI.match(s[i - 2]) and a not in PARTICLE:
                brk = False  # 送りがな（「使い｜方」「受け｜取り」「問い｜合わせ」を切らない。2026年12月31日）
            elif HIRA.match(a) and (KANJI.match(ch) or KATA.match(ch) or ch in marks or ch.isascii() and ch.isalnum()):
                brk = True
            elif KANJI.match(a) and KATA.match(ch):
                brk = True
            elif (a in marks) and (HIRA.match(ch) is None) and ch not in CLOSE:
                brk = True
            if brk and ch in NOSTART:
                brk = False  # 「・」「ー」はカタカナの範囲にも入るため、漢字のあとでも改行位置を作らない（2026年12月5日修正）
            if brk:
                out.append("\x00")
            elif (a in OPEN and ch not in OPEN and ch not in NOSTART and not ch.isspace()
                  and (i + 1 >= len(s) or s[i + 1] not in NOSTART)):
                # 開きかっこ「（ が行末に1つだけ残らないように、次の1文字と <span class="nw"> で結ぶ（2027年1月1日、
                # ご依頼「最初の鍵括弧だけが残ってる」。スマホの Safari で、切れ目のない長い語句が途中で折り返されたとき）
                out.insert(len(out) - 1, "\x01")
                out.append(ch)
                out.append("\x02")
                continue
            elif ch in NOSTART and a not in NOSTART:
                # 行頭に来てはいけない記号（、。・ー など）は、直前の1文字と一緒に <span class="nw">（折り返さない）で包む。
                # 以前は見えない文字 U+2060 を入れていたが、検索エンジンや AI が読む文字に混ざる（「イメ」と「ージ」の間に入る）ため
                # 2026年12月5日にやめた。CSS の line-break:strict だけでは、見出しの word-break:auto-phrase で「・」が行頭に来ることがあった。
                k = len(out) - 1
                # 「74号、」「60分。」：数字と単位のあとに記号が来るときは、数字ごとまとめる（「74｜号、」と切れないように。12/31）
                j = k if out[k].isdigit() else (k - 1 if out[k] in "年月日回件人分秒歳色本枚字冊号頁点種割%％" else -1)
                if j >= 0 and out[j].isdigit():
                    while j > 0 and k - j < 8 and (out[j - 1].isdigit() or out[j - 1] in ",.，．"):
                        j -= 1
                    k = j
                if k > 0 and out[k - 1] in OPEN:
                    k -= 1  # 「（例）」「「色と形」」：開きかっこも同じまとまりに（2027年1月1日）
                out.insert(k, "\x01")
                out.append(ch)
                out.append("\x02")
                continue
        out.append(ch)
    s = "".join(out)
    for k, w in marks.items():
        s = s.replace(k, w)
    out = esc(s).replace("\x00", "<wbr>").replace("\x01", '<span class="nw">').replace("\x02", "</span>")
    # <span class="nw"> を入れたときは全体を1つの <span> で包む。ボタンなど display:flex の中で、
    # 文の切れ端がばらばらの要素として並び、すき間が空くのを防ぐ（2026年12月5日）
    return f'<span class="jt">{out}</span>' if "\x01" in s else out


# ------------------------------------------------------------------ 日本語の行の区切り（2026年12月31日、ご依頼）
# 「お｜気軽に」のように1文字だけ行末に残る・ことばの途中で切れる、を人の目で見て自然な位置に直す。
# 日本語ページの <main> の文字に、仕上げとして次の3つを入れる（見た目の文字は変えない）：
#  1. 文節の切れ目に <wbr>（jp() と同じ決まり。見出しなど word-break:keep-all の所では、ここでだけ改行される）
#  2. 切れると変なことばを <jp-n>（折り返さない）で包む：人名・法人名などの PROTECT、「お気軽」「ご相談」のような「お」「ご」＋漢字
#  3. 段落・見出し・表のマスなどの最後の4文字を <jp-n> で包み、最後の行が1〜2文字だけにならないようにする
# 文字を変えたテキストは <jp-t> で包む（ボタンなど display:flex の中で、文字の切れ端がばらばらに並ばないように）。
# <jp-t>・<jp-n> は CSS のどの span 向けの指定にも当たらない独自の要素名。検索や AI が読む文字は変わらない。
JT_SKIP = {"script", "style", "svg", "textarea", "pre", "code", "template", "noscript", "title", "math", "select", "option", "jp-n"}
JT_BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "dd", "dt", "td", "th", "figcaption", "blockquote", "summary", "caption", "small", "label"}
JT_TAG = re.compile(r"(<!--.*?-->|<[^>]+>)", re.S)
JT_CJK = re.compile(r"[ぁ-ゟ゠-ヿ一-鿿々〆]")
JT_TRAIL = "、。，．・：！？!?）」』】〕〉》”―—…‥→↗←›»"


def _jt_glue_ranges(s):
    """折り返さないで包む文字の範囲 [(a, b)]：PROTECT のことば（長いものは「・」のあとで分ける）と「お」「ご」＋漢字。"""
    r = []
    for w in PROTECT:
        for part in (w.split("・") if len(w) > 9 else [w]):
            if len(part) < 2:
                continue
            start = 0
            while True:
                k = s.find(part, start)
                if k < 0:
                    break
                r.append((k, k + len(part)))
                start = k + len(part)
    for m in re.finditer(r"(?<![ぁ-ゟ])[おご][一-鿿々]{1,3}|(?<=[ぁ-ゟ])[おご][一-鿿々]{1,3}", s):
        r.append((m.start(), m.end()))
    # 数と単位・範囲（「3〜4回」「11分」「2026年」「約2時間」）
    for m in re.finditer(r"[0-9０-９]+(?:[.,．][0-9]+)?(?:\s?[〜～\-–－]\s?[0-9０-９]+)?(?:[年月日回件人分秒歳色本枚字冊号頁点か所種類%％]|時間|か月|ヶ月|週間|学年|年生|年代|割)", s):
        if m.end() - m.start() <= 10:
            r.append((m.start(), m.end()))
    return r


def _jt_brk(s, i):
    """s の i 文字目の前で区切ってよいか（文節の切れ目。jp() と同じ決まり）。"""
    a, ch = s[i - 1], s[i]
    if a.isspace() or ch.isspace():
        return False
    brk = False
    if a in BRACKET_CLOSE and HIRA.match(ch):
        brk = False
    elif a in CLOSE and ch not in CLOSE:
        brk = True
    elif ch in OPEN and a not in OPEN:
        brk = True
    elif a in PREFIX and KANJI.match(ch):
        brk = False
    elif a == "を" and (HIRA.match(ch) or KATA.match(ch) or KANJI.match(ch)):
        brk = True   # 「ことばを｜ひきだす」：「を」のあとはいつも区切れる
    elif a == "は" and HIRA.match(ch) and i >= 2 and KANJI.match(s[i - 2]):
        brk = True   # 「命は｜いろんな」
    elif a in "―—" and ch not in "―—":
        brk = True   # 「――｜丸い形」
    elif HIRA.match(a) and ch in PREFIX and i + 1 < len(s) and KANJI.match(s[i + 1]):
        brk = True
    elif HIRA.match(a) and KANJI.match(ch) and i >= 2 and KANJI.match(s[i - 2]) and a not in PARTICLE:
        brk = False
    elif HIRA.match(a) and (KANJI.match(ch) or KATA.match(ch) or ch.isascii() and ch.isalnum()):
        brk = True
    elif KANJI.match(a) and KATA.match(ch):
        brk = True
    return brk and ch not in NOSTART


def _jt_tail_start(v, glued=(), has_before=False):
    """文の最後の「文節」の始まり。最後の文節が短い（日本語の文字が3字未満）ときは、1つ前の文節から。
    包む長さは8字まで（それより長くなるなら包まない＝None）。glued：もともと折り返さない範囲（人名など）。"""
    end = len(v.rstrip())
    while end > 0 and (v[end - 1] in JT_TRAIL or v[end - 1].isspace()):
        end -= 1  # 最後の句読点・かっこ・矢印は、前の文節といっしょに包む
    if end == 0 or not JT_CJK.search(v[max(0, end - 8):end]):
        return None
    tail = v[max(0, end - 12):end]
    if re.search(r"[A-Za-z0-9]\s|\s[A-Za-z0-9]", tail):
        return None  # 英語の文の終わり
    bps = [i for i in range(1, end) if (_jt_brk(v, i) or (v[i - 1].isspace() and not v[i].isspace()))
           and not any(a < i < b for a, b in glued)]
    letters = lambda a: sum(1 for c in v[a:end] if JT_CJK.match(c))
    cand = [i for i in reversed(bps)]
    if (not cand and (end > 8 or not has_before)) or (cand and end - cand[0] > 8):
        # 最後の文節が長い（ふつうの文の終わり）：最後の4文字だけ包む（漢字・カタカナのことばの途中からは始めない。6字まで）
        k, n = end, 0
        while k > 0 and (v[k - 1] in JT_TRAIL or v[k - 1] in OPEN) and n == 0:
            k -= 1
        while k > 0 and n < 4:
            c = v[k - 1]
            if JT_CJK.match(c):
                n += 1
            elif not (c in JT_TRAIL or c in OPEN):
                break
            k -= 1
        if n < 2:
            return None
        back = 0
        while 0 < k < end and back < 3 and end - (k - 1) <= 6 and ((KANJI.match(v[k - 1]) and KANJI.match(v[k])) or (KATA.match(v[k - 1]) and KATA.match(v[k]) and v[k - 1] != "・")):
            k -= 1
            back += 1
        return k if (0 < k or has_before) and end - k <= 6 else None
    if has_before and end <= 8 and sum(1 for c in v[:end] if JT_CJK.match(c)) >= 2 and (not cand or sum(1 for c in v[cand[0]:end] if JT_CJK.match(c)) < 3):
        return 0  # 前に別の要素（太字・リンクなど）があり、この文字だけが最後に残るとき：全部を包む
    if not cand:
        return None
    last = cand[0]
    for i in cand:
        if end - i > 8:
            break
        if letters(i) >= 3:
            return i
    return last if letters(last) >= 2 else None


def _jt_text(raw, widow_from=None, wrap=True):
    """1つのテキスト（HTML の文字参照のまま）を、<wbr> と <jp-n> を入れた HTML にして返す。
    widow_from：その位置から最後までを折り返さないで包む（段落などの最後の数文字）。"""
    if widow_from == -1:
        return raw  # 外側の <jp-n> の中（区切りも包みも入れない）
    s = html.unescape(raw)
    if not JT_CJK.search(s):
        return raw
    glue = _jt_glue_ranges(s)
    if widow_from is not None and 0 <= widow_from < len(s.rstrip()):
        w = (widow_from, len(s.rstrip()))
        lo, hi = w
        for a, b in glue:
            if a <= hi and b >= lo:
                lo, hi = min(lo, a), max(hi, b)
        if hi - lo <= 10:  # 人名などとつながって長くなりすぎるときは包まない（狭いマスで「「｜色と形」の開発」とならないように）
            glue.append(w)
    inside = [False] * (len(s) + 1)   # その文字の前で切れないか
    spans = []
    for a, b in sorted(glue):
        if spans and a < spans[-1][1]:  # 重なるときだけひとつに（となりあう人名・法人名の間では区切れるように）
            spans[-1] = (spans[-1][0], max(spans[-1][1], b))
        else:
            spans.append((a, b))
    for a, b in spans:
        for q in range(a + 1, b):
            inside[q] = True
    out, open_at = [], {a: b for a, b in spans}
    close_at = {b for a, b in spans}
    changed = bool(spans)
    for i, ch in enumerate(s):
        if i in close_at:
            out.append("</jp-n>")
        if i and not inside[i] and _jt_brk(s, i):
                out.append("<wbr>")
                changed = True
        if i in open_at:
            out.append("<jp-n>")
        out.append(esc(ch) if ch not in "\"'" else ch)
    if len(s) in close_at:
        out.append("</jp-n>")
    if not wrap:
        return "".join(out) if changed else raw
    return "<jp-t>" + "".join(out) + "</jp-t>" if changed else raw


JT_VOID = {"br", "wbr", "img", "input", "hr", "meta", "link", "source", "col", "area"}


def _jt_runnable(x):
    return x[0] == "T" or x[1] == "<wbr>" or x[1].startswith('<span class="nw"') or x[1] in ("</span>", "<jp-n>", "</jp-n>")


def _jt_widow(out, start):
    """out[start:]（1つのブロックの中身）の最後の文節を <jp-n> で包み、最後の行が1〜2文字だけにならないようにする。
    最後の文字がつながっているテキストを（<wbr>・<span class="nw"> などをまたいで）1つの文にしてから位置を決め、
    同じテキストの中なら ("T", text, 位置)、テキストをまたぐときは <jp-n> を入れる（入れ子の深さをそろえる）。"""
    # 1. 後ろから、つながっているテキストを集める
    idx, stack, i, nlet = [], [], len(out) - 1, 0
    while i >= start:
        it = out[i]
        if it[1] == "</jp-n>" or (it[0] == "T" and it[2] is not None):
            if not any(JT_CJK.search(html.unescape(out[j][1])) for j in idx):
                return  # 最後の文字は、内側の要素（リンクなど）の終わりで、もう包んである
            break       # その後ろの文字だけで考える
        if it[0] == "H":
            m = re.match(r"<(/?)([a-zA-Z][\w-]*)", it[1])
            if m and m.group(2).lower() not in JT_VOID and not it[1].endswith("/>"):
                if m.group(1):
                    stack.append(i)
                elif stack:
                    stack.pop()
                else:
                    break
            elif m and m.group(2).lower() in ("br", "img"):
                break
        else:
            idx.append(i)
            nlet += len(JT_CJK.findall(html.unescape(it[1])))
            if nlet >= 14:
                break
        i -= 1
    if not idx:
        return
    idx.reverse()
    texts = [html.unescape(out[j][1]) for j in idx]
    v = "".join(texts)
    k = _jt_tail_start(v, _jt_glue_ranges(v), has_before=idx[0] > start)
    if k is None:
        return
    # 2. 位置 k を、どのテキストの何文字目かにもどす
    pos = 0
    for j, t in zip(idx, texts):
        if k < pos + len(t):
            ti, off = j, k - pos
            break
        pos += len(t)
    else:
        return
    # 3. その位置からブロックの終わりまでの入れ子を調べる
    def unmatched_close(frm):
        st = []
        for q in range(frm, len(out)):
            x = out[q]
            if x[0] == "H":
                m = re.match(r"<(/?)([a-zA-Z][\w-]*)", x[1])
                if m and m.group(2).lower() not in JT_VOID and not x[1].endswith("/>"):
                    if m.group(1):
                        if st:
                            st.pop()
                        else:
                            return q
                    else:
                        st.append(q)
        return None
    later = out[ti + 1:]
    if all(x[0] == "H" or not JT_CJK.search(html.unescape(x[1])) for x in later):
        out[ti] = ("T", out[ti][1], off)  # 同じテキストの中で包む
        return
    close_at = unmatched_close(ti + 1)
    begin, split = ti, True
    if close_at is not None:
        # 包みはじめが jp() の <span class="nw">（折り返さない短い組）の中なら、その組ごと包む
        depth, j = 0, ti - 1
        while j >= start:
            x = out[j]
            if x[0] == "H":
                m = re.match(r"<(/?)([a-zA-Z][\w-]*)", x[1])
                if m and m.group(2).lower() not in JT_VOID:
                    depth += 1 if m.group(1) else -1
                    if depth < 0:
                        break
            j -= 1
        if j >= start and 'class="nw"' in out[j][1]:
            begin, split = j, False
            close_at = unmatched_close(close_at + 1)
    if close_at is None:
        if not all(_jt_runnable(x) for x in out[begin + 1:]):
            return
        close_at = len(out)
    elif not all(_jt_runnable(x) or x[0] == "H" and x[1].startswith("<") for x in out[begin + 1:close_at]):
        return
    mid = [x for x in out[begin + 1:close_at] if not (x[0] == "H" and x[1] == "<wbr>")]
    mid = [("T", x[1], -1) if x[0] == "T" else x for x in mid]
    if split:
        t = html.unescape(out[ti][1])
        head = [("T", esc(t[:off]), None)] if t[:off] else []
        out[begin:close_at] = head + [("H", "<jp-n>")] + ([("T", esc(t[off:]), -1)] if t[off:] else []) + mid + [("H", "</jp-n>")]
    else:
        out[begin:close_at] = [("H", "<jp-n>")] + [out[begin]] + mid + [("H", "</jp-n>")]


JT_WIDOW_AT = JT_BLOCK | {"a", "div", "figure", "button", "b", "strong", "section", "article", "aside"}
JT_BOUNDARY = JT_BLOCK | {"div", "section", "article", "ul", "ol", "table", "tr", "dl", "figure", "nav", "aside", "header", "footer",
                          "details", "img", "button", "main"}
JT_BLOCK_SPAN = {"rs-sub", "fb"}  # 見た目はブロックの <span>（その前で段落が終わったとみなす）


def _jt_render(out):
    """out を HTML に。jp() の出力のように、<wbr>・<span class="nw">・<jp-n> だけでつながった文字のまとまりは、
    まとめて1つの <jp-t> で包む（display:flex の見出しなどで、文字の切れ端が別々の箱にならないように）。"""
    res, i, n = [], 0, len(out)

    def runnable(it):
        if it[0] == "T":
            return True
        t = it[1]
        return t == "<wbr>" or t.startswith('<span class="nw"') or t in ("</span>", "<jp-n>", "</jp-n>")
    while i < n:
        if not runnable(out[i]) or out[i][1] in ("</span>", "</jp-n>"):
            it = out[i]
            res.append(it[1] if it[0] == "H" else _jt_text(it[1], it[2]))
            i += 1
            continue
        # まとまりを集める（入れ子がつりあうところまで）
        j, stack, last_ok = i, [], i
        while j < n and runnable(out[j]):
            t = out[j][1] if out[j][0] == "H" else None
            if t and t.startswith('<span class="nw"'):
                stack.append("nw")
            elif t == "<jp-n>":
                stack.append("jn")
            elif t == "</span>":
                if not stack or stack[-1] != "nw":
                    break
                stack.pop()
            elif t == "</jp-n>":
                if not stack or stack[-1] != "jn":
                    break
                stack.pop()
            j += 1
            if not stack:
                last_ok = j
        j = last_ok
        run = out[i:j]
        if j <= i:
            it = out[i]
            res.append(it[1] if it[0] == "H" else _jt_text(it[1], it[2]))
            i += 1
            continue
        texts = sum(1 for x in run if x[0] == "T")
        if texts >= 2 or (texts == 1 and len(run) > 1):
            inner = "".join(x[1] if x[0] == "H" else _jt_text(x[1], x[2], wrap=False) for x in run)
            res.append("<jp-t>" + inner + "</jp-t>" if JT_CJK.search(html.unescape("".join(x[1] for x in run if x[0] == "T"))) else inner)
        else:
            res.extend(x[1] if x[0] == "H" else _jt_text(x[1], x[2]) for x in run)
        i = j
    return "".join(res)


def typeset_ja(doc):
    """日本語ページの <main> とお問い合わせの帯の文字に、行の区切りの仕上げ（上の説明）を入れる。"""
    a = doc.find('<main id="main">')
    b = doc.find("<footer", a)  # 本文と、その下のお問い合わせの帯まで（ヘッダー・フッターのメニューはさわらない）
    if b < 0:
        b = doc.rfind("</main>")
    if a < 0 or b < 0:
        return doc
    parts = JT_TAG.split(doc[a:b])
    skip, out, block_start, opened, raw = 0, [], 0, [], None
    for tok in parts:
        if not tok:
            continue
        if raw:  # <script>・<style> などの中身（JSON の中の "<svg" などをタグとみなさない）
            out.append(("H", tok))
            if tok.lower().startswith("</" + raw):
                raw = None
            continue
        if tok.startswith("<"):
            mm = re.match(r"<(script|style|textarea|title|template)\b", tok, re.I)
            if mm and not tok.endswith("/>"):
                raw = mm.group(1).lower()
                out.append(("H", tok))
                continue
            m = re.match(r"<(/?)([a-zA-Z][\w-]*)", tok)
            if m:
                name = m.group(2).lower()
                closing = m.group(1) == "/"
                selfclose = tok.endswith("/>") or name in JT_VOID
                cls = re.search(r'class="([^"]*)"', tok)
                cls = set(cls.group(1).split()) if cls else set()
                if name in JT_SKIP:
                    if closing:
                        skip = max(0, skip - 1)
                    elif not selfclose:
                        skip += 1
                ended = False
                if not skip:
                    if closing:
                        top = opened.pop() if opened else (name, set())
                        if name in JT_WIDOW_AT or (name == "span" and top[1] and "nw" not in top[1]):
                            _jt_widow(out, block_start)
                            ended = name in JT_BOUNDARY or (name == "span" and top[1] & JT_BLOCK_SPAN)
                    elif not selfclose:
                        if name == "span" and cls & JT_BLOCK_SPAN:
                            _jt_widow(out, block_start)
                            ended = True
                        opened.append((name, cls))
                    if name == "br":
                        _jt_widow(out, block_start)
                        ended = True
                if ended or (name in JT_BOUNDARY):
                    out.append(("H", tok))
                    block_start = len(out)
                    continue
            out.append(("H", tok))
        else:
            out.append(("H", tok) if skip or not tok.strip() else ("T", tok, None))
    return doc[:a] + _jt_render(out) + doc[b:]


LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def rich(s, lang):
    """文中のリンク [[表示する文字|URL]] を含む1段落を HTML に（日本語は jp() で改行位置を整える）。
    http で始まる URL は新しいタブで開き「↗」を付ける。よくある質問（faq.py）や why.py で使う。"""
    links = []

    def keep(m):
        links.append((m.group(1), m.group(2)))
        return chr(0xE100 + len(links) - 1)
    body = LINK.sub(keep, str(s))
    body = jp(body) if lang == "ja" else esc(body)
    for i, (label, href) in enumerate(links):
        lab = jp(label) if lang == "ja" else esc(label)
        ext = href.startswith("http")
        a = f'<a href="{esc(href)}"' + (' target="_blank" rel="noopener"' if ext else "") + f'>{lab}{" ↗" if ext else ""}</a>'
        body = body.replace(chr(0xE100 + i), a)
    return body


def T(lang, s):
    """見出しや短い文: 日本語は改行位置を整え、英語はそのまま。"""
    return jp(s) if lang == "ja" else esc(s)


def inline(s, lang):
    s = esc(s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + (
        ' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md(text, lang):
    """ブログ用の簡単な Markdown（見出し・段落・箇条書き・引用・画像・太字・リンク）を HTML にする。"""
    out = []
    # 見出しの次の行に空行がなくても、その段落を落とさないよう、見出しの後ろに空行を補う
    text = re.sub(r"^(#{2,3} [^\n]*)\n(?=[^\n])", r"\1\n\n", text.strip(), flags=re.M)
    for block in re.split(r"\n\s*\n", text):
        lines = [l.rstrip() for l in block.strip().split("\n")]
        first = lines[0]
        if first.startswith("### "):
            out.append(f"<h3>{T(lang, first[4:])}</h3>")
        elif first.startswith("## "):
            out.append(f"<h2>{T(lang, first[3:])}</h2>")
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:], lang)}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append("<ol>" + "".join("<li>" + inline(re.sub(r"^\d+\. ", "", l), lang) + "</li>" for l in lines) + "</ol>")
        elif all(l.startswith(">") for l in lines):
            out.append("<blockquote>" + "<br>".join(inline(l.lstrip('> '), lang) for l in lines) + "</blockquote>")
        elif re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", first) and len(lines) <= 4:
            m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", first)
            # 画像の次の行（最大3行）は説明文。複数行は改行して並べる（例：前列・後列の名前）
            cap = ("<figcaption>" + "<br>".join(inline(l, lang) for l in lines[1:]) + "</figcaption>") if len(lines) > 1 else ""
            img = f'<img src="{esc(m.group(2))}" alt="{esc(m.group(1))}" loading="lazy" decoding="async">'
            wk = C.work_by_img(m.group(2)) if "/assets/img/works/" in m.group(2) else None
            if wk:  # 子どもの作品の画像は、出典の本の Amazon（買える版）へリンクする
                img = f'<a href="{C.work_buy(wk, lang)[1]}" target="_blank" rel="noopener">{img}</a>'
            out.append(f'<figure class="pic">{img}{cap}</figure>')
        else:
            out.append("<p>" + "<br>".join(inline(l, lang) for l in lines) + "</p>")
    return "\n".join(out)


def plain(text):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"[#>*`-]", "", t)
    return re.sub(r"\s+", " ", t).strip()


# ------------------------------------------------------------------ shapes
SHAPES = {
    "c": '<circle cx="50" cy="50" r="44"/>',
    "s": '<rect x="13" y="13" width="74" height="74" rx="3" transform="rotate(-10 50 50)"/>',
    "t": '<path d="M50 8 94 88H6Z"/>',
    "h": '<path d="M6 76a44 44 0 0 1 88 0Z"/>',
}


# 意味を表す小さな線のアイコン（2026年12月6日）。
# 塗りの形の印（●■▲◗）はメニュー（各ページの印）専用。それ以外の小さな印（4つの姿・ブログの分類・見出しの印など）はこちらを使う。
ICONS = {
    "pencil": '<path d="M4 20l1-4L16 5l3 3L8 19z M14 7l3 3"/>',
    "chat": '<path d="M3 6a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3v-3a2 2 0 0 1-2-2z M19 9a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2v3l-4-3h-3"/>',
    "bulb": '<path d="M9 18h6 M10 21h4 M12 3a6 6 0 0 0-3.8 10.6c.6.6.8 1.3.8 2.4h6c0-1.1.2-1.8.8-2.4A6 6 0 0 0 12 3z"/>',
    "question": '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M9.6 9.2a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .9-1 1.6v.4 M12 16.8v.1"/>',
    "star": '<path d="M12 3l2.6 5.5 6 .7-4.5 4 1.3 5.9L12 16.1 6.6 19.1l1.3-5.9-4.5-4 6-.7z"/>',
    "sprout": '<path d="M12 21v-8 M12 13c0-4-3-6.5-7.5-6.5 0 4.2 3 6.5 7.5 6.5z M12 11c0-3.6 2.6-6.2 7.5-6.2 0 4-3 6.2-7.5 6.2z"/>',
    "board": '<path d="M3 4h18v12H3z M8.5 20l2-4 M15.5 20l-2-4 M7 8.5h6 M7 11.5h4"/>',
    "layers": '<path d="M12 3l9 4.5-9 4.5-9-4.5z M3 12l9 4.5 9-4.5 M3 16.5l9 4.5 9-4.5"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z M4 20.5V5.5 M20 18v3H6.5 M8.5 7.5h7"/>',
    "megaphone": '<path d="M3 10v4h3l9 5V5L6 10z M6 14v4.5 M18.5 9.5a3.5 3.5 0 0 1 0 5"/>',
    "doc": '<path d="M6 3h8.5L19 7.5V21H6z M14 3v5h5 M9 12.5h7 M9 16.5h5"/>',
    "speech": '<path d="M4 4h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-9l-5 4v-4H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1z M8 10h.01 M12 10h.01 M16 10h.01"/>',
    "clock": '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7.5V12l3 2"/>',
    "picture": '<path d="M3 5h18v14H3z M3 16l5-5 4 4 3-3 6 6 M15.5 8.6v.1"/>',
    "school": '<path d="M3 21h18 M5 21V10l7-5 7 5v11 M10 21v-5h4v5 M12 9.6v.1"/>',
    # トップのピックアップ（12/6）：紹介＝マイク、受賞＝トロフィー、掲載＝新聞、連載＝重なった原稿、論文＝学位帽
    "mic": '<path d="M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z M5.5 11a6.5 6.5 0 0 0 13 0 M12 17.5V21 M8.5 21h7"/>',
    "trophy": '<path d="M7 4h10v5a5 5 0 0 1-10 0z M7 6H4.5a2.5 2.5 0 0 0 2.8 3.9 M17 6h2.5a2.5 2.5 0 0 1-2.8 3.9 M12 14v3.5 M8.5 21h7 M9.5 17.5h5V21h-5z"/>',
    "news": '<path d="M4 5h13v14H6a2 2 0 0 1-2-2z M17 9h3v8a2 2 0 0 1-2 2 M7.5 8.5h6 M7.5 12h6 M7.5 15.5h4"/>',
    "series": '<path d="M8 3h11v14H8z M5 6v15h11 M11 7.5h5 M11 10.5h5 M11 13.5h3"/>',
    "cap": '<path d="M2 9l10-5 10 5-10 5z M6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5 M22 9v5"/>',
    # 研究業績（12/25）：分野＝地球（アメリカの道徳教育）・盾（いじめと子どもの権利）、PDFのダウンロード、つながりマップ
    "globe": '<path d="M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M3 12h18 M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9 M12 3C9.5 5.6 8.2 8.6 8.2 12s1.3 6.4 3.8 9"/>',
    "shield": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z M9 12l2.2 2.2L15.5 10"/>',
    "download": '<path d="M12 4v11 M7.5 10.5L12 15l4.5-4.5 M5 19.5h14"/>',
    "nodes": '<path d="M3.5 7a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0 M15.5 6a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0 M9.5 18a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0 M7.2 9.2L10.8 15.8 M16.9 8.2L13.1 15.8 M8.5 6.8L15.5 6.2"/>',
}


def icon(name, color="currentColor", cls="ico"):
    """意味を表す小さな線のアイコン（ICONS）。色は --k。"""
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" style="--k:{color}">{ICONS[name]}</svg>'


def shape(kind, color, cls="", label=None):
    a = f'role="img" aria-label="{esc(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 100 100" {a} fill="{color}">{SHAPES[kind]}</svg>'


PALETTE = ["#EB5F0A", "#8B0000", "#37790A", "#660AAA"]


def thumb_art(seed):
    """記事ごとに決まる「色と形」のサムネイル（画像ファイルなしで表示）。"""
    h = sum(ord(c) * (i + 7) for i, c in enumerate(seed))
    bgs = ["#F5E6D4", "#FFF1E6", "#EEF3E6", "#F1EAF6", "#F8E9E4"]
    bg = bgs[h % len(bgs)]
    c1, c2, c3 = PALETTE[h % 4], PALETTE[(h // 4 + 1) % 4], PALETTE[(h // 16 + 2) % 4]
    x1, y1 = 34 + h % 22, 40 + (h // 7) % 16
    x2 = 92 + (h // 3) % 26
    return (f'<svg viewBox="0 0 160 120" aria-hidden="true"><rect width="160" height="120" fill="{bg}"/>'
            f'<g style="mix-blend-mode:multiply"><circle cx="{x1}" cy="{y1}" r="26" fill="{c1}" opacity=".9"/>'
            f'<path d="M{x2} 18 {x2 + 34} 82H{x2 - 34}Z" fill="{c2}" opacity=".88"/>'
            f'<rect x="{50 + h % 20}" y="62" width="40" height="40" rx="2" transform="rotate({-14 + h % 28} {70 + h % 20} 82)" fill="{c3}" opacity=".88"/></g></svg>')


# ------------------------------------------------------------------ layout
FONTS = {
    "ja": "https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@1,500&family=Zen+Maru+Gothic:wght@400;500;700&family=Zen+Old+Mincho:wght@600;700&display=swap",
    "en": "https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600;700&display=swap",
}

# 研究所のロゴ（2026年12月5日〜）。.github/scripts/make_logo.py で基本図形から描いたオリジナル（SVG）
LOGO_DIR = "/assets/img/logo/"
LOGO = f'<img class="logo" src="{LOGO_DIR}mark.svg" width="48" height="48" alt="" decoding="async">'


def logo_mark(cls, sizes=None, eager=False):
    """ロゴマーク（各ページの見出し・ブログ記事の最後で使う）。"""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{LOGO_DIR}mark.svg" width="100" height="100" alt="" {load} decoding="async">'


# CSS・JS の版（中身から作る）。中身が変わるとURLが変わり、スマホなどに古い版が残らない
ASSET_V = {f: hashlib.sha1((ROOT / "assets" / f).read_bytes()).hexdigest()[:10]
           for f in ("style.css", "main.js", "research.js", "img/logo/apple-touch-icon.png")}

SITEMAP = []  # (path, alt_path or None, lastmod or None)
INDEXNOW_POSTS = []  # 公開中のブログ記事（IndexNow で検索エンジンに知らせる候補。.github/scripts/indexnow.py が使う）


def url(path):
    return SITE + path


def brand(lang):
    if lang == "ja":
        return f'{LOGO}<span>一般社団法人<b>ラーニング・プランニング研究所</b></span>'
    return f'{LOGO}<span>Ibaraki, Japan<b>Learning Planning Institute</b></span>'


ICON_GLOBE = ('<svg class="vi" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
              '<path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9S14.6 18.4 12 21c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>')
ICON_PC = ('<svg class="vi" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4.5" width="18" height="12" rx="1.6" fill="none" stroke="currentColor" stroke-width="1.8"/>'
           '<path d="M8.5 20h7M12 16.5V20" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')
ICON_SP = ('<svg class="vi" viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2.8" width="10" height="18.4" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/>'
           '<path d="M10.8 17.6h2.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')


def menu_more_links(lang):
    """フッターの「お問い合わせ・SNS」と同じリンク（YouTube・X・note・サイトポリシー）。メニューでも使う。
    ブログのRSSは画面には出さない（2026年12月5日ご依頼）。フィード自体は <head> の link rel="alternate" で案内している。"""
    L = C.UI[lang]
    ext = "".join(f'<a href="{h}" target="_blank" rel="noopener">{esc(t)} ↗</a>' for t, h in L["ext_links"])
    return ext + f'<a href="{L["policy"]}">{esc(L["policy_label"])}</a>'


def header(lang, cur, alt):
    L = C.UI[lang]
    items = [f'<li class="only-sp"><a href="{L["home"]}"' + (' aria-current="page"' if cur == L["home"] else "") +
             f'><span class="mk c" style="--k:var(--ink)"></span>{L["home_label"]}</a></li>']
    for href, full, short, k, col in L["nav"]:
        ac = ' aria-current="page"' if (cur == href or (href.endswith("/") and cur.startswith(href))  # ブログ・道徳教材つながりマップの下の階層も
                                         or (href.endswith(".html") and cur.startswith(href[:-5] + "-"))) else ""  # 下の階層（why-image-〇〇・research-map）も
        items.append(f'<li><a href="{href}"{ac}><span class="mk {k}" style="--k:{col}"></span>'
                     f'<span class="short">{esc(short)}</span><span class="full">{esc(full)}</span></a></li>')
    # ワークショップ／研修：PC幅のヘッダーのメニューにも出す（2026年12月30日ご依頼「トップの一番上の選べるところ・各ページにも」）。
    # 認定資格講座（/certification.html）を開いているときは、PC幅のメニューでだけ選ばれた表示にする（スマホのメニューには認定資格講座が別にあるため）
    ws_ac = ' aria-current="page"' if cur == L["workshops"] else (' class="parent"' if cur == L["cert"] else "")
    items.append(f'<li class="ws"><a href="{L["workshops"]}"{ws_ac}><span class="mk {C.WORKSHOP_MARK[0]}" style="--k:{C.WORKSHOP_MARK[1]}"></span>'
                 f'<span class="short">{esc(L["workshops_short"])}</span><span class="full">{esc(L["workshops_label"])}</span></a></li>')
    items.append(f'<li class="only-sp"><a href="{L["cert"]}"' + (' aria-current="page"' if cur == L["cert"] else "") +
                 f'><span class="mk {C.CERT_MARK[0]}" style="--k:{C.CERT_MARK[1]}"></span>{esc(L["cert_label"])}</a></li>')  # 2026年12月30日
    items.append(f'<li class="only-sp"><a href="{L["faq"]}"' + (' aria-current="page"' if cur == L["faq"] else "") +
                 f'><span class="mk {C.FAQ_MARK[0]}" style="--k:{C.FAQ_MARK[1]}"></span>{esc(L["faq_label"])}</a></li>')
    items.append(f'<li class="only-sp"><a href="{L["contact"]}"><span class="mk {C.CONTACT_MARK[0]}" style="--k:{C.CONTACT_MARK[1]}"></span>{esc(L["contact_label"])}</a></li>')
    items.append(f'<li class="only-sp gsub"><p>{esc(L["menu_more"])}</p><div>{menu_more_links(lang)}</div></li>')
    switch = alt or L["other_home"]
    items.append(f'<li class="only-sp"><a href="{switch}" hreflang="{L["other"]}">{ICON_GLOBE}{L["switch_long"]}</a></li>')
    items.append(f'<li class="only-sp vt vt-pc"><a href="#" role="button" data-view="pc">{ICON_PC}{esc(L["view_pc"])}</a></li>')
    items.append(f'<li class="only-sp vt vt-sp"><a href="#" role="button" data-view="sp">{ICON_SP}{esc(L["view_sp"])}</a></li>')
    return f'''<a class="skip" href="#main">{esc(L["skip"])}</a>
<header class="head"><div class="wrap">
<a class="brand" href="{L["home"]}" aria-label="{esc(L["org"])}">{brand(lang)}</a>
<nav class="gnav" id="gnav" aria-label="{esc(L["menu_label"])}"><ul>{"".join(items)}</ul></nav>
<a class="lang" href="{switch}" hreflang="{L["other"]}" lang="{L["other"]}">{L["switch_label"]}</a>
<a class="pill cta" href="{L["contact"]}">{esc(L["contact_label"])}</a>
<button class="pill menu-btn" type="button" aria-expanded="false" aria-controls="gnav"><span class="o">+ Menu</span><span class="x">× Close</span></button>
</div></header>'''


def cta_band(lang):
    L = C.UI[lang]
    return f'''<section class="cta-band band" aria-labelledby="cta-h"><div class="wrap">
<div><span class="en">{L["cta_en"]}</span><h2 id="cta-h">{T(lang, L["cta_h"])}</h2><p>{T(lang, L["cta_p"])}</p></div>
<a class="pill light" href="{L["contact"]}">{esc(L["cta_btn"])}</a>
</div></section>'''


def footer(lang, alt=None):
    L = C.UI[lang]
    switch = alt or L["other_home"]
    links = "".join(f'<li><a href="{h}">{esc(f)}</a></li>' for h, f, *_ in L["nav"])
    ext = "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{esc(t)} ↗</a></li>' for t, h in L["ext_links"])
    return f'''<footer class="foot"><div class="wrap">
<div class="grid">
<div><a class="foot-logo" href="{L["home"]}"><img src="{LOGO_DIR}logo-full-light.svg" width="261" height="100" alt="Learning Planning Institute" loading="lazy" decoding="async">
{('<span>一般社団法人<b>' + esc(L["org"].replace("一般社団法人", "")) + '</b></span>') if lang == "ja" else '<span>Ibaraki, Japan</span>'}</a>
<p class="desc">{T(lang, L["foot_desc"])}</p>
<p class="desc"><a class="award-mini" href="{L["award_post"]}">{shape("c", "#EB5F0A")}{esc(L["award_short"])}</a></p>
<p class="desc"><a href="{L["members"]}">{esc(L["foot_team"])}</a><br>{esc(L["foot_addr"])}</p></div>
<div><h2>{esc(L["sitemap"])}</h2><ul><li><a href="{L["home"]}">{esc(L["home_label"])}</a></li>{links}<li><a href="{L["workshops"]}">{esc(L["workshops_label"])}</a></li><li><a href="{L["cert"]}">{esc(L["cert_label"])}</a></li><li><a href="{L["faq"]}">{esc(L["faq_label"])}</a></li><li><a href="{L["contact"]}">{esc(L["contact_label"])}</a></li><li><a href="{L["history"]}" style="font-size:13px;opacity:.8">{esc(L["history_label"])}</a></li></ul></div>
<div><h2>{esc(L["follow"])}</h2><ul>{ext}<li><a href="{L["policy"]}">{esc(L["policy_label"])}</a></li></ul></div>
</div>
<div class="copy"><span>© {esc(L["org"])}</span><span>{esc(L["foot_tag"])}</span></div>
<nav class="viewbar" aria-label="{esc(L["view_label"])}"><a href="{switch}" hreflang="{L["other"]}">{ICON_GLOBE}{L["switch_long"]}</a>
<a class="vt vt-pc" href="#" role="button" data-view="pc">{ICON_PC}{esc(L["view_pc"])}</a><a class="vt vt-sp" href="#" role="button" data-view="sp">{ICON_SP}{esc(L["view_sp"])}</a></nav>
</div></footer>
<script src="/assets/main.js?v={ASSET_V["main.js"]}" defer></script>'''


def ld_org(lang):
    L = C.UI[lang]
    d = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org",
         "name": C.ORG_JA, "alternateName": [C.ORG_EN, "ラーニング・プランニング研究所"],
         "url": SITE + "/", "logo": SITE + LOGO_DIR + "icon-512.png", "image": SITE + og_default(lang),
         "description": L["org_desc"], "foundingDate": "2026-04-18",
         "address": {"@type": "PostalAddress", "addressRegion": "茨城県" if lang == "ja" else "Ibaraki",
                     "addressLocality": "潮来市" if lang == "ja" else "Itako", "addressCountry": "JP"},
         "founder": [{"@type": "Person", "@id": SITE + "/members.html#" + m["id"], "name": m["name"]}
                     for m in C.MEMBERS if m["id"] in ("uchikoshi", "miyamoto")],
         "member": [{"@type": "OrganizationRole", "roleName": m["role_ja" if lang == "ja" else "role_en"],
                     "member": {"@type": "Person", "@id": SITE + "/members.html#" + m["id"], "name": m["name"],
                                "url": url(L["members"] + "#" + m["id"])}} for m in C.MEMBERS],
         "knowsAbout": ["色と形", "イメージ", "思考の可視化", "Color & Shape", "image-based learning"],
         "award": L["award_ld"],
         "sameAs": [C.YT, C.XURL],
         # お問い合わせ先・サイトの方針（AI が「問い合わせ先は？」に答えるときの手がかり。2026年12月26日）
         "contactPoint": {"@type": "ContactPoint", "contactType": "お問い合わせ" if lang == "ja" else "general inquiries",
                          "url": url(L["contact"]), "availableLanguage": ["Japanese", "English"]},
         "publishingPrinciples": url("/policy.html" if lang == "ja" else "/en/policy.html")}
    return d


# 「PC版を表示」を選んだ人には、描画の前に画面幅を1280pxに広げる（スマホで PC と同じレイアウト）
EARLY_JS = ('<script>try{document.documentElement.classList.add("js");if(localStorage.getItem("lpi-view")==="pc"){'
            'document.documentElement.classList.add("pc-view");'
            'document.querySelector(\'meta[name="viewport"]\').setAttribute("content","width=1280")}}catch(e){}</script>')


def analytics_tags():
    """アクセス解析（Google アナリティクス）のタグ（content.py の GA_ID が入っているときだけ）。全ページの <head> に入る。
    Google アナリティクスは広告向けの機能（Google シグナル・広告のパーソナライズ）を切って使う。
    次のときはタグを読み込まない（アクセス数に入れない。2026年12月27日、ご依頼）：
    ・自動操作のブラウザ（navigator.webdriver が true。Claude が公開サイトを確認するときの Playwright など）
    ・そのブラウザで一度 ?notrack=1 を付けて開いたか、理事・関係者向けの /notrack.html（/en/notrack.html）を開いたとき
      （localStorage の lpi-notrack。?notrack=0 で元に戻る）
    gtag() 自体は定義しておくので、「なるほど」ボタンの gtag('event', …) はタグがなくてもエラーにならない。"""
    t = ""
    if C.GA_ID:
        t += ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
              '(function(){var off=false;try{var q=location.search;'
              'if(/[?&]notrack=1(&|$)/.test(q)||/\\/notrack\\.html$/.test(location.pathname))localStorage.setItem("lpi-notrack","1");'
              'if(/[?&]notrack=0(&|$)/.test(q))localStorage.removeItem("lpi-notrack");'
              'off=localStorage.getItem("lpi-notrack")==="1"}catch(e){}'
              'if(navigator.webdriver||off)return;'
              'var s=document.createElement("script");s.async=true;'
              f's.src="https://www.googletagmanager.com/gtag/js?id={C.GA_ID}";document.head.appendChild(s);'
              'gtag("js",new Date());'
              f'gtag("config","{C.GA_ID}",{{allow_google_signals:false,allow_ad_personalization_signals:false}})}})();</script>\n')
    return t


def og_default(lang):
    """SNSで共有されたときの画像（ロゴ入り、日英）。"""
    return "/assets/og.png" if lang == "ja" else "/assets/og-en.png"


def head(lang, path, title, desc, alt, ogtype="website", ld=(), image=None, extra="", noindex=False):
    L = C.UI[lang]
    canon = url(path)
    alts = ""
    if alt:
        ja_p, en_p = (path, alt) if lang == "ja" else (alt, path)
        alts = (f'<link rel="alternate" hreflang="ja" href="{url(ja_p)}"><link rel="alternate" hreflang="en" href="{url(en_p)}">'
                f'<link rel="alternate" hreflang="x-default" href="{url(ja_p)}">')
    img = image if image and image.startswith("http") else url(image or og_default(lang))
    ldh = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{"noindex" if noindex else "max-image-preview:large, max-snippet:-1, max-video-preview:-1"}">
{nh_meta()}{EARLY_JS}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{esc(img)}">
<meta property="og:site_name" content="{esc(L["org"])}">
<meta property="og:locale" content="{"ja_JP" if lang == "ja" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@suigoujugyo">
<meta name="theme-color" content="#FFF8F1">
<link rel="icon" href="{LOGO_DIR}favicon-16.png" sizes="16x16" type="image/png">
<link rel="icon" href="{LOGO_DIR}favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="{LOGO_DIR}favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="{LOGO_DIR}icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{LOGO_DIR}apple-touch-icon.png?v={ASSET_V["img/logo/apple-touch-icon.png"]}">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="{esc(L["rss"])}" href="{L["blog"]}feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS[lang]}">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V["style.css"]}">
{analytics_tags()}{extra}{ldh}
</head>'''


def write(path, text):
    p = OUT / (path.lstrip("/") + ("index.html" if path.endswith("/") else ""))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def page(lang, path, title, desc, body, alt=None, ld=(), crumbs=None, ogtype="website", image=None, cta=True,
         lastmod=None, sitemap=True, bodyclass=None, noindex=False):
    """lastmod はサイトマップの最終更新日。ほんとうの更新日がわかるページ（ブログ記事・一覧）だけに付ける。
    ビルドした日を全ページに付けると、Google が lastmod を信用しなくなるため（2026年12月8日、検索対策）。"""
    lds = list(ld)
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(u)} for i, (n, u) in enumerate(crumbs)]})
    # AI の検索・回答サービス向け：ページ自身の情報（WebPage など）を足し、サイト・研究所・翻訳ページとつなぐ（ai_ready.py）
    AI.enrich(lang, path, title, desc, alt, crumbs, image if image and image.startswith("http") else url(image or og_default(lang)), lds)
    if sitemap:
        AI.register(lang, path, title, desc, body, alt)
    # bodyclass：そのページだけの見た目に切り替えるときの印（トップページは "home"。2026年12月17日、案Cのデザイン）
    body_tag = f'<body class="{bodyclass}">' if bodyclass else "<body>"
    doc = (head(lang, path, title, desc, alt, ogtype, lds, image, noindex=noindex) + "\n" + body_tag + "\n" + header(lang, path, alt) +
           f'\n<main id="main">\n{body}\n</main>\n' + (cta_band(lang) if cta else "") + "\n" + footer(lang, alt) + "\n</body>\n</html>\n")
    if lang == "ja":
        doc = typeset_ja(doc)  # 日本語の行の区切りの仕上げ（2026年12月31日）
    write(path, doc)
    if sitemap:
        SITEMAP.append((path, alt, lastmod.isoformat() if lastmod else None))


def crumb_nav(lang, crumbs):
    parts = [f'<a href="{u}">{esc(n)}</a><span aria-hidden="true">›</span>' for n, u in crumbs[:-1]]
    parts.append(f'<span class="cur" aria-current="page">{esc(crumbs[-1][0])}</span>')
    return f'<nav class="crumb" aria-label="{"パンくずリスト" if lang == "ja" else "Breadcrumb"}">{"".join(parts)}</nav>'


VAR_HEX = {"var(--c1)": "#EB5F0A", "var(--c2)": "#8B0000", "var(--c3)": "#37790A", "var(--c4)": "#660AAA"}


def phero(lang, en, h1, lead, kind, color_var, color_hex, crumbs):
    """各ページの見出し。右（スマホでは一番上）に、研究所のロゴがくるっと回って現れ、ロゴの中央にそのページの形が入る。
    （12/5 に一度外したが、同日ご依頼で戻した。動きを減らす設定の端末では回らない）
    メニューにあるページは、メニューと同じ形・色にそろえる（content.py の menu_mark。12/5 ご依頼：役員紹介・よくある質問がずれていた）。"""
    mk = C.menu_mark(lang, crumbs[-1][1]) if crumbs else None
    if mk:
        kind, color_var = mk
        color_hex = VAR_HEX.get(color_var, color_var)
    return f'''<section class="phero" style="--k:{color_var}"><div class="wrap">
<div>{crumb_nav(lang, crumbs)}<span class="en">{en}</span><h1>{h1}</h1><p class="lead">{lead}</p></div>
<div class="ph-logo">{logo_mark("ph-mark", eager=True)}<span class="ph-shape">{shape(kind, color_hex)}</span></div>
</div></section>'''


# ------------------------------------------------------------------ blog
def publisher_box(lang):
    """ブログ記事の最後：書き手（研究所）をロゴつきで紹介。"""
    L = C.UI[lang]
    if lang == "ja":
        t, d, more = ("この記事を書いたのは", "茨城大学発ベンチャーとして、頭の中のイメージを色と形で表す学び「色と形」を、学校・企業・福祉の現場へ届けています。", "研究所について")
    else:
        t, d, more = ("Written by", "An Ibaraki University Venture in Japan. We bring Color &amp; Shape, a way of drawing what’s in your head before putting it into words, to schools, workplaces and care settings.", "About us")
    return (f'<aside class="pubbox">{logo_mark("pub-mark", "96px")}<div><p class="pt">{t}</p>'
            f'<p class="pn"><b>{esc(L["org"])}</b></p><p class="pd">{T(lang, d) if lang == "ja" else d}</p>'
            f'<a class="pill" href="{"/about.html" if lang == "ja" else "/en/about.html"}">{more} →</a></div></aside>')


def load_posts(lang):
    posts = []
    for f in sorted((ROOT / "content" / "blog" / lang).glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
        if not m:
            continue
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        meta["slug"] = f.stem
        meta["body"] = m.group(2)
        meta["date"] = date.fromisoformat(meta["date"])
        if meta["date"] > TODAY or meta.get("draft") == "true":
            continue
        meta.setdefault("category", "basics")
        meta.setdefault("description", plain(meta["body"])[:110])
        posts.append(meta)
    posts.sort(key=lambda p: (p["date"], p.get("order", "0")), reverse=True)
    return posts


def post_updated(p):
    """記事の最終更新日（front matter の updated:。なければ公開日）。"""
    try:
        return max(p["date"], date.fromisoformat(p["updated"])) if p.get("updated") else p["date"]
    except ValueError:
        return p["date"]


NH_PETALS = ("#E9483F", "#F6A623", "#A9C93A", "#1DA9A0", "#2F7FE0", "#8A4FD1")


def nh_mark(cls="sc-mark", size=40):
    """「なるほど」の印：色相環の6色の花びら（研究所オリジナル。ハートなど、ほかのサービスの「いいね」の印は使わない）。"""
    petals = "".join(f'<ellipse cx="24" cy="12.5" rx="5.6" ry="9" transform="rotate({i * 60} 24 24)" style="--pc:{c};--pd:{i * 45}ms"/>'
                     for i, c in enumerate(NH_PETALS))
    return (f'<svg class="{cls}" viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true">'
            f'<g class="sc-petals">{petals}</g><circle class="sc-core" cx="24" cy="24" r="4.2"/></svg>')


def fetch_naruhodo():
    """「なるほど」の回数（記事の slug ごと、日英の合計）を、ビルドのときに記録先から読む。読めなければ空（ページ側の JS があとで読む）。"""
    if not C.NARUHODO_API:
        return {}
    try:
        req = urllib.request.Request(C.NARUHODO_API, headers={"User-Agent": "learning-planning-build"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read().decode("utf-8"))
        return {k: int(v) for k, v in (data.get("counts") or {}).items()}
    except Exception as e:
        print("naruhodo: could not read counts:", e)
        return {}


NARUHODO = {}


def nh_meta():
    """「なるほど」の記録先（ページの JS が回数を読み、押されたら記録する）。記録先がないときは出さない。"""
    return f'<meta name="lpi-nh" content="{esc(C.NARUHODO_API)}">\n' if C.NARUHODO_API else ""


def naruhodo_badge(lang, slug):
    """トップページのブログ新着などに出す、小さな「なるほど」の印と回数。記録先がないときは出さない。"""
    if not C.NARUHODO_API:
        return ""
    n = NARUHODO.get(slug, 0)
    lab = C.SEND_COLOR[lang]["count"]
    return (f'<span class="nh" data-nh="{esc(slug)}" data-nh-label="{esc(lab)}" aria-label="{esc(lab.format(n=n))}">'
            f'{nh_mark("nh-mark", 15)}<span class="nh-n">{n}</span></span>')


def send_color_box(lang, p):
    """ブログ記事の「なるほど」ボタン（いいね・スキの代わり。研究所オリジナルの印：色相環の6色の花びら）。
    押すと花びらに色がつき、記事と日時を記録先（content.py の NARUHODO_API）と Google アナリティクスに送る。
    記録先があるときは、押された回数（日英の合計）をボタンの横に出す。"""
    L = C.SEND_COLOR[lang]
    data = {"slug": p["slug"], "title": p["title"], "lang": lang, "url": url(post_path(lang, p["slug"]))}
    count = ""
    if C.NARUHODO_API:
        n = NARUHODO.get(p["slug"], 0)
        count = (f'<span class="sc-count" data-nh="{esc(p["slug"])}" data-nh-label="{esc(L["count"])}" '
                 f'aria-label="{esc(L["count"].format(n=n))}"><span class="nh-n">{n}</span></span>')
    return (f'<div class="sendc" data-sendc=\'{esc(json.dumps(data, ensure_ascii=False))}\'>'
            f'<p class="sc-q">{esc(L["q"])}</p><div class="sc-row">'
            f'<button type="button" class="sc-btn" aria-pressed="false">{nh_mark()}'
            f'<span class="sc-l0">{esc(L["btn"])}</span><span class="sc-l1" aria-live="polite">{esc(L["done"])}</span></button>{count}</div>'
            f'<p class="sc-note">{esc(L["note"])}</p></div>')


def series_box(lang, p, posts):
    """続きもの（front matter の series:）の記事の下に、同じシリーズの公開済みの記事を古い順に並べる（内部リンク）。"""
    key = p.get("series", "")
    if key not in C.SERIES:
        return ""
    parts = sorted((q for q in posts if q.get("series") == key), key=lambda q: q["date"])
    if len(parts) < 2:
        return ""
    lis = "".join(
        (f'<li aria-current="page"><span>{T(lang, q["title"])}</span><small>{esc(C.BLOG_LABELS[lang]["series_now"])}</small></li>' if q is p
         else f'<li><a href="{post_path(lang, q["slug"])}">{T(lang, q["title"])}</a></li>') for q in parts)
    return f'<nav class="series" aria-label="{esc(C.SERIES[key][lang])}"><p class="st">{esc(C.SERIES[key][lang])}</p><ol>{lis}</ol></nav>'


def pillar_box(lang, p):
    """記事の分類に合わせて、サイト内のくわしいページを3つ案内する（内部リンク）。"""
    links = C.PILLAR_LINKS[lang].get(p["category"]) or C.PILLAR_LINKS[lang]["basics"]
    lis = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links)
    return f'<nav class="morelinks" aria-label="{esc(C.BLOG_LABELS[lang]["more"])}"><p class="st">{esc(C.BLOG_LABELS[lang]["more"])}</p><ul>{lis}</ul></nav>'


def fmt_date(d, lang):
    return f"{d.year}年{d.month}月{d.day}日" if lang == "ja" else d.strftime("%B %-d, %Y")


def post_path(lang, slug):
    return ("/blog/" if lang == "ja" else "/en/blog/") + slug + ".html"


def cat_of(lang, key):
    return C.CATS[lang].get(key, C.CATS[lang]["basics"])


def cat_icon(key, color):
    """ブログの分類のアイコン（content.py の CAT_ICONS）。"""
    return icon(C.CAT_ICONS.get(key, "star"), color)


def thumb(p, lang, big=False):
    if p.get("image"):
        return f'<img src="{esc(p["image"])}" alt="" loading="lazy" decoding="async">'
    return thumb_art(p["slug"])


def bitem(p, lang, h="h3"):
    label, color, kind = cat_of(lang, p["category"])
    return (f'<a class="bitem" href="{post_path(lang, p["slug"])}"><span class="bt">{thumb(p, lang)}</span>'
            f'<span class="bx"><span class="m2">{cat_icon(p["category"], color)}{esc(label)}'
            f'<time datetime="{p["date"].isoformat()}">{fmt_date(p["date"], lang)}</time></span>'
            f'<{h}>{T(lang, p["title"])}</{h}></span></a>')


def reading_time(p, lang):
    n = len(plain(p["body"]))
    return f"{max(1, round(n / 500))}分で読めます" if lang == "ja" else f"{max(1, round(len(plain(p['body']).split()) / 220))} min read"


def build_blog(lang, posts, alt_slugs):
    L = C.UI[lang]
    base = L["blog"]
    cats_present = [k for k in C.CATS[lang] if any(p["category"] == k for p in posts)]

    def cat_nav(cur):
        chips = [f'<a href="{base}"' + (' aria-current="page"' if cur is None else "") + f'>{esc(L["all"])}</a>']
        for k in cats_present:
            label, color, kind = cat_of(lang, k)
            chips.append(f'<a href="{base}category/{k}.html"' + (' aria-current="page"' if cur == k else "") +
                         f'>{cat_icon(k, color)}{esc(label)}</a>')
        return f'<nav class="cats" aria-label="{esc(L["cats_label"])}">{"".join(chips)}</nav>'

    def listing(items):
        return f'<div class="blist">{"".join(bitem(p, lang, "h2") for p in items)}</div>'

    pages = max(1, math.ceil(len(posts) / PER_PAGE))
    for n in range(1, pages + 1):
        items = posts[(n - 1) * PER_PAGE: n * PER_PAGE]
        path = base if n == 1 else f"{base}page/{n}.html"
        alt_path = C.UI["en" if lang == "ja" else "ja"]["blog"] if n == 1 else None
        crumbs = [(L["home_label"], L["home"]), (L["blog_label"], base)]
        pager = ""
        if pages > 1:
            prev = (f'<a href="{base if n == 2 else f"{base}page/{n - 1}.html"}">← {esc(L["newer"])}</a>' if n > 1 else "<span></span>")
            nxt = (f'<a href="{base}page/{n + 1}.html">{esc(L["older"])} →</a>' if n < pages else "<span></span>")
            pager = f'<nav class="pagination">{prev}<span>{n} / {pages}</span>{nxt}</nav>'
        body = phero(lang, "Blog", T(lang, L["blog_h1"]), T(lang, L["blog_lead"]), "c", "#9A6B3F", "#9A6B3F", crumbs)
        body += f'<section class="band tight"><div class="wrap">{cat_nav(None)}{listing(items)}{pager}</div></section>'
        title = L["blog_title"] if n == 1 else f'{L["blog_title"]}（{n}）' if lang == "ja" else f'{L["blog_title"]} (page {n})'
        page(lang, path, title, L["blog_desc"], body, alt=alt_path, crumbs=crumbs,
             ld=[{"@context": "https://schema.org", "@type": "Blog", "name": L["blog_title"], "url": url(base),
                  "inLanguage": lang, "publisher": {"@id": SITE + "/#org"}}],
             lastmod=posts[0]["date"] if posts else None)
    for k in cats_present:
        label, color, kind = cat_of(lang, k)
        items = [p for p in posts if p["category"] == k]
        path = f"{base}category/{k}.html"
        crumbs = [(L["home_label"], L["home"]), (L["blog_label"], base), (label, path)]
        body = phero(lang, "Blog", T(lang, label), T(lang, C.CAT_DESC[lang].get(k, L["blog_lead"])), kind, color, color, crumbs)
        body += f'<section class="band tight"><div class="wrap">{cat_nav(k)}{listing(items)}</div></section>'
        other = "en" if lang == "ja" else "ja"
        page(lang, path, f'{label}｜{L["blog_title"]}' if lang == "ja" else f'{label} | {L["blog_title"]}',
             C.CAT_DESC[lang].get(k, L["blog_desc"]), body, alt=f'{C.UI[other]["blog"]}category/{k}.html', crumbs=crumbs,
             lastmod=items[0]["date"])

    for i, p in enumerate(posts):
        path = post_path(lang, p["slug"])
        other = "en" if lang == "ja" else "ja"
        alt = post_path(other, p["slug"]) if p["slug"] in alt_slugs else None
        label, color, kind = cat_of(lang, p["category"])
        crumbs = [(L["home_label"], L["home"]), (L["blog_label"], base), (p["title"], path)]
        newer = posts[i - 1] if i > 0 else None
        older = posts[i + 1] if i + 1 < len(posts) else None
        pager = '<nav class="pager" aria-label="pager">'
        if older:
            pager += f'<a href="{post_path(lang, older["slug"])}"><small>← {esc(L["prev_post"])}</small>{T(lang, older["title"])}</a>'
        if newer:
            pager += f'<a class="nx" href="{post_path(lang, newer["slug"])}"><small>{esc(L["next_post"])} →</small>{T(lang, newer["title"])}</a>'
        pager += "</nav>"
        related = [q for q in posts if q is not p and q["category"] == p["category"]][:3]
        if len(related) < 3:
            related += [q for q in posts if q is not p and q not in related][: 3 - len(related)]
        rel = f'<section class="related"><h2>{esc(L["related"])}</h2><div class="blist">{"".join(bitem(q, lang) for q in related)}</div></section>' if related else ""
        bookbox = C.book_cta(lang, p.get("book"), H) if p.get("book") else ""
        share_url = url(path)
        share = (f'<div class="share"><span>{esc(L["share"])}</span>'
                 f'<a href="https://x.com/intent/post?text={urllib.request.quote(p["title"])}&url={urllib.request.quote(share_url)}" target="_blank" rel="noopener">X</a>'
                 f'<a href="https://www.facebook.com/sharer/sharer.php?u={urllib.request.quote(share_url)}" target="_blank" rel="noopener">Facebook</a>'
                 f'<a href="https://social-plugins.line.me/lineit/share?url={urllib.request.quote(share_url)}" target="_blank" rel="noopener">LINE</a></div>')
        hero_img = (f'<figure class="hero-img"><img src="{esc(p["image"])}" alt="{esc(p.get("image_alt", ""))}" width="1200" height="630" fetchpriority="high" decoding="async">'
                    + (f'<figcaption>{T(lang, p["image_caption"])}</figcaption>' if p.get("image_caption") else "") + "</figure>") if p.get("image") else ""
        upd_d = post_updated(p)
        upd = (f'<span class="upd">{esc(C.BLOG_LABELS[lang]["updated"])} <time datetime="{upd_d.isoformat()}">{fmt_date(upd_d, lang)}</time></span>'
               if upd_d > p["date"] else "")
        body = f'''<article class="article"><div class="wrap narrow">
{crumb_nav(lang, crumbs)}
<p class="m2"><a class="catchip" href="{base}category/{p["category"]}.html">{cat_icon(p["category"], color)}{esc(label)}</a><time datetime="{p["date"].isoformat()}">{fmt_date(p["date"], lang)}</time>{upd}<span>{reading_time(p, lang)}</span></p>
<h1>{T(lang, p["title"])}</h1>
<p class="lead">{T(lang, p["description"])}</p>
{hero_img}
<div class="prose">{md(p["body"], lang)}</div>
{send_color_box(lang, p)}
{series_box(lang, p, posts)}
{bookbox}
{pillar_box(lang, p)}
{publisher_box(lang)}
{share}
{pager}
{rel}
<div class="btn-row"><a class="btn" href="{base}">{esc(L["back_blog"])}</a></div>
</div></article>'''
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
              "description": p["description"], "datePublished": p["date"].isoformat(),
              "dateModified": post_updated(p).isoformat(), "inLanguage": lang,
              "mainEntityOfPage": url(path), "url": url(path),
              "image": (p["image"] if p.get("image", "").startswith("http") else url(p.get("image") or og_default(lang))),
              "author": {"@type": "Organization", "@id": SITE + "/#org", "name": L["org"],
                         "url": url("/about.html" if lang == "ja" else "/en/about.html")},
              "isPartOf": {"@type": "Blog", "name": L["blog_title"], "url": url(base)},
              "publisher": {"@type": "Organization", "@id": SITE + "/#org", "name": L["org"],
                            "logo": {"@type": "ImageObject", "url": SITE + LOGO_DIR + "icon-512.png", "width": 512, "height": 512}},
              "articleSection": label, "keywords": p.get("keywords", "")}
        page(lang, path, f'{p["title"]}｜{L["org_short"]}' if lang == "ja" else f'{p["title"]} | {L["org_short"]}',
             p["description"], body, alt=alt, crumbs=crumbs, ld=[ld], ogtype="article", image=p.get("image"),
             lastmod=post_updated(p))
        INDEXNOW_POSTS.append({"url": url(path), "date": p["date"].isoformat(), "updated": post_updated(p).isoformat(),
                               "src": f"content/blog/{lang}/{p['slug']}.md"})

    # RSS
    items = []
    for p in posts[:30]:
        link = url(post_path(lang, p["slug"]))
        dt = datetime(p["date"].year, p["date"].month, p["date"].day, 0, 5, tzinfo=JST)
        items.append(f"<item><title>{esc(p['title'])}</title><link>{link}</link><guid>{link}</guid>"
                     f"<pubDate>{format_datetime(dt)}</pubDate><description>{esc(p['description'])}</description></item>")
    rss = (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{esc(L["blog_title"])}</title>'
           f'<link>{url(base)}</link><description>{esc(L["blog_desc"])}</description><language>{lang}</language>{"".join(items)}</channel></rss>\n')
    (OUT / base.lstrip("/")).mkdir(parents=True, exist_ok=True)
    (OUT / base.lstrip("/") / "feed.xml").write_text(rss, encoding="utf-8")


# ------------------------------------------------------------------ note
def note_rss():
    """note の新着記事（RSS）。取得できなければ空のリスト。"""
    try:
        req = urllib.request.Request(C.NOTE + "/rss", headers={"User-Agent": "Mozilla/5.0 (site builder)"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
    except Exception as e:
        print("note RSS unavailable:", e)
        return []
    ns = {"media": "http://search.yahoo.com/mrss/"}
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        if not title or not link.startswith("https://note.com/"):
            continue
        d = None
        try:
            d = parsedate_to_datetime(it.findtext("pubDate")).astimezone(JST).date()
        except Exception:
            pass
        items.append({"title": title, "url": link, "likes": None, "date": d,
                      "image": (it.findtext("media:thumbnail", default="", namespaces=ns) or "").strip()})
    print(f"note RSS: {len(items)} notes")
    return items


def note_key(u):
    """note 記事URLから記事キー（/n/ の後ろ）を取り出す。"""
    m = re.search(r"/n/([0-9a-z]+)", u or "")
    return m.group(1) if m else ""


def x_posts():
    """X（旧Twitter）の投稿履歴（content/x-posts.json、新しい順）。トップページの note の下に出す（12/9 ご依頼）。
    X の公式のタイムライン埋め込みは、X にログインしていない人には表示されないため、投稿を JSON に書いて静的に出す。"""
    f = ROOT / "content" / "x-posts.json"
    if not f.exists():
        return []
    items = json.loads(f.read_text(encoding="utf-8"))
    for it in items:
        it["date"] = date.fromisoformat(it["date"])
    return sorted(items, key=lambda it: it["date"], reverse=True)


def note_titles_en():
    """英語版トップに出す note 記事タイトルの英訳（content/note-titles-en.json）。"""
    try:
        d = json.loads((ROOT / "content" / "note-titles-en.json").read_text(encoding="utf-8"))
        return {k: v for k, v in d.items() if not k.startswith("_") and v}
    except Exception as e:
        print("note-titles-en.json unreadable:", e)
        return {}


def note_top(n=5):
    """note の記事を「スキ」の多い順に並べて返す（note の公開API）。取れなければ RSS の新着順で代用し、ranked=False を返す。"""
    user = C.NOTE.rstrip("/").rsplit("/", 1)[-1]
    items = []
    try:
        for page_no in range(1, 21):
            req = urllib.request.Request(f"https://note.com/api/v2/creators/{user}/contents?kind=note&page={page_no}",
                                         headers={"User-Agent": "Mozilla/5.0 (site builder for the account owner)", "Accept": "application/json"})
            data = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8")).get("data") or {}
            for c in data.get("contents") or []:
                if c.get("status") not in (None, "published"):
                    continue
                key = c.get("key", "")
                d = None
                try:
                    d = datetime.fromisoformat(c.get("publishAt") or "").astimezone(JST).date()
                except Exception:
                    pass
                items.append({"title": (c.get("name") or "").strip(),
                              "url": c.get("noteUrl") or f"https://note.com/{user}/n/{key}",
                              "image": c.get("eyecatch") or "", "likes": int(c.get("likeCount") or 0), "date": d})
            if data.get("isLastPage", True):
                break
        items = [i for i in items if i["title"] and i["url"].startswith("https://note.com/")]
        items.sort(key=lambda i: (i["likes"], i["date"] or date.min), reverse=True)
        print(f"note API: {len(items)} notes; top likes = {[i['likes'] for i in items[:n]]}")
        if items:
            return items, True
    except Exception as e:
        print("note API unavailable:", e)
    return H.note_new, False


# ------------------------------------------------------------------ helpers passed to content.py
class H:
    esc = staticmethod(esc)
    jp = staticmethod(jp)
    logo_mark = staticmethod(logo_mark)
    rich = staticmethod(rich)
    T = staticmethod(T)
    md = staticmethod(md)
    shape = staticmethod(shape)
    phero = staticmethod(phero)
    bitem = staticmethod(bitem)
    url = staticmethod(url)
    fmt_date = staticmethod(fmt_date)
    ld_org = staticmethod(ld_org)
    thumb_art = staticmethod(thumb_art)
    thumb = staticmethod(thumb)
    cat_of = staticmethod(cat_of)
    post_path = staticmethod(post_path)
    icon = staticmethod(icon)
    cat_icon = staticmethod(cat_icon)
    naruhodo_badge = staticmethod(naruhodo_badge)
    note_key = staticmethod(note_key)
    ASSET_V = ASSET_V


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    for f in (ROOT / "static").glob("*"):
        shutil.copy(f, OUT / f.name)
    (OUT / ".nojekyll").write_text("")

    posts = {lang: load_posts(lang) for lang in ("ja", "en")}
    slugs = {lang: {p["slug"] for p in posts[lang]} for lang in posts}
    H.posts = posts
    H.today = TODAY
    NARUHODO.update(fetch_naruhodo())
    H.note_new = note_rss()
    H.note_ranked, H.note_top_ranked = note_top()
    H.note_top = H.note_ranked[:5]
    # 新しい順（トップの note 欄で、人気 TOP5 のあとに最新3件を出す。12/18 ご依頼）
    H.note_latest = (sorted([i for i in H.note_ranked if i.get("date")], key=lambda i: i["date"], reverse=True)
                     if H.note_top_ranked else list(H.note_new))
    H.note_en = note_titles_en()
    H.x_posts = x_posts()
    missing = [i for i in H.note_ranked + H.note_new if note_key(i["url"]) not in H.note_en]
    for i in {note_key(i["url"]): i for i in missing}.values():
        print(f"note: no English title yet for {note_key(i['url'])}\t{i['title']}")

    for lang in ("ja", "en"):
        for spec in C.pages(lang, H):
            page(lang, **spec)
        build_blog(lang, posts[lang], slugs["en" if lang == "ja" else "ja"])

    # 旧URL（ブログ移転前）からの転送
    for old, slug in C.REDIRECTS.items():
        target = post_path("ja", slug)
        write(old, f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>移動しました</title>'
                   f'<link rel="canonical" href="{url(target)}"><meta http-equiv="refresh" content="0; url={target}">'
                   f'<meta name="robots" content="noindex"></head><body><p><a href="{target}">新しいページへ移動します</a></p></body></html>')

    # 旧URL（ページの移動）からの転送：「手品師」のマップは研究業績の下から道徳教材つながりマップへ（2026年12月27日）
    import moral_maps as MM
    for old, new in MM.REDIRECTS.items():
        write(old, MM.redirect_html(old, new, url(new)))
    # 道徳教材つながりマップの資料の一覧（CSV。題名・発行元・年・リンクなどの情報だけ。2026年12月27日）
    for lang in ("ja", "en"):
        for path, text in MM.files(lang):
            write(path, text)

    # 404
    write("/404.html", typeset_ja(head("ja", "/404.html", "ページが見つかりません / Page not found", "", None) +
          '<body>' + header("ja", "/404.html", None) + '<main id="main">' +
          phero("ja", "Not Found", "ページが見つかりません", "お探しのページは移動または削除された可能性があります。<br>The page you are looking for could not be found.",
                "c", "var(--c1)", "#EB5F0A", [("ホーム", "/"), ("404", "/404.html")]) +
          '<section class="band"><div class="wrap btn-row"><a class="pill" href="/">トップページへ</a><a class="btn" href="/en/">English home</a></div></section>'
          '</main>' + footer("ja") + '</body></html>'))

    # sitemap & robots
    rows = []
    for path, alt, lm in SITEMAP:
        x = ""
        if alt:
            ja_p, en_p = (path, alt) if not path.startswith("/en/") else (alt, path)
            x = (f'<xhtml:link rel="alternate" hreflang="ja" href="{url(ja_p)}"/>'
                 f'<xhtml:link rel="alternate" hreflang="en" href="{url(en_p)}"/>')
        rows.append(f"<url><loc>{url(path)}</loc>{f'<lastmod>{lm}</lastmod>' if lm else ''}{x}</url>")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                     'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(rows) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(AI.robots(C.ORG_EN))
    # AI 向けの案内（/llms.txt）と全ページの本文（/llms-full.txt・/en/llms-full.txt）。2026年12月26日
    import research  # noqa: E402
    print("llms:", AI.write_files(OUT, C, research))
    # IndexNow 用の記事一覧（公開物ではないので _site の外に書く）
    (ROOT / ".build").mkdir(exist_ok=True)
    (ROOT / ".build" / "posts.json").write_text(json.dumps(INDEXNOW_POSTS, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"built {len(SITEMAP)} pages; posts ja={len(posts['ja'])} en={len(posts['en'])}; today={TODAY}")


if __name__ == "__main__":
    main()
