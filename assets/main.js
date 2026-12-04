/* 一般社団法人ラーニング・プランニング研究所 — サイト共通スクリプト */
{
  // メニュー（スマートフォン・タブレット）
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('gnav');
  if (btn && nav) {
    const close = () => { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', () => {
      const open = !nav.classList.contains('open');
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    nav.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    window.addEventListener('resize', () => { if (window.innerWidth > 1240) close(); });
  }

  // 画像が読み込めないときは、デザインされた代替表示（.fb）を見せる
  const fail = img => img.remove();
  document.querySelectorAll('img[data-fb]').forEach(img => {
    if (img.complete && img.naturalWidth === 0) fail(img);
    else img.addEventListener('error', () => fail(img), { once: true });
  });
}
