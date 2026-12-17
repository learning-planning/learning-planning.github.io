/**
 * ホームページの「お問い合わせ」フォーム（法人の Google アカウントの Google フォーム）に回答が届いたら、
 * 法人のアドレスに、回答の中身を書いたお知らせメールを送る（2026年12月17日、ご依頼）。
 *
 * 置き場所：法人の Google アカウントの Apps Script（単独のプロジェクト「ホームページのお問い合わせ通知」）。
 * 使い方：setup() を一度だけ実行する。フォームを仕上げ（メールアドレス・お問い合わせ内容の欄、送信後のメッセージ）、
 *         「フォームが送信されたら onContact を動かす」きっかけ（トリガー）を登録する。もう一度実行しても重ならない。
 * メール：件名「【お問い合わせ】種類｜お名前 様」。このメールに返信すると、お問い合わせの方（入力されたアドレス）に届く。
 */
const FORM_ID = '1gBr4CsSnuZoDH-LjPZSOWXQPAWWWkY7-sGb-38Iaohg';
const TO = 'learning.planning.institute@gmail.com';
const NAME_TITLE = 'お名前 / Name';
const TOPIC_TITLE = 'お問い合わせの種類 / Topic';
const EMAIL_TITLE = 'メールアドレス / Email';
const MSG_TITLE = 'お問い合わせ内容 / Message';

function setup() {
  const form = FormApp.openById(FORM_ID);
  // 1) 書きかけの、題のない質問を消す
  form.getItems().forEach(function (it) { if (!it.getTitle().trim()) form.deleteItem(it); });
  const titles = form.getItems().map(function (it) { return it.getTitle(); });
  // 2) メールアドレス（お名前のすぐ下、必須、メールの形かを確かめる）
  if (titles.indexOf(EMAIL_TITLE) < 0) {
    const item = form.addTextItem().setTitle(EMAIL_TITLE).setRequired(true)
      .setHelpText('ご返信先のメールアドレス / We will reply to this address')
      .setValidation(FormApp.createTextValidation()
        .setHelpText('メールアドレスの形でご入力ください / Please enter a valid email address')
        .requireTextIsEmail().build());
    const nameIdx = titles.indexOf(NAME_TITLE);
    form.moveItem(item.getIndex(), nameIdx < 0 ? 0 : nameIdx + 1);
  }
  // 3) お問い合わせ内容（いちばん下、必須）
  if (titles.indexOf(MSG_TITLE) < 0) {
    form.addParagraphTextItem().setTitle(MSG_TITLE).setRequired(true);
  }
  // 4) 送信後に出すメッセージ
  form.setConfirmationMessage('お問い合わせありがとうございます。内容を確認のうえ、ご入力のメールアドレスにご返信します。\n'
    + 'Thank you for getting in touch. We will reply by email.');
  // 5) 送信されたら onContact（きっかけは1つだけにする）
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'onContact') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('onContact').forForm(form).onFormSubmit().create();
  console.log('回答用URL: ' + form.getPublishedUrl());
  console.log(form.getItems().map(function (it) { return it.getIndex() + ' ' + it.getTitle() + ' (' + it.getType() + ')'; }).join('\n'));
}

function onContact(e) {
  const r = e.response;
  const ans = {}, lines = [];
  r.getItemResponses().forEach(function (ir) {
    const t = ir.getItem().getTitle();
    let v = ir.getResponse();
    if (Array.isArray(v)) v = v.join(', ');
    ans[t] = String(v);
    lines.push('■ ' + t + '\n' + v + '\n');
  });
  const name = ans[NAME_TITLE] || '';
  const topic = (ans[TOPIC_TITLE] || '').split(' / ')[0];
  const email = (ans[EMAIL_TITLE] || '').trim();
  const when = Utilities.formatDate(r.getTimestamp(), 'Asia/Tokyo', 'yyyy年M月d日 HH:mm');
  const body = 'ホームページのお問い合わせフォームから、新しいお問い合わせが届きました。\n'
    + '（このメールに返信すると、お問い合わせの方のメールアドレスに届きます）\n\n'
    + '受付日時：' + when + '\n\n' + lines.join('\n')
    + '\n――\nこれまでの回答の一覧：https://docs.google.com/forms/d/' + FORM_ID + '/edit#responses\n';
  const opt = { name: 'ホームページのお問い合わせ' };
  if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) opt.replyTo = email;
  MailApp.sendEmail(TO, '【お問い合わせ】' + (topic ? topic + '｜' : '') + (name || 'お名前なし') + ' 様', body, opt);
}
