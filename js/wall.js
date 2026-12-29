/* ASCENDO — wall view: posters shown to scale on a room wall. Tap one to zoom in, then go through them one by one.
   Units are centimetres on the wall. The room pictures in assets/rooms/ are 180 × 150 cm: x runs -90…90, y runs -30…120 (0 = desk top). */
(function () {
  "use strict";
  const C = window.ASCENDO_CONFIG, P = window.ASCENDO_POSTERS;
  if (!P) return;
  const byId = Object.fromEntries(P.map((p) => [p.id, p]));
  const RW = 180, RH = 150, TOP = 120, PW = 21, PH = 29.7, GAP = 4, SHEET_GAP = 1.2;
  const ROOM = { motivation: "study", money: "money", trading: "trading", cars: "study" };
  const LABEL = { motivation: "MOTIVATION", money: "MONEY", trading: "TRADING CHART", cars: "CAR" };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const img = (id, sm) => `/assets/posters/${id}${sm ? "-sm" : ""}.webp`;
  const catIds = (cat) => P.filter((p) => p.cat === cat).map((p) => p.id);

  const sheets = (id) => byId[id].pieces || 1;                 // A4 sheets in this product: 1, or 3 / 5 for a split set
  const widthOf = (id) => sheets(id) * (PW + SHEET_GAP) - SHEET_GAP;
  const perWall = (id) => (sheets(id) > 1 ? 2 : 8);           // a wall holds 8 single posters, or 2 split sets above each other

  /* ---------- layout ---------- */
  const colsOf = (ids) => (sheets(ids[0]) > 1 ? 1 : ids.length <= 4 ? ids.length : Math.ceil(ids.length / 2));
  function layout(ids) {
    const n = ids.length;
    if (n === 1) return [{ x: 0, y: 40 }];
    const cols = colsOf(ids), rows = Math.ceil(n / cols), base = rows > 1 ? 24 + PH / 2 : 50;
    return Array.from({ length: n }, (_, i) => {
      const row = Math.floor(i / cols), inRow = Math.min(cols, n - row * cols);
      return { x: ((i % cols) - (inRow - 1) / 2) * (PW + GAP), y: base + (rows - 1 - row) * (PH + GAP) };
    });
  }
  // the part of the wall a stage shows; never leaves the room picture
  function fit(view, ratio) {
    let w = Math.min(view.w, RW), h = w / ratio;
    if (h > RH) { h = RH; w = h * ratio; }
    const x = Math.max(-RW / 2 + w / 2, Math.min(RW / 2 - w / 2, view.x));
    const y = Math.max(TOP - RH + h / 2, Math.min(TOP - h / 2, view.y));
    return { x, y, w, h };
  }
  const camCss = (v) => `scale(${RW / v.w}) translate(${-((v.x + RW / 2 - v.w / 2) / RW) * 100}%, ${-((TOP - v.y - v.h / 2) / RH) * 100}%)`;
  const ratioOf = (el) => (el.clientWidth || 4) / (el.clientHeight || 5);

  function groupView(ids, ratio) {
    const n = ids.length, set = sheets(ids[0]) > 1;
    if (n === 1) return set ? { x: 0, y: 34, w: widthOf(ids[0]) + 14 } : { x: 0, y: 26.5, w: 60 };
    const cols = colsOf(ids), rows = Math.ceil(n / cols);
    const wide = set ? widthOf(ids[0]) : cols * (PW + GAP) - GAP;
    if (rows === 1) return { x: 0, y: 34, w: Math.max(wide + 12, 64 * ratio) };
    return { x: 0, y: 42, w: ratio > 1.2 ? RW : wide + 14 };
  }

  function scene(ids, room, sm) {
    const pos = layout(ids);
    return `<div class="wall__cam"><img class="wall__room" src="/assets/rooms/${room}.webp" alt="" width="1800" height="1500">${ids.map((id, i) => {
      const p = byId[id], a = pos[i];
      if (p.pieces) return `<button type="button" class="wall__p wall__p--set" data-wp="${id}" style="left:${((a.x - widthOf(id) / 2 + RW / 2) / RW) * 100}%;top:${((TOP - a.y - PH / 2) / RH) * 100}%;width:${(widthOf(id) / RW) * 100}%" aria-label="View ${esc(p.title)}, set of ${p.pieces}, up close">${Array.from({ length: p.pieces }, (_, k) => `<img src="${img(id + "-" + (k + 1))}" alt="${k ? "" : esc(p.title) + " car poster, set of " + p.pieces + ", on a wall"}">`).join("")}</button>`;
      return `<button type="button" class="wall__p" data-wp="${id}" style="left:${((a.x - PW / 2 + RW / 2) / RW) * 100}%;top:${((TOP - a.y - PH / 2) / RH) * 100}%" aria-label="View ${esc(p.title)} up close"><img src="${img(id, sm)}" alt="${esc(p.title)} poster on a wall"></button>`;
    }).join("")}</div>`;
  }
  const setCam = (stage, v) => { const c = stage.querySelector(".wall__cam"); if (c) c.style.transform = camCss(v); };

  /* ---------- a wall in a page ---------- */
  function show(stage, ids, list) {
    const room = ROOM[byId[ids[0]].cat];
    stage.innerHTML = scene(ids, room, ids.length > 1) + '<span class="wall__hint">Tap a poster to see it up close</span>';
    stage._ids = ids; stage._list = list || ids;
    place(stage);
  }
  function place(stage) { const r = ratioOf(stage); if (stage._ids && stage.clientWidth) setCam(stage, fit(groupView(stage._ids, r), r)); }
  const ro = window.ResizeObserver ? new ResizeObserver((es) => es.forEach((e) => place(e.target))) : null;
  const watch = (stage) => ro && ro.observe(stage);

  const chunks = (ids) => { const o = []; ids.forEach((id) => { const last = o[o.length - 1]; if (last && sheets(last[0]) === sheets(id) && last.length < perWall(id)) last.push(id); else o.push([id]); }); return o; };

  document.querySelectorAll("[data-wall-cats]").forEach((box) => {
    const stage = box.querySelector(".wall"), pager = box.querySelector(".wallpager"), tabs = [...box.querySelectorAll("[data-wall-cat]")];
    let cat = box.dataset.wallCats.split(",")[0], at = 0;
    const draw = () => {
      const all = catIds(cat), walls = chunks(all);
      at = (at + walls.length) % walls.length;
      show(stage, walls[at], all);
      tabs.forEach((t) => { const on = t.dataset.wallCat === cat; t.classList.toggle("is-active", on); t.setAttribute("aria-pressed", on); });
      pager.hidden = walls.length < 2;
      pager.querySelector("span").textContent = `Wall ${at + 1} of ${walls.length}`;
    };
    tabs.forEach((t) => t.addEventListener("click", () => { cat = t.dataset.wallCat; at = 0; draw(); }));
    pager.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { at += +b.dataset.step; draw(); }));
    // wait until the wall is near the screen before loading its pictures
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((e) => { if (e.some((x) => x.isIntersecting)) { io.disconnect(); draw(); watch(stage); } }, { rootMargin: "500px" });
      io.observe(stage);
    } else draw();
  });

  /* ---------- one poster: on the wall / close-up / set of 3 ---------- */
  function views(box, id, set) {
    const stage = box.querySelector(".wall"), flat = box.querySelector(".wallflat"), btns = [...box.querySelectorAll("[data-wall-view]")];
    const cat = catIds(byId[id].cat);
    const go = (v) => {
      btns.forEach((b) => { const on = b.dataset.wallView === v; b.classList.toggle("is-active", on); b.setAttribute("aria-pressed", on); });
      stage.hidden = v === "flat"; flat.hidden = v !== "flat";
      if (v === "wall") show(stage, [id], cat);
      if (v === "set") show(stage, set, set);
    };
    btns.forEach((b) => { b.onclick = () => go(b.dataset.wallView); });
    watch(stage);
    return go;
  }
  document.querySelectorAll("[data-wall-product]").forEach((box) => {
    const id = box.dataset.wallProduct, stage = box.querySelector(".wall");
    views(box, id, (box.dataset.wallSet || id).split(","));
    stage._ids = [id]; stage._list = catIds(byId[id].cat); place(stage); // the first view is already in the page
  });

  /* ---------- zoomed view ---------- */
  let lb, list = [], wall = [], cur = 0, whole = false, back = null, wasLocked = false;
  function build() {
    lb = document.createElement("div");
    lb.className = "walllb"; lb.hidden = true;
    lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true"); lb.setAttribute("aria-label", "Posters on the wall");
    lb.innerHTML = `
      <div class="walllb__stage"><div class="wall wall--lb"></div>
        <span class="walllb__count"></span>
        <span class="walllb__rule walllb__rule--w"><b>21 cm</b></span><span class="walllb__rule walllb__rule--h"><b>29.7 cm</b></span>
        <button type="button" class="walllb__x" data-lb="close" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
      </div>
      <div class="walllb__info">
        <div class="walllb__text" aria-live="polite"><p class="eyebrow"></p><h3></h3><p class="walllb__line"></p></div>
        <p class="walllb__price"><strong>₹${C.price}</strong> <small></small></p>
        <div class="walllb__nav">
          <button type="button" data-lb="prev" aria-label="Previous poster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg></button>
          <button type="button" data-lb="whole" class="walllb__whole"></button>
          <button type="button" data-lb="next" aria-label="Next poster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button>
        </div>
        <button type="button" class="btn btn--gold walllb__add">Add to cart</button>
        <a class="walllb__more">See full details →</a>
        <p class="walllb__note">Preview shown to A4 scale. Your printed poster has no watermark and comes unframed.</p>
      </div>`;
    document.body.append(lb);
    lb.addEventListener("click", (e) => {
      const b = e.target.closest("[data-lb]"), p = e.target.closest("[data-wp]");
      if (b) ({ close, prev: () => step(-1), next: () => step(1), whole: () => { whole = !whole; paint(); } })[b.dataset.lb]();
      else if (p) { const i = list.indexOf(p.dataset.wp); if (i === cur) whole = !whole; else { cur = i; whole = false; } paint(); }
    });
    let x0 = null;
    const st = lb.querySelector(".walllb__stage");
    st.addEventListener("touchstart", (e) => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
    st.addEventListener("touchend", (e) => { if (x0 === null) return; const d = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(d) > 45) step(d < 0 ? 1 : -1); });
    if (ro) new ResizeObserver(() => { if (!lb.hidden) camera(false); }).observe(st);
  }
  const W5 = (id) => Math.round(widthOf(id) / 5) * 5;
  const step = (d) => { cur = (cur + d + list.length) % list.length; whole = false; paint(); };

  function camera(move) {
    lb.classList.toggle("walllb--set", !!byId[list[cur]].pieces);
    const stage = lb.querySelector(".wall"), r = ratioOf(stage), i = wall.indexOf(list[cur]), a = layout(wall)[i], W = widthOf(list[cur]);
    const h = Math.max(PH / 0.68, W / (W > PW ? 0.86 : 0.62) / r);
    const v = fit(whole ? groupView(wall, r) : { x: a.x, y: a.y, w: h * r }, r);
    stage.classList.toggle("is-still", !move);
    setCam(stage, v);
    const k = stage.clientWidth / v.w, L = (a.x - W / 2 - v.x + v.w / 2) * k, T = (v.y + v.h / 2 - a.y - PH / 2) * k;
    const w = lb.querySelector(".walllb__rule--w").style, t = lb.querySelector(".walllb__rule--h").style;
    w.left = L + "px"; w.width = W * k + "px"; w.top = T - 24 + "px";
    t.top = T + "px"; t.height = PH * k + "px"; t.left = Math.min(L + W * k + 14, stage.clientWidth - 24) + "px";
  }
  function paint(first) {
    const id = list[cur], p = byId[id], stage = lb.querySelector(".wall");
    const next = chunks(list).find((c) => c.includes(id));
    const swap = next !== wall && next.join() !== wall.join();
    if (first || swap) { wall = next; stage.innerHTML = scene(wall, ROOM[p.cat], true); }
    stage.querySelectorAll("[data-wp]").forEach((b) => {
      const on = b.dataset.wp === id; b.classList.toggle("is-on", on);
      if (on && !p.pieces) { const im = b.querySelector("img"), full = new Image(); full.onload = () => { im.src = full.src; }; full.src = img(id); }
    });
    stage.classList.toggle("is-zoomed", !whole); lb.classList.toggle("is-whole", whole);
    if (first) { const w = whole; whole = true; camera(false); whole = w; void stage.offsetWidth; }
    camera(first || !swap);
    lb.querySelector(".walllb__count").textContent = `${cur + 1} of ${list.length}`;
    lb.querySelector(".eyebrow").textContent = LABEL[p.cat] + (p.pieces ? ` · SET OF ${p.pieces}` : "");
    lb.querySelector(".walllb__price strong").textContent = "₹" + (p.pieces ? C.setPrices[p.pieces] : C.price);
    lb.querySelector(".walllb__price small").textContent = p.pieces ? `${p.pieces} A4 sheets + free delivery` : `Any ${C.bundleQty} for ₹${C.bundlePrice} + free delivery`;
    lb.querySelector(".walllb__rule--w b").textContent = p.pieces ? `about ${W5(id)} cm` : "21 cm";
    lb.querySelector("h3").textContent = p.title;
    lb.querySelector(".walllb__line").textContent = p.line;
    lb.querySelector(".walllb__whole").textContent = whole ? "Zoom to poster" : "See whole wall";
    lb.querySelector(".walllb__more").href = `/posters/${p.slug}/`;
    const add = lb.querySelector(".walllb__add"), home = !!document.getElementById("cartList");
    add.setAttribute(home ? "data-add" : "data-add-cart", id);
    add.setAttribute("data-toast", `Added “${p.title}” to your cart`);
  }
  function open(ids, id) {
    if (!lb) build();
    list = ids; cur = Math.max(0, ids.indexOf(id)); whole = false; wall = [];
    back = document.activeElement; wasLocked = document.body.classList.contains("is-locked");
    lb.hidden = false; document.body.classList.add("is-locked");
    paint(true); lb.querySelector("[data-lb=close]").focus();
  }
  function close() {
    lb.hidden = true; if (!wasLocked) document.body.classList.remove("is-locked");
    if (back && back.focus) back.focus({ preventScroll: true });
  }
  document.addEventListener("keydown", (e) => {
    if (!lb || lb.hidden) return;
    if (e.key === "Escape") { e.stopImmediatePropagation(); close(); }
    else if (e.key === "ArrowRight") step(1);
    else if (e.key === "ArrowLeft") step(-1);
    else if (e.key === "Tab") {
      const f = [...lb.querySelectorAll("button, a[href]")].filter((x) => x.offsetParent), a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
      else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    }
  }, true);
  document.addEventListener("click", (e) => {
    const b = e.target.closest(".wall:not(.wall--lb) [data-wp]"); if (!b) return;
    const stage = b.closest(".wall"); open(stage._list || [b.dataset.wp], b.dataset.wp);
  });

  window.ASCENDO_WALL = { views, open };
})();
