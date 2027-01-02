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

  // 道徳教材つながりマップの入口：「教材から選ぶ」（学年のタブ。小学校・中学校それぞれ）と「内容項目から選ぶ」を切りかえる。
  // ?g=es5 や ?item=B3（?item=all）のようにアドレスにも残し、送ったり戻ったりしても同じ教材が開く
  document.querySelectorAll('[data-mm-pick]').forEach(box => {
    const cols = [...box.querySelectorAll('[data-mm-tabs]')], modes = [...box.querySelectorAll('.mm-mode button')];
    const items = [...box.querySelectorAll('.mm-items button')], sp = new URLSearchParams(location.search), g = {};
    let mode = 'grade', item = '';
    const show = save => {
      const im = mode === 'item';
      box.classList.toggle('by-item', im);
      modes.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === mode)));
      box.querySelectorAll('[data-for]').forEach(e => { e.hidden = e.dataset.for !== mode; });
      items.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.i === item)));
      cols.forEach(col => {
        const v = g[col.dataset.mmTabs] || '';
        col.querySelector('.mm-tabs').hidden = im;
        col.querySelectorAll('.mm-tabs button').forEach(b => { if (!b.disabled) b.setAttribute('aria-pressed', String(b.dataset.g === v)); });
        let n = 0;
        col.querySelectorAll('.mm-ccs li').forEach(li => {
          const ok = im ? !item || li.dataset.i.split(' ').includes(item) : !v || li.dataset.g.split(' ').includes(v);
          li.hidden = !ok; n += ok;
        });
        col.querySelector('.mm-none').hidden = n > 0;
      });
      if (!save) return;
      const u = new URL(location.href), gs = Object.entries(g).filter(x => x[1]).map(x => x.join('')).join(',');
      u.searchParams.delete('g'); u.searchParams.delete('item');
      if (im) u.searchParams.set('item', item || 'all'); else if (gs) u.searchParams.set('g', gs);
      try { history.replaceState(null, '', u.pathname + u.search.replace(/%2C/g, ',') + u.hash); } catch (e) { /* 使えないときは、しぼるだけ */ }
    };
    modes.forEach(b => b.addEventListener('click', () => { mode = b.dataset.mode; show(true); }));
    items.forEach(b => b.addEventListener('click', () => { item = b.dataset.i; show(true); }));
    cols.forEach(col => {
      const lv = col.dataset.mmTabs, bs = [...col.querySelectorAll('.mm-tabs button:not(:disabled)')];
      bs.forEach(b => b.addEventListener('click', () => { g[lv] = b.dataset.g; show(true); }));
      const q = (sp.get('g') || '').split(',').find(x => x.startsWith(lv));
      if (q && bs.some(b => b.dataset.g === q.slice(lv.length))) g[lv] = q.slice(lv.length);
    });
    const qi = sp.get('item');
    if (qi) { mode = 'item'; if (items.some(b => b.dataset.i === qi)) item = qi; }
    show(false);
  });
  // 期限のあるお知らせ（data-until＝締め切りの日時）。過ぎていたら .closed を付ける
  // （道徳教材つながりマップの「次にマップにしてほしい教材」の募集：フォームを隠して「締め切りました」を出し、お知らせは消す）
  document.querySelectorAll('[data-until]').forEach(el => {
    const t = Date.parse(el.dataset.until);
    if (!isNaN(t) && Date.now() > t) {
      el.classList.add('closed');
      el.querySelectorAll('iframe').forEach(f => f.remove());
    }
  });

  // YouTube の動画（2026年12月28日）：サムネイルを押したときにだけ、プライバシー強化モードのプレーヤーをその場に読み込む。
  // ctrl・⌘・shift を押しながら押したとき（新しいタブで開くなど）は、ふつうのリンクのまま YouTube を開く。
  document.addEventListener('click', e => {
    const a = e.target.closest('a.yt-play[data-yt]');
    if (!a || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const id = a.dataset.yt;
    if (!/^[\w-]{6,20}$/.test(id)) return;
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;
    f.title = a.getAttribute('aria-label') || 'YouTube';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    const box = a.parentNode;
    box.classList.add('playing');
    box.replaceChildren(f);
    f.focus();
  });

  // ワークショップ／研修の雰囲気動画（2026年12月30日）：ボタン（details）を開いたら、そのままプレーヤーを読み込む
  document.addEventListener('toggle', e => {
    const d = e.target;
    if (!(d instanceof HTMLDetailsElement) || !d.matches('details.wk-video')) return;
    const box = d.querySelector('.yt');
    if (!box) return;
    if (d.open) {
      if (!box.dataset.orig) box.dataset.orig = box.innerHTML;
      const a = box.querySelector('a.yt-play[data-yt]');
      if (a) a.click();
    } else if (box.dataset.orig && box.querySelector('iframe')) {
      box.innerHTML = box.dataset.orig; box.classList.remove('playing');  // 閉じたら止める
    }
  }, true);

  // 引用のしかたの「閲覧日」：ページを開いた日を入れる（data-today="ja" / "en"）
  document.querySelectorAll('[data-today]').forEach(el => {
    const d = new Date();
    el.textContent = el.dataset.today === 'ja' ? `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日`
      : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
  });
  // 「コピーする」ボタン（data-copy＝コピーする要素のセレクター）。押すとボタンの文字が data-done に2秒変わる
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-copy]');
    if (!b) return;
    const el = document.querySelector(b.dataset.copy);
    if (!el) return;
    const text = el.innerText.trim();
    const done = () => {
      const was = b.textContent;
      b.textContent = b.dataset.done || '✓';
      setTimeout(() => { b.textContent = was; }, 2000);
    };
    const fallback = () => {  // クリップボードが使えないときは、文字を選んだ状態にする
      const r = document.createRange();
      r.selectNodeContents(el);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(r);
      try { if (document.execCommand('copy')) done(); } catch (err) { /* 選んだ状態のまま */ }
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback);
    else fallback();
  });

  // 画像が読み込めないときは、デザインされた代替表示（.fb）を見せる
  const fail = img => img.remove();
  document.querySelectorAll('img[data-fb]').forEach(img => {
    if (img.hasAttribute('data-src') && !img.getAttribute('src')) { img.addEventListener('error', () => fail(img), { once: true }); return; }  // 表示の直前に読み込む画像（X の欄）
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
    // 件数の多い欄（X の50件）は、点の代わりに進み具合のバー1本と「3 / 50」の番号（.nr-count）
    const cbar = root.querySelector('.nr-count .nr-bar');
    const num = root.querySelector('.nr-num');
    let cur = 0, t = -(parseInt(root.dataset.offset, 10) || 0), playing = true, mouse = false, kbd = false;
    const bar = () => {
      const p = playing ? Math.min(Math.max(t, 0) / DUR, 1) : 1;
      dots.forEach((d, k) => d.style.setProperty('--p', k !== cur ? 0 : p));
      if (cbar) cbar.style.setProperty('--p', p);
    };
    // data-src の画像は、そのスライドと次のスライドを見せる直前に読み込む（X の50件を一度に読み込まないように）
    const load = k => slides[(k + slides.length) % slides.length].querySelectorAll('img[data-src]').forEach(im => {
      im.src = im.dataset.src; im.removeAttribute('data-src');
    });
    load(0); load(1);
    const go = (i, byUser) => {
      cur = (i + slides.length) % slides.length;
      load(cur); load(cur + 1);
      t = 0;
      slides.forEach((s, k) => s.classList.toggle('is-on', k === cur));
      dots.forEach((d, k) => k === cur ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current'));
      if (num) num.textContent = (cur + 1) + ' / ' + slides.length;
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

  // ブログ記事の「なるほど」ボタン（いいね・スキの代わりの、研究所オリジナルの印。2026年12月9日）
  // 押すと花びらに色がつき、記事と日時を記録先（<meta name="lpi-nh">、法人の Google スプレッドシート）と
  // Google アナリティクスに送る（お名前などは送らない）。同じブラウザで同じ記事は一度だけ（localStorage）。
  // 記録先があるときは、押された回数（日英の合計）を記事のボタンの横とトップのブログ新着に出す。
  const nhApi = (document.querySelector('meta[name="lpi-nh"]') || {}).content || '';
  const nhSet = (slug, n) => {
    document.querySelectorAll('[data-nh="' + slug + '"]').forEach(el => {
      const num = el.querySelector('.nh-n');
      if (num) num.textContent = n;
      if (el.dataset.nhLabel) el.setAttribute('aria-label', el.dataset.nhLabel.replace('{n}', n));
    });
  };
  const nhMine = () => {  // このブラウザで押した記事（記録先に届く前でも、自分の分を数に入れるため）
    const out = {};
    try {
      Object.keys(localStorage).forEach(k => {
        const m = k.match(/^lpi-sendc:(?:ja|en):(.+)$/);
        if (m) out[m[1]] = localStorage.getItem(k);
      });
    } catch (err) { /* 何もしない */ }
    return out;
  };
  if (nhApi && document.querySelector('[data-nh]')) {
    const show = counts => {
      const mine = nhMine();
      document.querySelectorAll('[data-nh]').forEach(el => {
        const slug = el.dataset.nh;
        let n = counts[slug] || 0;
        if (mine[slug] && n < 1) n = 1;
        nhSet(slug, n);
      });
    };
    let cached = null;
    try { cached = JSON.parse(sessionStorage.getItem('lpi-nh') || 'null'); } catch (err) { cached = null; }
    if (cached && Date.now() - cached.t < 60000) show(cached.c);
    else fetch(nhApi).then(r => r.json()).then(d => {
      const c = d.counts || {};
      try { sessionStorage.setItem('lpi-nh', JSON.stringify({ t: Date.now(), c: c })); } catch (err) { /* 何もしない */ }
      show(c);
    }).catch(() => {});
  }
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
      if (nhApi) {
        const num = box.querySelector('.sc-count .nh-n');
        const n = (parseInt(num && num.textContent, 10) || 0) + 1;
        nhSet(d.slug, n);
        try {
          const c = JSON.parse(sessionStorage.getItem('lpi-nh') || 'null');
          if (c) { c.c[d.slug] = n; sessionStorage.setItem('lpi-nh', JSON.stringify(c)); }
        } catch (err) { /* 何もしない */ }
        fetch(nhApi, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' },
          body: JSON.stringify({ slug: d.slug, lang: d.lang, title: d.title, url: d.url }) }).catch(() => {});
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

// トップの「Explore」（2026年12月28日）：くるっと前に出てくる立体のカードと、ひらいた中身（dialog）
document.querySelectorAll('.exp').forEach(root => {
  const cards = [...root.querySelectorAll('.ex-card')], n = cards.length;
  if (!n) return;
  const chips = [...root.querySelectorAll('.ex-chips button')], autoBtn = root.querySelector('.ex-auto');
  const stage = root.querySelector('.ex-stage'), dlg = root.querySelector('.ex-dlg'), body = dlg.querySelector('.ex-body');
  const home = root.querySelector('.ex-panels');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let cur = 0, timer = null, hover = false, panel = null, opener = null;
  const lay = () => {
    // カードを輪の上に並べる：前の1枚がいちばん下・手前、奥へ行くほど小さく上へ。真後ろのカードも前のカードの上からのぞく
    const w = cards[0].offsetWidth || 280, narrow = innerWidth <= 620, mid = innerWidth <= 999;
    const RX = w * (narrow ? .7 : mid ? .82 : .98), RZ = narrow ? 170 : 230, LIFT = narrow ? 74 : 96;
    cards.forEach((c, i) => {
      let d = ((i - cur) % n + n) % n; if (d > n / 2) d -= n;
      const ad = Math.abs(d), th = d * 2 * Math.PI / n, back = (1 - Math.cos(th)) / 2;  // back：0＝前、1＝真後ろ
      const v = { '--x': Math.sin(th) * RX + 'px', '--z': -back * 2 * RZ + 'px', '--y': Math.pow(back, .8) * LIFT + 'px',
        '--r': -Math.sin(th) * 30 + 'deg', '--o': (1 - back * .45).toFixed(3), '--b': (1 - back * .42).toFixed(3), '--zi': Math.round(10 - back * 8) };
      for (const k in v) c.style.setProperty(k, v[k]);
      c.classList.toggle('is-front', d === 0); c.classList.remove('is-far');
      c.setAttribute('aria-hidden', d === 0 ? 'false' : 'true');
      c.querySelectorAll('a').forEach(a => { a.tabIndex = d === 0 ? 0 : -1; });
    });
    chips.forEach((b, i) => b.setAttribute('aria-pressed', i === cur ? 'true' : 'false'));
    const ul = chips[cur] && chips[cur].closest('ul'), li = chips[cur] && chips[cur].parentElement;
    if (ul && ul.scrollWidth > ul.clientWidth) ul.scrollTo({ left: li.offsetLeft - ul.offsetLeft - (ul.clientWidth - li.offsetWidth) / 2, behavior: 'smooth' });
  };
  const go = i => { cur = ((i % n) + n) % n; lay(); };
  const stop = () => { clearInterval(timer); timer = null; autoBtn.classList.add('paused'); autoBtn.setAttribute('aria-label', autoBtn.dataset.play); };
  const start = () => {
    clearInterval(timer); autoBtn.classList.remove('paused'); autoBtn.setAttribute('aria-label', autoBtn.dataset.pause);
    timer = setInterval(() => { if (!hover && !panel && !document.hidden) go(cur + 1); }, 5200);
  };
  autoBtn.addEventListener('click', () => timer ? stop() : start());
  root.querySelector('.ex-prev').addEventListener('click', () => { stop(); go(cur - 1); });
  root.querySelector('.ex-next').addEventListener('click', () => { stop(); go(cur + 1); });
  chips.forEach((b, i) => b.addEventListener('click', () => { stop(); go(i); }));
  stage.addEventListener('mouseenter', () => { hover = true; });
  stage.addEventListener('mouseleave', () => { hover = false; });
  root.addEventListener('focusin', () => { hover = true; });
  root.addEventListener('focusout', () => { hover = false; });
  root.addEventListener('keydown', e => {
    if (panel || !/^Arrow(Left|Right)$/.test(e.key) || e.target.closest('input,textarea')) return;
    e.preventDefault(); stop(); go(cur + (e.key === 'ArrowRight' ? 1 : -1));
  });
  // 横になぞって回す（スマホ）。少し動いただけなら押したことにする
  let x0 = null, moved = false;
  stage.addEventListener('pointerdown', e => { x0 = e.clientX; moved = false; });
  stage.addEventListener('pointermove', e => { if (x0 !== null && Math.abs(e.clientX - x0) > 10) moved = true; });
  stage.addEventListener('pointerup', e => {
    if (x0 === null) return;
    const dx = e.clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) { stop(); go(cur + (dx < 0 ? 1 : -1)); }
  });
  const open = (id, from) => {
    const p = document.getElementById(id);
    if (!p || !p.classList.contains('ex-panel')) return false;
    panel = p; opener = from || null; body.appendChild(p);
    dlg.setAttribute('aria-label', p.dataset.title || '');
    document.documentElement.classList.add('ex-lock');
    dlg.showModal(); dlg.querySelector('.ex-dlg-in').scrollTop = 0; stop();
    return true;
  };
  dlg.addEventListener('close', () => {
    if (panel) home.appendChild(panel);
    panel = null; document.documentElement.classList.remove('ex-lock');
    if (location.hash) history.replaceState(null, '', location.pathname + location.search);
    if (opener) opener.focus({ preventScroll: true });
  });
  dlg.querySelector('.ex-x').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  cards.forEach((c, i) => c.addEventListener('click', e => {
    if (moved) { e.preventDefault(); return; }
    if (!c.classList.contains('is-front')) { e.preventDefault(); stop(); go(i); return; }
    const a = e.target.closest('.ex-open');
    if (a && open(a.dataset.ex, a)) e.preventDefault();
  }));
  // /#iro-katachi などで来たときは、そのカードを前に出して中身をひらく
  const fromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const k = cards.findIndex(c => c.dataset.id === id);
    if (k >= 0) { go(k); open(id); }
  };
  root.classList.add('ex-on');
  lay();
  let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(lay, 150); });
  if (location.hash) fromHash();
  if (!calm && !panel) start(); else stop();
  window.addEventListener('hashchange', fromHash);
});
