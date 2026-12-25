/* 研究業績（2026年12月25日）
   1) 研究業績ページ：論文の並べ方（年代順・分野別・種類別）の切り替え
   2) 論文のつながりマップ：論文を押すたびに、論文と論文をつなぐキーワードが見つかる（データは .github/scripts/research.py） */
(function () {
  "use strict";
  var list = document.querySelector(".rs-list");
  if (list) initList(list);
  var map = document.getElementById("rmap");
  if (map) initMap(map);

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

  /* ---------------------------------------------------------------- つながりマップ */
  function initMap(root) {
    var data = JSON.parse(document.getElementById("rmap-data").textContent);
    var T = data.ui;
    var stage = root.querySelector(".rmap-stage");
    var canvas = root.querySelector("canvas");
    var ctx = canvas.getContext("2d");
    var panel = root.querySelector(".rmap-panel");
    var toast = root.querySelector(".rmap-toast");
    var logEl = document.querySelector(".rmap-log");
    var autoBtn = root.querySelector('[data-act="auto"]');
    var go = root.querySelector(".rmap-go");  // 選んだ論文のすぐ下に出る「PDFをダウンロード」「J-STAGEで読む」など
    var goW = 0, goH = 0, goFor = null;
    var phoneUI = window.matchMedia ? matchMedia("(max-width:760px)") : { matches: false };
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    var font = getComputedStyle(document.body).fontFamily;
    var W = 0, H = 0, dpr = 1, S = 1, cx = 0, cy = 0;
    var Z = {};  // 文字・点の大きさ（スマホは読める大きさを保つ）
    var now = performance.now();

    /* 論文（点） */
    var fieldIds = Object.keys(data.fields);
    var papers = data.papers.map(function (p, i) {
      return Object.assign({}, p, { type: "p", i: i, x: 0, y: 0, vx: 0, vy: 0, r: 18, phase: i * 2.399, found: [], pulse: -1e9 });
    });
    var byId = {};
    papers.forEach(function (p) { byId[p.id] = p; });
    /* 分野ごとにまとまるように、はじめの位置（楕円の上）を決める */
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

    /* キーワード → それが出てくる論文 */
    var kwPapers = {};
    papers.forEach(function (p) {
      Object.keys(p.kw).forEach(function (k) { (kwPapers[k] = kwPapers[k] || []).push(p); });
    });
    var allKw = Object.keys(data.keywords).filter(function (k) { return (kwPapers[k] || []).length >= 2; });
    function pairKey(a, b) { return a.i < b.i ? a.id + "|" + b.id : b.id + "|" + a.id; }
    var allPairs = {};
    allKw.forEach(function (k) {
      var ps = kwPapers[k];
      for (var i = 0; i < ps.length; i++) for (var j = i + 1; j < ps.length; j++) allPairs[pairKey(ps[i], ps[j])] = 1;
    });
    var totalPairs = Object.keys(allPairs).length;
    var pt = root.querySelector('[data-n="pairtot"]');
    if (pt) pt.textContent = " / " + totalPairs + " " + T.pairs;

    var kwNodes = [], kwById = {}, edges = [], linked = {}, revealed = 0;
    var KEEP = 10;  // キーワードが多いときは、新しい10個と、選んでいる論文・キーワードに関わるものだけ名前を出し、ほかは小さな点にする
    var selected = null, hover = null, drag = null;
    var stars = [];

    /* ---------- 大きさ ---------- */
    function resize() {
      var r = stage.getBoundingClientRect();
      W = Math.max(280, r.width); H = Math.max(320, r.height);
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      S = Math.max(0.68, Math.min(1.15, Math.min(W, H * 1.3) / 760));
      var panelOpen = !panel.hidden && W > 760;
      cx = panelOpen ? (W - Math.min(340, W * 0.36)) / 2 + 8 : W / 2;
      cy = H / 2 + 12 * S;
      var phone = W < 520;
      Z = phone ? { lab: 10.5, kf: 11, yr: 9.5, r: 14, wrap: 92, pmin: 100, L: 92, top: 104, botP: 104, botK: 72 }
                : { lab: 12 * S, kf: 12.5 * S, yr: 10 * S, r: 19 * S, wrap: 140 * S, pmin: 150 * S, L: 120 * S, top: 92 * S,
                    botP: (W < 760 ? 104 : 104 * S), botK: (W < 760 ? 76 : 70 * S) };
      papers.forEach(function (p) { p.r = Z.r; });
      goW = 0;
      if (!stars.length || stars.w !== W) {
        stars = []; stars.w = W;
        var n = Math.round(W * H / 9000);
        for (var i = 0; i < n; i++) stars.push({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.3 + 0.3, a: Math.random() * 0.35 + 0.08, s: Math.random() * 0.06 + 0.01 });
      }
    }
    function home(p) {
      var rx = (W > 760 && !panel.hidden ? (W - Math.min(340, W * 0.36)) : W) * 0.36;
      var ry = H * 0.33;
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

    /* ---------- つながりを見つける ---------- */
    function candidates(p) {
      return Object.keys(p.kw).filter(function (k) { return kwPapers[k] && kwPapers[k].length >= 2 && !kwById[k]; });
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
      var node = { type: "k", id: k, label: info.label, color: info.color, born: now, order: ++revealed, sz: 1,
        x: origin.x + Math.cos(a) * 30 * S, y: origin.y + Math.sin(a) * 30 * S, vx: 0, vy: 0, phase: Math.random() * 6.3 };
      kwNodes.push(node); kwById[k] = node;
      var ps = kwPapers[k].slice().sort(function (x, y) { return (x === origin ? -1 : 0) - (y === origin ? -1 : 0); });
      var fresh = [];
      ps.forEach(function (q, idx) {
        edges.push({ k: node, p: q, t0: now + (q === origin ? 0 : 260 + idx * 130), seed: Math.random() });
        q.found.push(k);
        setTimeout(function () { q.pulse = performance.now(); }, reduce ? 0 : (q === origin ? 0 : 260 + idx * 130 + 450));
      });
      for (var i = 0; i < ps.length; i++) for (var j = i + 1; j < ps.length; j++) {
        var key = pairKey(ps[i], ps[j]);
        if (!linked[key]) { linked[key] = 1; fresh.push([ps[i], ps[j]]); }
      }
      if (!quiet) addLog(node, ps);
      updateCount();
      if (kwNodes.length === allKw.length) setTimeout(function () { showToast(T.complete); stopAuto(); }, quiet ? 0 : 900);
      return node;
    }
    function discover(p) {
      var k = nextFor(p);
      if (!k) { showToast(T.done); return null; }
      return reveal(k, p);
    }

    /* ---------- 表示（パネル・記録・数） ---------- */
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function updateCount() {
      root.querySelector('[data-n="kw"]').textContent = kwNodes.length;
      root.querySelector('[data-n="pair"]').textContent = Object.keys(linked).length;
    }
    function joinNames(ps) {
      var names = ps.map(function (q) { return "「" + q.short + "」"; });
      if (data.lang === "en") names = ps.map(function (q) { return q.short; });
      if (names.length <= 2) return names.join(T.conj);
      return names.slice(0, -1).join(T.sep) + T.conj + names[names.length - 1];
    }
    function addLog(node, ps) {
      if (!logEl) return;
      var empty = logEl.querySelector(".empty");
      if (empty) empty.remove();
      var li = document.createElement("li");
      li.innerHTML = '<button type="button" class="rk" style="--k:' + node.color + '">' + esc(node.label) + "</button>" +
        "<span>" + esc(T.logfmt.replace("{k}", node.label).replace("{p}", joinNames(ps))) + "</span>";
      li.querySelector("button").addEventListener("click", function () { select(node); });
      logEl.insertBefore(li, logEl.firstChild);
    }
    var toastTimer;
    function showToast(msg) {
      toast.textContent = msg; toast.classList.add("on");
      clearTimeout(toastTimer); toastTimer = setTimeout(function () { toast.classList.remove("on"); }, 2600);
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
    /* 論文を選んでいるあいだ、点のすぐ下に、その論文を読むためのボタンを出す */
    function updateGo() {
      var p = selected && selected.type === "p" ? selected : null;
      if (!go) return;
      if (!p) { go.hidden = true; goFor = null; return; }
      if (goFor !== p) {
        goFor = p;
        go.href = p.go.url;
        if (p.go.kind === "pdf") go.type = "application/pdf"; else go.removeAttribute("type");
        go.className = "rmap-go k-" + p.go.kind;
        go.innerHTML = goInner(p.go, p.go.chip);
        go.title = p.go.label;
        go.setAttribute("aria-label", p.go.label + "（" + p.short + "）");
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
      var x = p.x - goW / 2, y = (p.lb || p.y + p.r + 30) + 7;
      var floor = H - (phoneUI.matches ? 60 : 12);
      if (y + goH > floor) y = p.y - p.r - 9 * S - goH;  // 下に入らないときは点の上に
      var right = (!panel.hidden && W > 760) ? W - Math.min(340, W * 0.36) - 24 : W;
      x = Math.max(8, Math.min(right - goW - 8, x));
      go.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)";
    }
    function closePanel() { panel.hidden = true; root.classList.remove("open"); selected = null; updateGo(); resize(); }
    function renderPanel() {
      updateGo();
      if (!selected) { panel.hidden = true; root.classList.remove("open"); return; }
      var n = selected, h = "";
      if (n.type === "p") {
        var f = data.fields[n.field];
        var mine = n.found.map(function (k) { return kwById[k]; });
        var total = Object.keys(n.kw).filter(function (k) { return kwPapers[k] && kwPapers[k].length >= 2; }).length;
        var others = {};
        n.found.forEach(function (k) {
          kwPapers[k].forEach(function (q) { if (q !== n) (others[q.id] = others[q.id] || []).push(k); });
        });
        var ol = Object.keys(others).sort(function (a, b) { return others[b].length - others[a].length; });
        h += '<div class="rp-head"><i style="--k:' + n.color + '"></i><p>' + esc(f.label) + " · " + n.year + '</p><button type="button" class="rp-x" aria-label="' + esc(T.close) + '">×</button></div>';
        h += "<h3>" + esc(n.title) + "</h3><p class=\"rp-j\">" + esc(n.journal) + "</p>";
        h += '<p class="rp-go-row"><a class="rp-go k-' + n.go.kind + '"' + goAttrs(n.go) + ">" + goInner(n.go, n.go.label) + '</a></p><p class="rp-go-note">' + esc(n.go.note) + "</p>";
        h += '<p class="rp-sec">' + esc(T.found) + " <small>" + mine.length + " / " + total + "</small></p>";
        h += mine.length ? '<p class="rp-chips">' + mine.map(function (m) { return '<button type="button" class="rk" data-k="' + m.id + '" style="--k:' + m.color + '">' + esc(m.label) + "</button>"; }).join("") + "</p>" : '<p class="rp-none">' + esc(T.none) + "</p>";
        h += '<p class="rp-sec">' + esc(T.linked) + "</p>";
        h += ol.length ? '<ul class="rp-links">' + ol.map(function (id) {
          var q = byId[id];
          return '<li><button type="button" data-p="' + id + '"><i style="--k:' + q.color + '"></i>' + esc(q.short) + "<small>" + q.year + "</small></button><span>" +
            others[id].map(function (k) { return esc(kwById[k].label); }).join(T.sep) + "</span></li>";
        }).join("") + "</ul>" : '<p class="rp-none">' + esc(T.none) + "</p>";
        var more = candidates(n).length;
        h += '<div class="rp-act"><button type="button" class="rp-next"' + (more ? "" : " disabled") + ">" + esc(more ? T.next : T.done) + '</button><a href="' + n.href + '">' + esc(T.detail) + " →</a></div>";
      } else {
        var ps = kwPapers[n.id].slice().sort(function (a, b) { return b.kw[n.id] - a.kw[n.id]; });
        h += '<div class="rp-head"><i class="kw" style="--k:' + n.color + '"></i><p>' + esc(T.kwlab) + '</p><button type="button" class="rp-x" aria-label="' + esc(T.close) + '">×</button></div>';
        h += '<h3 class="rp-kw" style="--k:' + n.color + '">' + esc(n.label) + "</h3>";
        h += '<p class="rp-sec">' + esc(T.appears) + " <small>" + ps.length + T.papers_unit + "</small></p>";
        h += '<ul class="rp-links">' + ps.map(function (q) {
          return '<li><button type="button" data-p="' + q.id + '"><i style="--k:' + q.color + '"></i>' + esc(q.short) + "<small>" + q.year + "</small></button><span>" +
            (data.lang === "ja" ? q.kw[n.id] + T.times : T.times + q.kw[n.id]) + "</span></li>";
        }).join("") + "</ul>";
      }
      var wasHidden = panel.hidden;
      panel.innerHTML = h;
      panel.hidden = false;
      root.classList.add("open");
      if (wasHidden) resize();
      panel.querySelector(".rp-x").addEventListener("click", closePanel);
      [].forEach.call(panel.querySelectorAll("[data-k]"), function (b) { b.addEventListener("click", function () { select(kwById[b.dataset.k]); }); });
      [].forEach.call(panel.querySelectorAll("[data-p]"), function (b) { b.addEventListener("click", function () { tapPaper(byId[b.dataset.p]); }); });
      var nb = panel.querySelector(".rp-next");
      if (nb) nb.addEventListener("click", function () { discover(n); renderPanel(); });
    }
    function select(n) { selected = n; renderPanel(); }
    function tapPaper(p) {
      stopAuto();
      selected = p;
      discover(p);
      renderPanel();
    }

    /* ---------- 自動・ぜんぶ・はじめから ---------- */
    var autoTimer = null, autoIdx = 0;
    function stopAuto() {
      if (!autoTimer) return;
      clearInterval(autoTimer); autoTimer = null;
      autoBtn.setAttribute("aria-pressed", "false"); autoBtn.textContent = "▶ " + T.auto;
    }
    function autoStep() {
      for (var t = 0; t < papers.length; t++) {
        var p = papers[(autoIdx + t) % papers.length];
        if (candidates(p).length) {
          autoIdx = (autoIdx + t + 1) % papers.length;
          selected = p; discover(p); renderPanel();
          return;
        }
      }
      stopAuto();
    }
    autoBtn.addEventListener("click", function () {
      if (autoTimer) { stopAuto(); return; }
      if (kwNodes.length === allKw.length) reset();
      autoBtn.setAttribute("aria-pressed", "true"); autoBtn.textContent = "❚❚ " + T.stop;
      autoStep();
      autoTimer = setInterval(autoStep, 2300);
    });
    root.querySelector('[data-act="all"]').addEventListener("click", function () {
      stopAuto();
      var rest = allKw.filter(function (k) { return !kwById[k]; });
      rest.forEach(function (k, i) {
        setTimeout(function () {
          var o = kwPapers[k].slice().sort(function (a, b) { return b.kw[k] - a.kw[k]; })[0];
          reveal(k, o);
          if (selected) renderPanel();
        }, reduce ? 0 : i * 110);
      });
    });
    function reset() {
      stopAuto();
      kwNodes = []; kwById = {}; edges = []; linked = {}; revealed = 0;
      papers.forEach(function (p) { p.found = []; p.vx += (Math.random() - 0.5) * 6; p.vy += (Math.random() - 0.5) * 6; });
      if (logEl) logEl.innerHTML = '<li class="empty">' + (logEl.dataset.empty || "") + "</li>";
      closePanel(); updateCount();
    }
    if (logEl) { var e0 = logEl.querySelector(".empty"); logEl.dataset.empty = e0 ? e0.innerHTML : ""; }
    root.querySelector('[data-act="reset"]').addEventListener("click", reset);
    [].forEach.call(document.querySelectorAll(".rmap-papers [data-p]"), function (b) {
      b.addEventListener("click", function () {
        tapPaper(byId[b.dataset.p]);
        var r = root.getBoundingClientRect();
        if (r.top < -40 || r.bottom > innerHeight + 40) root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
      });
    });

    /* ---------- 操作（押す・ドラッグ） ---------- */
    function pos(ev) { var r = canvas.getBoundingClientRect(); return [ev.clientX - r.left, ev.clientY - r.top]; }
    function hit(x, y) {
      var best = null, bd = 1e9;
      kwNodes.forEach(function (n) {
        if (Math.abs(x - n.x) <= n.w / 2 + 6 && Math.abs(y - n.y) <= n.h / 2 + 6) { var d = Math.hypot(x - n.x, y - n.y); if (d < bd) { bd = d; best = n; } }
      });
      if (best) return best;
      papers.forEach(function (p) { var d = Math.hypot(x - p.x, y - p.y); if (d < p.r + 10 && d < bd) { bd = d; best = p; } });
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
    function step(dt) {
      var nodes = papers.concat(kwNodes);
      var i, j, a, b, dx, dy, d2, d, f;
      var rep = 2600 * S * S;
      for (i = 0; i < nodes.length; i++) { nodes[i].fx = 0; nodes[i].fy = 0; }
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        for (j = i + 1; j < nodes.length; j++) {
          b = nodes[j];
          dx = a.x - b.x; dy = a.y - b.y; d2 = dx * dx + dy * dy;
          if (d2 < 1) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = 1; }
          var m = (a.type === "p" && b.type === "p") ? 2.2 : (a.type === "k" && b.type === "k" ? 0.8 : 1.1);
          f = rep * m / Math.max(d2, 400 * S * S);
          d = Math.sqrt(d2);
          var minD = (a.type === "p" && b.type === "p") ? Z.pmin :
            (a.type === "p" ? a.r + 34 * S : (a.w || 40) / 2 + 8) + (b.type === "p" ? b.r + 34 * S : (b.w || 40) / 2 + 8);
          if (d < minD) f += (minD - d) * 0.05;
          a.fx += dx / d * f; a.fy += dy / d * f; b.fx -= dx / d * f; b.fy -= dy / d * f;
        }
      }
      var L = Z.L;
      edges.forEach(function (e) {
        if (now < e.t0) return;
        dx = e.p.x - e.k.x; dy = e.p.y - e.k.y; d = Math.sqrt(dx * dx + dy * dy) || 1;
        f = (d - L) * 0.012;
        e.k.fx += dx / d * f; e.k.fy += dy / d * f;
        e.p.fx -= dx / d * f * 0.25; e.p.fy -= dy / d * f * 0.25;
      });
      var t = now * 0.001;
      papers.forEach(function (p) {
        var h = home(p), k = 0.0045;
        p.fx += (h[0] - p.x) * k; p.fy += (h[1] - p.y) * k;
      });
      nodes.forEach(function (n) {
        n.fx += (cx - n.x) * 0.0007; n.fy += (cy - n.y) * 0.0007;
        if (!reduce) { n.fx += Math.cos(t * 0.55 + n.phase) * 0.05 * S; n.fy += Math.sin(t * 0.47 + n.phase * 1.7) * 0.05 * S; }
        var mx = 46 * S, top = Z.top, bottom = n.type === "p" ? Z.botP : Z.botK;
        var right = (!panel.hidden && W > 760) ? W - Math.min(340, W * 0.36) - 24 : W;
        if (n.x < mx) n.fx += (mx - n.x) * 0.04;
        if (n.x > right - mx) n.fx -= (n.x - (right - mx)) * 0.04;
        if (n.y < top) n.fy += (top - n.y) * 0.04;
        if (n.y > H - bottom) n.fy -= (n.y - (H - bottom)) * 0.04;
        if (drag && drag.moved && drag.n === n) return;
        n.vx = (n.vx + n.fx * dt) * 0.86; n.vy = (n.vy + n.fy * dt) * 0.86;
        var sp = Math.hypot(n.vx, n.vy), max = 7 * S;
        if (sp > max) { n.vx *= max / sp; n.vy *= max / sp; }
        n.x += n.vx * dt; n.y += n.vy * dt;
        var hw = n.type === "k" ? (n.w || 40) / 2 : Math.max(n.r, Z.wrap / 2 - 6);
        n.x = Math.max(hw + 8, Math.min(right - hw - 8, n.x));
        var slack = n.type === "k" ? 20 * S : 0;
        n.y = Math.max(top - slack, Math.min(H - bottom + slack, n.y));
      });
    }

    function ease(x) { return x < 0 ? 0 : x > 1 ? 1 : 1 - Math.pow(1 - x, 3); }
    function isHot(e) {
      var s = selected || hover;
      if (!s) return false;
      return s.type === "p" ? e.p === s : e.k === s;
    }
    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var g = ctx.createRadialGradient(cx, cy * 0.9, 0, cx, cy, Math.max(W, H) * 0.75);
      g.addColorStop(0, "#2a201a"); g.addColorStop(1, "#110d0b");
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      stars.forEach(function (s) {
        if (!reduce) { s.y -= s.s; if (s.y < -2) { s.y = H + 2; s.x = Math.random() * W; } }
        ctx.fillStyle = "rgba(255,236,214," + s.a + ")";
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
      });
      var focus = selected || hover;
      /* 線 */
      edges.forEach(function (e) {
        var pr = ease((now - e.t0) / 650);
        if (pr <= 0) return;
        var x2 = e.k.x + (e.p.x - e.k.x) * pr, y2 = e.k.y + (e.p.y - e.k.y) * pr;
        var hot = isHot(e);
        ctx.strokeStyle = rgba(e.k.color, hot ? 0.95 : (focus ? 0.18 : 0.42));
        ctx.lineWidth = (hot ? 2.4 : 1.4) * S;
        if (hot) { ctx.shadowColor = e.k.color; ctx.shadowBlur = 10; }
        ctx.beginPath(); ctx.moveTo(e.k.x, e.k.y); ctx.lineTo(x2, y2); ctx.stroke();
        ctx.shadowBlur = 0;
        if (!reduce && pr >= 1) {
          var u = (now * 0.00022 + e.seed) % 1;
          ctx.fillStyle = rgba(e.k.color, hot ? 1 : 0.75);
          ctx.beginPath(); ctx.arc(e.k.x + (e.p.x - e.k.x) * u, e.k.y + (e.p.y - e.k.y) * u, (hot ? 2.6 : 1.8) * S, 0, 6.283); ctx.fill();
        }
      });
      /* 論文 */
      var lab = Z.lab;
      papers.forEach(function (p) {
        var dim = focus && focus !== p && !(focus.type === "k" ? kwPapers[focus.id].indexOf(p) >= 0 : sharesFound(focus, p));
        var halo = ctx.createRadialGradient(p.x, p.y, p.r * 0.6, p.x, p.y, p.r * 2.6);
        halo.addColorStop(0, rgba(p.color, dim ? 0.10 : 0.34)); halo.addColorStop(1, rgba(p.color, 0));
        ctx.fillStyle = halo; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 2.6, 0, 6.283); ctx.fill();
        var pa = (now - p.pulse) / 900;
        if (pa >= 0 && pa < 1) {
          ctx.strokeStyle = rgba(p.color, 0.8 * (1 - pa)); ctx.lineWidth = 2 * S;
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 4 * S + pa * 22 * S, 0, 6.283); ctx.stroke();
        }
        if (selected === p) {
          ctx.strokeStyle = rgba("#ffffff", 0.55 + 0.25 * Math.sin(now * 0.005)); ctx.lineWidth = 1.5 * S;
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r + 7 * S, 0, 6.283); ctx.stroke();
        }
        ctx.fillStyle = "#1c1612"; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
        ctx.strokeStyle = rgba(p.color, dim ? 0.45 : 1); ctx.lineWidth = 3.2 * S;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r - 1.6 * S, 0, 6.283); ctx.stroke();
        setFont(Z.yr, 700);
        ctx.fillStyle = dim ? "rgba(255,255,255,.45)" : "#fff"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(p.year, p.x, p.y + 0.5);
        setFont(lab, 700);
        var lines = wrap(p.short, Z.wrap, 2);
        p.lb = p.y + p.r + 6 * S + lines.length * lab * 1.25;
        ctx.textBaseline = "top";
        lines.forEach(function (l, li) {
          var y = p.y + p.r + 6 * S + li * lab * 1.25;
          ctx.lineWidth = 4; ctx.strokeStyle = "rgba(17,13,11,.85)"; ctx.strokeText(l, p.x, y);
          ctx.fillStyle = dim ? "rgba(255,255,255,.4)" : "rgba(255,255,255,.95)"; ctx.fillText(l, p.x, y);
        });
      });
      /* キーワード（多いときは、名前のない小さな点にもなる） */
      var kf = Z.kf;
      setFont(kf, 700);
      kwNodes.forEach(function (n) {
        var b = ease((now - n.born) / 500);
        var hot = focus === n || (focus && focus.type === "p" && focus.found.indexOf(n.id) >= 0);
        var full = hot || hover === n || n.order > revealed - KEEP || kwNodes.length <= KEEP + 2;
        n.sz += ((full ? 1 : 0) - n.sz) * 0.12;
        var pw = ctx.measureText(n.label).width + 20 * S, ph = kf + 12 * S, dw = 12 * S;
        n.w = dw + (pw - dw) * n.sz; n.h = dw + (ph - dw) * n.sz;
        var dim = focus && !hot;
        ctx.save(); ctx.translate(n.x, n.y);
        if (n.sz < 0.98) {  // 点
          ctx.globalAlpha = b * (1 - n.sz) * (dim ? 0.5 : 1);
          ctx.shadowColor = n.color; ctx.shadowBlur = 8;
          ctx.fillStyle = n.color; ctx.beginPath(); ctx.arc(0, 0, 4.5 * S, 0, 6.283); ctx.fill();
          ctx.shadowBlur = 0;
        }
        if (n.sz > 0.02) {  // 名前の札
          var sc = (0.4 + 0.6 * b) * (0.55 + 0.45 * n.sz);
          ctx.scale(sc, sc); ctx.globalAlpha = b * n.sz * (dim ? 0.5 : 1);
          if (hot) { ctx.shadowColor = n.color; ctx.shadowBlur = 16; }
          ctx.fillStyle = rgba(n.color, hot ? 0.38 : 0.2);
          roundRect(-pw / 2, -ph / 2, pw, ph, ph / 2); ctx.fill();
          ctx.shadowBlur = 0;
          ctx.strokeStyle = rgba(n.color, 0.95); ctx.lineWidth = 1.4 * S; ctx.stroke();
          ctx.fillStyle = "#fff"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
          ctx.fillText(n.label, 0, 1);
        }
        ctx.restore();
      });
    }
    function sharesFound(a, b) {
      if (a.type !== "p") return false;
      return a.found.some(function (k) { return b.found.indexOf(k) >= 0; });
    }
    function roundRect(x, y, w, h, r) {
      ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
    }

    /* ---------- くり返し ---------- */
    var visible = true, last = performance.now(), raf = 0;
    function frame(ts) {
      raf = 0;
      var dt = Math.min(2, (ts - last) / 16.7); last = ts; now = ts;
      step(dt); draw(); placeGo();
      if (visible && !document.hidden) raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf && visible && !document.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); } }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; kick(); }).observe(root);
    }
    document.addEventListener("visibilitychange", kick);
    if ("ResizeObserver" in window) new ResizeObserver(function () { resize(); }).observe(stage);
    else window.addEventListener("resize", resize);
    resize(); placeAll();
    for (var w = 0; w < 120; w++) step(1);  // はじめに形を整えておく
    kick();

    /* ---------- 一覧からの行き先（?kw= / ?p=） ---------- */
    var qs = new URLSearchParams(location.search);
    var qk = qs.get("kw"), qp = qs.get("p");
    if (qk && kwPapers[qk] && kwPapers[qk].length >= 2) {
      setTimeout(function () {
        var o = kwPapers[qk].slice().sort(function (a, b) { return b.kw[qk] - a.kw[qk]; })[0];
        select(reveal(qk, o));
      }, 700);
    } else if (qp && byId[qp]) {
      setTimeout(function () { tapPaper(byId[qp]); }, 700);
    }
  }
})();
