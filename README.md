# 一般社団法人ラーニング・プランニング研究所 公式サイト

https://learning-planning.github.io/ （日本語）・ https://learning-planning.github.io/en/ （English）

GitHub Actions がファイル更新のたび、また3時間おきにサイトを生成して公開します（`.github/workflows/pages.yml`）。

## どこに何があるか

| 場所 | 内容 |
| --- | --- |
| `.github/scripts/content.py` | 各ページの文章と設定（役員、書籍、お問い合わせフォームのURL、メニューなど）。日本語・英語の両方 |
| `content/note-titles-en.json` | 英語版トップの note カルーセル用の記事タイトル英訳（英訳のない記事は英語版に出ない。週次タスクが追加） |
| `.github/scripts/build.py` | サイトを組み立てるしくみ（見出しの改行調整、ブログ、RSS、サイトマップ、noteの取り込み：トップ上部に「スキ」の多い順TOP5、下部に新着） |
| `.github/scripts/why.py` | 「どうして、いまイメージなのか？」のくわしい4ページ（/why-image-feelings.html 気持ちが、学びの真ん中へ＝次期学習指導要領の審議まとめ・これまでの日本・世界・これから／/why-image-research.html 研究＋開発者の論文（茨城大学リポジトリへリンク）・/why-image-world.html 世界の実践・/why-image-everyone.html 子ども／大人／高齢の方、英語版も）、入口ページの案内カード・出典（REFS）、トップページの Why now 欄「気持ちを分かち合う。それが、生きる力になる。」（home_section、見出し＋4つのタイル）。統計の数字や審議まとめは、新しい調査・答申・告示が出たら更新する |
| `.github/scripts/faq.py` | よくある質問ページ（/faq.html・/en/faq.html）。質問と答えと構造化データ（FAQPage）。役員の所属や肩書きを変えたら、content.py の MEMBERS とあわせてここも直す |
| `content/blog/ja/*.md`・`content/blog/en/*.md` | ブログ記事（同じファイル名が日本語版と英語版の組になります） |
| `content/blog/PLAN.md` | 毎日のブログの話題リストと書き方のルール（公開されません） |
| `assets/` | デザイン（style.css）、スクリプト、画像、SNS共有画像 |
| `static/` | Google Search Console の確認ファイルなど、そのまま置くファイル |

## ブログ記事の公開のしかた

`content/blog/ja/` と `content/blog/en/` に、同じ名前の `.md` ファイルを置きます。先頭に次の情報を書きます。

```
---
title: 記事のタイトル
date: 2026-12-20
category: basics | origin | classroom | theory | books | news
book: book1 | book2 | book4   （記事の最後に紹介する本。省略可）
description: 検索結果に出る説明文
keywords: キーワード, キーワード
image: /assets/img/xxx.jpg   （写真がある場合。省略可）
---
本文（## 見出し、段落、- 箇条書き、> 引用、**太字**、[リンク](URL)）
```

- `date` が未来の記事は、その日の0時台（日本時間）に自動で公開されます。
- 毎週水曜・土曜に定期タスクが動き、予約済みの記事が10日先より短くなったら、翌週分（最大7本）を作ります。

## よくある変更

- お問い合わせフォーム: `content.py` の `FORM_URL` にGoogleフォームのURLを入れると、お問い合わせページに埋め込まれます。
- 役員: `content.py` の `OFFICERS`（法人概要の表）と `MEMBERS`（役員紹介ページ /members.html・/en/members.html の名前・読み・所属・紹介文・リンク）。名前で検索されたときに見つかるよう、フルネーム・読み・所属をページ本文・タイトル・構造化データ（Person）に入れています。所属が変わったら `MEMBERS` を直してください。
- トップのブログ欄（カルーセル）: `content.py` の `BLOG_PINNED`（いつも1本目に出す記事の slug。いまは茨城大学発ベンチャーの記事）と `BLOG_SLIDES`（出す本数。いまは5本）。2本目からは新しい順です。
- 書籍: `content.py` の `BOOKS`。表紙画像は `assets/img/`。`url` は日本の Amazon、`url_intl` は海外の Amazon（今は英語版『Color & Shape』だけ。Amazon.com）。`url_intl` を書いた本は、出版情報・ブログの本の紹介・作品カードなど全部に海外のリンクが自動で出ます。英語版はさらに `stores_more`（国のドメイン）で、欧米のほかの Amazon へのリンクも自動で出ます（`asin` は ISBN-10）。
- 子どもの作品（トップの「子どもたちの『色と形』」「『色と形』とは」、どうして、いまイメージなのか？、使い方）: `content.py` の `WORKS`。画像は `assets/img/works/`。`spots` で載せる場所を選び、`desc_kotoba` などでその場所だけの説明に差し替えられます。
  - **方針：作品の画像と出典の書名は、どちらも出典の本の Amazon（買える版）へリンクします。**どのページに作品を載せるときも `content.py` の `_work()` でカードを作ってください（`book` ＝出典の本は必須）。
  - ブログ本文に `![説明](/assets/img/works/〜.jpg)` で載せた作品も、`WORKS` に登録されていれば自動で出典の本の Amazon へリンクされます。
- 日本語の改行: 日本語ページは書き出しの直前に `build.py` の `typeset_ja()` を通り、文節の切れ目に `<wbr>` を入れ、最後の行が1〜2文字だけにならないよう末尾のことばを `<jp-n>`（折り返さない）でまとめます。「お気軽に」「使い方」「60分」のように切りたくないまとまりは `_jt_glue_ranges()`、切れ目の決まりは `_jt_brk()`。新しい部品で改行がおかしいときは、`assets/style.css` の `word-break:keep-all` の対象や `JT_WIDOW_AT` に足してください。JavaScript で後から入れる文は対象外です（研究マップは `research.js` の `escT()`）。

## 検索エンジン対策

ページごとのタイトルと説明文、日英の対応（hreflang）、構造化データ（法人・役員・書籍・記事・パンくず）。トップのタイトルは「「色と形」でイメージを見える化｜…」で、「色と形」「イメージ」を先頭に置いています。全ページのフッターに役員4人の名前と役員紹介へのリンク、サイトマップ（日英・最終更新日つき）、ブログのRSS、記事ごとの関連記事と書籍への内部リンク。
