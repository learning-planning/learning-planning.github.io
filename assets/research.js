/* 研究業績（2026年12月25日。12月27日：ことばを入れるモード・別の宇宙・横向き表示）
   1) 研究業績ページ：論文の並べ方（年代順・分野別・種類別）の切り替え
   2) 論文のつながりマップ：論文を押すたびに、論文と論文をつなぐキーワードが見つかる（データは .github/scripts/research.py） */
(function () {
  "use strict";
  var list = document.querySelector(".rs-list");
  if (list) initList(list);
  var map = document.getElementById("rmap");
  /* 期間で選ぶ（12/27 ご依頼。道徳教材つながりマップ）：data.opts.yearFilter のとき、マップの上に「すべての年／年代を区切る」を出す。
     期間を変えると、ページの中身をはじめの状態にもどして、選んだ期間の資料だけでマップを作りなおす（?from=1990&to=2010 でも開ける） */
  /* 資料をしぼる（12/28 ご依頼。道徳教材つながりマップ）：data.opts.pubFilter のとき、マップの上に「資料の種類」（指導案・授業の資料／論文・研究・解説）と
     「発行元」（点の色：教育委員会・学校・大学など）の切りかえを出す。押すとすぐ、その資料だけでマップを作りなおす（?kind=lesson&pub=board,school でも開ける）。
     PF = { pub: 発行元の種類の id の配列（null＝すべて）, kg: "lesson"／"study"（null＝すべて） } */
  /* 条件を重ねてさがす（2027/1/2 ご依頼）：data.opts.facets のとき、PF に ks（キーワードの code の配列。全部あてはまる資料だけ）と mx（文部科学省だけ）が加わる。
     ?has=yakuwari,sheet&org=mext&from=2018 でも開ける */
  var MAPGEN = 0, MAPHOST = null, MAPPRISTINE = null, YR = null, PF = null, FGOPEN = null, FKEY = null, FDOPEN = null, FDTOP = 0, SHOWONLY = false;
  if (map) bootMap(map);
  function bootMap(m) {
    var d0 = {};
    try { d0 = JSON.parse(document.getElementById("rmap-data").textContent); } catch (e) { d0 = {}; }
    var o0 = d0.opts || {};
    if (o0.yearFilter || o0.pubFilter) {
      MAPHOST = [document.querySelector("[data-rmap-host]"), m.closest("main")].filter(function (h) { return h && h.contains(m); })[0] || document.body;
      MAPPRISTINE = MAPHOST.innerHTML;
      if (o0.yearFilter) YR = yearsFromUrl();
      try { SHOWONLY = new URLSearchParams(location.search).get("show") === "only"; } catch (e) { SHOWONLY = false; }
      if (o0.pubFilter) PF = pubsFromUrl(Object.keys(d0.fields || {}), o0.kindGroups || {}, o0.facets);
    }
    initMap(m);
  }
  function pubsFromUrl(fids, kgs, facets) {
    try {
      var q = new URLSearchParams(location.search), pub = q.get("pub"), kg = q.get("kind");
      var f = pub == null ? null : pub.split(",").filter(function (x) { return fids.indexOf(x) >= 0; });
      var codes = [].concat.apply([], (facets || []).map(function (g) { return g.items.map(function (x) { return x[0]; }); }));
      var ks = (q.get("has") || "").split(",").filter(function (x, i, a) { return codes.indexOf(x) >= 0 && a.indexOf(x) === i; });
      var mx = !!facets && q.get("org") === "mext";
      return normPF({ pub: mx ? null : f, kg: kgs[kg] ? kg : null, ks: ks, mx: mx }, fids);
    } catch (e) { return null; }
  }
  function normPF(pf, fids) {  // 何もしぼっていないときは null
    if (!pf) return null;
    var pub = pf.pub && fids && pf.pub.length === fids.length ? null : pf.pub;
    var ks = pf.ks && pf.ks.length ? pf.ks : null;
    return !pub && !pf.kg && !ks && !pf.mx ? null : { pub: pub, kg: pf.kg || null, ks: ks, mx: !!pf.mx };
  }
  function yearsFromUrl() {
    try {
      var q = new URLSearchParams(location.search), a = parseInt(q.get("from"), 10), b = parseInt(q.get("to"), 10);
      return isNaN(a) && isNaN(b) ? null : { from: isNaN(a) ? 0 : a, to: isNaN(b) ? 0 : b };
    } catch (e) { return null; }
  }
  function remap(yr, pf) {  // pf を渡さないときは、いまの「資料をしぼる」のまま
    if (arguments.length > 1) PF = pf;
    YR = yr; MAPGEN++;
    var d0 = MAPHOST.querySelector(".rmap-fcd");
    FDTOP = d0 ? d0.scrollTop : 0;
    var y = window.scrollY || 0;
    MAPHOST.innerHTML = MAPPRISTINE;
    try {
      var u = new URL(location.href);
      ["from", "to", "pub", "kind", "has", "org", "show", "p", "kw", "q", "stars"].forEach(function (k) { u.searchParams.delete(k); });
      if (yr) { if (yr.from) u.searchParams.set("from", yr.from); if (yr.to) u.searchParams.set("to", yr.to); }
      if (PF) { if (PF.kg) u.searchParams.set("kind", PF.kg); if (PF.pub) u.searchParams.set("pub", PF.pub.join(",")); if (PF.ks) u.searchParams.set("has", PF.ks.join(",")); if (PF.mx) u.searchParams.set("org", "mext"); }
      if (SHOWONLY && (yr || PF)) u.searchParams.set("show", "only");
      history.replaceState(null, "", u.pathname + u.search + u.hash);
    } catch (e) { /* アーティファクトの中などでは URL を変えない */ }
    var m = document.getElementById("rmap");
    if (m) initMap(m);
    window.scrollTo(0, y);
    if (FKEY) {  // 作りなおしても、押したボタンにキーボードの位置を残す
      var fb = MAPHOST.querySelector('.rmap-pubs [data-fk="' + FKEY + '"]');
      FKEY = null;
      if (fb) fb.focus({ preventScroll: true });
    }
    var dr = MAPHOST.querySelector(".rmap-fcd");
    if (dr) dr.scrollTop = FDTOP;
  }

  /* ---------------------------------------------------------------- 並べ方 */
  function initList(list) {
    var cfgEl = document.getElementById("rs-groups");
    if (!cfgEl) return;
    var cfg = JSON.parse(cfgEl.textContent);
    var cards = [].slice.call(list.querySelectorAll(".rs-card"));
    var btns = [].slice.call(document.querySelectorAll(".rs-views button"));

    function render(view) {
      var frag = document.createDocumentFragment();
      cfg[view].forEach(function (g) {
        var items = cards.filter(function (c) { return c.dataset[view] === g.id; })
          .sort(function (a, b) { return b.dataset.date.localeCompare(a.dataset.date); });
        if (!items.length) return;
        var sec = document.createElement("section");
        sec.className = "rs-group";
        sec.style.setProperty("--k", g.color);
        var h = document.createElement("h3");
        h.className = "rs-gh";
        h.innerHTML = (g.icon || "") + "<span>" + g.label + "</span><small>" + items.length + cfg.unit + "</small>";
        var box = document.createElement("div");
        box.className = "rs-cards";
        items.forEach(function (c) { box.appendChild(c); });
        sec.appendChild(h);
        sec.appendChild(box);
        frag.appendChild(sec);
      });
      list.textContent = "";
      list.appendChild(frag);
      list.dataset.view = view;
      btns.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.view === view)); });
    }
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        render(b.dataset.view);
        try {
          var u = new URL(location.href);
          if (b.dataset.view === "year") u.searchParams.delete("view"); else u.searchParams.set("view", b.dataset.view);
          history.replaceState(null, "", u);
        } catch (e) { /* 古いブラウザ */ }
      });
    });
    var v = new URLSearchParams(location.search).get("view");
    if (v && cfg[v] && v !== "year") render(v);
  }

  /* ---------------------------------------------------------------- つながりマップ
     ・自動で見つける：点を押すたびに、論文と論文をつなぐキーワードが1つずつ見つかる
     ・ことばを入れる：入れたことばが出てくる論文と、そのことばがつながる
     ・別の宇宙：入れたことばで、まだ読み込んでいない研究を外から探し、右どなりの宇宙に出す（data.opts.ext）
     ・同じ仕組みを、教材「手品師」の資料マップ（試作）でも使う（data.opts.dense） */
  function initMap(root) {
    var GEN = MAPGEN;  // 期間を変えて作りなおしたら、前のマップの動き（くり返し・自動）は止まる
    var data = JSON.parse(document.getElementById("rmap-data").textContent);
    var T = data.ui, O = data.opts || {}, dense = !!O.dense, JA = data.lang !== "en";
    var ALLP = data.papers;  // 期間で絞る前の資料
    if (O.yearFilter && YR) data.papers = data.papers.filter(function (p) {
      var y = +p.year;
      return y && (!YR.from || y >= YR.from) && (!YR.to || y <= YR.to);
    });
    var YRP = data.papers;  // 期間で絞ったあと・資料の種類と発行元で絞る前
    function pfOk(p, pub, kg, ks, mx) {
      return (!pub || pub.indexOf(p.field) >= 0) && (!kg || p.kg === kg) && (!mx || !!p.mx) && (!ks || ks.every(function (k) { return p.fq && p.fq[k]; }));
    }
    if (O.pubFilter && PF) data.papers = data.papers.filter(function (p) { return pfOk(p, PF.pub, PF.kg, PF.ks, PF.mx); });
    /* 全体の中で光らせる（2027/1/2 ご依頼）：条件を選んでも全体のマップはそのままにして、あてはまる資料を光らせ、ほかを薄くする。選んだキーワードは、マップにも札で出す。
       「あてはまる資料だけ」（?show=only）に切りかえると、その資料だけでマップを作る */
    var FIL = data.papers, HITS = null;
    if (O.facets && (PF || YR)) {
      HITS = {};
      FIL.forEach(function (p) { HITS[p.id] = 1; });
      if (!SHOWONLY) data.papers = ALLP;
    }
    var LIT = HITS && !SHOWONLY ? HITS : null;
    var stage = root.querySelector(".rmap-stage");
    var canvas = root.querySelector("canvas");
    var ctx = canvas.getContext("2d");
    var panel = root.querySelector(".rmap-panel");
    var toast = root.querySelector(".rmap-toast");
    var logEl = document.querySelector(".rmap-log");
    var extList = document.querySelector(".rmap-extlist");
    var autoBtn = root.querySelector('[data-act="auto"]');
    var ctrl = root.querySelector(".rmap-ctrl");
    var form = root.querySelector(".rmap-word");
    var qIn = form ? form.querySelector("input") : null;
    var hintEl = root.querySelector(".rmap-hint");
    var warpBtn = root.querySelector(".rmap-warp");
    var fsBtn = root.querySelector(".rmap-fs");
    var go = root.querySelector(".rmap-go");  // 選んだ点のすぐ下に出る「PDFをダウンロード」「J-STAGEで読む」など
    var goW = 0, goH = 0, goFor = null;
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    var font = getComputedStyle(document.body).fontFamily;
    var W = 0, H = 0, dpr = 1, S = 1, cx = 0, cy = 0, side = false, sideW = 0, phone = false;
    var Z = {};  // 文字・点の大きさ（スマホは読める大きさを保つ）
    var now = performance.now();
    /* 見た目の型（2027/1/2 ご依頼）：中学校の教材は data.opts.theme（moral_maps.LEVELS）で、色・空・点の描き方を小学校の教材と分ける */
    var TH = O.theme || {};
    var USERC = TH.user || "#FFE08A";  // 入れたことばの色
    var mode = "auto";

    /* 論文・資料（点） */
    var fieldIds = Object.keys(data.fields);
    var papers = data.papers.map(function (p, i) {
      return Object.assign({}, p, { type: "p", i: i, x: 0, y: 0, vx: 0, vy: 0, r: 18, phase: i * 2.399, found: [], pulse: -1e9, kw: Object.assign({}, p.kw) });
    });
    var byId = {};
    papers.forEach(function (p) { byId[p.id] = p; });
    /* 資料の番号（12/27 ご依頼）：マップの点の中・パネルの一覧・中心文献・PDF の記録で同じ番号を使う。番号は data の no（なければ並び順）。資料が多いマップ（dense）だけで出す */
    var NUM = O.numbers != null ? !!O.numbers : dense;
    papers.forEach(function (p, i) { if (p.no == null) p.no = i + 1; });
    function noTag(p) { return NUM && p && p.type === "p" ? '<b class="rp-no">' + p.no + "</b>" : ""; }
    if (O.layout === "ring") {  // 資料が多いとき：発行元の種類ごと・年の順に、二重の輪に並べる
      var ring = papers.slice().sort(function (a, b) {
        return fieldIds.indexOf(a.field) - fieldIds.indexOf(b.field) || (a.year || 9999) - (b.year || 9999);
      });
      ring.forEach(function (p, k) {
        var a = -Math.PI / 2 + (k + 0.5) * (Math.PI * 2 / ring.length), rr = k % 2 ? 0.80 : 0.97;
        p.ux = Math.cos(a) * rr; p.uy = Math.sin(a) * rr;
      });
    } else if (O.layout === "constellation") {  // 中学校の教材：発行元ごとの「星座」。まとまりのあいだをあけ、半径を大・小・中とずらして、年の順に線で結ぶ
      var cGroups = fieldIds.map(function (f) {
        return papers.filter(function (p) { return p.field === f; }).sort(function (a, b) { return (a.year || 9999) - (b.year || 9999) || a.no - b.no; });
      }).filter(function (g) { return g.length; });
      var cGap = 0.9, cTot = papers.length + cGap * cGroups.length, cPos = 0, cR = [1, 0.66, 0.86, 0.6];
      cGroups.forEach(function (g) {
        g.forEach(function (p, k) {
          var a = -Math.PI * 0.75 + (cPos + k + 0.5 + cGap / 2) * 2 * Math.PI / cTot;
          p.ux = Math.cos(a) * cR[k % 4]; p.uy = Math.sin(a) * cR[k % 4];
          if (k) p.cPrev = g[k - 1];
        });
        cPos += g.length + cGap;
      });
    } else {  // 分野ごとにまとまるように、はじめの位置（楕円の上）を決める
      var perField = {};
      papers.forEach(function (p) { (perField[p.field] = perField[p.field] || []).push(p); });
      fieldIds.forEach(function (f, fi) {
        var ps = perField[f] || [];
        var base = -Math.PI / 2 + fi * (Math.PI * 2 / fieldIds.length) + 0.35;
        ps.forEach(function (p, k) {
          var a = base + (k - (ps.length - 1) / 2) * 0.62;
          p.ux = Math.cos(a) * (0.78 + 0.12 * (k % 2));
          p.uy = Math.sin(a) * (0.78 + 0.12 * ((k + 1) % 2));
        });
      });
    }

    /* キーワード → それが出てくる論文 */
    var kwPapers = {};
    papers.forEach(function (p) {
      Object.keys(p.kw).forEach(function (k) { (kwPapers[k] = kwPapers[k] || []).push(p); });
    });
    var allKw = Object.keys(data.keywords).filter(function (k) { return (kwPapers[k] || []).length >= 2; });
    if (O.facets) {
      var fcH = document.createElement("div");
      fcH.className = "rmap-fch";
      fcH.innerHTML = "<b>" + esc(T.fc_h) + "</b><span>" + escT(T.fc_p) + "</span>";
      root.parentNode.insertBefore(fcH, root);
    }
    if (O.yearFilter) yearBar();
    if (O.pubFilter) pubBar();
    if (YR || PF) syncLists();
    function yearBar() {
      var ys = ALLP.map(function (p) { return +p.year; }).filter(Boolean);
      if (!ys.length) return;
      var dLo = Math.min.apply(null, ys), hi = Math.max.apply(null, ys), lo = Math.min(O.yearMin || dLo, dLo);
      var range = !!YR, f0 = YR && YR.from ? YR.from : lo, t0 = YR && YR.to ? YR.to : 0;
      function opts(sel, latest) {
        var h = latest ? '<option value=""' + (sel ? "" : " selected") + ">" + esc(T.yr_latest) + "</option>" : "";
        for (var y = hi; y >= lo; y--) h += '<option value="' + y + '"' + (y === sel ? " selected" : "") + ">" + y + esc(T.yr_unit || "") + "</option>";
        return h;
      }
      var st = !range ? T.yr_st_all.replace("{n}", ALLP.length).replace("{a}", dLo).replace("{b}", hi) :
        (YR.to ? T.yr_st_range.replace("{b}", YR.to) : T.yr_st_from).replace("{a}", YR.from || lo).replace("{n}", YRP.length).replace("{N}", ALLP.length);
      var bar = document.createElement("div");
      bar.className = "rmap-years";
      bar.setAttribute("role", "group");
      bar.setAttribute("aria-label", T.yr_label);
      bar.innerHTML = '<span class="lab">' + esc(T.yr_label) + "</span>" +
        '<button type="button" data-ym="all" aria-pressed="' + !range + '">' + esc(T.yr_all) + "</button>" +
        '<button type="button" data-ym="range" aria-pressed="' + range + '">' + esc(T.yr_range) + "</button>" +
        '<span class="yr-sel"' + (range ? "" : " hidden") + '><label>' + esc(T.yr_pre0 || "") + '<select data-y0>' + opts(f0) + "</select>" + esc(T.yr_post0 || "") + "</label>" +
        '<label>' + esc(T.yr_pre1 || "") + '<select data-y1>' + opts(t0, true) + "</select>" + esc(T.yr_post1 || "") + "</label>" +
        '<button type="button" class="yr-go">' + esc(T.yr_apply) + "</button></span>" +
        '<span class="yr-st">' + esc(st) + (range && ALLP.length > ys.length ? " " + esc(T.yr_unknown) : "") + (range && !YRP.length ? " " + esc(T.yr_none) : "") + "</span>";
      root.parentNode.insertBefore(bar, root);
      var sel = bar.querySelector(".yr-sel");
      bar.querySelector('[data-ym="all"]').addEventListener("click", function () { if (YR) remap(null); });
      bar.querySelector('[data-ym="range"]').addEventListener("click", function () {
        sel.hidden = false; this.setAttribute("aria-pressed", "true"); bar.querySelector('[data-ym="all"]').setAttribute("aria-pressed", "false");
        bar.querySelector("[data-y0]").focus();
      });
      bar.querySelector(".yr-go").addEventListener("click", function () {
        var a = parseInt(bar.querySelector("[data-y0]").value, 10) || lo, b = parseInt(bar.querySelector("[data-y1]").value, 10) || 0;
        if (b && b < a) { var t = a; a = b; b = t; }
        remap({ from: a, to: b });
      });
    }
    function pubBar() {  // 資料をしぼる：資料の種類（指導案・授業の資料／論文・研究・解説）と発行元（点の色）
      var KG = O.kindGroups || {}, kgIds = Object.keys(KG);
      var pub = PF && PF.pub, kg = PF && PF.kg, ks = (PF && PF.ks) || null, mx = !!(PF && PF.mx), FC = O.facets;
      function count(f, g) {  // 発行元のボタンは、押したときの件数（「文部科学省だけ」は解ける）。種類のボタンは、いまの発行元のまま
        return YRP.filter(function (p) { return pfOk(p, f, g, ks, mx && f === pub); }).length;
      }
      function countK(c) { return YRP.filter(function (p) { return pfOk(p, pub, kg, (ks || []).concat(c), mx); }).length; }
      var h = '<div class="pf-row"><span class="lab">' + esc(T.pf_kind) + "</span>" +
        '<button type="button" data-kg="" aria-pressed="' + !kg + '">' + esc(T.pf_all) + " <small>" + count(pub, null) + "</small></button>";
      kgIds.forEach(function (g) {
        h += '<button type="button" data-kg="' + g + '" aria-pressed="' + (kg === g) + '">' + esc(KG[g].label) + " <small>" + count(pub, g) + "</small></button>";
      });
      h += '</div><div class="pf-row"><span class="lab">' + esc(T.pf_pub) + "</span>";
      fieldIds.forEach(function (f) {
        var on = !mx && (!pub || pub.indexOf(f) >= 0), n = count([f], kg);
        h += '<button type="button" class="pf-f' + (n ? "" : " zero") + '" data-f="' + f + '" aria-pressed="' + on + '" style="--k:' + data.fields[f].color + '"><i></i>' +
          esc(data.fields[f].label) + " <small>" + n + "</small></button>";
      });
      h += '<span class="pf-all"><button type="button" class="pf-mini" data-pf="on">' + esc(T.pf_on) + '</button><button type="button" class="pf-mini" data-pf="off">' + esc(T.pf_off) + "</button></span></div>";
      if (FC) {
        if (ALLP.some(function (p) { return p.mx; })) {  // 発行元の段の最後に「文部科学省だけ」
          var nm = YRP.filter(function (p) { return pfOk(p, null, kg, ks, true); }).length;
          h = h.replace('<span class="pf-all">', '<button type="button" class="pf-mx" data-mx data-fk="mx" aria-pressed="' + mx + '"' + (nm || mx ? "" : " disabled") + ">" + esc(T.fc_mx) + " <small>" + nm + '</small></button><span class="pf-all">');
        }
        var LAB = {};
        FC.forEach(function (g) { g.items.forEach(function (x) { LAB[x[0]] = { l: x[1], c: g.color }; }); });
        h += '<div class="pf-row pf-kw"><span class="lab">' + esc(T.fc_kw) + "</span>";
        FC.forEach(function (g) {
          if (!g.items.length) return;
          var ns = g.items.filter(function (x) { return ks && ks.indexOf(x[0]) >= 0; }).length;
          h += '<button type="button" class="pf-g" data-g="' + g.id + '" data-fk="g-' + g.id + '" aria-expanded="' + (FGOPEN === g.id) + '" style="--k:' + g.color + '"><i></i>' + esc(g.label) + (ns ? " <small>✓" + ns + "</small>" : "") + "</button>";
        });
        h += "</div>";
        FC.forEach(function (g) {
          h += '<div class="pf-ks" data-gbox="' + g.id + '" style="--k:' + g.color + '"' + (FGOPEN === g.id ? "" : " hidden") + ">";
          g.items.map(function (x) { return { c: x[0], l: x[1], on: !!ks && ks.indexOf(x[0]) >= 0, n: countK(x[0]) }; })
            .forEach(function (x) {
              h += '<button type="button" class="pf-k" data-fkw="' + x.c + '" data-fk="k-' + x.c + '" aria-pressed="' + x.on + '"' + (x.n || x.on ? "" : " disabled") + ">" + esc(x.l) + " <small>" + x.n + "</small></button>";
            });
          h += "</div>";
        });
        if (ks) h += '<div class="pf-row pf-sel"><span class="lab">' + esc(T.fc_sel) + "</span>" + ks.map(function (c, i) {
          return (i ? '<span class="x" aria-hidden="true">×</span>' : "") + '<button type="button" class="pf-s" data-fkw="' + c + '" style="--k:' + LAB[c].c + '" aria-label="' + esc(LAB[c].l + " " + T.fc_rm) + '">' + esc(LAB[c].l) + " <b>✕</b></button>";
        }).join("") + "</div>";
      }
      var st = PF ? T.pf_st.replace("{n}", FIL.length).replace("{N}", YRP.length) : T.pf_st_all.replace("{n}", YRP.length);
      h += '<p class="pf-st">' + esc(st) + (PF && !FIL.length ? " " + esc(ks || mx ? T.fc_none : T.pf_none) : "") + " " + esc(T.pf_how) +
        (PF || (O.facets && YR) ? ' <button type="button" class="pf-reset">' + esc(T.pf_reset) + "</button>" : "") + "</p>";
      if (FC && (PF || YR)) h += '<div class="pf-row pf-view" role="group" aria-label="' + esc(T.fc_view) + '"><span class="lab">' + esc(T.fc_view) + '</span><button type="button" data-view="0" data-fk="v0" aria-pressed="' + !SHOWONLY + '">' + esc(T.fc_light) +
        '</button><button type="button" data-view="1" data-fk="v1" aria-pressed="' + SHOWONLY + '">' + esc(T.fc_only) + "</button></div>";
      if (ks || mx) {  // あてはまる資料を、マップの前にすぐ読める形で出す（ことばを中心に扱う資料から、新しい順）
        var hit = FIL.slice().sort(function (a, b) {
          var s = function (p) { return (ks || []).reduce(function (t, k) { return t + p.fq[k]; }, 0); };
          return s(b) - s(a) || (+b.year || 0) - (+a.year || 0);
        }), CAP = 8;
        h += '<div class="pf-res" role="status"><p class="pf-rh">' + esc(T.fc_res.replace("{n}", hit.length)) + "</p>";
        if (hit.length) h += "<ol>" + hit.slice(0, CAP).map(function (p) {
          return '<li style="--k:' + p.color + '"><a href="' + esc(p.url) + '" target="_blank" rel="noopener"><b class="tj-no">' + p.no + "</b>" + esc(p.title) + '<span class="ar" aria-hidden="true">↗</span></a><small>' +
            [p.org, p.year || "", p.kind].filter(Boolean).map(esc).join(" ・ ") + "</small>" + (p.q ? '<span class="q">' + esc(p.q) + "</span>" : "") +
            (ks ? '<span class="lv">' + ks.map(function (k) { return esc(LAB[k].l) + esc(T.fc_sep) + esc(p.fq[k] >= 2 ? T.fc_center : T.fc_touch); }).join(" ／ ") + "</span>" : "") + "</li>";
        }).join("") + "</ol>";
        if (hit.length > CAP) h += '<p class="pf-more">' + esc(T.fc_more.replace("{n}", hit.length - CAP)) + "</p>";
        h += "</div>";
      }
      var bar = document.createElement("div");
      bar.className = "rmap-pubs";
      bar.setAttribute("role", "group");
      bar.setAttribute("aria-label", T.pf_label);
      bar.innerHTML = h;
      root.parentNode.insertBefore(bar, root);
      function go(p, g, k, m) { remap(YR, normPF({ pub: p, kg: g, ks: k === undefined ? ks : k, mx: m === undefined ? false : m }, fieldIds)); }
      if (FC) {
        [].forEach.call(bar.querySelectorAll("[data-g]"), function (b) {
          b.addEventListener("click", function () {
            FGOPEN = FGOPEN === b.dataset.g ? null : b.dataset.g;
            [].forEach.call(bar.querySelectorAll("[data-g]"), function (x) { x.setAttribute("aria-expanded", String(x.dataset.g === FGOPEN)); });
            [].forEach.call(bar.querySelectorAll("[data-gbox]"), function (x) { x.hidden = x.dataset.gbox !== FGOPEN; });
          });
        });
        [].forEach.call(bar.querySelectorAll("[data-fkw]"), function (b) {
          b.addEventListener("click", function () {
            var cur = (ks || []).slice(), i = cur.indexOf(b.dataset.fkw);
            if (i >= 0) cur.splice(i, 1); else cur.push(b.dataset.fkw);
            FKEY = b.dataset.fk || null;
            go(pub, kg, cur, mx);
          });
        });
        [].forEach.call(bar.querySelectorAll("[data-view]"), function (b) {
          b.addEventListener("click", function () { SHOWONLY = b.dataset.view === "1"; FKEY = b.dataset.fk; remap(YR, PF); });
        });
        var mb = bar.querySelector("[data-mx]");
        if (mb) mb.addEventListener("click", function () { FKEY = "mx"; go(null, kg, ks, !mx); });
      }
      [].forEach.call(bar.querySelectorAll("[data-kg]"), function (b) {
        b.addEventListener("click", function () { go(pub, b.dataset.kg || null, ks, mx); });
      });
      [].forEach.call(bar.querySelectorAll("[data-f]"), function (b) {
        b.addEventListener("click", function () {
          var cur = mx ? [] : pub ? pub.slice() : fieldIds.slice(), f = b.dataset.f, i = cur.indexOf(f);
          if (i >= 0) cur.splice(i, 1); else cur.push(f);
          go(fieldIds.filter(function (x) { return cur.indexOf(x) >= 0; }), kg);  // 発行元の並びはいつも同じ順に
        });
      });
      bar.querySelector('[data-pf="on"]').addEventListener("click", function () { go(null, kg); });
      bar.querySelector('[data-pf="off"]').addEventListener("click", function () { go([], kg); });
      var rs = bar.querySelector(".pf-reset");
      if (rs) rs.addEventListener("click", function () { remap(FC ? null : YR, null); });
    }
    function syncLists() {  // ページの下の一覧も、選んだ期間・資料だけにする
      [].forEach.call(document.querySelectorAll(".tj-links li, .rmap-papers li"), function (li) {
        var b = li.querySelector("[data-p]");
        if (b) li.hidden = !(HITS || byId)[b.dataset.p];
      });
      [].forEach.call(document.querySelectorAll(".tj-g"), function (g) {
        var n = [].filter.call(g.querySelectorAll(".tj-links li"), function (li) { return !li.hidden; }).length, sm = g.querySelector("h3 small");
        if (sm) sm.textContent = n;
        g.hidden = !n;
      });
      [].forEach.call(document.querySelectorAll(".rmap-kwlist [data-k]"), function (b) {
        var n = (kwPapers[b.dataset.k] || []).filter(function (p) { return !HITS || HITS[p.id]; }).length, sm = b.querySelector("small");
        if (sm) sm.textContent = n;
        b.disabled = LIT ? (kwPapers[b.dataset.k] || []).length < 2 : n < 2;
      });
    }
    function pairKey(a, b) { return a.i < b.i ? a.id + "|" + b.id : b.id + "|" + a.id; }
    var allPairs = {};
    allKw.forEach(function (k) {
      var ps = kwPapers[k];
      for (var i = 0; i < ps.length; i++) for (var j = i + 1; j < ps.length; j++) allPairs[pairKey(ps[i], ps[j])] = 1;
    });
    var totalPairs = Object.keys(allPairs).length;
    var linkable = papers.filter(function (p) { return Object.keys(p.kw).some(function (k) { return (kwPapers[k] || []).length >= 2; }); }).length;
    var pt = root.querySelector('[data-n="pairtot"]');
    if (pt) pt.textContent = " / " + (dense ? linkable : totalPairs) + " " + T.pairs;

    /* 中心の星とグループのおすすめ：引用の数や雑誌の格ではなく、本文のことばから選ぶ（根拠はページの「選び方」）
       ① 特徴的なことばの重み（その論文によく出て、ほかの論文には少ないことばほど重い＝tf-idf）
       ② ことばの重なりでつながる強さ（重みのコサイン類似度を、ほかの全部の論文と足し合わせる）
       ③ ことばのグループへの広がり（グループごとの重みの割合から：1−Σ割合²。一つのグループにかたよらず、いくつものグループにまたがるか）
       中心文献は2種類（12/27 ご依頼。同日「中心の星」から「中心文献」に改名）：「多くとつながる文献」（②の順）と「入口となる文献」（12/27 に「橋わたしの星」→「入口となる星」→「入口となる文献」と改名。③の順。②が中くらい以上で、2つ以上のグループにまたがるもの）。
       2つを1つの点数に混ぜない（Guimerà & Amaral 2005 も、つながりの強さと広がりを2つの軸のまま扱う）。
       題名だけの資料は、マップがその中身を知らないので星にもおすすめにもしない（読み取りの確かさは点数にかけず、表示で示す）。資料が多いときは同じ種類から2件まで */
    var groups = data.groups || null, gIds = groups ? Object.keys(groups) : [];
    var idfK = {};
    allKw.forEach(function (k) { idfK[k] = Math.log2(papers.length / kwPapers[k].length); });
    papers.forEach(function (p) {
      var v = {}, nn = 0, gm = {}, tot = 0;
      Object.keys(p.kw).forEach(function (k) { if (idfK[k] > 0 && !data.keywords[k].user) { v[k] = Math.log2(1 + p.kw[k]) * idfK[k]; nn += v[k] * v[k]; } });
      Object.keys(v).forEach(function (k) { var g = data.keywords[k].group || "_"; gm[g] = (gm[g] || 0) + v[k]; tot += v[k]; });
      p.vec = v; p.vn = Math.sqrt(nn) || 1; p.nterm = Object.keys(v).length; p.gmass = gm;
      p.part = tot ? 1 - Object.keys(gm).reduce(function (a, g) { return a + Math.pow(gm[g] / tot, 2); }, 0) : 0;
      p.gspan = Object.keys(gm).filter(function (g) { return groups && groups[g] && gm[g] >= 0.15 * tot; }).sort(function (a, b) { return gm[b] - gm[a]; });
    });
    papers.forEach(function (p) {
      var st = 0, nb = 0;
      papers.forEach(function (q) {
        if (q === p) return;
        var d = 0;
        Object.keys(p.vec).forEach(function (k) { if (q.vec[k]) d += p.vec[k] * q.vec[k]; });
        if (d > 0) { st += d / (p.vn * q.vn); nb++; }
      });
      p.str = st; p.nb = nb;
    });
    papers.slice().sort(function (a, b) { return b.str - a.str; }).forEach(function (p, i) { p.strRank = i + 1; });
    function cosP(a, b) { var d = 0; Object.keys(a.vec).forEach(function (k) { if (b.vec[k]) d += a.vec[k] * b.vec[k]; }); return d / (a.vn * b.vn); }
    /* 似たものばかりにならないように選ぶ（MMR：λ×点数 −（1−λ）×すでに選んだものとの似かた。Carbonell & Goldstein 1998） */
    function mmrPick(items, val, n, lam) {
      var mx = items.reduce(function (a, it) { return Math.max(a, val(it)); }, 0) || 1, out = [], perT = {}, left = items.slice();
      while (out.length < n && left.length) {
        var best = null, bs = -Infinity;
        left.forEach(function (it) {
          var p = it.p || it;
          if (dense && (perT[p.field] || 0) >= 2) return;
          var red = out.reduce(function (a, o) { return Math.max(a, cosP(p, o.p || o)); }, 0), sc = lam * val(it) / mx - (1 - lam) * red;
          if (sc > bs) { bs = sc; best = it; }
        });
        if (!best) break;
        out.push(best); left.splice(left.indexOf(best), 1);
        var bp = best.p || best; perT[bp.field] = (perT[bp.field] || 0) + 1;
      }
      return out;
    }
    var STARN = O.stars != null ? O.stars : (papers.length > 30 ? 6 : 2);
    var MINT = dense ? 3 : 2;  // 特徴的なことばがこれより少ない資料は、星の候補にしない
    var eligible = papers.filter(function (p) { return p.src !== "題名" && p.str > 0 && p.nterm >= MINT; });
    var strMed = eligible.map(function (p) { return p.str; }).sort(function (a, b) { return a - b; })[Math.floor(eligible.length / 2)] || 0;
    var BRIDGE = O.bridgeStars !== false;  // 試作は false（12/27 ご依頼：教材全体の入口は星にしない）
    var bridgeCand = !BRIDGE ? [] : eligible.filter(function (p) { return gIds.length > 1 && p.gspan.length >= 2 && p.str >= strMed; });
    bridgeCand.slice().sort(function (a, b) { return b.part - a.part || b.str - a.str; }).forEach(function (p, i) { p.partRank = i + 1; });
    /* 似たものを避けるのは、それぞれの上位の中だけ（上位から遠い順位の資料が「多くとつながる文献」にならないように） */
    var SHORT = Math.ceil(STARN * 2.5);
    var starSets = {
      hub: mmrPick(eligible.slice().sort(function (a, b) { return b.str - a.str; }).slice(0, SHORT), function (p) { return p.str; }, STARN, 0.5),
      bridge: mmrPick(bridgeCand.slice().sort(function (a, b) { return b.part - a.part || b.str - a.str; }).slice(0, SHORT), function (p) { return p.part; }, STARN, 0.5)
    };
    var starMode = "hub", starList = [];
    try { var sm = new URLSearchParams(location.search).get("stars"); if (BRIDGE && (sm === "bridge" || sm === "both")) starMode = sm; } catch (e) {}
    /* キーワードごとの中心の星（12/27 ご依頼。opts.kwStars）：そのことばを中心的に扱う資料の中から、そのことばでつながる資料の「重心」
       （いっしょに出てくるほかのことばの出方の平均）にいちばん近い資料（コサイン類似度。Radev ほか 2004 の重心にもとづく代表の選び方）。
       特徴的かどうか（tf-idf）は使わず、中心的に扱っていれば1、触れていれば0.5。長い資料ほど有利にならない。題名だけの資料は使わない */
    var kstarCache = {};
    function kwStarFor(kid) {
      if (!O.kwStars || !kid) return null;
      if (kid in kstarCache) return kstarCache[kid];
      var kd = data.keywords[kid], ps = kwPapers[kid] || [], res = null;
      var cand = ps.filter(function (p) { return p.src !== "題名"; });
      if (kd && !kd.user && kd.cat !== "tb" && cand.length >= 3) {
        var ok = function (k) { var d = data.keywords[k]; return k !== kid && d && !d.user && d.cat !== "tb" && (kwPapers[k] || []).length >= 2; };
        var vec = function (p) { var v = {}; Object.keys(p.kw).forEach(function (k) { if (ok(k)) v[k] = p.kw[k] >= 3 ? 1 : 0.5; }); return v; };
        var vs = cand.map(vec), cen = {};
        vs.forEach(function (v) { Object.keys(v).forEach(function (k) { cen[k] = (cen[k] || 0) + v[k] / vs.length; }); });
        var nc = Math.sqrt(Object.keys(cen).reduce(function (a, k) { return a + cen[k] * cen[k]; }, 0));
        var W = Object.keys(cen).filter(function (k) { return cen[k] * vs.length >= 2; });
        cand.forEach(function (p, i) {
          if (p.kw[kid] < 3 && cand.some(function (q) { return q.kw[kid] >= 3; })) return;  // そのことばを中心的に扱う資料から選ぶ（なければ全部から）
          var v = vs[i], nv = Math.sqrt(Object.keys(v).reduce(function (a, k) { return a + v[k] * v[k]; }, 0));
          var c = nv && nc ? Object.keys(v).reduce(function (a, k) { return a + v[k] * (cen[k] || 0); }, 0) / (nv * nc) : 0;
          if (c > 0 && (!res || c > res.c || (c === res.c && (p.src === "本文") > (res.p.src === "本文")))) res = { p: p, c: c, m: W.filter(function (k) { return v[k]; }).length, n: W.length, center: p.kw[kid] >= 3, all: cand.length };
        });
      }
      return (kstarCache[kid] = res);
    }
    function kstarWhy(ks) {
      return T.kstar_why.replace("{c}", ks.center ? T.kstar_c : T.kstar_t).replace("{n}", ks.n).replace("{m}", ks.m).replace("{a}", ks.all);
    }
    function applyStars(m) {
      starMode = m;
      papers.forEach(function (p) { p.star = 0; p.starKind = null; });
      var list = m === "both" ? starSets.hub.concat(starSets.bridge.filter(function (p) { return starSets.hub.indexOf(p) < 0; })) : starSets[m] || [];
      list.forEach(function (p, i) {
        p.star = i + 1;
        var h = starSets.hub.indexOf(p) >= 0, b = starSets.bridge.indexOf(p) >= 0;
        p.starKind = m === "both" ? (h && b ? "both" : h ? "hub" : "bridge") : m;
      });
      starList = list;
    }
    applyStars(starMode);
    function starWhy(p) {  // 選んだ理由（数字は順位と件数だけ。細かい点数は出さない）
      var u = T.papers_unit || "", r = [], k = p.starKind || "hub";
      var r1 = T.star_r1.replace("{N}", papers.length).replace("{r}", p.strRank).replace("{n}", p.nb).replace(/\{u\}/g, u);
      var r2 = gIds.length > 1 && p.gspan.length ? T.star_r2.replace("{g}", p.gspan.length).replace("{gl}", p.gspan.map(function (g) { return groups[g].label; }).join(T.sep)) : "";
      if (k === "bridge") { if (r2) r.push(r2); if (p.partRank && T.star_r4) r.push(T.star_r4.replace("{N}", bridgeCand.length).replace("{r}", p.partRank).replace(/\{u\}/g, u)); r.push(r1); }
      else { r.push(r1); if (r2) r.push(r2); }
      if (p.src && T.srcl && T.srcl[p.src]) r.push(T.star_r3.replace("{s}", T.srcl[p.src]));
      return r;
    }
    function starBadge(p) { var k = p.starKind || "hub"; return k === "bridge" ? T.star_badge_bridge || T.star_badge : k === "both" ? T.star_badge_both || T.star_badge : T.star_badge_hub || T.star_badge; }
    function recFor(g) {  // グループのおすすめ：そのグループの特徴的なことばが、多く・よく出てくる順（題名だけの資料は出さない）
      var gk = gKws(g);
      var rs = papers.filter(function (p) { return p.src !== "題名"; }).map(function (p) {
        var m = 0, hits = [];
        gk.forEach(function (k) { if (p.vec[k]) { m += p.vec[k]; hits.push(k); } });
        return { p: p, m: m, hits: hits.sort(function (a, b) { return p.vec[b] - p.vec[a]; }) };
      }).filter(function (r) { return r.m > 0; });
      return mmrPick(rs, function (r) { return r.m; }, dense ? 5 : 3, 0.7);
    }
    var STARC = TH.star || "#FFD36E", BRIDGEC = TH.bridge || "#8EDBFF";
    function starC(p) { return p.starKind === "bridge" ? BRIDGEC : STARC; }
    var kwNodes = [], kwById = {}, edges = [], linked = {}, revealed = 0, autoCount = 0;
    var KEEP = 10;  // キーワードが多いときは、新しい10個と、選んでいる論文・キーワードに関わるものだけ名前を出し、ほかは小さな点にする
    var selected = null, hover = null, drag = null;
    var stars = [], stars2 = [];
    /* 別の宇宙（右どなり）：入口（入れたことば）と、外で見つかった研究 */
    var gates = [], exts = [], xEdges = [], cam = 0, camT = 0, camV = 0;
    /* グループ（タブ）：選ぶと、そのグループのことばをまとめて大きく出す（data.groups、キーワードの group） */
    var lens = null, topEl = root.querySelector(".rmap-top"), tabsEl = null;
    var dfMax = 1;
    allKw.forEach(function (k) { dfMax = Math.max(dfMax, kwPapers[k].length); });
    function gKws(g) { return allKw.filter(function (k) { return data.keywords[k].group === g; }); }

    /* ---------- 大きさ ---------- */
    function resize() {
      var r = stage.getBoundingClientRect();
      var oldW = W;
      W = Math.max(280, r.width); H = Math.max(260, r.height);
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      S = Math.max(0.68, Math.min(1.15, Math.min(W, H * 1.3) / 760));
      side = !panel.hidden && getComputedStyle(panel).position === "absolute";
      sideW = side ? panel.offsetWidth + 24 : 0;
      phone = W < 520;
      var short = H < 470 && W > 540;  // スマホの横向きなど、高さの低い画面
      if (dense) {
        Z = phone ? { lab: 9.5, kf: 10.5, yr: 7, r: 9, wrap: 92, pmin: 26, L: 64, top: 124, botP: 84, botK: 84 }
                  : { lab: 10.5 * S, kf: 11.5 * S, yr: 8.2 * S, r: 12.5 * S, wrap: 124 * S, pmin: 40 * S, L: 96 * S, top: 92 * S,
                      botP: (W < 760 ? 30 : 112 * S), botK: (W < 760 ? 40 : 100 * S) };
      } else {
        Z = phone ? { lab: 10.5, kf: 11, yr: 9.5, r: 14, wrap: 92, pmin: 100, L: 92, top: 122, botP: 104, botK: 72 }
                  : { lab: 12 * S, kf: 12.5 * S, yr: 10 * S, r: 19 * S, wrap: 140 * S, pmin: 150 * S, L: 120 * S, top: 92 * S,
                      botP: (W < 760 ? 104 : 104 * S), botK: (W < 760 ? 76 : 70 * S) };
      }
      if (short) { Z.top = Math.min(Z.top, 64); Z.botP = Math.min(Z.botP, 44); Z.botK = Math.min(Z.botK, 30); Z.pmin = Math.min(Z.pmin, 96 * S); }
      if (topEl && topEl.offsetHeight) Z.top = Math.max(Z.top, topEl.offsetTop + topEl.offsetHeight + (dense ? 14 : 18) + Z.r * (dense ? 0.5 : 0));
      cx = (W - sideW) / 2 + (side ? 8 : 0);
      cy = dense || short ? Z.top + (H - Z.top - Z.botP) / 2 : H / 2 + 12 * S;
      papers.forEach(function (p) { p.r = (p.star ? Z.r * 1.45 : Z.r) * (LIT ? (LIT[p.id] ? 1.25 : 0.85) : 1); });
      exts.forEach(function (x) { x.r = Z.r * 0.72; });
      if (oldW && oldW !== W) {  // 別の宇宙の点は、幅が変わった分だけ動かす
        gates.concat(exts).forEach(function (n) { n.x += W - oldW; });
        if (camT > 0) { camT = W; cam = W; }
      }
      goW = 0;
      if (!stars.length || stars.w !== W || stars.h !== H) {
        stars = []; stars2 = []; stars.w = W; stars.h = H;
        var n = Math.round(W * H / 9000);
        for (var i = 0; i < n; i++) {
          stars.push({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.3 + 0.3, a: Math.random() * 0.35 + 0.08, s: Math.random() * 0.06 + 0.01 });
          stars2.push({ x: W + Math.random() * W, y: Math.random() * H, r: Math.random() * 1.4 + 0.3, a: Math.random() * 0.45 + 0.1, s: Math.random() * 0.05 + 0.01 });
        }
      }
    }
    function home(p) {
      var uw = W - sideW;
      var rx = uw * (dense ? 0.43 : 0.36);
      var ry = dense || H < 470 ? (H - Z.top - Z.botP) * 0.5 : H * 0.33;
      return [cx + p.ux * rx, cy + p.uy * ry];
    }
    function placeAll() {
      papers.forEach(function (p) { var h = home(p); p.x = h[0] + (Math.random() - 0.5) * 20; p.y = h[1] + (Math.random() - 0.5) * 20; });
    }

    /* ---------- 文字 ---------- */
    function setFont(px, weight) { ctx.font = (weight || 600) + " " + px + "px " + font; }
    function wrap(text, maxW, maxLines) {
      var lines = [], line = "";
      var parts = /\s/.test(text) ? text.split(/(\s+)/) : Array.from(text);
      for (var i = 0; i < parts.length; i++) {
        var t = line + parts[i];
        if (ctx.measureText(t).width > maxW && line.trim()) {
          lines.push(line.trim()); line = parts[i].trim() ? parts[i] : "";
          if (lines.length === maxLines) { lines[maxLines - 1] += "…"; return lines; }
        } else line = t;
      }
      if (line.trim()) lines.push(line.trim());
      return lines;
    }
    function rgba(hex, a) {
      var h = hex.replace("#", "");
      var n = parseInt(h.length === 3 ? h.replace(/./g, "$&$&") : h, 16);
      return "rgba(" + (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255) + "," + a + ")";
    }

    /* ---------- つながりを見つける（自動） ---------- */
    function candidates(p) {
      return Object.keys(p.kw).filter(function (k) { return kwPapers[k] && kwPapers[k].length >= 2 && !kwById[k] && !data.keywords[k].user; });
    }
    /* 次に見つけるキーワードの選び方：その論文でよく出てくる × つながる論文でもよく出てくる × 限られた論文にだけ出てくる（特徴的）
       × まだつながっていない論文と結びつく。広く出てくることば（例：アメリカの教育）は、あとから見つかる */
    function score(p, k) {
      var s = 0, n = 0, fresh = 0, ps = kwPapers[k];
      ps.forEach(function (q) {
        if (q === p) return;
        s += Math.log2(1 + q.kw[k]); n++;
        if (!linked[pairKey(p, q)]) fresh++;
      });
      var idf = Math.log2(papers.length / ps.length) + 0.4;
      return Math.log2(1 + p.kw[k]) * (s / n) * idf * (1 + 0.35 * fresh);
    }
    function nextFor(p) {
      var c = candidates(p);
      if (!c.length) return null;
      c.sort(function (a, b) { return score(p, b) - score(p, a); });
      return c[0];
    }
    function reveal(k, origin, quiet) {
      if (kwById[k]) return kwById[k];
      var info = data.keywords[k];
      var a = Math.random() * Math.PI * 2;
      var ox = origin ? origin.x : cx, oy = origin ? origin.y : cy;
      var node = { type: "k", id: k, label: info.label, color: info.color, user: !!info.user, born: now, order: ++revealed, sz: 1,
        x: ox + Math.cos(a) * 30 * S, y: oy + Math.sin(a) * 30 * S, vx: 0, vy: 0, phase: Math.random() * 6.3 };
      kwNodes.push(node); kwById[k] = node;
      if (!node.user && !info.prem) autoCount++;
      var ps = (kwPapers[k] || []).slice().sort(function (x, y) { return (x === origin ? -1 : 0) - (y === origin ? -1 : 0); });
      ps.forEach(function (q, idx) {
        var dl = q === origin ? 0 : 260 + idx * (dense ? 60 : 130);
        edges.push({ k: node, p: q, t0: now + dl, seed: Math.random() });
        q.found.push(k);
        setTimeout(function () { q.pulse = performance.now(); }, reduce ? 0 : dl + 450);
      });
      for (var i = 0; i < ps.length; i++) for (var j = i + 1; j < ps.length; j++) {
        var key = pairKey(ps[i], ps[j]);
        if (!linked[key]) linked[key] = 1;
      }
      if (!quiet) addLog(node, ps);
      updateCount();
      if (!node.user && autoCount === allKw.length) setTimeout(function () { showToast(T.complete); stopAuto(); }, quiet ? 0 : 900);
      return node;
    }
    function discover(p) {
      var k = nextFor(p);
      if (!k) { showToast(T.done); return null; }
      return reveal(k, p);
    }

    /* ---------- ことばを入れる ---------- */
    var KANJI = "\\u4e00-\\u9fff\\u3005\\u3006\\u30f6", KATA = "\\u30a0-\\u30ff\\u31f0-\\u31ff\\uff66-\\uff9f";
    var HIRA_WORDS = ["いじめ", "おもいやり", "思いやり", "しつけ", "ゆとり", "きまり", "まなび", "いのち", "つながり", "ふるさと",
      "ねらい", "めあて", "ふり返り", "ふりかえり", "やくそく", "ルール"];
    var TOKEN = new RegExp("(?:" + HIRA_WORDS.join("|") + ")[" + KANJI + KATA + "]{1,14}|[" + KANJI + KATA + "]{2,16}|(?:" + HIRA_WORDS.join("|") + ")|[A-Za-z][A-Za-z\\-']{2,}", "g");
    /* 本文の索引（.github/scripts/paper_terms.py）と同じ整え方 */
    function norm(s) {
      s = String(s).normalize ? String(s).normalize("NFKC") : String(s);
      return s.replace(/子ども|こども/g, "子供").trim();
    }
    function toks(s) {
      return (norm(s).match(TOKEN) || []).map(function (w) { w = w.replace(/^[・ー]+|[・ー]+$/g, ""); return /^[A-Za-z]/.test(w) ? w.toLowerCase() : w; })
        .filter(function (w) { return w.length >= 2; });
    }
    var termsP = null, TERMS = null;
    function loadTerms() {
      if (!O.terms) return Promise.resolve(null);
      if (!termsP) termsP = fetch(O.terms).then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (j) { TERMS = j; return j; }).catch(function () { TERMS = {}; return TERMS; });
      return termsP;
    }
    function countIn(dict, q) {  // 索引の語のうち、q をふくむ語の回数の合計
      var n = 0;
      for (var w in dict) if (w.indexOf(q) >= 0) n += dict[w];
      return n;
    }
    function occ(text, q) { var n = 0, i = 0; if (!q) return 0; text = norm(text).toLowerCase(); while ((i = text.indexOf(q, i)) >= 0) { n++; i += q.length; } return n; }
    /* 入れたことば q が、それぞれの論文・資料に何回出てくるか */
    function countFor(raw) {
      var q = norm(raw), ql = q.toLowerCase(), out = {};
      var codes = Object.keys(data.keywords).filter(function (k) {  // キーワードの名前と同じ・ふくむ・別名
        var kw = data.keywords[k];
        if (kw.user) return false;
        var lab = norm(kw.label).toLowerCase();
        return lab === ql || (ql.length >= 2 && lab.indexOf(ql) >= 0) || (kw.alias || []).some(function (a) { return norm(a).toLowerCase() === ql; });
      });
      papers.forEach(function (p) {
        var n = 0;
        if (TERMS && TERMS[p.id]) {
          var dict = TERMS[p.id];
          if (/^[A-Za-z][A-Za-z\s\-']*$/.test(q)) {  // 英語：単語ごとに数え、いちばん少ない回数
            var ws = ql.split(/\s+/).filter(Boolean);
            n = Math.min.apply(null, ws.map(function (w) { return dict[w] || 0; }));
          } else {
            n = countIn(dict, q);
            if (!n) {  // 索引の語をまたぐことば（例：読み物教材）は、ことばを分けて数える
              var ts = toks(q);
              if (ts.length) n = Math.min.apply(null, ts.map(function (t) { return countIn(dict, t); }));
            }
          }
        }
        if (p.tx) n += occ(p.tx, ql);  // 資料の題名・要点・読み取った特徴
        codes.forEach(function (k) { if (p.kw[k]) n = Math.max(n, p.kw[k]); });
        if (n > 0) out[p.id] = n;
      });
      return out;
    }
    var userSeq = 0;
    function addWord(raw) {
      var q = String(raw || "").replace(/\s+/g, " ").trim().slice(0, 40);
      if (!q) return;
      var id = "u:" + norm(q).toLowerCase();
      if (kwById[id]) { select(kwById[id]); return; }
      stopAuto();
      loadTerms().then(function () {
        var counts = countFor(q);
        data.keywords[id] = { label: q, color: USERC, user: true, n: ++userSeq };
        var ps = Object.keys(counts).map(function (pid) { var p = byId[pid]; p.kw[id] = counts[pid]; return p; });
        ps.sort(function (a, b) { return counts[b.id] - counts[a.id]; });
        kwPapers[id] = ps;
        var node = reveal(id, ps[0] || null);
        node.ext = { state: O.ext ? "loading" : "off", items: [] };
        select(node);
        if (!ps.length) showToast(T.word_none_toast.replace("{k}", q));
        if (O.ext) searchExt(node);
      });
    }

    /* ---------- 別の宇宙（外の研究を探す） ---------- */
    function key(s) { return norm(s).toLowerCase().replace(/[\s\u3000・:：,，.。「」『』（）()\-—―〜~]/g, ""); }
    var haveTitles = papers.map(function (p) { return key(p.title).slice(0, 18); });
    var haveUrls = papers.map(function (p) { return p.url || (p.go && p.go.url) || ""; });
    /* マップの外の研究から外すもの（12/27 ご依頼）：Wikipedia、note、個人のブログ、SNS・動画、Q&A サイト */
    var NOT_SOURCE = /(^|\.)(wikipedia\.org|wikiwand\.com|weblio\.jp|note\.com|note\.mu|ameblo\.jp|ameba\.jp|hatenablog\.(com|jp)|hateblo\.jp|hatenadiary\.(com|jp|org)|hatena\.ne\.jp|blog\.jp|livedoor\.(blog|jp)|blogspot\.com|blogger\.com|wordpress\.com|fc2\.com|seesaa\.net|jugem\.jp|exblog\.jp|goo\.ne\.jp|cocolog-nifty\.com|so-net\.ne\.jp|medium\.com|substack\.com|x\.com|twitter\.com|facebook\.com|instagram\.com|threads\.net|tiktok\.com|youtube\.com|youtu\.be|chiebukuro\.yahoo\.co\.jp|detail\.chiebukuro\.yahoo\.co\.jp|okwave\.jp|amazon\.co\.jp|amazon\.com|rakuten\.co\.jp|mercari\.com)$/i;
    function notSource(it) {
      var h = "";
      try { h = new URL(it.url).hostname; } catch (e) { return true; }
      if (NOT_SOURCE.test(h)) return true;
      if (/\.(ac|ed|go|lg)\.jp$/i.test(h)) return false;  // 大学・学校・役所のサイトの「ブログ」（学校日記など）は残す
      return /(^|\.)blog\./i.test(h) || /\/blog(s)?\//i.test(new URL(it.url).pathname);
    }
    function isHave(it) {
      var t = key(it.title).slice(0, 18);
      return haveUrls.indexOf(it.url) >= 0 || (t.length >= 10 && haveTitles.indexOf(t) >= 0);
    }
    /* CiNii Research（J-STAGE・大学のリポジトリ・国立国会図書館の雑誌記事索引などをまとめて探せる）。論文に加えて、図書も少し探す */
    function ciniiOne(kind, q, n) {
      var url = "https://cir.nii.ac.jp/opensearch/" + kind + "?q=" + encodeURIComponent(q) + "&format=json&count=" + n + "&sortorder=2";
      return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) {
        var items = (j.items || []).map(function (it) {
          var au = it["dc:creator"] || [];
          if (!Array.isArray(au)) au = [au];
          var pub = String(it["prism:publicationName"] || it["dc:publisher"] || "");
          return { title: String(it.title || "").trim(), who: au.slice(0, 3).map(String).join(JA ? "・" : ", ") + (au.length > 3 ? (JA ? " ほか" : " et al.") : ""),
            where: kind === "books" ? (T.ext_book || "") + (pub ? (JA ? "（" + pub + "）" : " (" + pub + ")") : "") : pub,
            year: String(it["prism:publicationDate"] || "").slice(0, 4), url: String(it["@id"] || ""), src: "CiNii Research", book: kind === "books",
            subj: [].concat(it["dc:subject"] || []).map(String).slice(0, 12) };
        });
        items.total = +j["opensearch:totalResults"] || items.length;
        return items;
      });
    }
    function cinii(q) {
      if (O.extPrefix && q.indexOf(O.extPrefix) < 0) q = O.extPrefix + " " + q;  // 教材のマップ：教材名と合わせて探す（12/27）
      var books = O.extBooks ? ciniiOne("books", q, O.extBooks).catch(function () { return []; }) : Promise.resolve([]);
      return Promise.all([ciniiOne("articles", q, O.extCount || 14), books]).then(function (r) {
        var items = r[0].concat(r[1]);
        items.total = (r[0].total || 0) + (r[1].total || 0);
        items.more = "https://cir.nii.ac.jp/all?q=" + encodeURIComponent(q);
        return items;
      });
    }
    var samplerP = null;
    function sampler() {
      if (!samplerP) samplerP = (window.claude && typeof window.claude.use === "function") ? Promise.race([
        window.claude.use("sample"), new Promise(function (res) { setTimeout(function () { res(null); }, 20000); })
      ]).catch(function () { return null; }) : Promise.resolve(null);
      return samplerP;
    }
    function askClaude(q, isPrompt) {  // Claude にウェブ検索で探してもらう（「手品師」マップ。アーティファクトの sample 機能）
      return sampler().then(function (s) {
        if (!s) { var e = new Error("none"); e.code = "none"; throw e; }
        return Promise.resolve(s.limits ? s.limits() : {}).catch(function () { return {}; }).then(function (lim) {
          var have = haveUrls.filter(Boolean).map(function (u) { return u.replace(/^https?:\/\//, "").slice(0, 90); }).join("\n");
          var prompt = (isPrompt === false || q.length > 60 ? q : O.extPrompt.split("{q}").join(q)).replace("{have}", have);
          return s(prompt, { webSearch: !!(lim && lim.webSearch), modelTier: "default" });
        });
      }).then(function (res) {
        var t = String(res && res.text || ""), a = t.indexOf("{"), b = t.lastIndexOf("}");
        var j = {};
        try { j = JSON.parse(t.slice(a, b + 1)); } catch (e) { j = {}; }
        var items = (j.items || []).filter(function (it) { return it && /^https:\/\//.test(String(it.url || "")) && it.title; }).slice(0, 10).map(function (it) {
          return { title: String(it.title), who: String(it.org || ""), where: String(it.kind || ""), year: String(it.year || "").slice(0, 4),
            url: String(it.url), why: String(it.why || ""), field: String(it.field || ""), src: T.ext_src_web };
        });
        items.total = items.length;
        return items;
      });
    }
    function searchExt(node) {
      updateWarp();
      var run = O.ext === "claude" ? askClaude : cinii;
      run(node.label).then(function (items) {
        var keep = items.filter(function (it) {  // 雑誌の号そのもの（例：「道徳教育 1(1)」）や短すぎる題は除く
          return it.title && it.title.length >= 6 && !/^\S{0,14}\s*\d+\s*[(（]\d+[)）]\s*$/.test(it.title) && !isHave(it) && !notSource(it);
        });
        node.ext = { state: keep.length ? "done" : "none", items: [], total: items.total, more: items.more };
        if (keep.length) addGate(node, keep);
        showToast(keep.length ? T.ext_found.replace("{n}", keep.length) : T.ext_none);
      }).catch(function (e) {
        node.ext = { state: e && e.code === "none" ? "unavail" : "error", items: [] };
      }).then(function () { updateWarp(); renderExtList(); if (selected === node || (selected && selected.gate === node)) renderPanel(); });
    }
    function addGate(node, items) {
      var g = node.gate;
      if (!g) {
        g = { type: "g", id: "g:" + node.id, label: node.label, color: node.star ? STARC : USERC, star: node.star || null, word: node, x: W * 1.5, y: cy, vx: 0, vy: 0, born: now, phase: Math.random() * 6 };
        gates.push(g); node.gate = g;
      }
      var j0 = node.ext.items.length;
      items.forEach(function (it, j) {
        j += j0;
        var fc = node.star && it.fcat ? it.fcat : null;
        var x = { type: "x", id: "x:" + node.id + ":" + j, it: it, gate: g, short: it.title, fcat: fc, fother: it.fother || [],
          color: fc ? FCOL[fc] : node.star ? (TH.star || "#FFD9A0") : (TH.ext || (O.ext === "claude" ? "#8FE3B0" : "#8CC4FF")),
          x: g.x + Math.cos(j) * 40, y: g.y + Math.sin(j) * 40, vx: 0, vy: 0, r: Z.r * 0.72, phase: Math.random() * 6, j: j, m: j0 + items.length,
          go: { kind: "ext", url: it.url, chip: O.ext === "claude" ? T.ext_chip_web : T.ext_chip, label: (O.ext === "claude" ? T.ext_chip_web : T.ext_chip) } };
        exts.push(x); node.ext.items.push(x);
        xEdges.push({ k: g, p: x, t0: now + 300 + (j - j0) * 90, seed: Math.random(), col: fc ? FCOL[fc] : null, dash: fc === "cross" });
      });
      exts.forEach(function (x) { if (x.gate === g) x.m = node.ext.items.length; });
      relayX();
      layoutGates();
    }
    /* ---------- 「さらに読む文献」の分野（12/27 ご依頼）----------
       題名・掲載誌・キーワードのことばから、だいたいの分野を見分ける（目安）。もとの論文の分野のことばだけ → 同じ分野、
       ほかの分野のことばが出てくる・もとの分野のことばが出てこない → 分野をまたぐ。線の色と形（実線／点線）で分け、選んで見られる */
    var FCOL = { same: TH.same || "#FFD27A", cross: TH.cross || "#FF9ECF" };
    var DISC = [
      ["edu", "教育学", "Education", /教育|学校|授業|教師|教員|教職|学習|指導|児童|生徒|学級|教科|教材|カリキュラム|保育|幼児|幼稚園|小学|中学|高校|高等学校|特別支援|educat|school|teach|pedagog|curricul|classroom|pupil|student|learning/i],
      ["moral", "道徳教育", "Moral education", /道徳|徳育|徳目|人格教育|品性|価値教育|モラル|規範意識|思いやり|moral|character educ|virtue/i],
      ["psy", "心理学", "Psychology", /心理|認知|臨床|カウンセリング|パーソナリティ|情動|メンタル|psycholog|cognit|clinical|counsel|personality|emotion/i],
      ["phil", "哲学・思想", "Philosophy", /哲学|倫理学|思想|現象学|プラグマティズム|形而上|存在論|philosoph|ethics|phenomenolog/i],
      ["soc", "社会学・福祉", "Sociology & welfare", /社会学|社会福祉|福祉|ジェンダー|家族|貧困|共生社会|地域社会|sociolog|welfare|gender|family|poverty/i],
      ["law", "法・政策", "Law & policy", /法学|法律|憲法|条約|条例|権利|人権|政策|行政|政治|\blaw\b|legal|rights|policy|politic/i],
      ["hist", "歴史", "History", /歴史|史学|史的|教育史|思想史|history|historical/i],
      ["lang", "言語・文学", "Language & literature", /言語|国語|文学|日本語|英語|外国語|読書|読解|漢詩|詩歌|古典|小説|英文|linguist|literat|language|reading|english/i],
      ["sci", "数学・理科", "Math & science", /数学|算数|理科|物理|化学|生物|地学|科学教育|統計|mathemat|physics|chemi|biolog|science educ|statist/i],
      ["info", "情報・工学", "Computing & engineering", /情報|ICT|コンピュータ|プログラミング|工学|人工知能|ロボット|デジタル|タブレット|オンライン|メディア|\bAI\b|comput|digital|engineer|informat|online|media/i],
      ["med", "医療・看護・保健", "Health & medicine", /医学|医療|医師|看護|保健|健康|疾患|病院|リハビリ|ヘルス|オートプシー|nurs|medic|health|hospital/i],
      ["art", "芸術・音楽・体育", "Arts, music & PE", /美術|芸術|図画工作|図工|音楽|体育|スポーツ|ダンス|演劇|\barts?\b|music|sports?\b|drama/i],
      ["econ", "経済・経営", "Economics & business", /経済|経営|マーケティング|ブランド|消費者|産業|企業|economic|business|marketing|consum|industr/i],
      ["home", "家政・食物", "Home economics & food", /家政|食物|食品|栄養|調理|被服|食育|漬物|food|nutrition|cooking/i],
      ["rel", "宗教学", "Religious studies", /宗教|仏教|キリスト教|神学|religio|theolog|buddh|christian/i]
    ];
    var OLDK = { "學": "学", "敎": "教", "國": "国", "會": "会", "體": "体", "醫": "医", "藝": "芸", "經": "経", "濟": "済", "圖": "図", "畫": "画", "發": "発", "實": "実", "歷": "歴" };
    var DISC_LAB = {};
    DISC.forEach(function (d) { DISC_LAB[d[0]] = JA ? d[1] : d[2]; });
    function discOf(text) {
      var t = norm(text || "").replace(/文化/g, "文_")  // 「文化学習」などの「化学」を数えない
        .replace(/[學敎國會體醫藝經濟圖畫發實歷]/g, function (c) { return OLDK[c]; });  // 古い字体（例：教育學部紀要）
      return DISC.filter(function (d) { return d[3].test(t); }).map(function (d) { return d[0]; });
    }
    function discLabels(list) { return list.map(function (c) { return DISC_LAB[c]; }).join(JA ? "・" : ", "); }
    function origDisc(p) {  // もとの論文の分野：その論文の分野の決まった組み合わせ ＋ 題名・掲載誌のことば
      var base = (O.fieldDisc && O.fieldDisc[p.field]) || O.fieldDisc0 || ["edu"], out = base.slice();
      discOf([p.title, p.sub, p.journal, p.org].filter(Boolean).join(" ")).forEach(function (c) { if (out.indexOf(c) < 0) out.push(c); });
      return out;
    }
    function fieldOf(it, disc) {
      var d = discOf([it.title, it.where, it.field, (it.subj || []).join(" ")].filter(Boolean).join(" "));
      var inn = d.filter(function (c) { return disc.indexOf(c) >= 0; }), out = d.filter(function (c) { return disc.indexOf(c) < 0; });
      return !out.length && inn.length ? { cat: "same", other: [], has: inn } : { cat: "cross", other: out, has: d };
    }
    var xf = "all";  // 見る分野：all／same／cross
    function xShown(x) { return !x.fcat || xf === "all" || x.fcat === xf; }
    function relayX() {  // 見えている点だけで、輪の上に並べなおす
      gates.forEach(function (g) {
        var sh = exts.filter(function (x) { return x.gate === g && xShown(x); });
        sh.forEach(function (x, i) { x.jj = i; x.mm = sh.length; });
      });
    }
    function setXf(m) {
      xf = m; relayX();
      if (selected && selected.type === "x" && !xShown(selected)) selected = selected.gate;
      renderPanel(); renderExtList();
    }
    function fieldTag(x, inList) {  // inList：パネルの分野ごとの一覧の中（「同じ分野」の札は見出しと重なるので出さない）
      if (!x.fcat || (inList && x.fcat === "same")) return "";
      var t = x.fcat === "same" ? T.xf_same : (x.fother.length ? discLabels(x.fother) : T.xf_unclear);
      return '<em class="rp-ft ' + x.fcat + '">' + esc(t) + "</em>";
    }
    function starQuery(p) {  // その論文の主なことば（特徴的で、よく出てくるもの）2つ
      var ks = Object.keys(p.kw).filter(function (k) { return idfK[k] != null; })
        .sort(function (a, b) { return Math.log2(1 + p.kw[b]) * idfK[b] - Math.log2(1 + p.kw[a]) * idfK[a]; }).slice(0, 2);
      return ks.map(function (k) { var kw = data.keywords[k]; return JA ? kw.label : ((kw.alias || [])[0] || kw.label); });
    }
    function starUniverse(p) {
      var S = p.starNode;
      if (!S) {
        S = p.starNode = { type: "s", id: "s:" + p.id, label: p.short, star: p, ext: { state: "loading", items: [] }, disc: origDisc(p) };
        addGate(S, []);
        var words = starQuery(p);
        S.words = words;
        var run = O.ext === "claude" ? askClaude(O.starPrompt.replace("{title}", p.title).replace("{org}", p.org || p.journal || "").replace("{year}", p.year || "").replace("{url}", p.url || (p.go && p.go.url) || ""))
          : (words.length ? cinii(words.join(" ")).then(function (it) { return it.length >= 3 || words.length < 2 ? it : cinii(words[0]); }) : Promise.resolve([]));
        run.then(function (items) {
          var keep = items.filter(function (it) { return it.title && it.title.length >= 6 && !/^\S{0,14}\s*\d+\s*[(（]\d+[)）]\s*$/.test(it.title) && !isHave(it) && !notSource(it); }).slice(0, 12);
          keep.forEach(function (it) { var f = fieldOf(it, S.disc); it.fcat = f.cat; it.fother = f.other; });
          keep.sort(function (a, b) { return (a.fcat === "same" ? 0 : 1) - (b.fcat === "same" ? 0 : 1); });  // 同じ分野をまとめて、輪の片側に
          S.ext.state = keep.length ? "done" : "none"; S.ext.total = items.total; S.ext.more = items.more;
          if (keep.length) addGate(S, keep);
          showToast(keep.length ? T.star_found.replace("{n}", keep.length) : T.ext_none);
        }).catch(function (e) { S.ext.state = e && e.code === "none" ? "unavail" : "error"; })
          .then(function () { updateWarp(); renderExtList(); if (selected && (selected === S.gate || selected.gate === S.gate)) renderPanel(); });
      }
      stopAuto();
      camT = W; selected = S.gate; renderPanel(); updateWarp(); scrollToMap();
    }
    function layoutGates() {
      var uw = W - sideW, n = gates.length, R = Math.min(uw, H) * (n > 1 ? 0.2 : 0);
      gates.forEach(function (g, i) {
        var a = -Math.PI / 2 + i * Math.PI * 2 / Math.max(1, n);
        g.hx = W + uw / 2 + Math.cos(a) * R * 1.3; g.hy = cy + Math.sin(a) * R * 0.75;
      });
    }
    function xHome(x) {
      var g = x.gate, uw = W - sideW, n = gates.length;
      var rr = Math.min(uw * (n > 1 ? 0.22 : 0.4), (H - Z.top - Z.botK) * (n > 1 ? 0.3 : 0.44));
      var jx = x.jj != null ? x.jj : x.j, mx = x.mm || x.m;
      var a = -Math.PI / 2 + jx * Math.PI * 2 / mx + (gates.indexOf(g) * 0.5);
      var wob = 0.82 + 0.18 * ((jx % 3) / 2);
      return [g.hx + Math.cos(a) * rr * wob * 1.25, g.hy + Math.sin(a) * rr * wob];
    }
    function warpTo(b) {
      camT = b ? W : 0;
      if (b && selected && selected.type === "k") selected = selected.gate || null;
      if (!b && selected && (selected.type === "g" || selected.type === "x")) { var w0 = selected.word || selected.gate.word; selected = w0.type === "s" ? w0.star : w0; }
      renderPanel(); updateWarp();
    }
    function extCount() { return exts.length; }
    function loadingAny() { return kwNodes.some(function (n) { return n.ext && n.ext.state === "loading"; }) || papers.some(function (p) { return p.starNode && p.starNode.ext.state === "loading"; }); }
    function updateWarp() {
      if (!warpBtn) return;
      var n = extCount(), busy = loadingAny();
      warpBtn.hidden = !(n || busy || camT > 0);
      var inB = camT > 0;
      warpBtn.classList.toggle("back", inB);
      warpBtn.classList.toggle("busy", busy && !inB);
      warpBtn.innerHTML = inB ? "<span>◂ " + esc(T.warp_back) + "</span>" :
        "<span>" + esc(busy && !n ? T.ext_loading_short : T.warp_go) + " ▸</span>" + (n ? "<b>" + n + "</b>" : "");
    }
    if (warpBtn) warpBtn.addEventListener("click", function () { warpTo(camT === 0); });
    function renderExtList() {
      if (!extList) return;
      var words = kwNodes.filter(function (n) { return n.user && n.ext && n.ext.items.length; })
        .concat(papers.filter(function (p) { return p.starNode && p.starNode.ext.items.length; }).map(function (p) { return p.starNode; }));
      var box = extList.closest("[data-extbox]");
      if (box) box.hidden = !words.length;
      extList.innerHTML = words.map(function (n) {
        return "<li><p class=\"rx-w\"><span class=\"rk u\">" + (n.star ? "★ " : "✦ ") + esc(n.label) + "</span><small>" + n.ext.items.length + esc(T.papers_unit) + "</small></p><ul>" +
          n.ext.items.map(function (x) {
            return "<li><a href=\"" + esc(x.it.url) + "\" target=\"_blank\" rel=\"noopener\">" + esc(x.it.title) + "</a><small>" + fieldTag(x) +
              esc([x.it.who, x.it.where, x.it.year].filter(Boolean).join(" ／ ")) + "</small></li>";
          }).join("") + "</ul></li>";
      }).join("");
    }

    /* ---------- 表示（パネル・記録・数） ---------- */
    function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
    // 日本語の題名の最後の4文字を <jp-n>（折り返さない）で包み、最後の行が1〜2文字だけにならないようにする（2026年12月31日。build.py の typeset_ja と同じ考え方）
    function escT(s) {
      s = String(s || "");
      if (document.documentElement.lang !== "ja") return esc(s);
      var CJK = /[ぁ-ゟ゠-ヿ一-鿿々〆]/, TR = /[、。，．・：！？!?）」』】〕〉》”―—…‥→↗「『（〈《【〔“\s]/, KJ = /[一-鿿々〆]/, KT = /[゠-ヿ]/;
      var k = s.length, n = 0;
      while (k > 0 && TR.test(s[k - 1])) k--;
      while (k > 0 && n < 4) { var c = s[k - 1]; if (CJK.test(c)) n++; else if (!TR.test(c)) break; k--; }
      if (n < 2 || k <= 0) return esc(s);
      var back = 0;
      while (k > 0 && back < 4 && ((KJ.test(s[k - 1]) && KJ.test(s[k])) || (KT.test(s[k - 1]) && KT.test(s[k]) && s[k - 1] !== "・"))) { k--; back++; }
      if (k <= 0 || s.length - k > 10) return esc(s);
      return esc(s.slice(0, k)) + "<jp-n>" + esc(s.slice(k)) + "</jp-n>";
    }
    function updateCount() {
      root.querySelector('[data-n="kw"]').textContent = autoCount;
      var v;
      if (dense) {
        var touched = {};
        kwNodes.forEach(function (n) { (kwPapers[n.id] || []).forEach(function (q) { touched[q.id] = 1; }); });
        v = Object.keys(touched).length;
      } else v = Object.keys(linked).filter(function (k) { return allPairs[k]; }).length;
      root.querySelector('[data-n="pair"]').textContent = v;
    }
    function joinNames(ps) {
      if (dense) return ps.slice(0, 3).map(function (q) { return q.short; }).join(T.sep) + (ps.length > 3 ? T.etc : "");
      var names = ps.map(function (q) { return JA ? "「" + q.short + "」" : q.short; });
      if (names.length <= 2) return names.join(T.conj);
      return names.slice(0, -1).join(T.sep) + T.conj + names[names.length - 1];
    }
    function addLog(node, ps) {
      if (!logEl) return;
      var empty = logEl.querySelector(".empty");
      if (empty) empty.remove();
      var li = document.createElement("li");
      var msg = node.user ? (ps.length ? T.logword : T.lognone) : T.logfmt;
      li.innerHTML = '<button type="button" class="rk' + (node.user ? " u" : "") + '" style="--k:' + node.color + '">' + (node.user ? "✦ " : "") + esc(node.label) + "</button>" +
        "<span>" + esc(msg.replace("{k}", node.label).replace("{n}", ps.length).replace("{p}", joinNames(ps))) + "</span>";
      li.querySelector("button").addEventListener("click", function () { warpTo(false); select(node); });
      logEl.insertBefore(li, logEl.firstChild);
    }
    var toastTimer;
    function showToast(msg) {
      toast.textContent = msg; toast.classList.add("on");
      clearTimeout(toastTimer); toastTimer = setTimeout(function () { toast.classList.remove("on"); }, 2800);
    }
    var ICON = {
      pdf: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11 M7.5 10.5L12 15l4.5-4.5 M5 19.5h14"/></svg>',
      ext: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5 M19 5l-8 8 M17 13.5V19H5V7h5.5"/></svg>'
    };
    function goInner(g, text) {
      return g.kind === "pdf" ? ICON.pdf + "<span>" + esc(text) + "</span>" : "<span>" + esc(text) + "</span>" + ICON.ext;
    }
    function goAttrs(g) {
      return ' href="' + esc(g.url) + '" target="_blank" rel="noopener"' + (g.kind === "pdf" ? ' type="application/pdf"' : "");
    }
    /* 点を選んでいるあいだ、点のすぐ下に、その論文・研究を読むためのボタンを出す */
    function updateGo() {
      var p = selected && (selected.type === "p" || selected.type === "x") && selected.go && /^https?:/.test(selected.go.url) ? selected : null;
      if (!go) return;
      if (!p) { go.hidden = true; goFor = null; return; }
      if (goFor !== p) {
        goFor = p;
        go.href = p.go.url;
        if (p.go.kind === "pdf") go.type = "application/pdf"; else go.removeAttribute("type");
        go.className = "rmap-go k-" + p.go.kind;
        go.innerHTML = goInner(p.go, p.go.chip);
        go.title = p.go.label;
        go.setAttribute("aria-label", p.go.label + (JA ? "（" + p.short + "）" : " (" + p.short + ")"));
        go.hidden = false;
        go.style.animation = "none"; void go.offsetWidth; go.style.animation = "";
        goW = go.offsetWidth; goH = go.offsetHeight;
        placeGo();
      }
    }
    function placeGo() {
      if (!go || go.hidden || !goFor) return;
      var p = goFor;
      if (!goW) { goW = go.offsetWidth; goH = go.offsetHeight; }
      var px = p.x - cam;
      var x = px - goW / 2, y = (p.lb || p.y + p.r + 30) + 7;
      var floor = H - (W < 760 && !side ? 60 : 12);
      if (y + goH > floor) y = p.y - p.r - 9 * S - goH;  // 下に入らないときは点の上に
      x = Math.max(8, Math.min(W - sideW - goW - 8, x));
      go.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)";
      go.style.visibility = px < -40 || px > W + 40 ? "hidden" : "";
    }
    function closePanel() { panel.hidden = true; root.classList.remove("open"); selected = null; updateGo(); resize(); layoutGates(); }
    function yearOf(n) { return n.year ? String(n.year) : ""; }
    /* パネルの一覧の各行：名前を押すとマップでその点を選び、右の小さなボタンで、その論文・資料そのもの（PDF・J-STAGE・CiNii・元のページ）を開く（12/27 ご依頼） */
    function goChip(q) {
      var g = q && q.go;
      if (!g || !/^https?:\/\//.test(g.url || "")) return "";
      var short = { pdf: "PDF", jstage: "J-STAGE", cinii: "CiNii" }[g.kind] || (JA ? "開く" : "Open");
      return '<a class="rp-lk"' + goAttrs(g) + ' title="' + esc(g.label || g.chip) + '" aria-label="' + esc((q.title || q.short || "") + " — " + (g.chip || short)) + '">' + goInner(g, short) + "</a>";
    }
    function paperLi(q, note) {
      return '<li><div class="rp-row"><button type="button" data-p="' + q.id + '">' + noTag(q) + '<i style="--k:' + q.color + '"></i>' + esc(q.short) + "<small>" + esc(yearOf(q)) + "</small></button>" +
        goChip(q) + "</div><span>" + note + "</span></li>";
    }
    function extLi(x) {
      return '<li><div class="rp-row"><button type="button" data-x="' + x.id + '"><i style="--k:' + x.color + '"></i>' + esc(x.it.title) + "<small>" + esc(x.it.year) + "</small></button>" +
        goChip(x) + "</div><span>" + fieldTag(x, true) + esc([x.it.who, x.it.where].filter(Boolean).join(" ／ ")) + "</span></li>";
    }
    /* researchmap の研究者検索（研究キーワード）へのリンク。researchmap の API はブラウザから読めない（CORS なし・403）ため、リンクだけ */
    function rmLink(word) {
      if (!T.rm_link || !word) return "";
      return '<p class="rp-go-note rp-rm"><a href="https://researchmap.jp/researchers?research_interests%5Bkeyword%5D=' + encodeURIComponent(word) +
        '" target="_blank" rel="noopener">' + esc(T.rm_link.replace("{k}", word)) + " ↗</a></p>";
    }
    function extSection(n) {  // 入れたことばのパネル：別の宇宙
      var e = n.ext || {}, h = '<p class="rp-sec rp-mv">' + esc(T.ext_title) + "</p>";
      if (e.state === "loading") return h + '<p class="rp-none rp-busy">' + esc(T.ext_loading) + "</p>";
      if (e.state === "unavail") return h + '<p class="rp-none">' + esc(T.ext_unavail) + "</p>" + rmLink(n.label);
      if (e.state === "error") return h + '<p class="rp-none">' + esc(T.ext_err) + "</p>" + rmLink(n.label);
      if (e.state === "none") return h + '<p class="rp-none">' + esc(T.ext_none) + "</p>" + rmLink(n.label);
      if (e.state !== "done") return "";
      h = '<p class="rp-sec rp-mv">' + esc(T.ext_title) + " <small>" + e.items.length + esc(T.papers_unit) + "</small></p>";
      h += '<p class="rp-go-row"><button type="button" class="rp-warp">' + esc(T.ext_see) + " ▸</button></p>";
      h += '<ul class="rp-links">' + e.items.slice(0, 6).map(extLi).join("") + "</ul>";
      if (e.more) h += '<p class="rp-go-note"><a href="' + esc(e.more) + '" target="_blank" rel="noopener">' + esc(T.ext_more.replace("{n}", e.total)) + " ↗</a></p>";
      return h + rmLink(n.label);
    }
    function renderPanel() {
      updateGo();
      if (!selected) { if (!panel.hidden) { panel.hidden = true; root.classList.remove("open"); resize(); layoutGates(); } return; }
      var n = selected, h = "";
      var head = function (dot, label) {
        return '<div class="rp-head">' + dot + "<p>" + esc(label) + '</p><button type="button" class="rp-x" aria-label="' + esc(T.close) + '">×</button></div>';
      };
      if (n.type === "p") {
        var f = data.fields[n.field];
        var mine = n.found.map(function (k) { return kwById[k]; });
        var total = Object.keys(n.kw).filter(function (k) { return kwPapers[k] && kwPapers[k].length >= 2 && !data.keywords[k].user; }).length;
        var others = {};
        n.found.forEach(function (k) {
          kwPapers[k].forEach(function (q) { if (q !== n) (others[q.id] = others[q.id] || []).push(k); });
        });
        var ol = Object.keys(others).sort(function (a, b) { return others[b].length - others[a].length; });
        h += head(noTag(n) + '<i style="--k:' + n.color + '"></i>', f.label + (n.year ? " · " + n.year : ""));
        if (n.star) h += '<p class="rp-star' + (n.starKind === "bridge" ? " br" : "") + '">' + esc(starBadge(n)) + '</p><p class="rp-sec">' + esc(T.star_r_head) + '</p><ul class="rp-why">' +
          starWhy(n).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + '</ul><p class="rp-go-note">' + esc(T.star_note) + "</p>";
        if (n.star || O.ext) h += '<p class="rp-go-row"><button type="button" class="rp-starbtn' + (n.star ? "" : " sub") + '">' + esc(n.star ? T.star_btn : T.star_btn2) + " ▸</button></p>";
        if (dense) {
          h += "<h3>" + esc(n.title) + "</h3><p class=\"rp-j\">" + esc(n.org) + (n.author ? (JA ? "（" + esc(n.author) + "）" : " (" + esc(n.author) + ")") : "") + "</p>";
          h += '<dl class="rp-meta">' + [[T.m_kind, n.kind], [T.m_grade, n.grade], [T.m_tb, n.tb]].filter(function (r) { return r[1]; })
            .map(function (r) { return "<dt>" + esc(r[0]) + "</dt><dd>" + esc(r[1]) + "</dd>"; }).join("") + "</dl>";
          if (n.q) h += '<p class="rp-q"><b>' + esc(T.m_q) + "</b>" + esc(n.q) + "</p>";
        } else {
          h += "<h3>" + esc(n.title) + "</h3><p class=\"rp-j\">" + esc(n.journal) + "</p>";
        }
        if (n.go) h += '<p class="rp-go-row"><a class="rp-go k-' + n.go.kind + '"' + goAttrs(n.go) + ">" + goInner(n.go, n.go.label) + '</a></p><p class="rp-go-note">' + esc(n.go.note) + "</p>";
        else if (T.no_online) h += '<p class="rp-go-note">' + esc(T.no_online) + "</p>";
        var words = mine.filter(function (m) { return m.user; }), autos = mine.filter(function (m) { return !m.user; });
        if (words.length) {
          h += '<p class="rp-sec">' + esc(T.word_in) + "</p>";
          h += '<p class="rp-chips">' + words.map(function (m) { return '<button type="button" class="rk u" data-k="' + esc(m.id) + '">✦ ' + esc(m.label) + " <small>" + n.kw[m.id] + esc(dense ? "" : T.times) + "</small></button>"; }).join("") + "</p>";
        }
        h += '<p class="rp-sec">' + esc(T.found) + " <small>" + autos.length + " / " + total + "</small></p>";
        h += autos.length ? '<p class="rp-chips">' + autos.map(function (m) { return '<button type="button" class="rk" data-k="' + esc(m.id) + '" style="--k:' + m.color + '">' + esc(m.label) + "</button>"; }).join("") + "</p>" : '<p class="rp-none">' + esc(mode === "word" ? T.word_tip : T.none) + "</p>";
        h += '<p class="rp-sec">' + esc(T.linked) + "</p>";
        var cap = dense ? 12 : 99, olMore = Math.max(0, ol.length - cap);
        h += ol.length ? '<ul class="rp-links">' + ol.slice(0, cap).map(function (id) {
          return paperLi(byId[id], others[id].map(function (k) { return (kwById[k].user ? "✦ " : "") + esc(kwById[k].label); }).join(T.sep));
        }).join("") + "</ul>" + (olMore ? '<p class="rp-none">' + esc(T.more_n.replace("{n}", olMore)) + "</p>" : "") : '<p class="rp-none">' + esc(T.none) + "</p>";
        var more = candidates(n).length;
        h += '<div class="rp-act">' + (mode === "auto" ? '<button type="button" class="rp-next"' + (more ? "" : " disabled") + ">" + esc(more ? T.next : T.done) + "</button>" : "") +
          (n.href && T.detail ? '<a href="' + esc(n.href) + '">' + esc(T.detail) + " →</a>" : "") + "</div>";
      } else if (n.type === "k" && n.user) {
        var ws = kwPapers[n.id].slice().sort(function (a, b) { return b.kw[n.id] - a.kw[n.id]; });
        h += head('<i class="kw u"></i>', T.user);
        h += '<h3 class="rp-kw" style="--k:' + USERC + '">✦ ' + esc(n.label) + "</h3>";
        h += '<p class="rp-go-row"><button type="button" class="rp-pick" data-pick="' + esc(n.id) + '">' + esc(picks.indexOf(n.id) >= 0 ? T.picked : T.pick) + "</button></p>";
        h += '<p class="rp-sec">' + esc(T.word_papers) + " <small>" + ws.length + esc(T.papers_unit) + "</small></p>";
        h += ws.length ? '<ul class="rp-links">' + ws.map(function (q) { return paperLi(q, dense ? esc(T.word_hit) : (JA ? q.kw[n.id] + T.times : T.times + q.kw[n.id])); }).join("") + "</ul>"
          : '<p class="rp-none">' + esc(T.word_none) + "</p>";
        h += '<p class="rp-go-note">' + esc(T.word_how) + "</p>";
        h += extSection(n);
      } else if (n.type === "k") {
        var ps = kwPapers[n.id].slice().sort(function (a, b) { return b.kw[n.id] - a.kw[n.id]; });
        h += head('<i class="kw" style="--k:' + n.color + '"></i>', T.kwlab);
        h += '<h3 class="rp-kw" style="--k:' + n.color + '">' + esc(n.label) + "</h3>";
        h += '<p class="rp-go-row"><button type="button" class="rp-pick" data-pick="' + esc(n.id) + '">' + esc(picks.indexOf(n.id) >= 0 ? T.picked : T.pick) + "</button></p>";
        var ks = kwStarFor(n.id);
        if (ks) {
          ps.splice(ps.indexOf(ks.p), 1); ps.unshift(ks.p);
          h += '<div class="rp-kstar"><p class="rp-sec">★ ' + esc(T.kstar_title) + "</p>" + '<ul class="rp-links">' + paperLi(ks.p, esc(kstarWhy(ks))) + "</ul>" +
            '<p class="rp-go-note">' + esc(T.kstar_note) + "</p></div>";
        }
        h += '<p class="rp-sec">' + esc(T.appears) + " <small>" + ps.length + T.papers_unit + "</small></p>";
        h += '<ul class="rp-links">' + ps.map(function (q) {
          var note = dense ? (data.keywords[n.id].cat === "tb" ? T.m_src : (q.kw[n.id] >= 3 ? T.m_center : T.m_touch)) : (JA ? q.kw[n.id] + T.times : T.times + q.kw[n.id]);
          if (ks && q === ks.p) note = "★ " + T.kstar_title + T.sep + note;
          return paperLi(q, esc(note));
        }).join("") + "</ul>";
      } else if (n.type === "cmp") {
        var cs = cmpSets();
        h += head('<i class="kw u"></i>', T.cmp_title);
        h += '<h3 class="rp-kw" style="--k:#fff">' + picks.map(function (k) { return esc(kwById[k].label); }).join(" × ") + "</h3>";
        h += '<p class="rp-sec">' + esc(T.cmp_and) + " <small>" + cs.and.length + esc(T.papers_unit) + "</small></p>";
        h += cs.and.length ? '<ul class="rp-links">' + cs.and.map(function (q) { return paperLi(q, picks.map(function (k) { return esc(kwById[k].label); }).join(T.sep)); }).join("") + "</ul>" : '<p class="rp-none">' + esc(T.cmp_none) + "</p>";
        if (cs.co.length) h += '<p class="rp-sec">' + esc(T.cmp_co) + '</p><p class="rp-chips">' + cs.co.map(function (k) {
          return '<button type="button" class="rk" data-cok="' + esc(k) + '" style="--k:' + data.keywords[k].color + '">' + esc(data.keywords[k].label) + " <small>" + cs.coN[k] + "</small></button>"; }).join("") + "</p>";
        if (cs.or.length) h += '<p class="rp-sec">' + esc(T.cmp_or) + " <small>" + cs.or.length + esc(T.papers_unit) + '</small></p><ul class="rp-links">' + cs.or.slice(0, 12).map(function (q) {
          return paperLi(q, picks.filter(function (k) { return q.kw[k]; }).map(function (k) { return esc(kwById[k].label); }).join(T.sep)); }).join("") + "</ul>";
        h += '<div class="rp-act"><button type="button" class="rp-pdf">' + esc(T.pdf_cmp) + "</button></div>";
      } else if (n.type === "grp") {
        var gr = groups[n.id], gk = gKws(n.id).sort(function (a, b) { return kwPapers[b].length - kwPapers[a].length; });
        h += head('<i class="kw" style="--k:' + gr.color + '"></i>', T.tab_lab);
        h += '<h3 class="rp-kw" style="--k:' + gr.color + '">' + esc(gr.label) + "</h3>";
        if (gr.desc) h += '<p class="rp-go-note">' + esc(gr.desc) + "</p>";
        var rc = recFor(n.id);
        if (rc.length) h += '<p class="rp-sec">' + esc(T.rec_title) + '</p><ul class="rp-links rp-rec">' + rc.map(function (r) {
          return paperLi(r.p, (r.p.star ? "★ " : "") + esc(T.rec_why.replace("{n}", r.hits.length).replace("{w}", r.hits.slice(0, 3).map(function (k) { return data.keywords[k].label; }).join(T.sep))));
        }).join("") + '</ul><p class="rp-go-note">' + esc(T.rec_note) + "</p>";
        h += '<p class="rp-sec">' + esc(T.tab_words) + " <small>" + gk.length + "</small></p>";
        h += '<ul class="rp-bars">' + gk.map(function (k) {
          var c = kwPapers[k].length;
          return '<li><button type="button" data-k="' + esc(k) + '">' + esc(data.keywords[k].label) + '</button><span class="b"><b style="width:' +
            Math.round(100 * c / papers.length) + '%;background:' + gr.color + '"></b></span><small>' + c + esc(T.papers_unit) + "</small></li>";
        }).join("") + "</ul>";
        h += '<p class="rp-go-note">' + esc(T.tab_how) + "</p>";
      } else if (n.type === "g") {
        var it = n.word.ext.items, st = n.word.ext.state;
        h += head('<i class="kw u"></i>', n.star ? T.star_title : T.ext_title);
        h += '<h3 class="rp-kw" style="--k:' + n.color + '">' + (n.star ? "★ " : "✦ ") + esc(n.label) + "</h3>";
        h += '<p class="rp-go-note">' + esc(n.star ? T.star_about.replace("{k}", n.label).replace("{w}", (n.word.words || []).join("・")) : T.ext_about.replace("{k}", n.label)) + "</p>";
        if (st === "loading") h += '<p class="rp-none rp-busy">' + esc(O.ext === "claude" ? T.ext_loading : T.star_loading) + "</p>";
        if (st === "none" || st === "error" || st === "unavail") h += '<p class="rp-none">' + esc(st === "none" ? T.ext_none : st === "error" ? T.ext_err : T.ext_unavail) + "</p>";
        if (n.star) h += '<p class="rp-go-row"><button type="button" class="rp-back">◂ ' + esc(T.star_back) + "</button></p>";
        var fsame = it.filter(function (x) { return x.fcat === "same"; }), fcross = it.filter(function (x) { return x.fcat === "cross"; });
        if (n.star && it.length && (fsame.length || fcross.length)) {  // 分野で線の色を分け、どちらを見るか選ぶ（12/27 ご依頼）
          h += '<p class="rp-sec">' + esc(T.xf_title) + "</p>";
          h += '<div class="rp-xf" role="group" aria-label="' + esc(T.xf_title) + '">' + [["all", T.xf_all, it.length], ["same", T.xf_same, fsame.length], ["cross", T.xf_cross, fcross.length]].map(function (b) {
            return '<button type="button" data-xf="' + b[0] + '" aria-pressed="' + (xf === b[0]) + '">' + (b[0] === "all" ? "" : '<i class="ln ' + b[0] + '"></i>') + esc(b[1]) + " <small>" + b[2] + "</small></button>";
          }).join("") + "</div>";
          h += '<p class="rp-go-note">' + esc(T.xf_orig.replace("{d}", discLabels(n.word.disc || []))) + " " + esc(T.xf_how) + "</p>";
          [["same", fsame, T.xf_same_h], ["cross", fcross, T.xf_cross_h]].forEach(function (grp) {
            if (!grp[1].length || (xf !== "all" && xf !== grp[0])) return;
            h += '<p class="rp-sec rp-xf-h"><i class="ln ' + grp[0] + '"></i>' + esc(grp[2]) + " <small>" + grp[1].length + esc(T.papers_unit) + "</small></p>";
            h += '<ul class="rp-links">' + grp[1].map(extLi).join("") + "</ul>";
          });
        } else {
          h += '<p class="rp-sec">' + esc(T.ext_list) + " <small>" + it.length + esc(T.papers_unit) + "</small></p>";
          h += '<ul class="rp-links">' + it.map(extLi).join("") + "</ul>";
        }
        if (n.word.ext.more) h += '<p class="rp-go-note"><a href="' + esc(n.word.ext.more) + '" target="_blank" rel="noopener">' + esc(T.ext_more.replace("{n}", n.word.ext.total)) + " ↗</a></p>";
        h += '<div class="rp-act"><button type="button" class="rp-back">◂ ' + esc(T.warp_back) + "</button></div>";
      } else if (n.type === "x") {
        var x = n.it;
        h += head('<i style="--k:' + n.color + '"></i>', x.src + (x.year ? " · " + x.year : ""));
        h += "<h3>" + escT(x.title) + "</h3><p class=\"rp-j\">" + esc([x.who, x.where].filter(Boolean).join(" ／ ")) + "</p>";
        if (n.fcat) h += '<p class="rp-xf-one"><i class="ln ' + n.fcat + '"></i>' + esc(n.fcat === "same" ? T.xf_same_h : T.xf_cross_h) +
          (n.fcat === "cross" ? "：" + esc(n.fother.length ? discLabels(n.fother) : T.xf_unclear) : "") + "</p>";
        if (x.why) h += '<p class="rp-q"><b>' + esc(T.ext_why) + "</b>" + esc(x.why) + "</p>";
        h += '<p class="rp-go-row"><a class="rp-go k-ext"' + goAttrs(n.go) + ">" + goInner(n.go, n.go.label) + "</a></p>";
        h += '<p class="rp-go-note">' + esc(T.ext_note.replace("{k}", n.gate.label)) + "</p>";
        h += '<div class="rp-act"><button type="button" class="rp-gate">✦ ' + esc(n.gate.label) + "</button><button type=\"button\" class=\"rp-back\">◂ " + esc(T.warp_back) + "</button></div>";
      }
      var wasHidden = panel.hidden;
      panel.innerHTML = h;
      panel.hidden = false;
      root.classList.add("open");
      if (wasHidden) { resize(); layoutGates(); }
      panel.querySelector(".rp-x").addEventListener("click", closePanel);
      [].forEach.call(panel.querySelectorAll("[data-k]"), function (b) { b.addEventListener("click", function () { select(kwById[b.dataset.k]); }); });
      [].forEach.call(panel.querySelectorAll("[data-p]"), function (b) { b.addEventListener("click", function () { warpTo(false); tapPaper(byId[b.dataset.p]); }); });
      [].forEach.call(panel.querySelectorAll("[data-x]"), function (b) {
        b.addEventListener("click", function () { var x = exts.filter(function (e) { return e.id === b.dataset.x; })[0]; if (x) { camT = W; select(x); updateWarp(); } });
      });
      [].forEach.call(panel.querySelectorAll("[data-pick]"), function (b) { b.addEventListener("click", function () { togglePick(b.dataset.pick); }); });
      [].forEach.call(panel.querySelectorAll("[data-cok]"), function (b) {
        b.addEventListener("click", function () { var k = b.dataset.cok, o = kwPapers[k].slice().sort(function (a, c) { return c.kw[k] - a.kw[k]; })[0]; reveal(k, o); select(kwById[k]); });
      });
      [].forEach.call(panel.querySelectorAll("[data-xf]"), function (b) { b.addEventListener("click", function () { setXf(b.dataset.xf); }); });
      var pb = panel.querySelector(".rp-pdf");
      if (pb) pb.addEventListener("click", function () { exportPdf("cmp"); });
      var sb = panel.querySelector(".rp-starbtn");
      if (sb) sb.addEventListener("click", function () { starUniverse(n); });
      var nb = panel.querySelector(".rp-next");
      if (nb) nb.addEventListener("click", function () { discover(n); renderPanel(); });
      var wb = panel.querySelector(".rp-warp");
      if (wb) wb.addEventListener("click", function () { camT = W; select(n.gate); updateWarp(); });
      [].forEach.call(panel.querySelectorAll(".rp-back"), function (bb) { bb.addEventListener("click", function () { warpTo(false); }); });
      var gb = panel.querySelector(".rp-gate");
      if (gb) gb.addEventListener("click", function () { select(n.gate); });
    }
    function select(n) { selected = n; renderPanel(); }
    function tapPaper(p) {
      stopAuto();
      selected = p;
      if (mode === "auto") discover(p);
      renderPanel();
    }

    /* ---------- ことばを2つ以上えらんで共通点をさがす・PDFで保存（12/27） ---------- */
    var picks = [];
    var picksEl = document.createElement("div");
    picksEl.className = "rmap-picks"; picksEl.hidden = true;
    stage.appendChild(picksEl);
    var pdfBtn = document.createElement("button");
    pdfBtn.type = "button"; pdfBtn.className = "rmap-pdfbtn"; pdfBtn.title = T.pdf; pdfBtn.setAttribute("aria-label", T.pdf);
    pdfBtn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z M14 3v4h4 M9 13h6 M9 17h6"/></svg><span>PDF</span>';
    stage.appendChild(pdfBtn);
    pdfBtn.addEventListener("click", function () { exportPdf(selected && selected.type === "cmp" ? "cmp" : "all"); });
    function togglePick(id) {
      var i = picks.indexOf(id);
      if (i >= 0) picks.splice(i, 1); else picks.push(id);
      if (selected && selected.type === "cmp" && picks.length < 2) selected = null;
      renderPicks(); renderPanel();
    }
    function renderPicks() {
      picks = picks.filter(function (k) { return kwById[k]; });
      picksEl.hidden = !picks.length;
      picksEl.innerHTML = '<span class="pl">' + esc(T.picks_lab) + "</span>" + picks.map(function (k) {
        var n = kwById[k];
        return '<button type="button" class="rk' + (n.user ? " u" : "") + '" data-unpick="' + esc(k) + '" style="--k:' + (n.user ? USERC : n.color) + '">' + (n.user ? "✦ " : "") + esc(n.label) + " ×</button>";
      }).join("") + '<button type="button" class="go"' + (picks.length < 2 ? " disabled" : "") + ">" + esc(T.picks_go) + "</button>";
      [].forEach.call(picksEl.querySelectorAll("[data-unpick]"), function (b) { b.addEventListener("click", function () { togglePick(b.dataset.unpick); }); });
      picksEl.querySelector(".go").addEventListener("click", function () { if (picks.length >= 2) select({ type: "cmp" }); });
    }
    function cmpSets() {
      var and = [], or = [];
      papers.forEach(function (p) {
        var c = picks.filter(function (k) { return p.kw[k]; }).length;
        if (c === picks.length) and.push(p); else if (c) or.push(p);
      });
      var sc = function (p) { return picks.reduce(function (a, k) { return a + Math.log2(1 + (p.kw[k] || 0)); }, 0); };
      and.sort(function (a, b) { return sc(b) - sc(a); });
      or.sort(function (a, b) { return picks.filter(function (k) { return b.kw[k]; }).length - picks.filter(function (k) { return a.kw[k]; }).length || sc(b) - sc(a); });
      var co = {};
      and.forEach(function (p) { Object.keys(p.kw).forEach(function (k) { if (idfK[k] != null && picks.indexOf(k) < 0) co[k] = (co[k] || 0) + 1; }); });
      var cos = Object.keys(co).filter(function (k) { return co[k] >= Math.max(2, Math.ceil(and.length / 2)) || (and.length === 1); })
        .sort(function (a, b) { return co[b] - co[a]; }).slice(0, 12);
      return { and: and, or: or, co: cos, coN: co };
    }
    function who(p) { return p.who || p.author || p.org || ""; }
    function where(p) { return p.journal || (p.who && p.org && p.org !== p.who ? p.org : "") || ""; }
    var PS = JA ? { sl: " ／ ", co: "：", h1: "：", lq: "「", rq: "」", ls: "、", dot: "・", par: function (n) { return "（" + n + "）"; } }
      : { sl: " / ", co: ": ", h1: " — ", lq: "“", rq: "”", ls: ", ", dot: ", ", par: function (n) { return " (" + n + ")"; } };
    /* 記録の中身（印刷・PDF の両方で使う）：見出しと、論文ごとの題名・著者・URL */
    function docItem(p, n, extra) {
      return { k: "li", n: n, s: p.title, url: p.go && p.go.url || p.url || "",
        m: [who(p), where(p), p.year].filter(Boolean).join(PS.sl) + (extra ? PS.sl + extra : "") };
    }
    function reportModel(kind) {
      var d = new Date(), ds = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
      var B = [{ k: "h1", s: document.title.split(/[｜|]/)[0].trim() + PS.h1 + (kind === "cmp" ? T.pdf_title_cmp : T.pdf_title_all) },
        { k: "meta", s: T.pdf_made + " " + ds + PS.sl + location.href.split("#")[0] }];
      var list = function (arr, f) { arr.forEach(function (x, i) { B.push(f(x, i + 1)); }); };
      var cnt = function (p, k) { return p.kw[k] + (JA ? T.times : "×"); };
      if (kind === "cmp") {
        var cs = cmpSets();
        B.push({ k: "h2", s: T.picks_lab + PS.co + picks.map(function (k) { return PS.lq + kwById[k].label + PS.rq; }).join(" × ") });
        B.push({ k: "h3", s: T.cmp_and + PS.par(cs.and.length) });
        if (cs.and.length) list(cs.and, function (p, i) {
          return docItem(p, i, picks.map(function (k) { return kwById[k].label + (data.keywords[k].user || !dense ? " " + cnt(p, k) : ""); }).join(PS.dot));
        });
        else B.push({ k: "p", s: T.cmp_none });
        if (cs.co.length) { B.push({ k: "h3", s: T.cmp_co }); B.push({ k: "p", s: cs.co.map(function (k) { return data.keywords[k].label + PS.par(cs.coN[k]); }).join(PS.ls) }); }
        if (cs.or.length) {
          B.push({ k: "h3", s: T.cmp_or + PS.par(cs.or.length) });
          list(cs.or, function (p, i) { return docItem(p, i, picks.filter(function (k) { return p.kw[k]; }).map(function (k) { return kwById[k].label; }).join(PS.dot)); });
        }
      } else {
        var ks = kwNodes.slice().sort(function (a, b) { return a.order - b.order; });
        var sets = ks.map(function (n) { return (kwPapers[n.id] || []).slice().sort(function (a, b) { return b.kw[n.id] - a.kw[n.id]; }); });
        if (!ks.length) B.push({ k: "p", s: T.pdf_none });
        if (sets.reduce(function (a, ps) { return a + ps.length; }, 0) <= 80) {
          ks.forEach(function (n, i) {
            B.push({ k: "h2", s: (n.user ? "✦ " : "") + n.label + PS.par(sets[i].length) });
            list(sets[i], function (p, j) { return docItem(p, j, !dense || n.user ? cnt(p, n.id) : ""); });
          });
          if (starList.length) {
            B.push({ k: "h2", s: "★ " + String(T.m_star_h || T.star_badge).replace(/^★\s*/, "") });
            list(starList, function (p, i) { return docItem(p, i, starWhy(p).join(PS.sl)); });
          }
        } else {  // 資料が多いとき：ことばごとには番号と短い題名だけを出し、題名・著者・URL は最後の一覧にまとめる（同じ資料をくり返さない）
          var no = {}, order = [], ref = function (p) { if (!no[p.id]) { order.push(p); no[p.id] = NUM ? p.no : order.length; } return no[p.id]; };
          var tag = function (p) { return (JA ? "［" + ref(p) + "］" : "[" + ref(p) + "] ") + (p.short || p.title); };
          if (starList.length) { B.push({ k: "h2", s: "★ " + String(T.m_star_h || T.star_badge).replace(/^★\s*/, "") }); B.push({ k: "p", s: starList.map(tag).join(PS.ls) }); }
          ks.forEach(function (n, i) {
            B.push({ k: "h3", s: (n.user ? "✦ " : "") + n.label + PS.par(sets[i].length) });
            B.push({ k: "p", s: sets[i].map(tag).join(PS.ls) });
          });
          B.push({ k: "h2", s: T.pdf_list });
          if (NUM) order.sort(function (a, b) { return a.no - b.no; });
          order.forEach(function (p) { B.push(docItem(p, no[p.id], p.nb && starList.indexOf(p) >= 0 ? "★" : "")); });
        }
      }
      var xs = gates.filter(function (g) { return g.word.ext.items.length; });
      if (xs.length) {
        B.push({ k: "h2", s: T.pdf_ext });
        xs.forEach(function (g) {
          B.push({ k: "h3", s: (g.star ? "★ " : "✦ ") + g.label });
          list(g.word.ext.items, function (x, i) { return { k: "li", n: i, s: x.it.title, url: x.it.url, m: [x.it.who, x.it.where, x.it.year].filter(Boolean).join(PS.sl) }; });
        });
      }
      B.push({ k: "note", s: T.pdf_note });
      B.forEach(function (b) { if (b.url && !/^https?:\/\//.test(b.url)) b.url = ""; });
      return B;
    }
    function modelHtml(B) {
      var h = '<div class="rp-doc">', ol = false;
      B.forEach(function (b) {
        if (b.k !== "li" && ol) { h += "</ol>"; ol = false; }
        if (b.k === "li") {
          if (!ol) { h += "<ol>"; ol = true; }
          h += '<li><p class="rd-t">' + (b.url ? '<a href="' + esc(b.url) + '">' + esc(b.s) + "</a>" : esc(b.s)) + '</p><p class="rd-m">' + esc(b.m) + "</p>" +
            (b.url ? '<p class="rd-u">' + esc(b.url) + "</p>" : "") + "</li>";
        } else if (/^h[123]$/.test(b.k)) h += "<" + b.k + ">" + esc(b.s) + "</" + b.k + ">";
        else h += '<p class="rd-' + b.k + '">' + esc(b.s) + "</p>";
      });
      return h + (ol ? "</ol>" : "") + "</div>";
    }
    /* PDF をページの中で作る（ライブラリを使わない）：各ページを絵にして、題名と URL の上にリンクを重ねる */
    var PDF_FONT = '"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","YuGothic","Meiryo","Noto Sans JP","Noto Sans CJK JP",sans-serif';
    function makePdf(B) {
      var S = 2, PW = 595.28, PH = 841.89, CW = Math.round(PW * S), CH = Math.round(PH * S), M = 42 * S, MW = CW - M * 2;
      /* [太さ, 文字の大きさ(pt), 行の高さ, 後ろのあき(pt), 色] */
      var st = { h1: [700, 17, 1.4, 4, "#111"], meta: [400, 8.5, 1.45, 10, "#555"], h2: [700, 13, 1.45, 5, "#111"], h3: [700, 11, 1.45, 4, "#222"],
        p: [400, 10, 1.6, 8, "#222"], note: [400, 8.5, 1.5, 0, "#555"], t: [700, 10, 1.45, 1, "#0b4fb3"], m: [400, 8.5, 1.45, 0, "#444"], u: [400, 7.5, 1.4, 7, "#666"] };
      var cv = document.createElement("canvas"); cv.width = CW; cv.height = CH;
      var g = cv.getContext("2d"), pages = [], links = [], y = M;
      var setF = function (s) { g.font = s[0] + " " + s[1] * S + "px " + PDF_FONT; };
      var LH = function (s) { return s[1] * S * s[2]; };
      var clear = function () { g.fillStyle = "#fff"; g.fillRect(0, 0, CW, CH); };
      var flush = function () { pages.push({ img: cv.toDataURL("image/jpeg", 0.82), w: CW, h: CH, links: links }); links = []; clear(); y = M; };
      var room = function (h) { if (y + h > CH - M && y > M) flush(); };
      function wrap(s, s0, w) {
        setF(s0);
        var toks = String(s).match(/[A-Za-z0-9\u00C0-\u024F'’\-_.,:;!?\/#=&%~+@()[\]]+\s*|\s+|[\s\S]/gu) || [], lines = [], line = "";
        toks.forEach(function (t) {
          if (g.measureText(line + t).width <= w || (line && /^[、。，．）」』］】〕・：；！？)\]]/.test(t))) { line += t; return; }  // 閉じかっこ・句読点は行の頭に来ないように
          if (line.trim()) {
            var op = line.match(/[［「『（【〔(\[]+$/);  // 開きかっこは行の終わりに残さない
            if (op && op[0].length < line.length) { line = line.slice(0, -op[0].length); t = op[0] + t; }
            lines.push(line.replace(/\s+$/, "")); line = ""; t = t.replace(/^\s+/, "");
          }
          while (t && g.measureText(t).width > w) {  // 1語が1行より長いとき（URL など）は、文字の途中で折り返す
            var i = 1;
            while (i < t.length && g.measureText(t.slice(0, i + 1)).width <= w) i++;
            lines.push(t.slice(0, i)); t = t.slice(i);
          }
          line = t;
        });
        if (line.trim()) lines.push(line.replace(/\s+$/, ""));
        return lines.length ? lines : [""];
      }
      function draw(lines, s0, x, url) {
        setF(s0); g.textBaseline = "top"; g.fillStyle = s0[4];
        var lh = LH(s0), fs = s0[1] * S;
        lines.forEach(function (l) {
          var w = g.measureText(l).width;
          g.fillText(l, x, y + (lh - fs) / 2);
          if (url) { g.fillRect(x, y + (lh + fs) / 2 + S * 0.5, w, S * 0.6); links.push({ x: x, y: y, w: w, h: lh, url: url }); }
          y += lh;
        });
      }
      clear();
      B.forEach(function (b) {
        if (b.k === "li") {
          var ind = 20 * S, tl = wrap(b.s, st.t, MW - ind), ml = wrap(b.m, st.m, MW - ind), ul = b.url ? wrap(b.url, st.u, MW - ind) : [];
          room(tl.length * LH(st.t) + ml.length * LH(st.m) + ul.length * LH(st.u) + (st.t[3] + st.u[3]) * S);
          var num = b.n + ".";
          setF(st.t); g.textBaseline = "top"; g.fillStyle = "#333";
          g.fillText(num, M + ind - 5 * S - g.measureText(num).width, y + (LH(st.t) - st.t[1] * S) / 2);
          draw(tl, st.t, M + ind, b.url); y += st.t[3] * S;
          draw(ml, st.m, M + ind); draw(ul, st.u, M + ind, b.url); y += st.u[3] * S;
          return;
        }
        var s0 = st[b.k] || st.p, ls = wrap(b.s, s0, MW), h = LH(s0) * ls.length;
        if (b.k === "h2" || b.k === "note") { room(h + 16 * S + (b.k === "h2" ? 56 * S : 0)); y += 6 * S; g.fillStyle = "#ccc"; g.fillRect(M, y, MW, S * 0.8); y += 9 * S; }
        else if (b.k === "h3") { room(h + 48 * S); y += 5 * S; }
        else room(h);
        draw(ls, s0, M); y += s0[3] * S;
      });
      flush();
      return pdfBlob(pages, PW, PH, 1 / S, B[0].s);
    }
    function pdfBlob(pages, PW, PH, k, title) {
      var parts = [], off = 0, offs = [], enc = new TextEncoder();
      var put = function (x) { var b = typeof x === "string" ? enc.encode(x) : x; parts.push(b); off += b.length; };
      var obj = function (n, body) { offs[n] = off; put(n + " 0 obj\n"); body(); put("\nendobj\n"); };
      var f = function (v) { return String(Math.round(v * 100) / 100); };
      var bytes = function (url) { var s = atob(url.split(",")[1]), u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; };
      var pstr = function (s) { return "(" + String(s).replace(/[^\x20-\x7e]/g, function (c) { return encodeURIComponent(c); }).replace(/[\\()]/g, "\\$&") + ")"; };
      var hex16 = function (s) { var h = "FEFF"; for (var i = 0; i < s.length; i++) h += ("000" + s.charCodeAt(i).toString(16)).slice(-4); return "<" + h.toUpperCase() + ">"; };
      var np = pages.length, an = 4 + np * 3, ann = pages.map(function (pg) { return pg.links.map(function () { return an++; }); });
      put("%PDF-1.4\n%\u00e2\u00e3\u00cf\u00d3\n");
      obj(1, function () { put("<< /Type /Catalog /Pages 2 0 R >>"); });
      obj(2, function () { put("<< /Type /Pages /Count " + np + " /Kids [" + pages.map(function (_, i) { return 4 + i * 3 + " 0 R"; }).join(" ") + "] >>"); });
      obj(3, function () { put("<< /Title " + hex16(title) + " /Producer (Learning Planning Institute research map) >>"); });
      pages.forEach(function (pg, i) {
        var p0 = 4 + i * 3, img = bytes(pg.img), cs = "q " + f(PW) + " 0 0 " + f(PH) + " 0 0 cm /Im0 Do Q";
        obj(p0, function () {
          put("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 " + f(PW) + " " + f(PH) + "] /Resources << /XObject << /Im0 " + (p0 + 2) + " 0 R >> >> /Contents " + (p0 + 1) + " 0 R" +
            (ann[i].length ? " /Annots [" + ann[i].map(function (a) { return a + " 0 R"; }).join(" ") + "]" : "") + " >>");
        });
        obj(p0 + 1, function () { put("<< /Length " + cs.length + " >>\nstream\n" + cs + "\nendstream"); });
        obj(p0 + 2, function () {
          put("<< /Type /XObject /Subtype /Image /Width " + pg.w + " /Height " + pg.h + " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + img.length + " >>\nstream\n");
          put(img); put("\nendstream");
        });
      });
      pages.forEach(function (pg, i) {
        pg.links.forEach(function (l, j) {
          obj(ann[i][j], function () {
            put("<< /Type /Annot /Subtype /Link /Rect [" + [f(l.x * k), f(PH - (l.y + l.h) * k), f((l.x + l.w) * k), f(PH - l.y * k)].join(" ") + "] /Border [0 0 0] /A << /S /URI /URI " + pstr(l.url) + " >> >>");
          });
        });
      });
      var xref = off;
      put("xref\n0 " + an + "\n0000000000 65535 f \n");
      for (var i = 1; i < an; i++) put(("000000000" + offs[i]).slice(-10) + " 00000 n \n");
      put("trailer\n<< /Size " + an + " /Root 1 0 R /Info 3 0 R >>\nstartxref\n" + xref + "\n%%EOF\n");
      return new Blob(parts, { type: "application/pdf" });
    }
    function exportPdf(kind) {
      if (kind === "cmp" && picks.length < 2) { showToast(T.cmp_need); return; }
      var B = reportModel(kind);
      var fname = ((JA ? "つながりマップ_" : "research-map_") + (kind === "cmp" ? picks.map(function (k) { return kwById[k].label; }).join("_").slice(0, 40) : (JA ? "記録" : "links"))).replace(/[\\\/:*?"<>|]/g, "_") + ".pdf";
      var inArtifact = !!(window.claude && typeof window.claude.use === "function");
      if (!inArtifact) {  // サイト：印刷の画面から「PDFに保存」（文字をえらべて、リンクも生きる PDF になる）
        var box = document.querySelector(".rmap-print") || document.body.appendChild(Object.assign(document.createElement("div"), { className: "rmap-print" }));
        box.innerHTML = modelHtml(B);
        document.documentElement.classList.add("rmap-printing");
        var done = function () { document.documentElement.classList.remove("rmap-printing"); window.removeEventListener("afterprint", done); };
        window.addEventListener("afterprint", done);
        showToast(T.pdf_print);
        setTimeout(function () { try { window.print(); } catch (e) { done(); } setTimeout(done, 60000); }, 300);
        return;
      }
      showToast(T.pdf_wait);  // アーティファクト：ページの中で PDF を作り、保存の確認を出す（downloads）
      window.claude.use("downloads").then(function (dl) {
        if (!dl) throw { code: "unavailable" };
        return dl.save({ filename: fname, data: makePdf(B) });
      }).then(function () { showToast(T.pdf_done); }).catch(function (e) {
        var c = e && e.code;
        if (c === "declined") return;
        showToast(/unavailable|not_granted|capability_|host_unavailable/.test(c || "") ? T.pdf_unavail : T.pdf_fail);
      });
    }

    /* ---------- 中心の星の一覧（マップの下）と、星の種類の切りかえ ---------- */
    var starBox = document.querySelector("[data-starbox]");
    function renderStarBox() {
      if (!starBox) return;
      if (!starSets.hub.length && !starSets.bridge.length) { starBox.hidden = true; return; }
      starBox.hidden = false;
      var sw = starBox.querySelector(".rmap-starmode");
      if (!BRIDGE) { if (sw) sw.remove(); sw = null; }
      else if (!sw) {
        sw = document.createElement("div"); sw.className = "rmap-starmode"; sw.setAttribute("role", "group"); sw.setAttribute("aria-label", T.star_mode_lab || "");
        var ol = starBox.querySelector(".rmap-starlist"); ol.parentNode.insertBefore(sw, ol);
      }
      var opts = [["hub", T.star_hub], ["bridge", T.star_bridge], ["both", T.star_both]].filter(function (o) { return o[0] !== "bridge" || starSets.bridge.length; });
      if (sw) sw.innerHTML = '<span class="lab">' + esc(T.star_mode_lab || "") + "</span>" + opts.map(function (o) {
        return '<button type="button" data-starmode="' + o[0] + '" aria-pressed="' + (starMode === o[0]) + '">' + (o[0] === "bridge" ? "✧ " : o[0] === "hub" ? "★ " : "") + esc(o[1]) + "</button>";
      }).join("") + '<p class="about">' + esc(starMode === "bridge" ? T.star_bridge_about : starMode === "both" ? T.star_both_about : T.star_hub_about) + "</p>";
      if (sw) [].forEach.call(sw.querySelectorAll("[data-starmode]"), function (b) { b.addEventListener("click", function () { setStarMode(b.dataset.starmode); }); });
      starBox.querySelector(".rmap-starlist").innerHTML = starList.map(function (p) {
        var br = p.starKind === "bridge";
        return '<li class="' + (br ? "br" : p.starKind === "both" ? "both" : "") + '"><span class="no">' + (br ? "✧" : "★") + '</span><div>' + noTag(p) + (p.go ? '<a href="' + esc(p.go.url) + '" target="_blank" rel="noopener">' + escT(p.title) + "</a>" : "<b>" + escT(p.title) + "</b>") + "<small>" +
          esc([p.org || p.journal, p.year].filter(Boolean).join(" ・ ")) + '</small><small class="kind">' + esc(starBadge(p)) + '</small><small class="why">' + esc(starWhy(p).join(JA ? " ／ " : " · ")) + '</small></div><p><button type="button" data-star-map="' + p.id + '">' +
          esc(T.star_onmap) + '</button><button type="button" data-star-go="' + p.id + '">' + esc(T.star_go) + "</button></p></li>";
      }).join("");
      [].forEach.call(starBox.querySelectorAll("[data-star-map]"), function (b) { b.addEventListener("click", function () { warpTo(false); select(byId[b.dataset.starMap]); scrollToMap(); }); });
      [].forEach.call(starBox.querySelectorAll("[data-star-go]"), function (b) { b.addEventListener("click", function () { starUniverse(byId[b.dataset.starGo]); }); });
    }
    function setStarMode(m) {
      if (m === starMode) return;
      applyStars(m); resize(); renderStarBox(); renderPanel();
      showToast(m === "bridge" ? T.star_bridge : m === "both" ? T.star_both : T.star_hub);
    }
    renderStarBox();

    /* ---------- モード ---------- */
    function setMode(m) {
      mode = m;
      [].forEach.call(root.querySelectorAll("[data-mode]"), function (b) { b.setAttribute("aria-pressed", String(b.dataset.mode === m)); });
      if (ctrl) ctrl.hidden = m !== "auto";
      if (form) form.hidden = m !== "word";
      if (hintEl) hintEl.textContent = m === "auto" ? T.hint : T.hint_word;
      root.dataset.mode = m;
      if (m === "word") { stopAuto(); if (qIn && !matchMedia("(pointer:coarse)").matches) qIn.focus({ preventScroll: true }); loadTerms(); }
      if (selected) renderPanel();
    }
    [].forEach.call(root.querySelectorAll("[data-mode]"), function (b) { b.addEventListener("click", function () { setMode(b.dataset.mode); }); });
    if (groups && topEl) {
      tabsEl = document.createElement("div");
      tabsEl.className = "rmap-tabs"; tabsEl.setAttribute("role", "group"); tabsEl.setAttribute("aria-label", T.tabs);
      tabsEl.innerHTML = '<button type="button" data-g="" aria-pressed="true" style="--k:#fff">' + esc(T.tab_all) + "</button>" +
        Object.keys(groups).map(function (g) {
          return '<button type="button" data-g="' + esc(g) + '" aria-pressed="false" style="--k:' + groups[g].color + '"><i></i>' + esc(groups[g].label) + "<small>" + gKws(g).length + "</small></button>";
        }).join("");
      topEl.appendChild(tabsEl);
      [].forEach.call(tabsEl.querySelectorAll("button"), function (b) {
        b.addEventListener("click", function () { setLens(b.dataset.g && b.dataset.g !== lens ? b.dataset.g : null); });
      });
    }
    function setLens(g) {
      lens = g || null;
      if (tabsEl) [].forEach.call(tabsEl.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", String((b.dataset.g || null) === lens)); });
      root.classList.toggle("lens", !!lens);
      if (!lens) { if (selected && selected.type === "grp") closePanel(); return; }
      stopAuto(); if (camT > 0) warpTo(false);
      var ks = gKws(lens), added = 0;
      ks.forEach(function (k, i) {
        if (kwById[k]) return;
        added++;
        var o = kwPapers[k].slice().sort(function (a, b) { return b.kw[k] - a.kw[k]; })[0];
        setTimeout(function () { reveal(k, o, true); }, reduce ? 0 : i * 60);
      });
      if (added && logEl) {
        var empty = logEl.querySelector(".empty");
        if (empty) empty.remove();
        var li = document.createElement("li");
        li.innerHTML = '<button type="button" class="rk" style="--k:' + groups[lens].color + '">' + esc(groups[lens].label) + "</button><span>" +
          esc(T.loglens.replace("{g}", groups[lens].label).replace("{n}", ks.length)) + "</span>";
        var gid = lens;
        li.querySelector("button").addEventListener("click", function () { setLens(gid); });
        logEl.insertBefore(li, logEl.firstChild);
      }
      select({ type: "grp", id: lens });
    }
    if (form) form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = qIn.value;
      if (!v.trim()) { qIn.focus(); return; }
      if (camT > 0) warpTo(false);
      addWord(v); qIn.value = "";
      if (matchMedia("(pointer:coarse)").matches) qIn.blur();
    });
    [].forEach.call(document.querySelectorAll("[data-word]"), function (b) {
      b.addEventListener("click", function () { setMode("word"); addWord(b.dataset.word); scrollToMap(); });
    });

    /* ---------- 自動・ぜんぶ・はじめから ---------- */
    var autoTimer = null, autoIdx = 0;
    function stopAuto() {
      if (!autoTimer) return;
      clearInterval(autoTimer); autoTimer = null;
      autoBtn.setAttribute("aria-pressed", "false"); autoBtn.textContent = "▶ " + T.auto;
    }
    function autoStep() {
      if (GEN !== MAPGEN) { clearInterval(autoTimer); return; }
      var pool = LIT && FIL.length ? papers.filter(function (p) { return LIT[p.id]; }) : papers;  // 光っている資料から順に見つける
      for (var t = 0; t < pool.length; t++) {
        var p = pool[(autoIdx + t) % pool.length];
        if (candidates(p).length) {
          autoIdx = (autoIdx + t + 1) % pool.length;
          selected = p; discover(p); renderPanel();
          return;
        }
      }
      stopAuto();
    }
    autoBtn.addEventListener("click", function () {
      if (autoTimer) { stopAuto(); return; }
      if (autoCount === allKw.length) reset();
      if (camT > 0) warpTo(false);
      autoBtn.setAttribute("aria-pressed", "true"); autoBtn.textContent = "❚❚ " + T.stop;
      autoStep();
      autoTimer = setInterval(autoStep, 2300);
    });
    root.querySelector('[data-act="all"]').addEventListener("click", function () {
      stopAuto();
      if (camT > 0) warpTo(false);
      var rest = allKw.filter(function (k) { return !kwById[k]; });
      rest.forEach(function (k, i) {
        setTimeout(function () {
          var o = kwPapers[k].slice().sort(function (a, b) { return b.kw[k] - a.kw[k]; })[0];
          reveal(k, o);
          if (selected) renderPanel();
        }, reduce ? 0 : i * (dense ? 70 : 110));
      });
    });
    function reset() {
      stopAuto();
      kwNodes.forEach(function (n) { if (n.user) { papers.forEach(function (p) { delete p.kw[n.id]; }); delete kwPapers[n.id]; delete data.keywords[n.id]; } });
      kwNodes = []; kwById = {}; edges = []; linked = {}; revealed = 0; autoCount = 0;
      gates = []; exts = []; xEdges = []; camT = 0;
      papers.forEach(function (p) { delete p.starNode; });
      if (lens) setLens(null);
      setTimeout(showConds, 0);
      picks = []; renderPicks();
      papers.forEach(function (p) { p.found = []; p.vx += (Math.random() - 0.5) * 6; p.vy += (Math.random() - 0.5) * 6; });
      if (logEl) logEl.innerHTML = '<li class="empty">' + (logEl.dataset.empty || "") + "</li>";
      closePanel(); updateCount(); updateWarp(); renderExtList();
    }
    if (logEl) { var e0 = logEl.querySelector(".empty"); logEl.dataset.empty = e0 ? e0.innerHTML : ""; }
    [].forEach.call(root.querySelectorAll('[data-act="reset"]'), function (b) { b.addEventListener("click", reset); });
    function scrollToMap() {
      var r = root.getBoundingClientRect();
      if (r.top < -40 || r.bottom > innerHeight + 40) root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    }
    [].forEach.call(document.querySelectorAll(".rmap-papers [data-p], .tj-onmap[data-p]"), function (b) {
      b.addEventListener("click", function () { warpTo(false); tapPaper(byId[b.dataset.p]); scrollToMap(); });
    });
    [].forEach.call(document.querySelectorAll(".rmap-kwlist [data-k]"), function (b) {
      b.addEventListener("click", function () {
        var k = b.dataset.k;
        if (!kwPapers[k] || kwPapers[k].length < 2) return;
        stopAuto(); warpTo(false);
        var o = kwPapers[k].slice().sort(function (a, c) { return c.kw[k] - a.kw[k]; })[0];
        select(reveal(k, o));
        scrollToMap();
      });
    });

    /* ---------- 全画面・横向き ---------- */
    /* 全画面・スマホの横向きでも「条件を重ねてさがす」を使えるように（2027/1/2 ご依頼）：マップの中の引き出し（.rmap-fcd）に、同じボタンをそのまま移す。
       条件を変えるとページの中身を作りなおすので、全画面にするのは作りなおしても残る外側（MAPHOST）。マップは .fs で画面いっぱいに広げる */
    var fsEl = (O.yearFilter || O.pubFilter) && MAPHOST && MAPHOST !== document.body ? MAPHOST : root;
    var fcBars = [].filter.call(root.parentNode.children, function (e) { return /\brmap-(fch|years|pubs)\b/.test(e.className); });
    var fcSync = function () {};
    if (fcBars.length) {
      var drawer = document.createElement("div"), fcb = document.createElement("button"), fcx = document.createElement("button");
      var mqS = window.matchMedia("(orientation:landscape) and (max-height:540px)"), mqW = window.matchMedia("(min-width:1000px) and (min-height:541px)");
      var nsel = (YR ? 1 : 0) + (PF ? (PF.kg ? 1 : 0) + (PF.pub || PF.mx ? 1 : 0) + (PF.ks ? PF.ks.length : 0) : 0);
      drawer.className = "rmap-fcd"; drawer.id = "rmap-fcd"; drawer.hidden = true;
      fcb.type = fcx.type = "button"; fcb.className = "rmap-fcb"; fcx.className = "rmap-fcx"; fcb.hidden = true;
      fcb.setAttribute("aria-controls", "rmap-fcd");
      fcx.textContent = T.fc_back.replace("{n}", FIL.length);
      root.appendChild(drawer);
      var modesEl = root.querySelector(".rmap-modes");
      modesEl.parentNode.insertBefore(fcb, modesEl.nextSibling);
      fcSync = function () {
        if (GEN !== MAPGEN) return;
        var inside = root.classList.contains("fs") || mqS.matches;
        if (inside && FDOPEN === null) FDOPEN = mqW.matches;  // 広い画面では、はじめから左に出しておく
        if (!inside) FDOPEN = null;
        var was = drawer.contains(fcBars[0]);
        if (inside && !was) { fcBars.forEach(function (e) { drawer.appendChild(e); }); drawer.appendChild(fcx); }
        if (!inside && was) fcBars.forEach(function (e) { root.parentNode.insertBefore(e, root); });
        var on = inside && !!FDOPEN;
        drawer.hidden = !on; fcb.hidden = !inside;
        root.classList.toggle("fcopen", on);
        fcb.setAttribute("aria-expanded", String(on));
        fcb.innerHTML = esc(on ? T.fc_hide : T.fc_open) + (nsel ? " <small>" + nsel + "</small>" : "");
      };
      fcb.addEventListener("click", function () { FDOPEN = !FDOPEN; fcSync(); });
      fcx.addEventListener("click", function () { FDOPEN = false; fcSync(); fcb.focus(); });
      [mqS, mqW].forEach(function (q) { if (q.addEventListener) q.addEventListener("change", fcSync); });
    }
    var fsOK = !!(root.requestFullscreen || root.webkitRequestFullscreen) && (document.fullscreenEnabled || document.webkitFullscreenEnabled);
    if (fsBtn && fsOK) {
      fsBtn.hidden = false;
      fsBtn.addEventListener("click", function () {
        var on = document.fullscreenElement || document.webkitFullscreenElement;
        try {
          if (on) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
          else { var p = (fsEl.requestFullscreen || fsEl.webkitRequestFullscreen).call(fsEl); if (p && p.catch) p.catch(function () {}); }
        } catch (e) { /* 使えない環境 */ }
      });
      var fsSync = function () {
        var on = (document.fullscreenElement || document.webkitFullscreenElement) === fsEl;
        if (GEN !== MAPGEN) return;
        var wasFs = root.classList.contains("fs");
        root.classList.toggle("fs", on); fsBtn.setAttribute("aria-pressed", String(on));
        fsBtn.setAttribute("aria-label", on ? T.fs_exit : T.fs); fsBtn.title = on ? T.fs_exit : T.fs;
        fcSync();
        if (wasFs && !on) setTimeout(function () { root.scrollIntoView({ block: "center", behavior: "instant" }); }, 120);
      };
      document.addEventListener("fullscreenchange", fsSync); document.addEventListener("webkitfullscreenchange", fsSync);
      fsSync();  // 全画面のまま条件を変えたとき
    }
    fcSync();
    if (window.matchMedia) {  // スマホを横向きにしたら、マップが画面いっぱいに入るように
      var land = matchMedia("(orientation: landscape) and (max-height: 540px)");
      var onLand = function () {
        if (!land.matches) return;
        var r = root.getBoundingClientRect();
        if (r.bottom > 0 && r.top < innerHeight) setTimeout(function () { root.scrollIntoView({ block: "start", behavior: "auto" }); }, 250);
      };
      if (land.addEventListener) land.addEventListener("change", onLand); else if (land.addListener) land.addListener(onLand);
    }

    /* ---------- 操作（押す・ドラッグ） ---------- */
    function pos(ev) { var r = canvas.getBoundingClientRect(); return [ev.clientX - r.left + cam, ev.clientY - r.top]; }
    function hit(x, y) {
      var best = null, bd = 1e9, inB = cam > W / 2;
      var ks = inB ? gates : kwNodes, ps = inB ? exts : papers;
      ks.forEach(function (n) {
        var hw = (n.w || 40) / 2 + 6, hh = (n.h || 24) / 2 + 6;
        if (Math.abs(x - n.x) <= hw && Math.abs(y - n.y) <= hh) { var d = Math.hypot(x - n.x, y - n.y); if (d < bd) { bd = d; best = n; } }
      });
      if (best) return best;
      ps.forEach(function (p) { if (inB && !xShown(p)) return; var d = Math.hypot(x - p.x, y - p.y); if (d < p.r + 10 && d < bd) { bd = d; best = p; } });
      return best;
    }
    canvas.addEventListener("pointerdown", function (ev) {
      var q = pos(ev), n = hit(q[0], q[1]);
      drag = { n: n, x: q[0], y: q[1], moved: false, touch: ev.pointerType === "touch" };
      if (n && !drag.touch) canvas.setPointerCapture(ev.pointerId);
    });
    canvas.addEventListener("pointermove", function (ev) {
      var q = pos(ev);
      if (drag && drag.n && !drag.touch) {
        if (Math.hypot(q[0] - drag.x, q[1] - drag.y) > 5) drag.moved = true;
        if (drag.moved) { drag.n.x = q[0]; drag.n.y = q[1]; drag.n.vx = drag.n.vy = 0; }
      } else if (!drag) {
        hover = hit(q[0], q[1]);
        canvas.style.cursor = hover ? "pointer" : "default";
      }
    });
    canvas.addEventListener("pointerup", function (ev) {
      if (!drag) return;
      var q = pos(ev), d = drag;
      drag = null;
      if (d.moved || Math.hypot(q[0] - d.x, q[1] - d.y) > 10) return;
      if (!d.n) { if (selected) closePanel(); return; }
      if (d.n.type === "p") tapPaper(d.n); else select(d.n);
    });
    canvas.addEventListener("pointercancel", function () { drag = null; });
    canvas.addEventListener("pointerleave", function () { if (!drag) hover = null; });

    /* ---------- 動き（ばねと反発、ゆっくりした揺らぎ） ---------- */
    function bound(n, left, right, bottom) {
      var mx = 46 * S, top = Z.top;
      if (n.x < left + mx) n.fx += (left + mx - n.x) * 0.04;
      if (n.x > right - mx) n.fx -= (n.x - (right - mx)) * 0.04;
      if (n.y < top) n.fy += (top - n.y) * 0.04;
      if (n.y > H - bottom) n.fy -= (n.y - (H - bottom)) * 0.04;
    }
    function move(n, dt, left, right, bottom, hw) {
      if (drag && drag.moved && drag.n === n) return;
      n.vx = (n.vx + n.fx * dt) * 0.86; n.vy = (n.vy + n.fy * dt) * 0.86;
      var sp = Math.hypot(n.vx, n.vy), max = 7 * S;
      if (sp > max) { n.vx *= max / sp; n.vy *= max / sp; }
      n.x += n.vx * dt; n.y += n.vy * dt;
      n.x = Math.max(left + hw + 8, Math.min(right - hw - 8, n.x));
      var slack = n.type === "p" || n.type === "x" ? 0 : 20 * S;
      n.y = Math.max(Z.top - slack, Math.min(H - bottom + slack, n.y));
    }
    function repel(nodes, mult) {
      var i, j, a, b, dx, dy, d2, d, f, rep = 2600 * S * S;
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        for (j = i + 1; j < nodes.length; j++) {
          b = nodes[j];
          dx = a.x - b.x; dy = a.y - b.y; d2 = dx * dx + dy * dy;
          if (d2 < 1) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = 1; }
          var ap = a.type === "p" || a.type === "x", bp = b.type === "p" || b.type === "x";
          var m = mult(ap, bp);
          f = rep * m / Math.max(d2, 400 * S * S);
          d = Math.sqrt(d2);
          var pad = dense ? 14 * S : 34 * S;
          var minD = (ap && bp) ? Z.pmin * (a.type === "x" ? 0.8 : 1) :
            (ap ? a.r + pad : (a.w || 40) / 2 + (dense ? 6 : 8)) + (bp ? b.r + pad : (b.w || 40) / 2 + (dense ? 6 : 8));
          if (d < minD) f += (minD - d) * 0.05;
          a.fx += dx / d * f; a.fy += dy / d * f; b.fx -= dx / d * f; b.fy -= dy / d * f;
          if (!ap && !bp && a.w && b.w) {  // ことばの札どうしは、四角が重ならないように（主に上下に）よける
            var ox = (a.w + b.w) / 2 + 6 * S - Math.abs(dx), oy = (a.h + b.h) / 2 + 4 * S - Math.abs(dy);
            if (ox > 0 && oy > 0) {
              if (oy < ox) { var fy = oy * 0.22 * (dy < 0 ? -1 : 1); a.fy += fy; b.fy -= fy; }
              else { var fx = ox * 0.12 * (dx < 0 ? -1 : 1); a.fx += fx; b.fx -= fx; }
            }
          }
        }
      }
    }
    function step(dt) {
      var t = now * 0.001, right = W - sideW;
      /* もとの宇宙 */
      var nodes = papers.concat(kwNodes);
      nodes.forEach(function (n) { n.fx = 0; n.fy = 0; });
      repel(nodes, function (ap, bp) { return ap && bp ? (dense ? 0.5 : 2.2) : (!ap && !bp ? (dense ? 0.9 : 0.8) : (dense ? 0.6 : 1.1)); });
      var L = Z.L, d, dx, dy, f;
      edges.forEach(function (e) {
        if (now < e.t0) return;
        dx = e.p.x - e.k.x; dy = e.p.y - e.k.y; d = Math.sqrt(dx * dx + dy * dy) || 1;
        f = (d - L) * (dense ? 0.006 : 0.012);
        e.k.fx += dx / d * f; e.k.fy += dy / d * f;
        e.p.fx -= dx / d * f * (dense ? 0.04 : 0.25); e.p.fy -= dy / d * f * (dense ? 0.04 : 0.25);
      });
      papers.forEach(function (p) {
        var h = home(p), k = dense ? 0.02 : 0.0045;
        p.fx += (h[0] - p.x) * k; p.fy += (h[1] - p.y) * k;
      });
      nodes.forEach(function (n) {
        var cp = dense && n.type === "k" ? 0.004 : 0.0007;
        if (lens && n.type === "k" && data.keywords[n.id] && data.keywords[n.id].group === lens) cp = 0.0025;
        n.fx += (cx - n.x) * cp; n.fy += (cy - n.y) * cp;
        if (!reduce) { n.fx += Math.cos(t * 0.55 + n.phase) * 0.05 * S; n.fy += Math.sin(t * 0.47 + n.phase * 1.7) * 0.05 * S; }
        bound(n, 0, right, n.type === "p" ? Z.botP : Z.botK);
        move(n, dt, 0, right, n.type === "p" ? Z.botP : Z.botK, n.type === "k" ? (n.w || 40) / 2 : Math.max(n.r, Z.wrap / 2 - 6));
      });
      /* 別の宇宙 */
      if (gates.length) {
        var b2 = gates.concat(exts);
        b2.forEach(function (n) { n.fx = 0; n.fy = 0; });
        repel(b2, function (ap, bp) { return ap && bp ? 0.7 : 0.9; });
        gates.forEach(function (g) { g.fx += (g.hx - g.x) * 0.03; g.fy += (g.hy - g.y) * 0.03; });
        exts.forEach(function (x) { var h = xHome(x); x.fx += (h[0] - x.x) * 0.02; x.fy += (h[1] - x.y) * 0.02; });
        b2.forEach(function (n) {
          if (!reduce) { n.fx += Math.cos(t * 0.5 + n.phase) * 0.05 * S; n.fy += Math.sin(t * 0.43 + n.phase * 1.7) * 0.05 * S; }
          bound(n, W, W + right, Z.botK);
          move(n, dt, W, W + right, Z.botK, n.type === "g" ? (n.w || 40) / 2 : Math.max(n.r, Z.wrap / 2 - 6));
        });
      }
      /* 宇宙のあいだを移る（カメラ） */
      var prev = cam;
      cam += (camT - cam) * (reduce ? 1 : Math.min(1, 0.085 * dt));
      if (Math.abs(camT - cam) < 0.5) cam = camT;
      camV = cam - prev;
    }

    function ease(x) { return x < 0 ? 0 : x > 1 ? 1 : 1 - Math.pow(1 - x, 3); }
    function isHot(e) {
      var s = selected || hover;
      if (!s) return false;
      return s.type === "p" || s.type === "x" ? e.p === s : e.k === s;
    }
    function drawSky(x0, c0, c1, list, tint) {
      if (x0 - cam > W || x0 + W - cam < 0) return;
      var gcx = x0 + (W - sideW) / 2;
      var g = ctx.createRadialGradient(gcx, cy * 0.9, 0, gcx, cy, Math.max(W, H) * 0.75);
      g.addColorStop(0, c0); g.addColorStop(1, c1);
      ctx.fillStyle = g; ctx.fillRect(x0, 0, W, H);
      var streak = Math.abs(camV) > 1.5 && !reduce;
      list.forEach(function (s) {
        if (!reduce) { s.y -= s.s; if (s.y < -2) { s.y = H + 2; s.x = x0 + Math.random() * W; } }
        if (streak) {
          ctx.strokeStyle = tint + s.a + ")"; ctx.lineWidth = s.r;
          ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.lineTo(s.x + camV * 6 * (0.4 + s.r), s.y); ctx.stroke();
        } else {
          ctx.fillStyle = tint + s.a + ")";
          ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
        }
      });
    }
    function drawPill(n, label, color, hot, dim, b, user) {
      var kf = Z.kf * (n.bg || 1);
      setFont(kf, 700);
      var pw = ctx.measureText(label).width + 20 * S, ph = kf + 12 * S, dw = 12 * S;
      n.w = dw + (pw - dw) * n.sz; n.h = dw + (ph - dw) * n.sz;
      ctx.save(); ctx.translate(n.x, n.y);
      if (n.sz < 0.98) {  // 点
        ctx.globalAlpha = b * (1 - n.sz) * (dim ? 0.5 : 1);
        ctx.shadowColor = color; ctx.shadowBlur = 8;
        ctx.fillStyle = color; ctx.beginPath(); ctx.arc(0, 0, 4.5 * S, 0, 6.283); ctx.fill();
        ctx.shadowBlur = 0;
      }
      if (n.sz > 0.02) {  // 名前の札
        var sc = (0.4 + 0.6 * b) * (0.55 + 0.45 * n.sz);
        ctx.scale(sc, sc); ctx.globalAlpha = b * n.sz * (dim ? 0.5 : 1);
        if (hot || user) { ctx.shadowColor = color; ctx.shadowBlur = hot ? 16 : 10; }
        ctx.fillStyle = rgba(color, hot ? 0.42 : (user ? 0.3 : 0.2));
        roundRect(-pw / 2, -ph / 2, pw, ph, ph / 2); ctx.fill();
        ctx.shadowBlur = 0;
        ctx.strokeStyle = rgba(color, 0.95); ctx.lineWidth = (user ? 2 : 1.4) * S;
        if (user) ctx.setLineDash([5 * S, 3 * S]);
        ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = "#fff"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(label, 0, 1);
      }
      ctx.restore();
    }
    function onColor(hex) {  // 塗りの点の上の数字：明るい色には黒、暗い色には白
      var n = parseInt(hex.slice(1), 16);
      return (n >> 16 & 255) * 0.299 + (n >> 8 & 255) * 0.587 + (n & 255) * 0.114 > 125 ? "#0a0c12" : "#fff";
    }
    function drawConstellation(faint) {  // 中学校の教材：同じ発行元の資料を結ぶ「星座」の線
      papers.forEach(function (p) {
        if (!p.cPrev) return;
        ctx.strokeStyle = rgba(p.color, faint ? 0.16 : 0.5); ctx.lineWidth = 1.3 * S;
        ctx.beginPath(); ctx.moveTo(p.cPrev.x, p.cPrev.y); ctx.lineTo(p.x, p.y); ctx.stroke();
      });
    }
    var kstP = null;
    function drawDot(p, dim, label, yearTxt) {
      var st = p.star || (p === kstP ? 7 : 0);
      if (st) {  // 中心文献（★）：金色の光と、回る十字の光
        var gl = ctx.createRadialGradient(p.x, p.y, p.r, p.x, p.y, p.r * 3.6);
        gl.addColorStop(0, rgba(starC(p), dim ? 0.12 : 0.42)); gl.addColorStop(1, rgba(starC(p), 0));
        ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 3.6, 0, 6.283); ctx.fill();
        var ra = reduce ? 0 : now * 0.0006 + st, L1 = p.r * 2.3, L2 = p.r * 0.32;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(ra); ctx.fillStyle = rgba(starC(p), dim ? 0.3 : 0.85);
        ctx.beginPath();
        for (var si = 0; si < 8; si++) { var rr = si % 2 ? L2 : L1, aa = si * Math.PI / 4; ctx[si ? "lineTo" : "moveTo"](Math.cos(aa) * rr, Math.sin(aa) * rr); }
        ctx.closePath(); ctx.fill(); ctx.restore();
      }
      var halo = ctx.createRadialGradient(p.x, p.y, p.r * 0.6, p.x, p.y, p.r * 2.6);
      halo.addColorStop(0, rgba(p.color, dim ? 0.10 : 0.34)); halo.addColorStop(1, rgba(p.color, 0));
      ctx.fillStyle = halo; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 2.6, 0, 6.283); ctx.fill();
      var pa = (now - (p.pulse || -1e9)) / 900;
      if (pa >= 0 && pa < 1) {
        ctx.strokeStyle = rgba(p.color, 0.8 * (1 - pa)); ctx.lineWidth = 2 * S;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 4 * S + pa * 22 * S, 0, 6.283); ctx.stroke();
      }
      if (selected === p) {
        ctx.strokeStyle = rgba("#ffffff", 0.55 + 0.25 * Math.sin(now * 0.005)); ctx.lineWidth = 1.5 * S;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 7 * S, 0, 6.283); ctx.stroke();
      }
      var solid = TH.solid && p.type !== "x";  // 中学校の教材：塗りの点
      if (solid) { ctx.fillStyle = "#000"; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill(); }
      ctx.fillStyle = solid ? rgba(p.color, dim ? 0.35 : 1) : p.type === "x" ? (TH.sky2 ? TH.sky2[1] : "#121428") : "#1c1612"; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
      ctx.strokeStyle = rgba(p.color, dim ? 0.45 : 1); ctx.lineWidth = (p.type === "x" ? 2.4 : 3.2) * S;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r - 1.6 * S, 0, 6.283); ctx.stroke();
      if (st) { ctx.strokeStyle = rgba(starC(p), dim ? 0.4 : 1); ctx.lineWidth = 2 * S; ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 3 * S, 0, 6.283); ctx.stroke(); }
      if (yearTxt) {
        setFont(Z.yr * (p.type === "x" ? 0.85 : 1) * (yearTxt.length >= 3 && yearTxt.length < 4 ? 0.8 : 1), 700);
        ctx.fillStyle = dim ? "rgba(255,255,255,.45)" : solid ? onColor(p.color) : "#fff"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(yearTxt, p.x, p.y + 0.5);
      }
      var lab = Z.lab;
      setFont(lab, 700);
      if (st && label) label = (p.starKind === "bridge" ? "✧" : "★") + label;
      var lines = label ? wrap(label, Z.wrap * (p.type === "x" ? 1.1 : st ? 1.25 : 1), dense || p.type === "x" ? 1 : 2) : [];
      p.lb = p.y + p.r + 6 * S + lines.length * lab * 1.25;
      ctx.textAlign = "center"; ctx.textBaseline = "top";
      lines.forEach(function (l, li) {
        var y = p.y + p.r + 6 * S + li * lab * 1.25;
        ctx.lineWidth = 4; ctx.strokeStyle = "rgba(17,13,11,.85)"; ctx.strokeText(l, p.x, y);
        ctx.fillStyle = st ? (dim ? rgba(starC(p), 0.5) : starC(p)) : (dim ? "rgba(255,255,255,.4)" : "rgba(255,255,255,.95)"); ctx.fillText(l, p.x, y);
      });
    }
    function drawEdge(e, focus, many) {
      var pr = ease((now - e.t0) / 650);
      if (pr <= 0) return;
      var x2 = e.k.x + (e.p.x - e.k.x) * pr, y2 = e.k.y + (e.p.y - e.k.y) * pr;
      var hot = isHot(e), user = e.k.user || e.k.type === "g";
      var col = e.col || (e.k.type === "g" ? e.k.color : (user ? USERC : e.k.color));
      var base = many ? (focus ? 0.06 : (edges.length > 160 ? 0.13 : 0.28)) : (focus ? 0.18 : 0.42);
      var outL = lens && e.k.type === "k" && !e.k.user && data.keywords[e.k.id] && data.keywords[e.k.id].group !== lens;
      if (lens && !focus) base = outL ? 0.035 : base * 1.7;
      if (LIT && e.p.type === "p" && !LIT[e.p.id]) { base *= 0.45; if (!focus) outL = true; }
      else if (e.k.cond && !focus) base = 0.75;  // 選んだことばと、あてはまる資料をつなぐ線
      ctx.strokeStyle = rgba(col, hot ? 0.95 : (user ? base + 0.15 : base));
      var w = user && e.p.kw && e.p.kw[e.k.id] ? Math.min(3, 0.8 + Math.log2(1 + e.p.kw[e.k.id]) * 0.45) : 1;
      ctx.lineWidth = (hot ? (many ? 2 : 2.4) : (many ? 1 : 1.4) * w) * S;
      if (hot) { ctx.shadowColor = col; ctx.shadowBlur = 10; }
      if (e.dash) ctx.setLineDash([7 * S, 5 * S]);  // 分野をまたぐ研究への線は点線（色だけに頼らない）
      ctx.beginPath(); ctx.moveTo(e.k.x, e.k.y); ctx.lineTo(x2, y2); ctx.stroke();
      if (e.dash) ctx.setLineDash([]);
      ctx.shadowBlur = 0;
      if (!reduce && pr >= 1 && !outL && (hot || !many || edges.length < 120 || (lens && !focus))) {
        var u = (now * 0.00022 + e.seed) % 1;
        ctx.fillStyle = rgba(col, hot ? 1 : 0.75);
        ctx.beginPath(); ctx.arc(e.k.x + (e.p.x - e.k.x) * u, e.k.y + (e.p.y - e.k.y) * u, (hot ? 2.6 : 1.8) * S, 0, 6.283); ctx.fill();
      }
    }
    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.translate(-cam, 0);
      drawSky(0, TH.sky ? TH.sky[0] : "#2a201a", TH.sky ? TH.sky[1] : "#110d0b", stars, TH.tint || "rgba(255,236,214,");
      if (gates.length || cam > 0) drawSky(W, TH.sky2 ? TH.sky2[0] : "#1d1b45", TH.sky2 ? TH.sky2[1] : "#090a19", stars2, TH.tint || "rgba(214,226,255,");
      if (gates.length || cam > 0) {  // 宇宙のさかいめ（光の幕）
        var gw = 60 * S, gg = ctx.createLinearGradient(W - gw, 0, W + gw, 0);
        var pulse = 0.22 + 0.1 * Math.sin(now * 0.003);
        var wc = TH.warp;
        gg.addColorStop(0, wc ? rgba(wc, 0) : "rgba(160,140,255,0)"); gg.addColorStop(0.5, wc ? rgba(wc, pulse) : "rgba(190,170,255," + pulse + ")"); gg.addColorStop(1, wc ? rgba(wc, 0) : "rgba(160,140,255,0)");
        ctx.fillStyle = gg; ctx.fillRect(W - gw, 0, gw * 2, H);
      }
      var focus = selected || hover, inB = cam > W / 2, f0grp = focus && (focus.type === "grp" || focus.type === "cmp");
      var cmpOn = selected && selected.type === "cmp", cmpAnd = cmpOn ? cmpSets().and : null;
      /* もとの宇宙 */
      if (cam < W) {
        if (O.layout === "constellation") drawConstellation(!!focus || !!LIT);
        edges.forEach(function (e) { drawEdge(e, inB || f0grp ? null : focus, dense); });
        var kf = !inB && focus && focus.type === "k" ? kwStarFor(focus.id) : null;
        kstP = kf ? kf.p : null;
        papers.forEach(function (p) {
          var f = inB || f0grp ? null : focus;
          var dim = f && f !== p && !(f.type === "k" ? (kwPapers[f.id] || []).indexOf(p) >= 0 : sharesFound(f, p));
          if (lens && !f) dim = !p.found.some(function (k) { return data.keywords[k] && data.keywords[k].group === lens; });
          if (cmpOn) dim = cmpAnd.indexOf(p) < 0;
          var off = LIT && !LIT[p.id] && !(selected === p || hover === p), lit = LIT && LIT[p.id];
          if (off) dim = true;
          var showLab = off ? false : lit ? (FIL.length <= (phone ? 8 : 26) || p.star || selected === p || hover === p || (f && !dim)) : p.star || p === kstP || !(dense && (phone || papers.length > 40)) || selected === p || hover === p || (f && !dim);
          ctx.globalAlpha = off ? 0.42 : 1;
          if (lit && !dim) {  // あてはまる資料：白い輪と、ゆっくり明るくなる光
            var lw = reduce ? 0.5 : 0.5 + 0.5 * Math.sin(now * 0.003 + p.phase), lg = ctx.createRadialGradient(p.x, p.y, p.r, p.x, p.y, p.r * 3.2);
            lg.addColorStop(0, "rgba(255,255,255," + (0.3 + 0.2 * lw) + ")"); lg.addColorStop(1, "rgba(255,255,255,0)");
            ctx.fillStyle = lg; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 3.2, 0, 6.283); ctx.fill();
            ctx.strokeStyle = "rgba(255,255,255,.95)"; ctx.lineWidth = 2.2 * S;
            ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 4.5 * S, 0, 6.283); ctx.stroke();
          }
          drawDot(p, dim, showLab ? p.short : "", NUM ? String(p.no) : dense ? (p.year ? String(p.year).slice(2) : "–") : String(p.year));
          ctx.globalAlpha = 1;
        });
        kwNodes.forEach(function (n) {
          var b = ease((now - n.born) / 500), f = inB || (f0grp) ? null : focus;
          var inL = lens ? data.keywords[n.id].group === lens : null;
          var hot = f === n || (f && f.type === "p" && f.found.indexOf(n.id) >= 0);
          var full = inL === true || (inL === null && (hot || hover === n || n.user || n.order > revealed - KEEP || kwNodes.length <= KEEP + 2)) || (inL === false && (hover === n || n.user));
          n.sz += ((full ? 1 : 0) - n.sz) * 0.12;
          var dfr = (kwPapers[n.id] || []).length / dfMax;
          var big = inL ? (phone ? 1.02 + 0.3 * dfr : 1.12 + 0.5 * dfr) : 1;
          n.bg = (n.bg || 1) + (big - (n.bg || 1)) * 0.12;
          if (inL === false && !n.user) { hot = false; }
          if (cmpOn) { hot = picks.indexOf(n.id) >= 0; if (hot) full = true; }
          if (n.cond) { full = true; if (!f && !cmpOn) hot = true; }  // 条件で選んだことばは、いつも札で出す
          drawPill(n, (n.user ? "✦ " : n.cond ? "✓ " : "") + n.label, n.user ? USERC : n.color, hot || inL === true, (f && !hot) || inL === false, b, n.user);
          if (n.user && n.ext && n.ext.state === "loading" && !reduce) {  // 別の宇宙を探しているあいだ、まわりを回る光
            var a = now * 0.004;
            ctx.fillStyle = rgba(TH.warp || "#C9B8FF", 0.9);
            ctx.beginPath(); ctx.arc(n.x + Math.cos(a) * (n.w / 2 + 8 * S), n.y + Math.sin(a) * (n.h / 2 + 8 * S), 2.6 * S, 0, 6.283); ctx.fill();
          }
        });
      }
      /* 別の宇宙 */
      if (gates.length && cam > 0) {
        xEdges.forEach(function (e) { if (xShown(e.p)) drawEdge(e, inB ? focus : null, false); });
        exts.forEach(function (x) {
          if (!xShown(x)) return;
          var f = inB ? focus : null;
          var dim = f && f !== x && !(f.type === "g" ? x.gate === f : (f.type === "x" && f.gate === x.gate));
          drawDot(x, dim, x.short, x.it.year ? x.it.year.slice(2) : "");
        });
        gates.forEach(function (g) {
          var b = ease((now - g.born) / 600);
          g.sz = 1;
          var r0 = 26 * S, rot = now * 0.0012;  // 入口：回る光の輪
          ctx.save(); ctx.translate(g.x, g.y); ctx.globalAlpha = b;
          for (var i = 0; i < 3; i++) {
            ctx.strokeStyle = rgba(i === 1 ? (TH.warp || "#C9B8FF") : g.color, 0.5 - i * 0.12); ctx.lineWidth = 2 * S;
            ctx.setLineDash([10 * S, 7 * S]); ctx.lineDashOffset = -rot * 40 * (i % 2 ? -1 : 1);
            ctx.beginPath(); ctx.ellipse(0, 0, (r0 + i * 12 * S) * 1.9, r0 + i * 12 * S, 0, 0, 6.283); ctx.stroke();
          }
          ctx.setLineDash([]); ctx.restore();
          drawPill(g, (g.star ? "★ " : "✦ ") + g.label, g.color, focus === g || (focus && focus.gate === g), false, b, true);
        });
      }
    }
    function sharesFound(a, b) {
      if (a.type !== "p") return false;
      return a.found.some(function (k) { return b.found.indexOf(k) >= 0; });
    }
    function roundRect(x, y, w, h, r) {
      ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
    }

    /* ---------- 選んだ条件をマップの上に出す（2027/1/2 ご依頼） ---------- */
    function showConds() {
      if (GEN !== MAPGEN || !HITS) return;
      var LB = {}, tags = [];
      O.facets.forEach(function (g) { g.items.forEach(function (x) { LB[x[0]] = { label: x[1], color: g.color, group: g.id }; }); });
      ((PF && PF.ks) || []).forEach(function (c) {  // キーワードの札（前提のことばなど、つながりに使わないことばも、選んだときだけ出す）
        tags.push({ c: LB[c].color, l: LB[c].label });
        if (!data.keywords[c]) data.keywords[c] = Object.assign({ prem: true }, LB[c]);
        if (!kwPapers[c] || kwPapers[c].length < 2) data.keywords[c].prem = true;
        kwPapers[c] = papers.filter(function (p) { return p.fq && p.fq[c]; });
        kwPapers[c].forEach(function (p) { if (!p.kw[c]) p.kw[c] = p.fq[c] >= 2 ? 3 : 1; });
        if (kwPapers[c].length) reveal(c, null, true).cond = true;
      });
      if (PF && PF.mx) tags.push({ c: data.fields.board ? data.fields.board.color : "#fff", l: T.fc_mx });
      if (PF && PF.pub) PF.pub.forEach(function (f) { tags.push({ c: data.fields[f].color, l: data.fields[f].label, dot: 1 }); });
      if (PF && PF.kg) tags.push({ l: O.kindGroups[PF.kg].label });
      if (YR) tags.push({ l: (T.fc_from.replace("{a}", YR.from || "") + (YR.to ? T.fc_to.replace("{b}", YR.to) : "")) });
      var old = root.querySelector(".rmap-cond");
      if (old) old.remove();
      var el = document.createElement("p");
      el.className = "rmap-cond";
      el.innerHTML = tags.map(function (t) { return '<span class="t' + (t.dot ? " d" : "") + '"' + (t.c ? ' style="--k:' + t.c + '"' : "") + ">" + (t.c ? "<i></i>" : "") + esc(t.l) + "</span>"; }).join(" ") +
        ' <b>' + esc(T.fc_res.replace("{n}", FIL.length)) + "</b>";
      var cnt = root.querySelector(".rmap-count");
      cnt.parentNode.insertBefore(el, cnt);
      [].forEach.call(root.querySelectorAll(".rmap-legend li"), function (li, i) {  // 選んだ発行元だけ、下の色の見出しも明るく
        var f = fieldIds[i];
        li.classList.toggle("off", !!(PF && PF.pub && PF.pub.indexOf(f) < 0) || !!(PF && PF.mx && f !== "board"));
      });
      resize();
    }

    /* ---------- くり返し ---------- */
    var visible = true, last = performance.now(), raf = 0;
    function frame(ts) {
      if (GEN !== MAPGEN) return;
      raf = 0;
      var dt = Math.min(2, (ts - last) / 16.7); last = ts; now = ts;
      step(dt); draw(); placeGo();
      if (visible && !document.hidden) raf = requestAnimationFrame(frame);
    }
    function kick() { if (GEN !== MAPGEN) return; if (!raf && visible && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; kick(); }).observe(root);
    }
    document.addEventListener("visibilitychange", kick);
    if ("ResizeObserver" in window) new ResizeObserver(function () { resize(); layoutGates(); }).observe(stage);
    else window.addEventListener("resize", function () { resize(); layoutGates(); });
    resize(); placeAll();
    for (var w = 0; w < 120; w++) step(1);  // はじめに形を整えておく
    setMode("auto");
    showConds();
    kick();

    /* ---------- 一覧からの行き先（?kw= / ?p= / ?q=） ---------- */
    var qs = new URLSearchParams(location.search);
    var qk = qs.get("kw"), qp = qs.get("p"), qq = qs.get("q");
    if (qq) {
      setTimeout(function () { setMode("word"); addWord(qq); }, 700);
    } else if (qk && kwPapers[qk] && kwPapers[qk].length >= 2) {
      setTimeout(function () {
        var o = kwPapers[qk].slice().sort(function (a, b) { return b.kw[qk] - a.kw[qk]; })[0];
        select(reveal(qk, o));
      }, 700);
    } else if (qp && byId[qp]) {
      setTimeout(function () { tapPaper(byId[qp]); }, 700);
    }
  }
})();
