"""Shared layout for ASCENDO inner pages (policies, contact, blog).
Run `python _src/build_pages.py` from the website folder to regenerate the pages."""
import html, json

SITE = "https://ascendoposters.in"
UPDATED = "29 December 2026"
UPDATED_ISO = "2026-12-29"  # sitemap date
from business import CERT_READY, CERT_PATH
CERT_LINK = f'<a href="{CERT_PATH}">Dark pattern self-audit certificate</a>' if CERT_READY else ""
ASSET_V = "2026123101"  # bump this (and the ?v= in index.html) after changing css/ or js/ so phones load the new files

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='8' "
           "fill='%230A0A0A'/%3E%3Cpath d='M20 6 L34 34 H27 L20 19.5 L13 34 H6 Z' fill='%23F2E8D5'/%3E%3Cpath d='M20 6 L24 14 H16 Z' fill='%23E8B04B'/%3E%3C/svg%3E")

ICON = {
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14l-1.2 12.1a2 2 0 0 1-2 1.9H8.2a2 2 0 0 1-2-1.9Z"/><path d="M9 7V6a3 3 0 0 1 6 0v1"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12Z"/></svg>',
}

def esc(s):
    return html.escape(s, quote=True)

def header():
    return f'''<div class="offerbar">
  <p><strong>OFFER</strong> · ANY <span data-bundle-qty>3</span> POSTERS <span data-bundle>₹399</span> + FREE DELIVERY <a href="/#shop">SHOP NOW →</a></p>
</div>
<header class="header" id="top">
  <div class="header__inner wrap">
    <a href="/" class="logo" aria-label="ASCENDO home">
      <img class="logo__img" src="/assets/logo.webp" alt="ASCENDO" width="800" height="110">
    </a>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="/motivational-posters/">Motivation</a>
      <a href="/money-posters/">Money</a>
      <a href="/trading-chart-posters/">Trading</a>
      <a href="/car-posters/">Cars</a>
      <a href="/posters/">All Posters</a>
      <a href="/custom-posters/">Custom</a>
      <a href="/blog/">Blog</a>
      <a href="/contact/">Contact</a>
    </nav>
    <div class="header__actions">
      <a class="iconbtn" href="/#shop" aria-label="Search posters">{ICON["search"]}</a>
      <a class="iconbtn cartbtn" href="/#cart" aria-label="Open cart">{ICON["bag"]}<span class="cartbtn__count" id="cartCount" hidden>0</span></a>
      <button class="iconbtn menubtn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="nav">{ICON["menu"]}</button>
    </div>
  </div>
</header>'''

def footer():
    return '''<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <p class="footer__word"><img src="/assets/logo.webp" alt="ASCENDO" width="800" height="110" loading="lazy"></p>
        <p class="footer__tag">RISE ABOVE.</p>
        <p class="footer__desc">Motivational, money mindset, trading chart, car &amp; custom A4 wall posters. Made for people who want more. Chennai, India.</p>
      </div>
      <div class="footer__cols footer__cols--4">
        <div><h4>Shop</h4><a href="/motivational-posters/">Motivational posters</a><a href="/money-posters/">Money posters</a><a href="/trading-chart-posters/">Trading charts</a><a href="/car-posters/">Car posters</a><a href="/custom-posters/">Custom posters</a><a href="/posters/">All posters</a></div>
        <div><h4>Help</h4><a href="/#how">How to order</a><a href="/wall-posters-chennai/">Wall posters in Chennai</a><a href="/shipping/">Shipping</a><a href="/refunds/">Refunds &amp; replacement</a><a href="/contact/">Contact us</a></div>
        <div><h4>Company</h4><a href="/blog/">Blog</a><a href="/privacy/">Privacy policy</a><a href="/terms/">Terms of service</a><a href="/terms/#grievance">Complaints &amp; grievance officer</a>{CERT_LINK}</div>
        <div><h4>Follow</h4><a href="#" data-instagram>Instagram</a><a href="#" data-whatsapp>WhatsApp</a></div>
      </div>
    </div>
    <div class="footer__pay">
      <span class="footer__label">SECURE PAYMENTS</span>
      <span class="chip">UPI</span><span class="chip">GPay</span><span class="chip">PhonePe</span><span class="chip">Paytm</span><span class="chip">BHIM</span>
    </div>
    <p class="footer__copy">© <span id="year">2026</span> ASCENDO · ascendoposters.in · All poster designs and images are copyrighted. Copying, reproducing or reselling them is not allowed. <a href="/terms/#ip">Terms</a></p>
  </div>
</footer>'''.replace("{CERT_LINK}", CERT_LINK)

def page(*, path, title, desc, body, og_image="/assets/posters/dont-follow-the-crowd.webp", jsonld=None, og_type="website", wall=False):
    url = SITE + path
    ld = ""
    walljs = "".join(f'\n<script src="/js/{f}.js?v={ASSET_V}" defer></script>' for f in ("posters", "wall")) if wall else ""
    if jsonld:
        ld = '\n  <script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#0A0A0A">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}{og_image}">
  <meta property="og:type" content="{og_type}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="/assets/brand/icon-48.png">
  <link rel="apple-touch-icon" href="/assets/brand/icon-180.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/style.css?v={ASSET_V}">{ld}
</head>
<body>
{header()}
<main>
{body}
</main>
{footer()}
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<script src="/js/config.js?v={ASSET_V}" defer></script>
<script src="/js/page.js?v={ASSET_V}" defer></script>{walljs}
</body>
</html>
'''

def legal(*, path, eyebrow, h1, intro, sections, title, desc):
    toc = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
    secs = "".join(f'<section id="{sid}"><h2>{h}</h2>{content}</section>' for sid, h, content in sections)
    body = f'''<section class="pagehero">
  <div class="wrap">
    <p class="eyebrow"><span class="dot"></span> {esc(eyebrow)}</p>
    <h1>{h1}</h1>
    <p class="pagehero__sub">{intro}</p>
    <p class="pagehero__meta">Last updated: {UPDATED}</p>
  </div>
</section>
<section class="pagebody">
  <div class="wrap pagebody__grid">
    <aside class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></aside>
    <article class="prose">{secs}
      <div class="helpbox">
        <p><strong>Questions?</strong> <a href="#" data-whatsapp="Hi ASCENDO! I have a question.">Message us on WhatsApp</a>. We reply Monday to Saturday, 10 AM – 7 PM.</p>
        <a class="btn btn--wa" href="#" data-whatsapp="Hi ASCENDO! I have a question.">{ICON["wa"]}<span>Chat on WhatsApp</span></a>
      </div>
    </article>
  </div>
</section>'''
    return page(path=path, title=title, desc=desc, body=body)

def poster_strip(ids_titles):
    from posters_data import BY_ID
    cards = "".join(
        f'<a class="minicard{" minicard--set" if BY_ID[pid].get("pieces") else ""}" href="/posters/{BY_ID[pid]["slug"]}/"><img src="/assets/posters/{pid}{"" if BY_ID[pid].get("pieces") else "-sm"}.webp" alt="{esc(t)} poster" loading="lazy" width="360"{"" if BY_ID[pid].get("pieces") else " height=504"}><span>{esc(t)}</span></a>'
        for pid, t in ids_titles)
    return f'<div class="ministrip">{cards}</div>'

def shop_cta(text="Shop all posters"):
    return f'''<div class="ctabox">
  <div>
    <p class="ctabox__title">Build your wall with ASCENDO</p>
    <p>Premium A4 posters, <span data-price>₹149</span> each, or any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> with free delivery across Tamil Nadu. Pay by UPI, order on WhatsApp.</p>
  </div>
  <a class="btn btn--gold" href="/#shop">{esc(text)}</a>
</div>'''
