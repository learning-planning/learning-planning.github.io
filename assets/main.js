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
    window.addEventListener('resize', () => { if (window.innerWidth > 1320) close(); });
  }

  // 画像が読み込めないときは、デザインされた代替表示（.fb）を見せる
  const fail = img => img.remove();
  document.querySelectorAll('img[data-fb]').forEach(img => {
    if (img.complete && img.naturalWidth === 0) fail(img);
    else img.addEventListener('error', () => fail(img), { once: true });
  });

  // トップのカルーセル（ブログの記事・note 人気記事。どちらも6.5秒ごとに、同じタイミングで入れ替え）
  // data-offset（ミリ秒）があれば、最初の切り替えをその分だけ遅らせる（ブログと note が同時に切り替わらないように）
  // 一時停止は「一時停止ボタン」「マウスを乗せている間」「キーボードで操作している間」だけ。
  // タップや記事を開いて戻ってきたあとに止まったままにならないよう、:hover や :focus では止めない。
  document.querySelectorAll('[data-rotator]').forEach(root => {
    const slides = [...root.querySelectorAll('.nr-slide')];
    const dots = [...root.querySelectorAll('.nr-dots button')];
    const track = root.querySelector('.nr-track');
    const pause = root.querySelector('.nr-pause');
    if (slides.length < 2 || !pause) return;
    const DUR = 6500, STEP = 100;
    let cur = 0, t = -(parseInt(root.dataset.offset, 10) || 0), playing = true, mouse = false, kbd = false;
    const bar = () => dots.forEach((d, k) => d.style.setProperty('--p', k !== cur ? 0 : (playing ? Math.min(Math.max(t, 0) / DUR, 1) : 1)));
    const go = (i, byUser) => {
      cur = (i + slides.length) % slides.length;
      t = 0;
      slides.forEach((s, k) => s.classList.toggle('is-on', k === cur));
      dots.forEach((d, k) => k === cur ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current'));
      if (byUser) track.setAttribute('aria-live', 'polite');
      bar();
    };
    const play = on => {
      playing = on;
      root.classList.toggle('playing', on);
      pause.setAttribute('aria-label', on ? pause.dataset.pause : pause.dataset.play);
      if (on) track.setAttribute('aria-live', 'off');
      bar();
    };
    setInterval(() => {
      if (!playing || mouse || kbd || document.hidden) return;
      t += STEP;
      if (t >= DUR) go(cur + 1); else bar();
    }, STEP);
    root.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') mouse = true; });
    root.addEventListener('pointerleave', () => { mouse = false; });
    root.addEventListener('focusin', e => { try { kbd = e.target.matches(':focus-visible'); } catch (err) { kbd = false; } });
    root.addEventListener('focusout', e => { if (!root.contains(e.relatedTarget)) kbd = false; });
    window.addEventListener('pageshow', () => { mouse = false; kbd = false; });
    dots.forEach((d, k) => d.addEventListener('click', () => go(k, true)));
    root.querySelector('.nr-prev').addEventListener('click', () => go(cur - 1, true));
    root.querySelector('.nr-next').addEventListener('click', () => go(cur + 1, true));
    pause.addEventListener('click', () => play(!playing));
    root.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') { go(cur - 1, true); e.preventDefault(); }
      if (e.key === 'ArrowRight') { go(cur + 1, true); e.preventDefault(); }
    });
    let x0 = null;
    track.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    track.addEventListener('touchend', e => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1), true);
      x0 = null;
    }, { passive: true });
    play(true);
  });

  // ブログ記事の「色をおくる」ボタン（いいね・スキの代わりの、研究所オリジナルの印。2026年12月9日）
  // 押すと花びらに色がつき、記事の名前と日時を Google フォームと Google アナリティクスに記録する（お名前などは送らない）。
  // 同じブラウザで同じ記事を二度数えないよう、押したことを localStorage に覚えておく。
  document.querySelectorAll('[data-sendc]').forEach(box => {
    let d = {};
    try { d = JSON.parse(box.dataset.sendc); } catch (err) { return; }
    const btn = box.querySelector('.sc-btn');
    const key = 'lpi-sendc:' + d.lang + ':' + d.slug;
    const show = anim => {
      box.classList.add('is-sent');
      if (anim) box.classList.add('is-anim');
      btn.setAttribute('aria-pressed', 'true');
    };
    try { if (localStorage.getItem(key)) show(false); } catch (err) { /* 保存できない環境でも押せる */ }
    btn.addEventListener('click', () => {
      if (box.classList.contains('is-sent')) return;
      show(true);
      try { localStorage.setItem(key, new Date().toISOString()); } catch (err) { /* 何もしない */ }
      if (d.form && d.fields) {
        const body = new URLSearchParams();
        Object.keys(d.fields).forEach(k => body.append(k, d.fields[k]));
        fetch(d.form, { method: 'POST', mode: 'no-cors', body: body }).catch(() => {});
      }
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'send_color', { article_slug: d.slug, article_title: d.title, language: d.lang });
      }
    });
  });

  // 「PC版を表示」「スマホ版を表示」：選んだ表示を覚えておき（次のページでも有効）、ページを開き直す
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-view]');
    if (!a) return;
    e.preventDefault();
    const pc = a.dataset.view === 'pc';
    try {
      if (pc) localStorage.setItem('lpi-view', 'pc'); else localStorage.removeItem('lpi-view');
      // reload() だと拡大率が引き継がれるため、同じページを新しく開き直す
      location.replace(location.pathname + location.search);
    } catch (err) {
      document.documentElement.classList.toggle('pc-view', pc);
      document.querySelector('meta[name="viewport"]').setAttribute('content', pc ? 'width=1280' : 'width=device-width, initial-scale=1');
    }
  });
}
