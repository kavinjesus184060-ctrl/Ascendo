"""Category pages, the all-posters page, the custom-posters page and one page per poster."""
import json
from layout import page, esc, ICON, SITE, shop_cta, poster_strip
from category_content import CONTENT
from posters_data import POSTERS, BY_SLUG, CATEGORIES, name, url, pieces

PRICE = 149
SET_PRICES = {3: 399, 5: 549}  # split car sets, free delivery; also set setPrices in js/config.js
CHART_SET = 700  # all trading charts together; also set chartSetPrice in js/config.js
WA_ICON = ICON["wa"]

def img(p, size=""):
    return f"/assets/posters/{p['id']}{'-sm' if size == 'sm' else ''}.webp"

def alt(p):
    first = p["about"].split(". ")[0].rstrip(".")
    return f"{full_name(p)}: {first}"

def full_name(p):
    """Burn the Boats poster / M2 car poster / Mustang car poster, set of 3"""
    if p["cat"] != "cars":
        return f"{name(p)} poster"
    return f"{name(p)} car poster" + (f", set of {pieces(p)}" if pieces(p) > 1 else "")

def price_html(p):
    n = pieces(p)
    return f'<span class="price" data-set-price="{n}">₹{SET_PRICES[n]}</span>' if n > 1 else f'<span class="price" data-price>₹{PRICE}</span>'

def card(p, show_cat=True):
    n = pieces(p)
    cat = CATEGORIES[p["cat"]]["label"] + (f" · SET OF {n}" if n > 1 else "")
    pic = f'<img src="{img(p)}" alt="{esc(alt(p))}" loading="lazy" width="720">' if n > 1 else f'<img src="{img(p, "sm")}" alt="{esc(alt(p))}" loading="lazy" width="360" height="504">'
    return f'''<article class="card{" card--set" if n > 1 else ""}">
  <div class="card__media">
    <a class="card__img" href="{url(p)}">{pic}{f'<span class="card__cat">{cat}</span>' if show_cat else ''}</a>
    <button class="card__quick" type="button" data-add-cart="{p['id']}" data-toast="Added “{esc(full_name(p)) if n > 1 else esc(name(p))}”">QUICK ADD <span aria-hidden="true">+</span></button>
  </div>
  <div class="card__body">
    <h3 class="card__title"><a href="{url(p)}">{esc(p['title'])}</a></h3>
    <p class="card__line">{esc(p['line'])}</p>
    <div class="card__foot">{price_html(p)}<span class="card__size">{f"{n} × " if n > 1 else ""}A4</span></div>
  </div>
</article>'''

def wall_box(cats, heading, sub, tabs=False):
    """A room wall with every poster of these categories. js/wall.js fills it in."""
    tabhtml = '<div class="tabs" aria-label="Choose a wall">' + "".join(
        f'<button class="tab{" is-active" if i == 0 else ""}" type="button" data-wall-cat="{c}" aria-pressed="{"true" if i == 0 else "false"}">{CATEGORIES[c]["label"].title()}</button>'
        for i, c in enumerate(cats)) + "</div>" if tabs else ""
    return f'''<div class="wallbox" data-wall-cats="{",".join(cats)}">
      <div class="wallbox__head"><div><h2>{heading}</h2><p>{sub}</p></div>{tabhtml}</div>
      <div class="wall wall--wide"></div>
      <div class="wallpager" hidden><button type="button" data-step="-1" aria-label="Previous wall">←</button><span></span><button type="button" data-step="1" aria-label="Next wall">→</button></div>
    </div>'''

ROOMS = {"motivation": "study", "money": "money", "trading": "trading", "cars": "study"}

def wall_product(p, set3):
    """Poster page picture: on the wall (first view, works without JavaScript), close-up, set of 3."""
    # same numbers as js/wall.js: a 60 x 66.67 cm piece of the 180 x 150 cm room, poster centre 40 cm above the desk
    x, y = (90 - 30) / 180 * 100, (120 - 26.5 - 33.333) / 150 * 100
    left, top = (90 - 10.5) / 180 * 100, (120 - 40 - 14.85) / 150 * 100
    a = esc(alt(p))
    if pieces(p) > 1:
        return wall_product_set(p)
    return f'''<div class="product__img" data-wall-product="{p['id']}" data-wall-set="{",".join(q["id"] for q in set3)}">
        <div class="wall"><div class="wall__cam" style="transform:scale({180 / 60:.4f}) translate(-{x:.4f}%, -{y:.4f}%)"><img class="wall__room" src="/assets/rooms/{ROOMS[p["cat"]]}.webp" alt="" width="1800" height="1500"><button type="button" class="wall__p" data-wp="{p['id']}" style="left:{left:.4f}%;top:{top:.4f}%" aria-label="View {esc(name(p))} up close"><img src="{img(p)}" alt="{a}" width="720" height="1008" fetchpriority="high"></button></div><span class="wall__hint">Tap a poster to see it up close</span></div>
        <div class="wallflat" hidden><img src="{img(p)}" alt="{a}" width="720" height="1008" loading="lazy"></div>
        <div class="wallviews" role="group" aria-label="Choose a view"><button type="button" class="is-active" data-wall-view="wall" aria-pressed="true">On the wall</button><button type="button" data-wall-view="flat" aria-pressed="false">Close-up</button><button type="button" data-wall-view="set" aria-pressed="false">Set of 3</button></div>
      </div>'''

def wall_product_set(p):
    """The same for a split set: 3 or 5 sheets side by side. Numbers as in js/wall.js (sheet gap 1.2 cm, stage 4:3)."""
    n = pieces(p)
    w = n * 22.2 - 1.2
    vw = w + 14
    vh = vw * 3 / 4
    x, y = (90 - vw / 2) / 180 * 100, (120 - 34 - vh / 2) / 150 * 100
    left, top = (90 - w / 2) / 180 * 100, (120 - 40 - 14.85) / 150 * 100
    a = esc(alt(p))
    sheets = "".join(f'<img src="/assets/posters/{p["id"]}-{i + 1}.webp" alt="{a if i == 0 else ""}" width="360" height="509">' for i in range(n))
    return f'''<div class="product__img product__img--set" data-wall-product="{p['id']}">
        <div class="wall"><div class="wall__cam" style="transform:scale({180 / vw:.4f}) translate(-{x:.4f}%, -{y:.4f}%)"><img class="wall__room" src="/assets/rooms/{ROOMS[p["cat"]]}.webp" alt="" width="1800" height="1500"><button type="button" class="wall__p wall__p--set" data-wp="{p['id']}" style="left:{left:.4f}%;top:{top:.4f}%;width:{w / 180 * 100:.4f}%" aria-label="View {esc(name(p))}, set of {n}, up close">{sheets}</button></div><span class="wall__hint">Tap a poster to see it up close</span></div>
        <div class="wallflat" hidden><img src="{img(p)}" alt="{a}" width="720" loading="lazy"></div>
        <div class="wallviews" role="group" aria-label="Choose a view"><button type="button" class="is-active" data-wall-view="wall" aria-pressed="true">On the wall</button><button type="button" data-wall-view="flat" aria-pressed="false">Close-up</button></div>
      </div>'''

def crumbs(items):
    """items: list of (label, path or None)."""
    parts = []
    for label, path in items:
        parts.append(f'<a href="{path}">{esc(label)}</a>' if path else f'<span aria-current="page">{esc(label)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">›</span>'.join(parts) + '</nav>'

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": label, **({"item": SITE + path} if path else {})}
        for i, (label, path) in enumerate(items)]}

def itemlist_ld(posters):
    return {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": SITE + url(p), "name": full_name(p)} for i, p in enumerate(posters)]}

def faq_ld(qas):
    import re, html as _h
    clean = lambda s: _h.unescape(re.sub(r"<[^>]+>", "", s))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in qas]}

def faq_block(qas):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in qas)
    return f'<div class="faq__list catfaq">{items}</div>'

COMMON_FAQ = [
    ("What size are the posters?", "Every ASCENDO poster is A4 (210 × 297 mm), printed in rich full colour and packed flat so it arrives without creases."),
    ("Do they come framed?", "No, posters are sold unframed. Any standard A4 frame fits perfectly. See our <a href=\"/blog/a4-poster-size-guide/\">A4 size guide</a>."),
    ("How much is delivery in Tamil Nadu?", "₹40 for 1–2 posters, and <strong>free</strong> when you order 3 or more. Any 3 posters cost ₹399. See <a href=\"/shipping/\">shipping</a>."),
    ("How do I pay?", "By UPI (GPay, PhonePe, Paytm or any UPI app). Add posters to your cart, pay, then send the order to us on WhatsApp."),
]

# ---------------------------------------------------------------- categories
CAT_COPY = {
    "motivation": dict(
        title="Motivational Posters for Study Room, Gym & Bedroom | ASCENDO",
        desc="Cinematic A4 motivational wall posters for your study room, gym, bedroom and office. ₹149 each, any 3 for ₹399 with free delivery across Tamil Nadu.",
        h1="MOTIVATIONAL POSTERS",
        intro="Cinematic A4 posters about discipline, courage and never giving up. Each design tells one clear story, so your wall pushes you every time you look at it.",
        body="""
<h2>Wall posters that tell a story</h2>
<p>Most motivational posters are a quote on a plain background. Ours are built around a picture you'll remember: a golden fish swimming against the crowd, a boulder finally splitting after hundreds of blows, a shadow climbing a mountain while its owner scrolls a phone. The idea lands in a second, from across the room, every single day.</p>
<h2>Choose by room</h2>
<ul>
  <li><strong>Study room or desk:</strong> <a href="/posters/focus/">Focus.</a>, <a href="/posters/time-wont-wait/">Time Won't Wait.</a> and <a href="/posters/not-by-force/">Not by Force.</a> Calm, sharp reminders to start and stay consistent.</li>
  <li><strong>Gym or workout corner:</strong> <a href="/posters/you-vs-you/">You vs You.</a>, <a href="/posters/no-days-off/">No Days Off.</a> and <a href="/posters/stay-hungry/">Stay Hungry.</a> Built for the last rep.</li>
  <li><strong>Bedroom:</strong> <a href="/posters/who-you-could-be/">Who You Could Be.</a>, <a href="/posters/comfort-is-a-cage/">Comfort Is a Cage.</a> and <a href="/posters/dont-follow-the-crowd/">Don't Follow the Crowd.</a> The first thing you see every morning.</li>
  <li><strong>Comeback season:</strong> <a href="/posters/broken-not-finished/">Broken. Not Finished.</a>, <a href="/posters/pressure-makes-diamonds/">Pressure Makes Diamonds.</a> and <a href="/posters/endure/">Endure.</a></li>
</ul>
<p>Pick any three and they're <strong>₹399 with free delivery</strong> anywhere in Tamil Nadu. Read more ideas in <a href="/blog/motivational-posters-for-study-room/">Motivational Posters for Your Study Room</a>.</p>""",
    ),
    "money": dict(
        title="Money & Hustle Posters for Office & Shop | ASCENDO",
        desc="Money mindset and hustle A4 wall posters for offices, shops, startups and home workspaces. ₹149 each, any 3 for ₹399 with free delivery across Tamil Nadu.",
        h1="MONEY & HUSTLE POSTERS",
        intro="Ambition on your wall. Premium black, gold and bold-colour A4 posters about building, owning and levelling up, for offices, shops and home workspaces.",
        body="""
<h2>For people building something</h2>
<p>These posters are for founders, freelancers, shop owners and anyone with big goals. Instead of luck and shortcuts, they're about the things you control: thinking like an owner, building step by step and letting results do the talking.</p>
<h2>Choose by space</h2>
<ul>
  <li><strong>Office or startup:</strong> <a href="/posters/think-like-an-owner/">Think Like an Owner.</a>, <a href="/posters/plan-build-empire/">Plan. Build. Empire.</a> and <a href="/posters/build-dont-beg/">Build. Don't Beg.</a></li>
  <li><strong>Shop counter or reception:</strong> <a href="/posters/no-elevator-to-wealth/">No Elevator to Wealth.</a> and <a href="/posters/build-on-rock/">Build on Rock.</a> Premium designs that quietly tell customers you mean business.</li>
  <li><strong>Bedroom or home desk:</strong> <a href="/posters/stack-quietly/">Stack Quietly.</a>, <a href="/posters/earn-while-you-sleep/">Earn While You Sleep.</a> and <a href="/posters/start-small/">Start Small.</a></li>
</ul>
<p>Ordering for an office, gym or café? Message us on WhatsApp for bulk orders. More ideas in <a href="/blog/money-mindset-posters-for-workspace/">Money Mindset Posters for Your Workspace</a>.</p>""",
    ),
    "trading": dict(
        title="Trading Chart Posters: Candlestick & Patterns | ASCENDO",
        desc="Clean A4 trading chart posters: candlestick basics, bullish and bearish candles, chart patterns and trends. ₹149 each, or all 6 for ₹700 with free delivery.",
        h1="TRADING CHART POSTERS",
        intro="Clear, accurate A4 reference charts for your trading desk or study wall. Candlesticks, chart patterns and trend basics, with only eight or nine patterns per sheet so the names are easy to read.",
    ),
    "cars": dict(
        title="Car Posters: Split Sets of 3 & 5, Single A4 | ASCENDO",
        desc="Car wall posters in A4: split sets of 3 for ₹399, sets of 5 for ₹549 and single posters for ₹149. Mustang, GT-R, Supra, 911 GT3 RS. Tamil Nadu delivery.",
        h1="CAR POSTERS",
        intro="One car stretched across three or five A4 sheets, or a single poster for a smaller spot. Smoke, neon rain and sunrise roads for bedrooms, gaming setups and garages.",
    ),
}
CAR_NOTE = "Fan-style digital artwork, not official merchandise. ASCENDO is not connected with or approved by any car maker. Car names belong to their owners."
TRADING_NOTE = "For decoration and general learning only. Not investment advice, and no pattern guarantees a result. All prices shown are made up."

def category(cat):
    c, copy = CATEGORIES[cat], CAT_COPY[cat]
    items = [p for p in POSTERS if p["cat"] == cat]
    others = " · ".join(f'<a href="{o["path"]}">{o["name"]} →</a>' for k, o in CATEGORIES.items() if k != cat)
    trading, cars = cat == "trading", cat == "cars"
    setpill = f'<span class="catpill">All {len(items)} charts <span data-chart-set>₹{CHART_SET}</span></span>' if trading else ""
    allset = f'''<div class="setbox">
      <div class="setbox__head">
        <div><p class="eyebrow">THE FULL SET</p><h2>All {len(items)} charts for <span data-chart-set>₹{CHART_SET}</span></h2><p>One of each chart on this page, with free delivery across Tamil Nadu. The price applies automatically in your cart.</p></div>
        <button class="btn btn--gold" type="button" data-add-cart="{",".join(p["id"] for p in items)}" data-toast="Added all {len(items)} charts to your cart">Add all {len(items)} charts</button>
      </div>
    </div>
    <p class="pricenote">{TRADING_NOTE}</p>''' if trading else ""
    pills = f'<span class="catpill">Any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> + free delivery</span>{setpill}'
    count = f'{len(items)} DESIGNS · A4 · <span data-price>₹149</span> EACH'
    grid = f'<div class="grid{" grid--3" if trading else ""}">{"".join(card(p, show_cat=False) for p in items)}</div>'
    if cars:
        by = {n: [p for p in items if pieces(p) == n] for n in (1, 3, 5)}
        count = f'{len(by[3]) + len(by[5])} SPLIT SETS · {len(by[1])} SINGLE POSTERS · A4'
        pills = (f'<span class="catpill">Set of 3 · <span data-set-price="3">₹{SET_PRICES[3]}</span></span><span class="catpill">Set of 5 · <span data-set-price="5">₹{SET_PRICES[5]}</span></span>'
                 '<span class="catpill">Single · <span data-price>₹149</span></span><span class="catpill">Free delivery on every set</span>')
        head = lambda i, h, s: f'<div class="catsection" id="{i}"><div class="catsection__head"><div><h2>{h}</h2><p>{s}</p></div></div>'
        grid = (head("sets-of-3", "SETS OF 3", f'Three A4 sheets, one wide picture, about 65 cm across. <strong><span data-set-price="3">₹{SET_PRICES[3]}</span> with free delivery.</strong>')
                + f'<div class="grid grid--sets">{"".join(card(p, show_cat=False) for p in by[3])}</div></div>'
                + head("sets-of-5", "SETS OF 5", f'Five A4 sheets, about 110 cm across. <strong><span data-set-price="5">₹{SET_PRICES[5]}</span> with free delivery.</strong>')
                + f'<div class="grid grid--sets">{"".join(card(p, show_cat=False) for p in by[5])}</div></div>'
                + head("singles", "SINGLE POSTERS", '<span data-price>₹149</span> each, or <strong>any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> with free delivery.</strong>')
                + f'<div class="grid grid--3">{"".join(card(p, show_cat=False) for p in by[1])}</div></div>'
                + f'<p class="pricenote">{CAR_NOTE}</p>')
    trail = [("Home", "/"), (c["name"], None)]
    extra = CONTENT[cat]
    faqs = extra["faq"] + COMMON_FAQ
    themes_html = "".join(
        f'<div class="theme"><div class="theme__text"><h3>{esc(t)}</h3><p>{esc(txt)}</p></div>'
        f'{poster_strip([(BY_SLUG[s]["id"], BY_SLUG[s]["title"]) for s in slugs])}</div>'
        for t, txt, slugs in extra["themes"])
    body = f'''<section class="pagehero">
  <div class="wrap">
    {crumbs(trail)}
    <p class="eyebrow"><span class="dot"></span> {count}</p>
    <h1>{copy["h1"]}</h1>
    <p class="pagehero__sub">{copy["intro"]}</p>
    <div class="catpills">{pills}<span class="catpill">Pay by UPI</span><span class="catpill">Tamil Nadu delivery</span></div>
  </div>
</section>
<section class="pagebody">
  <div class="wrap">
    {wall_box([cat], "See them on a wall", "Tap any poster to zoom in, then go through them one by one. Shown to A4 scale.")}
    {grid}
    {allset}
    <div class="catswitch">Looking for something else? {others} · <a href="/custom-posters/">Custom posters →</a></div>
    <h2 class="catcopy__h localh">SHOP BY THEME</h2>
    <div class="themes">{themes_html}</div>
    <div class="catcopy">
      <div class="prose">{extra["sections"]}</div>
      <div class="catcopy__side"><h2 class="catcopy__h">Questions</h2>{faq_block(faqs)}</div>
    </div>
    {shop_cta("Open the shop")}
  </div>
</section>'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": c["name"], "url": SITE + c["path"], "description": copy["desc"]},
          itemlist_ld(items), crumbs_ld(trail), faq_ld(faqs)]
    return c["path"], page(path=c["path"], title=copy["title"], desc=copy["desc"], body=body,
                           og_image=img(items[0]), jsonld=ld, wall=True)

def all_posters():
    trail = [("Home", "/"), ("All Posters", None)]
    sections = ""
    for cat in CATEGORIES:
        c = CATEGORIES[cat]
        items = [p for p in POSTERS if p["cat"] == cat]
        sections += f'''<div class="catsection">
      <div class="catsection__head"><h2>{c["name"].upper()}</h2><a href="{c["path"]}">See all {len(items)} →</a></div>
      <div class="grid">{"".join(card(p, show_cat=False) for p in items)}</div>
    </div>'''
    body = f'''<section class="pagehero">
  <div class="wrap">
    {crumbs(trail)}
    <p class="eyebrow"><span class="dot"></span> {len(POSTERS)} ORIGINAL DESIGNS</p>
    <h1>ALL POSTERS</h1>
    <p class="pagehero__sub">Every ASCENDO design in one place: motivational, money mindset, trading chart and car A4 wall posters. Single posters are <span data-price>₹149</span> each or any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> with free delivery across Tamil Nadu. Split car sets have their own price.</p>
  </div>
</section>
<section class="pagebody">
  <div class="wrap">{wall_box(list(CATEGORIES), "See them on a wall", "Pick a wall, then tap any poster to zoom in. Shown to A4 scale.", tabs=True)}{sections}
    <div class="catswitch">Want your own design printed? <a href="/custom-posters/">Custom posters →</a></div>
  </div>
</section>'''
    ld = [itemlist_ld(POSTERS), crumbs_ld(trail)]
    return "/posters/", page(path="/posters/", title="All A4 Wall Posters: Motivation, Money, Cars | ASCENDO",
                             desc=f"Browse all {len(POSTERS)} ASCENDO A4 wall posters: motivational, money, trading chart and car designs. ₹149 each, any 3 for ₹399 with free delivery in Tamil Nadu.",
                             body=body, jsonld=ld, wall=True)

# ---------------------------------------------------------------- custom
def custom():
    trail = [("Home", "/"), ("Custom Posters", None)]
    wa_msg = "Hi ASCENDO! I'd like a custom A4 poster. I'll send my photo / design here. Number of copies: "
    body = f'''<section class="pagehero">
  <div class="wrap">
    {crumbs(trail)}
    <p class="eyebrow"><span class="dot"></span> CUSTOM PRINTS · TAMIL NADU</p>
    <h1>CUSTOM POSTERS</h1>
    <p class="pagehero__sub">Your photo, quote, artwork or goal list, printed as a premium A4 poster and delivered across Tamil Nadu. Same price as our designs: <span data-price>₹149</span> each, or any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> with free delivery.</p>
    <a class="btn btn--wa" href="#" data-whatsapp="{esc(wa_msg)}">{WA_ICON}<span>Start a custom order on WhatsApp</span></a>
  </div>
</section>
<section class="pagebody">
  <div class="wrap">
    <div class="ideagrid">
      <div class="idea"><strong>Photos</strong><span>Family, friends, travel, your pet, your first bike.</span></div>
      <div class="idea"><strong>Quotes &amp; mantras</strong><span>Your own words, a favourite line, a prayer.</span></div>
      <div class="idea"><strong>Goal &amp; vision boards</strong><span>This year's targets, exam timetables, habit trackers.</span></div>
      <div class="idea"><strong>Artwork</strong><span>Your drawings, digital art or AI-generated designs you made.</span></div>
      <div class="idea"><strong>Business walls</strong><span>Company values, gym rules, café menus, your own branding.</span></div>
      <div class="idea"><strong>Gifts</strong><span>Birthdays, anniversaries, farewells and "you've got this" gifts.</span></div>
    </div>

    <div class="catcopy">
      <div class="prose">
        <h2>How it works</h2>
        <ol>
          <li><strong>Send your file on WhatsApp</strong> with how many copies you want.</li>
          <li><strong>We check the quality</strong> and send you a preview of how it will print on A4.</li>
          <li><strong>Approve and pay by UPI.</strong> We print it and pack it flat.</li>
          <li><strong>Delivered to your door</strong> anywhere in Tamil Nadu, usually 2–4 days after you approve in Chennai and 4–7 days elsewhere.</li>
        </ol>
        <h2>Tips for a sharp print</h2>
        <ul>
          <li><strong>Send the original file,</strong> not a screenshot or a WhatsApp-compressed copy. Use "Send as document" in WhatsApp to keep full quality.</li>
          <li><strong>Portrait works best.</strong> A4 is tall (about 5:7). Landscape images get white space or a crop, and we'll show you which.</li>
          <li><strong>Bigger is better:</strong> around 2480 × 3508 pixels is ideal. Most modern phone photos are fine.</li>
          <li><strong>Text designs:</strong> keep words away from the very edges so nothing gets trimmed.</li>
        </ul>
        <h2>What we can't print</h2>
        <p>Please send only photos and designs <strong>you own or have permission to use</strong>. We can't print other brands' logos, film or cartoon characters, celebrity photos or anything hateful, explicit or illegal. If we can't print something, we'll tell you before you pay. See our <a href="/terms/">terms</a>.</p>
      </div>
      <div>
        <h2 class="catcopy__h">Questions</h2>
        {faq_block([
          ("How much does a custom poster cost?", "The same as our designs: ₹149 each, or any 3 for ₹399 with free delivery across Tamil Nadu. 1–2 posters have a ₹40 delivery charge."),
          ("Can I see it before it's printed?", "Yes. We always send a preview on WhatsApp, and we only print after you approve it."),
          ("What if my image is low quality?", "We'll tell you honestly before printing. A blurry or tiny image looks worse on A4, so we may suggest a better file or a smaller design."),
          ("Can I order many copies for my office or event?", "Yes. Message us on WhatsApp with the quantity for a bulk order."),
          ("Can I return a custom poster?", "Custom posters are made just for you, so they can't be returned once approved and printed. Damage in delivery is always replaced. See <a href=\"/refunds/\">refunds</a>."),
        ])}
      </div>
    </div>
    <div class="ctabox">
      <div><p class="ctabox__title">Ready to print your idea?</p><p>Send your photo or design on WhatsApp. We reply Monday to Saturday, 10 AM – 7 PM.</p></div>
      <a class="btn btn--wa" href="#" data-whatsapp="{esc(wa_msg)}">{WA_ICON}<span>Order on WhatsApp</span></a>
    </div>
  </div>
</section>'''
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": "Custom A4 poster printing", "serviceType": "Poster printing",
           "provider": {"@type": "Organization", "name": "ASCENDO", "url": SITE + "/"}, "areaServed": {"@type": "State", "name": "Tamil Nadu"},
           "offers": {"@type": "Offer", "price": str(PRICE), "priceCurrency": "INR"}}, crumbs_ld(trail)]
    return "/custom-posters/", page(path="/custom-posters/", title="Custom Poster Printing, Chennai & Tamil Nadu | ASCENDO",
                                    desc="Print your own photo, quote, artwork or goal board as a premium A4 poster. ₹149 each, any 3 for ₹399 with free delivery across Tamil Nadu. Order on WhatsApp.",
                                    body=body, jsonld=ld)

# ---------------------------------------------------------------- poster pages
def poster(p):
    c = CATEGORIES[p["cat"]]
    n = name(p)
    path = url(p)
    trail = [("Home", "/"), (c["name"], c["path"]), (n, None)]
    pairs = [BY_SLUG[s] for s in p["pairs"]]
    set3 = [p] + pairs[:2]
    trading, cars, count = p["cat"] == "trading", p["cat"] == "cars", pieces(p)
    split, cost = count > 1, SET_PRICES.get(count, PRICE)
    n_charts = sum(x["cat"] == "trading" for x in POSTERS)
    setline = f' <a class="inline" href="{c["path"]}">All {n_charts} trading charts together: <span data-chart-set>₹{CHART_SET}</span></a>' if trading else ""
    line = esc(p["line"]) if trading or cars else f'“{esc(p["line"])}”'
    chips = "".join(f'<span class="tagchip">{esc(b)}</span>' for b in p["best_for"])
    wa_msg = f'Hi ASCENDO! I\'d like to order the {"%s car poster (set of %d)" % (n, count) if split else f'"{n}" A4 poster'}.'
    offer = f'<span data-set-price="{count}">₹{cost}</span> <small>· {count} A4 sheets + free delivery</small>' if split else '<span data-price>₹149</span> <small>· Any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> + free delivery</small>'
    note = "Price includes all taxes and delivery in Tamil Nadu. Split sets have their own price, so they are not part of the any 3 offer." if split else f'Price includes all taxes. Delivery is <span data-delivery>₹40</span> for 1–2 posters, free on <span data-free-qty>3</span>+.{setline}'
    size = f"{count} sheets, each A4 · about {round((count * 22.2 - 1.2) / 5) * 5} × 30 cm together" if split else "A4 · 210 × 297 mm"
    deliv = 'Anywhere in Tamil Nadu · free' if split else 'Anywhere in Tamil Nadu · <span data-delivery>₹40</span>, free on 3+ posters'
    set3box = "" if split else f'''<div class="setbox">
      <div class="setbox__head">
        <div><p class="eyebrow">COMPLETE THE WALL</p><h2>Make it a set of 3</h2><p>{"This chart with two that go well beside it" if trading else "This poster with two that match its mood"}: <strong><span data-bundle>₹399</span> for all three</strong>, with free delivery across Tamil Nadu.</p></div>
        <button class="btn btn--gold" type="button" data-add-cart="{",".join(x["id"] for x in set3)}" data-toast="Added the set of 3 to your cart">Add this set of 3</button>
      </div>
      <div class="setbox__row">{"".join(f'<a class="minicard" href="{url(x)}"><img src="{img(x, "sm")}" alt="{esc(alt(x))}" loading="lazy" width="360" height="504"><span>{esc(x["title"])}</span></a>' for x in set3)}</div>
    </div>'''
    heading = "How to use this chart" if trading else "The story" if cars else "What it means"
    disclaimer = TRADING_NOTE if trading else CAR_NOTE if cars else ""
    noun = f"Car Poster Set of {count}" if split else "Car Poster" if cars else "Poster"
    body = f'''<section class="product{" product--set" if split else ""}">
  <div class="wrap">
    {crumbs(trail)}
    <div class="product__grid">
      {wall_product(p, set3)}
      <div class="product__info">
        <p class="eyebrow"><a href="{c["path"]}">{c["label"]} POSTER</a></p>
        <h1>{esc(n)} <span>{noun}</span></h1>
        <p class="product__line">{line}</p>
        <p class="product__price">{offer}</p>
        <p class="pricenote">{note}</p>
        <div class="product__btns">
          <button class="btn btn--gold" type="button" data-add-cart="{p['id']}" data-toast="Added “{esc(n)}” to your cart">Add to cart</button>
          <a class="btn btn--wa" href="#" data-whatsapp="{esc(wa_msg)}">{WA_ICON}<span>Order on WhatsApp</span></a>
        </div>
        <ul class="speclist">
          <li>{size}</li>
          <li>Premium full-colour print</li>
          <li>Unframed · packed flat</li>
          <li>Delivery across Tamil Nadu</li>
        </ul>
        <p class="product__about">{esc(p["about"])}</p>
      </div>
    </div>
  </div>
</section>
<section class="pagebody pagebody--tight">
  <div class="wrap">
    <div class="detailgrid">
      <div class="prose">
        <h2>{heading}</h2>
        <p>{esc(p["meaning"])}</p>
        <h2>Perfect for</h2>
        <div class="tagchips">{chips}</div>
        {f"<p>{disclaimer}</p>" if disclaimer else ""}
      </div>
      <dl class="facts">
        <dt>Collection</dt><dd><a href="{c["path"]}">{c["name"]}</a></dd>
        <dt>Style</dt><dd>{esc(p["style"])}</dd>
        <dt>Colours</dt><dd>{esc(p["palette"])}</dd>
        <dt>Size</dt><dd>{size if split else "A4 (210 × 297 mm / 8.3 × 11.7 in)"}</dd>
        <dt>Quantity</dt><dd>{f"1 set ({count} A4 sheets)" if split else "1 poster"}</dd>
        <dt>MRP</dt><dd>{price_html(p).replace(' class="price"', "")}, including all taxes</dd>
        <dt>Made in</dt><dd>India</dd>
        <dt>Frame</dt><dd>{"Unframed, each sheet fits any A4 frame" if split else "Unframed, fits any A4 frame"}</dd>
        <dt>Delivery</dt><dd>{deliv} · <a href="/shipping/">details</a></dd>
        <dt>Replacement</dt><dd>Damaged, faulty or not as shown? Free replacement or refund · <a href="/refunds/">details</a></dd>
      </dl>
    </div>

    {set3box}

    <h2 class="catcopy__h">You may also like</h2>
    <div class="grid {"grid--sets" if split else "grid--3"}">{"".join(card(x) for x in pairs[:2 if split else 3])}</div>
  </div>
</section>'''
    desc = f'{n} A4 wall poster: {p["about"].split(". ")[0].rstrip(".")}. ₹{PRICE}, any 3 for ₹399 with free delivery across Tamil Nadu.'
    if len(desc) > 160:
        desc = f'{n} A4 {c["short"].lower()} poster. {p["line"]} ₹{PRICE}, any 3 for ₹399 + free delivery across Tamil Nadu.'
    if cars:
        desc = f'{n} car poster{f", split set of {count} A4 sheets" if split else " in A4"}. {p["line"]} ₹{cost}' + (" with free delivery across Tamil Nadu." if split else ", any 3 for ₹399 with free delivery across Tamil Nadu.")
    product_ld = {
        "@context": "https://schema.org", "@type": "Product",
        "name": f"{n} {noun}", "image": [SITE + img(p)],
        "description": f'{p["about"]} {p["meaning"]}',
        "sku": f"ASC-{p['slug']}", "brand": {"@type": "Brand", "name": "ASCENDO"},
        "category": c["name"], "size": f"{count} x A4" if split else "A4", "color": p["palette"],
        "offers": {"@type": "Offer", "url": SITE + path, "priceCurrency": "INR", "price": str(cost),
                   "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition",
                   "seller": {"@type": "Organization", "name": "ASCENDO"}},
    }
    title = f"{n} {noun} | A4 Wall Art | ASCENDO"
    if len(title) > 60:
        title = f"{n} {noun} | ASCENDO"
    return path, page(path=path, title=title, desc=desc, body=body, og_image=img(p), og_type="product",
                      jsonld=[product_ld, crumbs_ld(trail)], wall=True)

# ---------------------------------------------------------------- shop data
def posters_js():
    rows = []
    for p in POSTERS:
        d = {k: p[k] for k in ("id", "slug", "title", "line", "cat")}
        if pieces(p) > 1:
            d["pieces"] = pieces(p)
        if p.get("featured"):
            d["featured"] = True
        rows.append("  " + json.dumps(d, ensure_ascii=False))
    return ("/* ASCENDO poster list for the shop. GENERATED by _src/build_pages.py from _src/posters_data.py.\n"
            "   Don't edit by hand: edit _src/posters_data.py and rebuild. */\n"
            "window.ASCENDO_POSTERS = [\n" + ",\n".join(rows) + "\n];\n")
