/* ASCENDO — small script for inner pages (policies, contact, blog). */
(function () {
  "use strict";
  const C = window.ASCENDO_CONFIG || {};
  const $$ = (s) => [...document.querySelectorAll(s)];
  const wa = `https://wa.me/${C.whatsappNumber}`;
  const ig = `https://instagram.com/${C.instagram}`;
  const pretty = (n) => "+" + n.slice(0, 2) + " " + n.slice(2, 7) + " " + n.slice(7);

  $$("[data-whatsapp]").forEach((a) => {
    const msg = a.getAttribute("data-whatsapp");
    a.href = wa + (msg ? "?text=" + encodeURIComponent(msg) : "");
    a.target = "_blank"; a.rel = "noopener";
  });
  $$("[data-instagram]").forEach((a) => { a.href = ig; a.target = "_blank"; a.rel = "noopener"; });
  $$("[data-wa-number]").forEach((el) => (el.textContent = pretty(C.whatsappNumber || "")));
  $$("[data-ig-handle]").forEach((el) => (el.textContent = "@" + C.instagram));
  $$("[data-price]").forEach((el) => (el.textContent = "₹" + C.price));
  $$("[data-bundle]").forEach((el) => (el.textContent = "₹" + C.bundlePrice));
  $$("[data-bundle-qty]").forEach((el) => (el.textContent = C.bundleQty));
  $$("[data-delivery]").forEach((el) => (el.textContent = "₹" + C.delivery));
  $$("[data-free-qty]").forEach((el) => (el.textContent = C.freeDeliveryQty));
  const y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();

  // cart badge (cart itself lives on the home page)
  try {
    const cart = JSON.parse(localStorage.getItem("ascendo-cart") || "{}");
    const n = Object.values(cart).reduce((a, b) => a + b, 0);
    const badge = document.getElementById("cartCount");
    if (badge && n > 0) { badge.textContent = n; badge.hidden = false; }
  } catch (e) {}

  // mobile menu
  const nav = document.getElementById("nav"), btn = document.getElementById("menuBtn");
  if (nav && btn) {
    btn.addEventListener("click", () => { const o = nav.classList.toggle("is-open"); btn.setAttribute("aria-expanded", o); });
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) { nav.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); } });
  }
})();
