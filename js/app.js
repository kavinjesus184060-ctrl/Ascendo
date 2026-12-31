/* ASCENDO — shop logic: catalogue, cart, checkout (UPI + WhatsApp). No server needed. */
(function () {
  "use strict";
  const C = window.ASCENDO_CONFIG;
  const P = window.ASCENDO_POSTERS;
  const byId = Object.fromEntries(P.map(p => [p.id, p]));
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const rs = n => "₹" + n.toLocaleString("en-IN");
  const img = (id, size) => `assets/posters/${id}${size === "sm" ? "-sm" : ""}.webp`;
  const catLabel = c => ({ money: "MONEY", trading: "TRADING CHART", cars: "CAR" }[c] || "MOTIVATION");
  // split car sets (p.pieces = 3 or 5 A4 sheets) have their own price and are not part of the "any 3" offer
  const priceOf = p => p.pieces ? C.setPrices[p.pieces] : C.price;
  const orderName = p => p.title + (p.pieces ? ` (set of ${p.pieces})` : p.cat === "cars" ? " (car poster)" : "");
  const esc = s => String(s).replace(/[&<>"']/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
  const isPlaceholder = () => /X/.test(C.whatsappNumber) || /yourname/.test(C.upiId);

  /* ---------- storage (safe) ---------- */
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} }
  };

  /* ---------- static bits ---------- */
  $("#year").textContent = new Date().getFullYear();
  $("#statCount").textContent = P.length;
  $$("[data-count]").forEach(el => { el.textContent = P.filter(p => p.cat === el.dataset.count).length; });
  const hasBundle = C.bundleQty > 1 && C.bundlePrice > 0;
  $$(".js-price").forEach(el => (el.textContent = rs(C.price)));
  $$("[data-set-price]").forEach(el => (el.textContent = rs(C.setPrices[el.dataset.setPrice])));
  $$(".js-delivery").forEach(el => (el.textContent = rs(C.delivery)));
  $$(".js-bundle").forEach(el => (el.textContent = rs(C.bundlePrice)));
  $$(".js-bundle-qty").forEach(el => (el.textContent = C.bundleQty));
  $$(".js-free-qty").forEach(el => (el.textContent = C.freeDeliveryQty));
  const waBase = `https://wa.me/${C.whatsappNumber}`;
  const igUrl = `https://instagram.com/${C.instagram}`;
  $("#faqWhatsapp").href = waBase + "?text=" + encodeURIComponent("Hi ASCENDO! I have a question about your posters.");
  $$("[data-whatsapp]").forEach(a => { a.href = waBase; a.target = "_blank"; a.rel = "noopener"; });
  $$("[data-instagram]").forEach(a => (a.href = igUrl));
  $("#customWa").href = waBase + "?text=" + encodeURIComponent("Hi ASCENDO! I'd like a custom A4 poster.\n\nI'll send my photo / design here.\nNumber of copies: \nDelivery city and pincode (Tamil Nadu): ");
  $("#igLink").href = igUrl;
  $("#igLink").textContent = "Follow @" + C.instagram;

  /* offer banners at the top: scroll-snap track, so swiping works without this code */
  // plain per-poster price, no crossed-out prices: the 2027 e-commerce rules limit how price cuts are shown
  const each = (sum, n) => (sum % n ? "about " : "") + rs(Math.round(sum / n)) + " each";
  $$(".js-bundle-each").forEach(el => (el.textContent = each(C.bundlePrice, C.bundleQty || 1)));
  $$(".js-charts").forEach(el => (el.textContent = rs(C.chartSetPrice)));
  $$(".js-charts-each").forEach(el => (el.textContent = each(C.chartSetPrice, P.filter(p => p.cat === "trading").length)));
  if (!(C.bundleQty > 1)) $("[data-offer=bundle]").remove();       // an offer switched off in config.js loses its banner
  if (!(C.chartSetPrice > 0)) $("[data-offer=charts]").remove();
  (() => {
    const box = $("#promo"), track = $(".promo__track", box), slides = $$(".slide", box), dots = $(".promo__dots", box), play = $(".promo__play", box);
    const calm = matchMedia("(prefers-reduced-motion: reduce)");
    let cur = 0, paused = calm.matches, hold = false, waitUntil = 0, seen = true;
    slides.forEach((s, i) => s.setAttribute("aria-label", `Offer ${i + 1} of ${slides.length}`));
    dots.innerHTML = slides.map((_, i) => `<button type="button" data-slide="${i}" aria-label="Show offer ${i + 1}"><i></i></button>`).join("");
    const left = i => slides[i].offsetLeft - (track.clientWidth - slides[i].offsetWidth) / 2;
    const mark = i => { cur = i; [...dots.children].forEach((d, k) => { d.classList.toggle("is-on", k === i); k === i ? d.setAttribute("aria-current", "true") : d.removeAttribute("aria-current"); }); };
    const go = i => { i = (i + slides.length) % slides.length; mark(i); track.scrollTo({ left: left(i), behavior: calm.matches ? "auto" : "smooth" }); };
    const nearest = () => slides.reduce((b, _, i) => Math.abs(left(i) - track.scrollLeft) < Math.abs(left(b) - track.scrollLeft) ? i : b, 0);
    const rest = () => { waitUntil = Date.now() + 9000; };          // someone is using it: leave it alone for a while
    const showPlay = () => { play.classList.toggle("is-paused", paused); play.setAttribute("aria-label", paused ? "Play the banners" : "Pause the banners"); };
    let t; track.addEventListener("scroll", () => { clearTimeout(t); t = setTimeout(() => mark(nearest()), 120); }, { passive: true });
    ["pointerdown", "touchstart", "wheel", "keydown"].forEach(ev => track.addEventListener(ev, rest, { passive: true }));
    box.addEventListener("click", e => {
      const g = e.target.closest("[data-go]"), d = e.target.closest("[data-slide]");
      if (g) { rest(); go(cur + +g.dataset.go); } else if (d) { rest(); go(+d.dataset.slide); }
      else if (e.target.closest(".promo__play")) { paused = !paused; waitUntil = 0; showPlay(); }
    });
    box.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") hold = true; });
    box.addEventListener("pointerleave", () => { hold = false; });
    new IntersectionObserver(([x]) => { seen = x.isIntersecting; }, { threshold: .4 }).observe(track);
    addEventListener("resize", () => track.scrollTo({ left: left(cur), behavior: "instant" }));
    setInterval(() => { if (!paused && !hold && seen && !document.hidden && Date.now() > waitUntil && !(box.contains(document.activeElement) && document.activeElement.matches(":focus-visible"))) go(cur + 1); }, 5500);
    mark(0); showPlay();
  })();

  /* featured drop */
  $("#dropGrid").innerHTML = P.filter(p => p.featured).map(p => `
    <article class="feature" data-open="${p.id}" tabindex="0" aria-label="${esc(p.title)}">
      <span class="badge">NEW</span>
      <div class="feature__img"><img src="${img(p.id)}" alt="${esc(p.title)} poster" loading="lazy"></div>
      <div class="feature__body">
        <p class="eyebrow">${catLabel(p.cat)}</p>
        <h3>${esc(p.title)}</h3>
        <p>${esc(p.line)}</p>
        <div class="feature__row"><span class="price">${rs(C.price)}</span><button class="btn btn--gold" data-add="${p.id}">Add to cart</button></div>
      </div>
    </article>`).join("");

  /* ---------- catalogue grid ---------- */
  let filter = "all", query = "";
  function renderGrid() {
    const q = query.trim().toLowerCase();
    const list = P.filter(p => (filter === "all" || p.cat === filter) && (!q || (p.title + " " + p.line + " " + p.cat + (p.pieces ? " split set of " + p.pieces : "")).toLowerCase().includes(q)));
    $("#grid").innerHTML = list.map(p => `
      <article class="card${p.pieces ? " card--set" : ""}">
        <div class="card__img" data-open="${p.id}">
          <img src="${img(p.id, p.pieces ? "" : "sm")}" alt="${esc(p.title)} poster" loading="lazy" ${p.pieces ? 'width="720"' : 'width="360" height="504"'}>
          <span class="card__cat">${catLabel(p.cat)}${p.pieces ? " · SET OF " + p.pieces : ""}</span>
          <button class="card__quick" data-add="${p.id}" aria-label="Add ${esc(p.title)} to cart">QUICK ADD <span aria-hidden="true">+</span></button>
        </div>
        <div class="card__body">
          <h3 class="card__title" data-open="${p.id}">${esc(p.title)}</h3>
          <p class="card__line">${esc(p.line)}</p>
          <div class="card__foot"><span class="price">${rs(priceOf(p))}</span><span class="card__size">${p.pieces ? p.pieces + " × " : ""}A4</span></div>
        </div>
      </article>`).join("");
    $("#empty").hidden = list.length > 0;
    $("#shopCount").textContent = `(${list.length})`;
  }
  function setFilter(f) {
    filter = f;
    $$(".tab[data-filter]").forEach(t => { const on = t.dataset.filter === f; t.classList.toggle("is-active", on); t.setAttribute("aria-selected", on); });
    renderGrid();
  }
  $$(".tab[data-filter]").forEach(t => t.addEventListener("click", () => setFilter(t.dataset.filter)));
  $$("[data-filter-link]").forEach(a => a.addEventListener("click", () => { setFilter(a.dataset.filterLink); closeMenu(); }));
  $("#searchInput").addEventListener("input", e => { query = e.target.value; renderGrid(); });
  $("#searchBtn").addEventListener("click", () => { $("#shop").scrollIntoView({ behavior: "smooth" }); setTimeout(() => $("#searchInput").focus({ preventScroll: true }), 450); });
  renderGrid();

  /* ---------- mobile menu ---------- */
  const nav = $("#nav"), menuBtn = $("#menuBtn");
  function closeMenu() { nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", () => { const open = nav.classList.toggle("is-open"); menuBtn.setAttribute("aria-expanded", open); });
  nav.addEventListener("click", e => { if (e.target.closest("a")) closeMenu(); });

  /* ---------- cart ---------- */
  let cart = store.get("ascendo-cart", {});
  Object.keys(cart).forEach(id => { if (!byId[id]) delete cart[id]; });

  const chartIds = P.filter(p => p.cat === "trading").map(p => p.id);
  function totals() {
    let units = 0, carSets = 0, carSum = 0; // units = single posters, carSets = split sets
    Object.keys(cart).forEach(id => { const p = byId[id], q = cart[id]; if (p.pieces) { carSets += q; carSum += q * priceOf(p); } else units += q; });
    // full set of trading charts first, then "any 3" on whatever is left
    const sets = chartIds.length && C.chartSetPrice > 0 ? Math.min(...chartIds.map(id => cart[id] || 0)) : 0;
    const left = units - sets * chartIds.length;
    const bundles = hasBundle ? Math.floor(left / C.bundleQty) : 0;
    const rest = hasBundle ? left % C.bundleQty : left;
    const subtotal = sets * C.chartSetPrice + bundles * C.bundlePrice + rest * C.price + carSum;
    const mrp = units * C.price + carSum;
    const delivery = units === 0 || carSets > 0 || units >= C.freeDeliveryQty ? 0 : C.delivery;
    return { units, carSets, count: units + carSets, sets, left, bundles, rest, subtotal, mrp, save: mrp - subtotal, delivery, total: subtotal + delivery };
  }
  function save() { store.set("ascendo-cart", cart); }
  function add(id, n = 1) {
    cart[id] = (cart[id] || 0) + n; save(); renderCart();
    toast(`Added “${byId[id].title}”`, true);
  }
  function setQty(id, n) { if (n <= 0) delete cart[id]; else cart[id] = Math.min(n, 20); save(); renderCart(); }

  function renderCart() {
    const t = totals();
    const count = $("#cartCount");
    count.hidden = t.count === 0; count.textContent = t.count;
    const ids = Object.keys(cart);
    $("#cartList").innerHTML = ids.map(id => {
      const p = byId[id], q = cart[id];
      return `<li class="citem${p.pieces ? " citem--set" : ""}">
        <img src="${img(id, "sm")}" alt="">
        <div>
          <p class="citem__title">${esc(p.title)}</p>
          <p class="citem__meta">${p.pieces ? `Car set of ${p.pieces} · free delivery` : `A4 · ${catLabel(p.cat).toLowerCase()}`}</p>
          <div class="qty"><button type="button" data-dec="${id}" aria-label="Less">−</button><span>${q}</span><button type="button" data-inc="${id}" aria-label="More">+</button></div>
        </div>
        <div class="citem__right"><span class="citem__price">${rs(q * priceOf(p))}</span><button type="button" class="citem__remove" data-rm="${id}">Remove</button></div>
      </li>`;
    }).join("");
    $("#cartEmpty").hidden = ids.length > 0;

    // nudge toward bundle / free delivery
    let nudge = "";
    if (t.units === 0 && t.carSets > 0) nudge = `🎉 <strong>Free delivery</strong> is included with your car set.`;
    else if (t.units > 0) {
      const need = hasBundle ? (C.bundleQty - (t.left % C.bundleQty)) % C.bundleQty : 0;
      const missing = chartIds.filter(id => !cart[id]).length;
      if (C.chartSetPrice > 0 && !t.sets && missing > 0 && missing <= 2) nudge = `Add the last <strong>${missing > 1 ? missing + " charts" : "chart"}</strong> to get <strong>all ${chartIds.length} trading charts for ${rs(C.chartSetPrice)}</strong>.`;
      else if (t.sets && t.left === 0) nudge = `🎉 All ${chartIds.length} charts for <strong>${rs(C.chartSetPrice)}</strong> and <strong>free delivery</strong> unlocked.`;
      else if (need > 0 && t.carSets) nudge = `Free delivery unlocked. Add <strong>${need} more</strong> single poster${need > 1 ? "s" : ""} to get <strong>any ${C.bundleQty} for ${rs(C.bundlePrice)}</strong>.`;
      else if (need > 0 && t.units < C.bundleQty) nudge = `Add <strong>${need} more</strong> poster${need > 1 ? "s" : ""} to unlock <strong>any ${C.bundleQty} for ${rs(C.bundlePrice)} + free delivery</strong>.`;
      else if (need > 0) nudge = `Add <strong>${need} more</strong> poster${need > 1 ? "s" : ""} to get another <strong>${C.bundleQty} for ${rs(C.bundlePrice)}</strong>.`;
      else if (t.delivery > 0) { const more = C.freeDeliveryQty - t.units; nudge = `Add <strong>${more} more poster${more > 1 ? "s" : ""}</strong> to get <strong>free delivery</strong>.`; }
      else nudge = hasBundle ? `🎉 Bundle price and <strong>free delivery</strong> unlocked.` : `🎉 You have unlocked <strong>free delivery</strong>.`;
    }
    $("#nudge").innerHTML = nudge;

    $("#totals").innerHTML = t.count === 0 ? "" : `
      <dt>${t.carSets ? "Items" : "Posters"} (${t.count})</dt><dd>${rs(t.mrp)}</dd>
      ${t.save > 0 ? `<dt>${t.sets && !t.bundles ? "Full chart set offer" : t.sets ? "Offers" : "Bundle offer"}</dt><dd class="save">−${rs(t.save)}</dd>` : ""}
      <dt>Delivery</dt><dd>${t.delivery ? rs(t.delivery) : '<span class="save">FREE</span>'}</dd>
      <dt class="grand">Total</dt><dd class="grand">${rs(t.total)}</dd>`;
    $("#drawerFoot").hidden = t.count === 0 && step === "cart";
    $("#nextBtn").disabled = t.count === 0;
  }
  document.addEventListener("click", e => {
    const a = e.target.closest("[data-add]"); if (a) { e.stopPropagation(); add(a.dataset.add); return; }
    const o = e.target.closest("[data-open]"); if (o) { openModal(o.dataset.open); return; }
    const inc = e.target.closest("[data-inc]"); if (inc) { setQty(inc.dataset.inc, cart[inc.dataset.inc] + 1); return; }
    const dec = e.target.closest("[data-dec]"); if (dec) { setQty(dec.dataset.dec, cart[dec.dataset.dec] - 1); return; }
    const rm = e.target.closest("[data-rm]"); if (rm) { setQty(rm.dataset.rm, 0); return; }
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Enter" && e.target.matches(".feature")) openModal(e.target.dataset.open);
  });

  /* ---------- toast ---------- */
  let toastTimer;
  function toast(msg, withCart) {
    const el = $("#toast");
    el.innerHTML = `<span>${esc(msg)}</span>${withCart ? '<button type="button" id="toastCart">View cart</button>' : ""}`;
    el.hidden = false;
    if (withCart) $("#toastCart").onclick = () => { el.hidden = true; openCart(); };
    clearTimeout(toastTimer); toastTimer = setTimeout(() => (el.hidden = true), 2800);
  }

  /* ---------- overlays (modal + drawer) ---------- */
  let lastFocus = null;
  function lock(on) { document.body.classList.toggle("is-locked", on); }

  const modal = $("#modal"); let modalId = null, modalQty = 1;
  function openModal(id, fromLink) {
    const p = byId[id]; if (!p) return;
    if (!fromLink && location.hash !== "#" + id) history.replaceState(null, "", "#" + id);
    modalId = id; modalQty = 1; lastFocus = document.activeElement;
    $("#modalImg").src = img(id); $("#modalImg").alt = p.title + " poster";
    $("#modalCat").textContent = p.pieces ? `CAR POSTER · SET OF ${p.pieces}` : catLabel(p.cat) + " POSTER";
    $("#modalTitle").textContent = p.title;
    $("#modalLine").textContent = p.line;
    $("#modalPrice").textContent = rs(priceOf(p));
    $("#modalOffer").hidden = $("#modalNote").hidden = !!p.pieces; $("#modalSetOffer").hidden = $("#modalSetNote").hidden = !p.pieces;
    $("#modalSize").textContent = p.pieces ? `${p.pieces} sheets, each A4 · 210 × 297 mm` : "A4 · 210 × 297 mm";
    $("#modalWall").classList.toggle("modal__img--set", !!p.pieces);
    if (p.slug) $("#modalMore").href = "posters/" + p.slug + "/";
    $("#qtyVal").textContent = 1;
    modal.hidden = false; lock(true); $(".modal__close").focus();
    window.ASCENDO_WALL.views($("#modalWall"), id, [id])("wall");
  }
  function closeModal() {
    modal.hidden = true; lock(false);
    if (byId[location.hash.slice(1)]) history.replaceState(null, "", location.pathname + location.search);
    lastFocus && lastFocus.focus && lastFocus.focus();
  }
  $("#qtyMinus").onclick = () => { modalQty = Math.max(1, modalQty - 1); $("#qtyVal").textContent = modalQty; };
  $("#qtyPlus").onclick = () => { modalQty = Math.min(20, modalQty + 1); $("#qtyVal").textContent = modalQty; };
  $("#modalAdd").onclick = () => { add(modalId, modalQty); closeModal(); };
  $$("[data-close]", modal).forEach(b => b.addEventListener("click", closeModal));

  const drawer = $("#drawer"); let step = "cart";
  function openCart() { lastFocus = document.activeElement; drawer.hidden = false; lock(true); goStep(step === "pay" ? "pay" : "cart"); $(".drawer__head .iconbtn").focus(); }
  function closeCart() { drawer.hidden = true; lock(false); lastFocus && lastFocus.focus && lastFocus.focus(); }
  $("#cartBtn").addEventListener("click", openCart);
  $$("[data-close-cart]", drawer).forEach(b => b.addEventListener("click", closeCart));
  document.addEventListener("keydown", e => {
    if (e.key !== "Escape") return;
    if (!modal.hidden) closeModal(); else if (!drawer.hidden) closeCart();
  });

  /* ---------- checkout steps ---------- */
  const form = $("#detailsForm");
  const saved = store.get("ascendo-customer", {});
  Object.entries(saved).forEach(([k, v]) => { if (form.elements[k]) form.elements[k].value = v; });

  function goStep(s) {
    step = s;
    $$("[data-view]", drawer).forEach(v => (v.hidden = v.dataset.view !== s));
    const order = ["cart", "details", "pay"];
    $$("#steps li").forEach(li => li.classList.toggle("is-on", order.indexOf(li.dataset.step) <= order.indexOf(s)));
    $("#backBtn").hidden = s === "cart";
    $("#nextBtn").hidden = s === "pay";
    $("#nextBtn").textContent = s === "cart" ? "Checkout" : "Continue to payment";
    $("#totals").hidden = s === "pay";
    renderCart();
    if (s === "pay") buildPay();
  }
  $("#backBtn").onclick = () => goStep(step === "pay" ? "details" : "cart");
  $("#nextBtn").onclick = () => {
    if (step === "cart") return goStep("details");
    if (step === "details" && validate()) goStep("pay");
  };

  function validate() {
    const f = form.elements, err = $("#formError");
    const data = Object.fromEntries(["name", "phone", "address", "area", "city", "pincode", "landmark"].map(k => [k, f[k].value.trim()]));
    $$("input", form).forEach(i => i.classList.remove("is-bad"));
    let msg = "";
    const bad = k => { f[k].classList.add("is-bad"); if (!msg) f[k].focus(); };
    if (!data.name) { bad("name"); msg = msg || "Please enter your name."; }
    const phone = data.phone.replace(/\D/g, "").replace(/^91(?=\d{10}$)/, "");
    if (!/^[6-9]\d{9}$/.test(phone)) { bad("phone"); msg = msg || "Please enter a valid 10-digit mobile number."; }
    if (!data.address) { bad("address"); msg = msg || "Please enter your house / street."; }
    if (!data.area) { bad("area"); msg = msg || "Please enter your area."; }
    if (!data.city) { bad("city"); msg = msg || "Please enter your city or town."; }
    if (!/^\d{6}$/.test(data.pincode)) { bad("pincode"); msg = msg || "Please enter a 6-digit pincode."; }
    else if (+data.pincode.slice(0, 3) < C.pincodeRange[0] || +data.pincode.slice(0, 3) > C.pincodeRange[1]) { bad("pincode"); msg = msg || "Sorry, we deliver only within Tamil Nadu right now."; }
    else if (C.blockedPincodes.includes(+data.pincode)) { bad("pincode"); msg = msg || "Sorry, we can't deliver to Puducherry or Karaikal pincodes. If your address is in Tamil Nadu, please message us on WhatsApp."; }
    err.textContent = msg; err.hidden = !msg;
    if (!msg) { data.phone = phone; store.set("ascendo-customer", data); }
    return !msg;
  }

  let orderId = store.get("ascendo-order-id", "");
  function newOrderId() {
    const d = new Date(), pad = n => String(n).padStart(2, "0");
    return `ASC-${String(d.getFullYear()).slice(2)}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${Math.random().toString(36).slice(2, 6).toUpperCase()}`;
  }

  function buildPay() {
    const t = totals();
    const sig = JSON.stringify(cart);
    if (!orderId || store.get("ascendo-order-sig", "") !== sig) { orderId = newOrderId(); store.set("ascendo-order-id", orderId); store.set("ascendo-order-sig", sig); }
    $("#orderId").textContent = orderId;
    $("#payAmount").textContent = rs(t.total);
    $("#paySplit").textContent = `Posters ${rs(t.subtotal)} + delivery ${t.delivery ? rs(t.delivery) : "FREE"} · all taxes included`;
    $("#vpa").textContent = C.upiId;
    const upi = `upi://pay?pa=${encodeURIComponent(C.upiId)}&pn=${encodeURIComponent(C.upiName)}&am=${t.total.toFixed(2)}&cu=INR&tn=${encodeURIComponent(orderId)}`;
    $("#upiBtn").href = upi;
    const qrEl = $("#qr");
    if (window.qrcode) {
      const qr = window.qrcode(0, "M"); qr.addData(upi); qr.make();
      qrEl.innerHTML = qr.createSvgTag({ cellSize: 4, margin: 0, scalable: true });
    } else { qrEl.innerHTML = ""; $("#qrWrap").querySelector("p").textContent = "Open this page on your phone to pay by UPI."; }
    $("#cfgWarn").hidden = !isPlaceholder();
    updateWa();
  }
  function updateWa() {
    const t = totals(), c = store.get("ascendo-customer", {});
    const lines = Object.keys(cart).map(id => `• ${orderName(byId[id])} × ${cart[id]}`);
    const utr = $("#utr").value.trim();
    const msg = [
      `*New ASCENDO order* — ${orderId}`,
      "",
      ...lines,
      "",
      `${[t.units ? `Posters: ${t.units}` : "", t.carSets ? `Car sets: ${t.carSets}` : ""].filter(Boolean).join("  |  ")}  |  Subtotal: ${rs(t.subtotal)}${t.save ? ` (saved ${rs(t.save)})` : ""}`,
      `Delivery: ${t.delivery ? rs(t.delivery) : "FREE"}`,
      `*Total paid: ${rs(t.total)}* via UPI${utr ? ` (UTR ${utr})` : ""}`,
      "",
      `*Deliver to:*`,
      c.name, `${c.address}, ${c.area}`, `${c.city} ${c.pincode}`, c.landmark ? `Landmark: ${c.landmark}` : null, `Phone: ${c.phone}`
    ].filter(l => l !== undefined && l !== null).join("\n").replace(/\n{3,}/g, "\n\n");
    $("#waBtn").href = `${waBase}?text=${encodeURIComponent(msg)}`;
  }
  $("#utr").addEventListener("input", updateWa);
  $("#copyVpa").onclick = async () => {
    try { await navigator.clipboard.writeText(C.upiId); toast("UPI ID copied"); } catch { toast("UPI ID: " + C.upiId); }
  };
  $("#waBtn").addEventListener("click", () => {
    // After sending, start a fresh cart next time.
    setTimeout(() => {
      cart = {}; save(); store.set("ascendo-order-id", ""); orderId = "";
      goStep("cart"); closeCart(); toast("Thank you! We'll confirm your order on WhatsApp.");
    }, 800);
  });

  renderCart();

  /* ---------- deep links ---------- */
  // ?cat=motivation|money|trading|cars  -> filter the shop.  #<poster-id> -> open that poster.  #cart -> open the cart.
  const params = new URLSearchParams(location.search);
  if (["motivation", "money", "trading", "cars"].includes(params.get("cat"))) setFilter(params.get("cat"));
  function fromHash() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (byId[h]) openModal(h, true);
    else if (h === "cart") openCart();
  }
  window.addEventListener("hashchange", fromHash);
  fromHash();

  if (isPlaceholder()) console.info("ASCENDO: set whatsappNumber and upiId in js/config.js before going live.");
  /* ---------- image protection: no right-click save, drag or long-press on images ---------- */
  document.addEventListener("contextmenu", (e) => { if (e.target.closest("img")) e.preventDefault(); });
  document.addEventListener("dragstart", (e) => { if (e.target.closest("img")) e.preventDefault(); });
})();
