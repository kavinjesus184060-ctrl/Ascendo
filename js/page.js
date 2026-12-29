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
  $$("[data-chart-set]").forEach((el) => (el.textContent = "₹" + C.chartSetPrice));
  $$("[data-set-price]").forEach((el) => (el.textContent = "₹" + C.setPrices[el.dataset.setPrice]));
  $$("[data-delivery]").forEach((el) => (el.textContent = "₹" + C.delivery));
  $$("[data-free-qty]").forEach((el) => (el.textContent = C.freeDeliveryQty));
  const y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();

  // cart (the cart drawer itself lives on the home page at /#cart)
  const readCart = () => { try { return JSON.parse(localStorage.getItem("ascendo-cart") || "{}"); } catch (e) { return {}; } };
  const badge = () => {
    const n = Object.values(readCart()).reduce((a, b) => a + b, 0);
    const el = document.getElementById("cartCount");
    if (el) { el.textContent = n; el.hidden = n === 0; }
  };
  badge();

  let toastTimer;
  function toast(msg) {
    const el = document.getElementById("toast"); if (!el) return;
    el.innerHTML = "";
    const span = document.createElement("span"); span.textContent = msg;
    const link = document.createElement("a"); link.href = "/#cart"; link.textContent = "View cart"; link.className = "toast__link";
    el.append(span, link); el.hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => (el.hidden = true), 3200);
  }

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-add-cart]"); if (!b) return;
    e.preventDefault();
    const cart = readCart();
    b.getAttribute("data-add-cart").split(",").forEach((id) => { cart[id] = Math.min((cart[id] || 0) + 1, 20); });
    try { localStorage.setItem("ascendo-cart", JSON.stringify(cart)); } catch (err) {}
    badge();
    toast(b.getAttribute("data-toast") || "Added to your cart");
  });

  // mobile menu
  const nav = document.getElementById("nav"), btn = document.getElementById("menuBtn");
  if (nav && btn) {
    btn.addEventListener("click", () => { const o = nav.classList.toggle("is-open"); btn.setAttribute("aria-expanded", o); });
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) { nav.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); } });
  }
  /* ---------- image protection: no right-click save, drag or long-press on images ---------- */
  document.addEventListener("contextmenu", (e) => { if (e.target.closest("img")) e.preventDefault(); });
  document.addEventListener("dragstart", (e) => { if (e.target.closest("img")) e.preventDefault(); });
})();
