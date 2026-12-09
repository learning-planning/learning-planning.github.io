/** @OnlyCurrentDoc */  // このスプレッドシートだけを読み書きする（ほかのファイルには触れない）
/**
 * ブログの「なるほど」ボタンの記録と回数（一般社団法人ラーニング・プランニング研究所）
 * 2026年12月9日。Google Apps Script のウェブアプリとして、法人の Google アカウントのスプレッドシートで動かす。
 *
 * ・ボタンが押されると（POST）、シート「記録」に「押された日時・記事（slug）・言語・記事のタイトル・記事のURL」を1行足す。
 *   押した人のお名前・メールアドレスなどは受け取らない・記録しない。
 * ・サイトのページ（GET）には、記事ごとの回数（日英の合計）を返す。60秒だけキャッシュする。
 *
 * 設定のしかた（1回だけ）:
 *  1. 法人の Google アカウントで、新しいスプレッドシート「ブログ「なるほど」の記録」を作る
 *     （タイムゾーンは、最初の記録のときにスクリプトが「東京」に設定する）。
 *  2. 拡張機能 → Apps Script を開き、このファイルの中身をすべて貼り付けて保存する。
 *  3. デプロイ → 新しいデプロイ → 種類「ウェブアプリ」、次のユーザーとして実行「自分」、アクセスできるユーザー「全員」→ デプロイ。
 *     はじめての承認で「このアプリは Google で確認されていません」と出たら、「詳細」→「（安全ではないページ）に移動」→「許可」。
 *     （このスクリプトが使うのは、このスプレッドシートへの書き込みだけ）
 *  4. 表示された「ウェブアプリの URL」（…/exec）を、サイトの .github/scripts/content.py の NARUHODO_API に入れる。
 *  コードを直したら、デプロイ → デプロイを管理 → 編集 → バージョン「新バージョン」→ デプロイ（URL は変わらない）。
 */
const SHEET = '記録';
const HEADER = ['押された日時', '記事（slug）', '言語', '記事のタイトル', '記事のURL'];
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+){0,11}$/;
const SITE = 'https://learning-planning.github.io/';

function doGet() {
  return json_(counts_());
}

function doPost(e) {
  let d = {};
  try {
    d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
  } catch (err) {
    d = (e && e.parameter) || {};
  }
  const slug = String(d.slug || '');
  const lang = String(d.lang || '');
  const url = String(d.url || '');
  if (!SLUG.test(slug) || !/^(ja|en)$/.test(lang) || (url && url.indexOf(SITE) !== 0)) {
    return json_({ ok: false });
  }
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    sheet_().appendRow([new Date(), slug, lang, String(d.title || '').slice(0, 200), url.slice(0, 300)]);
    CacheService.getScriptCache().remove('counts');
  } finally {
    lock.releaseLock();
  }
  return json_({ ok: true });
}

function counts_() {
  const cache = CacheService.getScriptCache();
  const hit = cache.get('counts');
  if (hit) return JSON.parse(hit);
  const sh = sheet_();
  const last = sh.getLastRow();
  const counts = {};
  if (last > 1) {
    sh.getRange(2, 2, last - 1, 1).getValues().forEach(function (r) {
      const s = String(r[0] || '');
      if (s) counts[s] = (counts[s] || 0) + 1;
    });
  }
  const out = { counts: counts, updated: new Date().toISOString() };
  cache.put('counts', JSON.stringify(out), 60);
  return out;
}

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET);
  if (!sh) {
    ss.setSpreadsheetTimeZone('Asia/Tokyo');
    sh = ss.insertSheet(SHEET);
    sh.appendRow(HEADER);
    sh.setFrozenRows(1);
    sh.getRange('A:A').setNumberFormat('yyyy/mm/dd hh:mm:ss');
  }
  return sh;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
