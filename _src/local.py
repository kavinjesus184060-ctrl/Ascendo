"""Local landing page: Wall Posters in Chennai (/wall-posters-chennai/)."""
from layout import page, esc, ICON, SITE
from catalog import card, crumbs, crumbs_ld, faq_block, img
from posters_data import BY_SLUG, CATEGORIES

PATH = "/wall-posters-chennai/"

TOP_PICKS = ["dont-follow-the-crowd", "think-like-an-owner", "keep-hammering", "you-vs-you",
             "focus", "stay-hungry", "burn-the-boats", "plan-build-empire"]

AREAS = {
    "South Chennai": ["Velachery", "Adyar", "Besant Nagar", "Thiruvanmiyur", "Mylapore", "Guindy", "Saidapet",
                      "Medavakkam", "Pallikaranai", "Tambaram", "Chromepet", "Pallavaram"],
    "OMR & ECR": ["Perungudi", "Thoraipakkam", "Sholinganallur", "Navalur", "Kelambakkam", "ECR"],
    "Central Chennai": ["T. Nagar", "Nungambakkam", "Egmore", "Kilpauk", "Royapettah", "Triplicane", "West Mambalam", "Kodambakkam"],
    "West Chennai": ["Anna Nagar", "K.K. Nagar", "Ashok Nagar", "Vadapalani", "Porur", "Valasaravakkam", "Mogappair", "Ambattur", "Avadi"],
    "North Chennai": ["Perambur", "Kolathur", "Madhavaram", "Tondiarpet", "Washermanpet"],
}

FAQ = [
    ("Do you have a poster shop in Chennai I can visit?",
     "We're an online store, so there's no walk-in shop. You order on the website or WhatsApp, pay by UPI, and we deliver to your door anywhere in Chennai."),
    ("How fast is delivery in Chennai?",
     "Most orders arrive 2–4 days after your payment is confirmed. We'll share the dispatch date with you on WhatsApp."),
    ("How much does delivery cost?",
     "₹40 for 1–2 posters, and free when you order 3 or more. Any 3 posters cost ₹399 in total."),
    ("Which areas do you deliver to?",
     "All of Chennai and nearby areas with pincodes starting 600, 601, 602 or 603, from Tambaram and OMR to Anna Nagar, Avadi and Perambur. We also deliver everywhere else in Tamil Nadu."),
    ("Do you offer cash on delivery?",
     "Not at the moment. We take UPI payments (GPay, PhonePe, Paytm and others) before dispatch, so we can keep prices low."),
    ("Can you print my own photo or design?",
     "Yes. Custom A4 posters are the same price. Send your file on WhatsApp and we'll share a preview before printing. See <a href=\"/custom-posters/\">custom posters</a>."),
    ("Do you take bulk orders for offices, gyms or coaching centres?",
     "Yes. Message us on WhatsApp with the quantity and the designs you like, and we'll arrange it."),
]

def chennai():
    trail = [("Home", "/"), ("Wall Posters in Chennai", None)]
    picks = "".join(card(BY_SLUG[s]) for s in TOP_PICKS)
    areas = "".join(
        f'<div class="areagroup"><h3>{esc(zone)}</h3><div class="tagchips">{"".join(f"<span class=tagchip>{esc(a)}</span>" for a in names)}</div></div>'
        for zone, names in AREAS.items())
    cats = f'''<div class="ideagrid ideagrid--links">
      <a class="idea" href="{CATEGORIES["motivation"]["path"]}"><strong>Motivational posters →</strong><span>Discipline, courage and never giving up. For study rooms, gyms and bedrooms.</span></a>
      <a class="idea" href="{CATEGORIES["money"]["path"]}"><strong>Money &amp; hustle posters →</strong><span>Ambition, ownership and building. For offices, shops and workspaces.</span></a>
      <a class="idea" href="{CATEGORIES["trading"]["path"]}"><strong>Trading chart posters →</strong><span>Candlesticks, chart patterns and trend basics. For trading desks and study walls.</span></a>
      <a class="idea" href="{CATEGORIES["cars"]["path"]}"><strong>Car posters →</strong><span>Split sets of 3 and 5 sheets, plus single A4 posters. For bedrooms, gaming setups and garages.</span></a>
      <a class="idea" href="/custom-posters/"><strong>Custom posters →</strong><span>Your photo, quote or artwork printed on A4, at the same price.</span></a>
    </div>'''
    wa_msg = "Hi ASCENDO! I'd like to order wall posters in Chennai."
    body = f'''<section class="pagehero">
  <div class="wrap">
    {crumbs(trail)}
    <p class="eyebrow"><span class="dot"></span> CHENNAI · DOOR DELIVERY IN 2–4 DAYS</p>
    <h1>WALL POSTERS<br>IN CHENNAI</h1>
    <p class="pagehero__sub">Premium A4 wall posters from a Chennai poster brand, delivered to your door anywhere in the city. <span data-price>₹149</span> each, or any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> with free delivery. Order online, pay by UPI.</p>
    <div class="catpills"><span class="catpill">Any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span> + free delivery</span><span class="catpill">Pincodes 600–603</span><span class="catpill">Pay by UPI</span><span class="catpill">Packed flat</span></div>
    <div class="herobtns">
      <a class="btn btn--gold" href="/#shop">Shop all posters</a>
      <a class="btn btn--wa" href="#" data-whatsapp="{esc(wa_msg)}">{ICON["wa"]}<span>Order on WhatsApp</span></a>
    </div>
  </div>
</section>
<section class="pagebody">
  <div class="wrap">
    <div class="catsection__head"><h2>OUR TOP PICKS</h2><a href="/posters/">See all 36 →</a></div>
    <div class="grid">{picks}</div>

    <h2 class="catcopy__h localh">SHOP BY COLLECTION</h2>
    {cats}

    <div class="catcopy">
      <div class="prose">
        <h2>Delivered across Chennai</h2>
        <p>We deliver to <strong>every pincode starting 600, 601, 602 and 603</strong>. That covers the whole city and nearby areas, including:</p>
        <div class="areas">{areas}</div>
        <p>Outside Chennai? We deliver <strong>everywhere else in Tamil Nadu</strong> too, at the same price, usually in 4–7 days. See our <a href="/shipping/">shipping page</a>.</p>
      </div>
      <div>
        <h2 class="catcopy__h">Delivery charges</h2>
        <div class="prose">
          <table>
            <thead><tr><th>Order</th><th>Price</th><th>Delivery</th></tr></thead>
            <tbody>
              <tr><td>1 poster</td><td><span data-price>₹149</span></td><td><span data-delivery>₹40</span></td></tr>
              <tr><td>2 posters</td><td>₹298</td><td><span data-delivery>₹40</span></td></tr>
              <tr><td><strong>3 posters</strong></td><td><strong><span data-bundle>₹399</span></strong></td><td><strong>FREE</strong></td></tr>
              <tr><td>4+ posters</td><td>₹399 per 3 + <span data-price>₹149</span> each extra</td><td><strong>FREE</strong></td></tr>
            </tbody>
          </table>
          <p>Most orders reach you <strong>2–4 days</strong> after payment is confirmed. Full details on our <a href="/shipping/">shipping page</a>.</p>
        </div>
      </div>
    </div>

    <div class="catcopy">
      <div class="prose">
        <h2>Why Chennai orders from ASCENDO</h2>
        <ul>
          <li><strong>Original designs you won't find in street shops.</strong> Every poster is designed by us around one clear story, not a stock quote on a plain background.</li>
          <li><strong>No trip across the city.</strong> Skip the traffic to the poster stalls. Order from your phone and we bring it to your door.</li>
          <li><strong>Premium A4 prints, packed flat.</strong> Rich colour, no folds, no tubes, no creases.</li>
          <li><strong>Simple, honest pricing.</strong> <span data-price>₹149</span> per poster, any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span>, free delivery on 3+. No hidden charges.</li>
          <li><strong>Local support.</strong> We're in Chennai and reply on WhatsApp Monday to Saturday, 10 AM – 7 PM. Damaged in delivery? We replace it free.</li>
        </ul>
        <h2>Made for Chennai rooms</h2>
        <p>Living in a rented flat, PG or hostel? A4 posters are light enough for removable strips, so you don't need to drill. During the monsoon months, Chennai's humidity can loosen tape and make paper wavy, so a simple A4 frame keeps your poster flat and protected. Read our guide: <a href="/blog/decorate-room-with-posters-on-a-budget-chennai/">How to decorate your room with posters on a budget</a>.</p>
        <h2>For homes, offices and businesses</h2>
        <p>Students decorate study rooms and hostel walls, professionals pick posters for home offices, and businesses order sets for offices, gyms, cafés and coaching centres. For bulk orders or your own designs, message us on WhatsApp.</p>
      </div>
      <div>
        <h2 class="catcopy__h">Questions</h2>
        {faq_block(FAQ)}
      </div>
    </div>

    <div class="ctabox">
      <div><p class="ctabox__title">Your next wall, delivered in Chennai</p><p>Pick any 3 posters for <span data-bundle>₹399</span> with free delivery, or start with one for <span data-price>₹149</span>.</p></div>
      <a class="btn btn--gold" href="/#shop">Shop all posters</a>
    </div>
  </div>
</section>'''
    store_ld = {
        "@context": "https://schema.org", "@type": "OnlineStore", "name": "ASCENDO",
        "url": SITE + "/", "logo": SITE + "/assets/brand/icon-180.png",
        "description": "Premium A4 motivational, money mindset and custom wall posters, delivered across Tamil Nadu.",
        "areaServed": {"@type": "State", "name": "Tamil Nadu"},
        "contactPoint": {"@type": "ContactPoint", "telephone": "+91-70102-66975", "contactType": "customer service",
                         "areaServed": "IN", "hoursAvailable": {"@type": "OpeningHoursSpecification",
                         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                         "opens": "10:00", "closes": "19:00"}},
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace('<a href="/custom-posters/">', "").replace("</a>", "")}}
        for q, a in FAQ]}
    return PATH, page(
        path=PATH,
        title="Wall Posters in Chennai, Delivered to Your Door | ASCENDO",
        desc="Buy premium A4 wall posters in Chennai: motivational, money and custom designs. ₹149 each, any 3 for ₹399 with free delivery across Chennai in 2–4 days.",
        body=body, og_image=img(BY_SLUG["dont-follow-the-crowd"]),
        jsonld=[store_ld, faq_ld, crumbs_ld(trail)])
