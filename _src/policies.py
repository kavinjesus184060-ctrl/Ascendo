"""Policy + contact page content. Edit the wording here, then run build_pages.py."""
from layout import legal, page, esc, ICON, SITE
from business import LEGAL_NAME, ADDRESS, EMAIL, AUDIT_APPROVED_ON

def shipping():
    return legal(
        path="/shipping/", eyebrow="HELP · SHIPPING", h1="SHIPPING &amp; DELIVERY",
        title="Shipping & Delivery Policy, Tamil Nadu | ASCENDO Posters",
        desc="Where ASCENDO delivers in Tamil Nadu, delivery charges, free delivery on 3+ posters, delivery times and packaging.",
        intro="Everything about how your posters reach you: where we deliver, how much it costs and how long it takes.",
        sections=[
            ("area", "Where we deliver", """
<p>We deliver <strong>anywhere in Tamil Nadu</strong>, from Chennai to Coimbatore, Madurai, Tiruchirappalli, Salem, Tirunelveli, Kanniyakumari and every town and village in between. Our checkout accepts pincodes starting <strong>600 to 643</strong>, except Puducherry and Karaikal pincodes. A few of those are shared with nearby Tamil Nadu villages, so if yours is blocked and your address is in Tamil Nadu, message us on WhatsApp.</p>
<p>In Chennai? See our <a href="/wall-posters-chennai/">Wall Posters in Chennai</a> page. Outside Tamil Nadu, including Puducherry and Karaikal? We're not shipping there yet. Message us on WhatsApp and we'll let you know as soon as we expand.</p>"""),
            ("charges", "Delivery charges", """
<table>
  <thead><tr><th>Order</th><th>Delivery charge</th></tr></thead>
  <tbody>
    <tr><td>1–2 posters</td><td><span data-delivery>₹40</span></td></tr>
    <tr><td><span data-free-qty>3</span> or more posters</td><td><strong>FREE</strong></td></tr>
    <tr><td>Any order with a split car set (3 or 5 sheets)</td><td><strong>FREE</strong></td></tr>
  </tbody>
</table>
<p>The charge is the same everywhere in Tamil Nadu, and it's shown in your cart before you pay. There are no hidden fees.</p>"""),
            ("time", "Processing &amp; delivery time", """
<ul>
  <li><strong>Payment confirmation:</strong> after you pay by UPI and send your order on WhatsApp, we check the payment and confirm your order.</li>
  <li><strong>Printing &amp; packing:</strong> usually within 1–2 days of confirmation.</li>
  <li><strong>Delivery:</strong> most orders arrive <strong>2–4 days after payment is confirmed in Chennai</strong>, and <strong>4–7 days in the rest of Tamil Nadu</strong>.</li>
  <li><strong>Custom posters:</strong> allow about one extra day, because we send you a preview to approve before printing.</li>
</ul>
<p>Times can be longer during festivals, heavy rain or other events outside our control. If there's a delay, we'll tell you on WhatsApp.</p>"""),
            ("packing", "Packaging", """
<p>Every poster is packed <strong>flat</strong> with protective backing so it reaches you without folds or creases. We never roll or fold posters.</p>"""),
            ("updates", "Order updates", """
<p>We send updates on WhatsApp to the number you gave at checkout: order confirmed, dispatched and delivered. If you have a question about your order, message us with your <strong>order ID</strong> (for example <code>ASC-261202-AB12</code>).</p>"""),
            ("failed", "Wrong address or missed delivery", """
<p>Please double-check your address, pincode and phone number at checkout. If the delivery partner can't reach you or the address is incorrect, we'll contact you to arrange a new time. A second delivery attempt may cost the delivery charge again.</p>"""),
        ])

def refunds():
    return legal(
        path="/refunds/", eyebrow="HELP · REFUNDS", h1="REFUNDS &amp; REPLACEMENT",
        title="Refund & Replacement Policy | ASCENDO Posters",
        desc="ASCENDO replaces posters damaged in delivery or printed wrongly. How to report a problem, cancellations and refunds to UPI.",
        intro="If something's wrong with your order, we'll make it right. Here's exactly how it works.",
        sections=[
            ("damaged", "Damaged, wrong or faulty posters", """
<p>If your poster arrives <strong>damaged</strong>, you receive the <strong>wrong design</strong>, there's a clear <strong>printing defect</strong>, or it's <strong>not what we showed or agreed</strong>, we'll send a <strong>free replacement</strong>.</p>
<ol>
  <li>Message us on WhatsApp, <strong>within 48 hours of delivery</strong> if you can. It helps us claim from the courier. If you find a real problem later, still tell us.</li>
  <li>Share your <strong>order ID</strong> and clear <strong>photos</strong> of the poster and the packaging.</li>
  <li>We'll confirm and send the replacement at no extra cost. If we can't replace it, or you'd rather not have a replacement, we'll refund the amount you paid for that poster.</li>
</ol>
<p>If we ask for the poster back, <strong>we pay the return shipping</strong>. You never pay to return a damaged, wrong or faulty poster.</p>"""),
            ("late", "Late delivery", """
<p>If your order arrives later than the delivery time we gave you, you can <strong>refuse it or return it for a full refund</strong>, including delivery. This doesn't apply when the delay was caused by something outside our control, such as a flood, a strike or a government restriction. We'll tell you on WhatsApp if that happens.</p>"""),
            ("change", "Change of mind", """
<p>Because each poster is printed for your order, we <strong>can't accept returns or give refunds for change of mind</strong> once an order has been dispatched. Please check your designs and quantities before paying.</p>"""),
            ("cancel", "Cancelling an order", """
<ul>
  <li><strong>Before dispatch:</strong> message us on WhatsApp and we'll cancel and give you a <strong>full refund</strong>. There's no cancellation charge.</li>
  <li><strong>After dispatch:</strong> the order can't be cancelled.</li>
</ul>"""),
            ("custom", "Custom posters", """
<p>Custom posters are made just for you. Once you've <strong>approved the preview</strong> and we've printed it, we can't refund or cancel it. This doesn't apply if the poster is damaged, faulty, late or different from the preview you approved. Then the same replacement and refund rules above apply.</p>
<p>Image quality depends on the file you send. We'll warn you if your image looks too small or blurry before printing.</p>"""),
            ("colour", "Colours on screen vs print", """
<p>Every screen shows colours a little differently, so a printed poster can look slightly different from what you see on your phone. Small colour differences are normal and aren't treated as a defect.</p>"""),
            ("warranty", "Exchange &amp; warranty", """
<p>We exchange posters only for the reasons above. Posters are paper prints, so there's no separate warranty or guarantee beyond this policy and your rights under Indian consumer law.</p>"""),
            ("how", "How refunds are paid", """
<p>Approved refunds are sent back to the <strong>same UPI account you paid from</strong>, usually within <strong>5–7 working days</strong>. We'll share the refund reference on WhatsApp.</p>"""),
        ])

def privacy():
    return legal(
        path="/privacy/", eyebrow="COMPANY · PRIVACY", h1="PRIVACY POLICY",
        title="Privacy Policy | ASCENDO",
        desc="What personal information ASCENDO collects when you order posters, how it is used, who it is shared with and your choices.",
        intro="We keep this simple: we only collect what we need to deliver your posters, and we never sell your data.",
        sections=[
            ("who", "Who we are", """
<p>ASCENDO is a small poster business based in Chennai, India, selling through <strong>ascendoposters.in</strong>, WhatsApp and Instagram. In this policy, "we" and "us" means ASCENDO.</p>"""),
            ("collect", "What we collect", """
<ul>
  <li><strong>Order details you send us on WhatsApp:</strong> your name, WhatsApp number, delivery address, area, city, pincode, landmark, the posters you ordered and your UPI payment reference.</li>
  <li><strong>Custom poster files:</strong> photos or designs you send us to print.</li>
  <li><strong>Messages:</strong> anything you choose to tell us on WhatsApp or Instagram.</li>
</ul>
<p>Our website has <strong>no accounts or logins</strong>. Your cart and the details you type at checkout are saved <strong>only in your own browser</strong> (local storage) so you don't have to type them again. We don't receive them until you send the order to us on WhatsApp.</p>"""),
            ("payments", "Payments", """
<p>You pay through your own UPI app (GPay, PhonePe, Paytm, BHIM and others). The payment is handled by your bank and UPI app. <strong>We never see your UPI PIN, card or bank login details</strong>. We only see the payer name, amount and transaction reference so we can match your payment to your order.</p>"""),
            ("use", "How we use your information", """
<ul>
  <li>To confirm, print, pack and deliver your order.</li>
  <li>To contact you about your order, delivery or a replacement.</li>
  <li>To answer your questions and give customer support.</li>
  <li>To send you news about new posters, <strong>only if you ask us to</strong>.</li>
</ul>"""),
            ("share", "Who we share it with", """
<ul>
  <li><strong>Delivery partners:</strong> your name, phone number and address, only so they can deliver your order.</li>
  <li><strong>Authorities:</strong> only if the law requires it.</li>
</ul>
<p>We <strong>do not sell or rent</strong> your personal information to anyone.</p>"""),
            ("third", "Services our website uses", """
<p>Like most websites, ours relies on a few outside services. They may see technical details such as your IP address and browser type when you visit:</p>
<ul>
  <li><strong>Our hosting provider</strong>, which keeps basic server logs for security.</li>
  <li><strong>Google Fonts</strong> (for our fonts) and <strong>cdnjs by Cloudflare</strong> (for the payment QR code).</li>
  <li><strong>WhatsApp</strong> and <strong>Instagram</strong> (Meta), when you message or follow us, under their own privacy policies.</li>
</ul>
<p>We <strong>don't use advertising or analytics cookies</strong> on this website. If that changes, we'll update this page first.</p>"""),
            ("keep", "How long we keep it", """
<p>We keep order details for as long as we need them to deliver your order, handle replacements and meet legal and tax record-keeping requirements. Custom poster files are deleted once your order is complete, unless you ask us to keep them for a re-order.</p>"""),
            ("rights", "Your choices", """
<p>You can ask us to <strong>see, correct or delete</strong> the personal information we hold about you, or to stop sending you updates, at any time. Just message us on WhatsApp. We follow India's privacy laws, including the Digital Personal Data Protection Act, 2023.</p>
<p>If you're under 18, please order with a parent's or guardian's permission.</p>"""),
            ("changes", "Changes to this policy", """
<p>If we change this policy, we'll update the date at the top of this page.</p>"""),
        ])

def terms():
    return legal(
        path="/terms/", eyebrow="COMPANY · TERMS", h1="TERMS OF SERVICE",
        title="Terms of Service | ASCENDO",
        desc="The terms for buying ASCENDO posters and custom prints: orders, prices, payment, custom content, intellectual property and more.",
        intro="These terms apply when you use ascendoposters.in or buy posters from ASCENDO. By placing an order, you agree to them.",
        sections=[
            ("products", "Our products", """
<p>We sell <strong>A4 (210 × 297 mm) printed posters</strong>, unframed, and custom posters printed from your own files. Some car posters are split sets: one picture across 3 or 5 A4 sheets. Images on the website are digital previews. The printed poster may look slightly different in colour and texture.</p>"""),
            ("prices", "Prices &amp; offers", """
<ul>
  <li>All prices are in Indian Rupees (₹) and <strong>include all taxes</strong>. Delivery is the only extra charge, and the cart shows it before you pay. The price shown in your cart when you pay is the price you pay.</li>
  <li>Current pricing: <span data-price>₹149</span> per poster, any <span data-bundle-qty>3</span> for <span data-bundle>₹399</span>, one of each of the 6 trading charts for <span data-chart-set>₹700</span>, split car sets <span data-set-price="3">₹399</span> (3 sheets) and <span data-set-price="5">₹549</span> (5 sheets) with free delivery. For other orders, delivery is <span data-delivery>₹40</span> for 1–2 posters and free for <span data-free-qty>3</span> or more.</li>
  <li>We may change prices or end offers at any time. Changes don't affect orders already confirmed.</li>
</ul>"""),
            ("orders", "Orders &amp; payment", """
<ul>
  <li>Orders are paid in advance by <strong>UPI</strong>. We don't add any payment fee, and there are no subscriptions or automatic payments.</li>
  <li>UPI payments are protected by the UPI PIN in your own app. If money leaves your account but the payment fails, contact your bank or UPI app, and message us so we can check too.</li>
  <li>Your order is <strong>confirmed only after we verify your payment</strong> and confirm on WhatsApp.</li>
  <li>We may decline or cancel an order, for example if the address is outside our delivery area or the payment can't be verified. If you've already paid, we'll refund you in full.</li>
</ul>"""),
            ("delivery", "Delivery, refunds &amp; replacements", """
<p>Delivery is explained in our <a href="/shipping/">Shipping &amp; Delivery Policy</a>. Damaged items, cancellations and refunds are explained in our <a href="/refunds/">Refund &amp; Replacement Policy</a>.</p>"""),
            ("custom", "Custom posters: your content", """
<p>When you send us a photo, quote or design to print, you confirm that <strong>you own it or have permission to use it</strong>, and you're responsible for that content.</p>
<p>We may refuse to print content that is illegal, hateful, explicit or violent, or that uses someone else's brand, logo, characters, artwork or photos without permission. If we refuse, we'll refund anything you've paid for that poster.</p>"""),
            ("ip", "Our designs", """
<p>All ASCENDO poster designs, text, images and branding belong to ASCENDO. Buying a poster gives you the physical print for your own use. You may not copy, scan, screenshot, download, reproduce, print, resell or share our designs or website images, or use them to train AI models, without our written permission. Website images are watermarked previews; using them anywhere else is a copyright infringement.</p>"""),
            ("site", "Using our website", """
<p>Please don't misuse the website, for example by trying to break it, copy it in bulk or use it for anything unlawful.</p>"""),
            ("liability", "Our responsibility", """
<p>We take care with every order. To the extent the law allows, our total responsibility for any order is limited to the amount you paid for it. Nothing in these terms affects your rights under Indian consumer law.</p>"""),
            ("law", "Governing law", """
<p>These terms are governed by the laws of India. Any disputes will be handled by the courts in Chennai, Tamil Nadu.</p>"""),
            ("grievance", "Contact &amp; grievances", """
<p>For any complaint or grievance, please contact our Grievance Officer. Within 48 hours we'll acknowledge your complaint and send you a <strong>complaint number</strong> and a <strong>copy of the complaint as we recorded it</strong>. Use the number to ask for an update at any time. We'll resolve it within one month.</p>
<p>You can also call the <strong>National Consumer Helpline on 1915</strong> or use <a href="https://consumerhelpline.gov.in/" rel="noopener">consumerhelpline.gov.in</a>.</p>
<table>
  <tbody>
    <tr><th scope="row">Grievance Officer</th><td>Kavin, Founder, ASCENDO</td></tr>
    <tr><th scope="row">WhatsApp</th><td><a href="#" data-whatsapp="Hi Kavin, I have a complaint about my ASCENDO order. Order ID: "><span data-wa-number>+91 70102 66975</span></a></td></tr>
    <tr><th scope="row">Hours</th><td>Monday to Saturday, 10 AM – 7 PM</td></tr>
    <tr><th scope="row">Location</th><td>Chennai, Tamil Nadu, India</td></tr>
  </tbody>
</table>"""),
        ])

def contact():
    EMAIL_ROW = f'\n          <tr><th scope="row">Email</th><td><a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></td></tr>' if EMAIL else ""
    facts = [("Seller", LEGAL_NAME and f"{LEGAL_NAME}, trading as ASCENDO"), ("Address", ADDRESS), ("Website", "ascendoposters.in"),
             ("Mobile", "+91 70102 66975"), ("Email", EMAIL)]
    BUSINESS = ""
    if LEGAL_NAME:
        rows = "".join(f'<tr><th scope="row">{k}</th><td>{esc(v)}</td></tr>' for k, v in facts if v)
        BUSINESS = f'<h2 class="contact__h2" id="business">Business details</h2><div class="prose"><table><tbody>{rows}</tbody></table></div>\n\n    '
    body = f'''<section class="pagehero">
  <div class="wrap">
    <p class="eyebrow"><span class="dot"></span> HELP · CONTACT</p>
    <h1>TALK TO US</h1>
    <p class="pagehero__sub">Questions about a poster, your order, a custom print or a bulk order? We're on WhatsApp Monday to Saturday, 10 AM – 7 PM.</p>
  </div>
</section>
<section class="pagebody">
  <div class="wrap">
    <div class="contactgrid">
      <a class="contactcard contactcard--wa" href="#" data-whatsapp="Hi ASCENDO! I have a question.">
        <span class="contactcard__icon">{ICON["wa"]}</span>
        <span class="contactcard__label">WhatsApp (fastest)</span>
        <strong data-wa-number>+91 70102 66975</strong>
        <span class="contactcard__cta">Start a chat →</span>
      </a>
      <a class="contactcard" href="#" data-instagram>
        <span class="contactcard__icon"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg></span>
        <span class="contactcard__label">Instagram</span>
        <strong data-ig-handle>@ascendoposters</strong>
        <span class="contactcard__cta">See new drops →</span>
      </a>
      <div class="contactcard contactcard--static">
        <span class="contactcard__icon"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg></span>
        <span class="contactcard__label">Where we deliver</span>
        <strong>All of Tamil Nadu</strong>
        <span class="contactcard__cta">Pincodes 600–643</span>
      </div>
    </div>

    <h2 class="contact__h2">Quick help</h2>
    <div class="quickgrid">
      <a class="quick" href="#" data-whatsapp="Hi ASCENDO! I'd like an update on my order. Order ID: ">
        <strong>Where's my order?</strong><span>Send your order ID and we'll update you.</span>
      </a>
      <a class="quick" href="#" data-whatsapp="Hi ASCENDO! I'd like a custom A4 poster. I'll send my photo / design here.">
        <strong>Custom poster</strong><span>Send your photo, quote or artwork.</span>
      </a>
      <a class="quick" href="#" data-whatsapp="Hi ASCENDO! I'd like a bulk order of posters for my office / gym / café / event. Quantity: ">
        <strong>Bulk orders</strong><span>Offices, gyms, cafés, coaching centres and events.</span>
      </a>
      <a class="quick" href="#" data-whatsapp="Hi ASCENDO! My poster arrived damaged. Order ID: ">
        <strong>Damaged poster</strong><span>Report within 48 hours with photos.</span>
      </a>
    </div>

    {BUSINESS}<h2 class="contact__h2">Support hours &amp; grievances</h2>
    <div class="prose">
      <p>We reply on WhatsApp <strong>Monday to Saturday, 10 AM – 7 PM</strong>. Messages sent outside these hours are answered the next working day.</p>
      <table>
        <tbody>
          <tr><th scope="row">Grievance Officer</th><td>Kavin, Founder, ASCENDO</td></tr>
          <tr><th scope="row">WhatsApp</th><td><a href="#" data-whatsapp="Hi Kavin, I have a complaint about my ASCENDO order. Order ID: "><span data-wa-number>+91 70102 66975</span></a></td></tr>
          <tr><th scope="row">Response</th><td>Complaint number and a copy of your complaint within 48 hours, resolved within one month</td></tr>{EMAIL_ROW}
          <tr><th scope="row">National Consumer Helpline</th><td>1915</td></tr>
        </tbody>
      </table>
    </div>

    <div class="prose contact__links">
      <p>Before you message, these pages may already answer your question: <a href="/shipping/">Shipping &amp; Delivery</a> · <a href="/refunds/">Refunds &amp; Replacement</a> · <a href="/#faq">FAQ</a></p>
    </div>
  </div>
</section>'''
    return page(path="/contact/", title="Contact ASCENDO | Poster Orders & Custom Prints, Chennai",
                desc="Contact ASCENDO on WhatsApp for poster orders, delivery updates, custom A4 prints and bulk orders across Tamil Nadu.",
                body=body)

def certificate():
    """Yearly dark-pattern self-audit certificate. Built only after the owner approves it (see business.py)."""
    checks = [
        ("False urgency", "No countdowns, fake stock numbers or fake popularity claims."),
        ("Basket sneaking", "Nothing is added to the cart unless the customer adds it."),
        ("Confirm shaming", "No wording that shames a customer for saying no."),
        ("Forced action", "No account, app or newsletter is needed to order."),
        ("Subscription trap", "We sell no subscriptions."),
        ("Interface interference", "Prices, delivery charges and the close, remove and back buttons are clearly visible."),
        ("Bait and switch", "The design, size and price ordered are the ones we supply."),
        ("Drip pricing", "Delivery is stated on product pages, and the full total is shown before payment."),
        ("Disguised advertisement", "No third-party adverts, sponsored listings or fake reviews."),
        ("Nagging", "No repeated pop-ups or notifications."),
        ("Trick question", "No confusing choices or pre-ticked boxes."),
        ("SaaS billing", "No recurring or automatic payments."),
        ("Rogue malware", "No fake virus alerts or unwanted downloads."),
    ]
    rows = "".join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in checks)
    return legal(
        path="/dark-pattern-certificate/", eyebrow="COMPANY · SELF-AUDIT", h1="DARK PATTERN SELF-AUDIT CERTIFICATE",
        title="Dark Pattern Self-Audit Certificate | ASCENDO",
        desc="ASCENDO's yearly self-audit certificate under the Consumer Protection (E-Commerce) Rules and the Dark Patterns Guidelines, 2023.",
        intro="We check our website every year so that nothing on it tricks or pressures you into buying.",
        sections=[
            ("certificate", "Certificate", f"""
<p>I, <strong>{esc(LEGAL_NAME)}</strong>, owner of ASCENDO, certify that a self-audit of <strong>ascendoposters.in</strong> was carried out against the Guidelines for Prevention and Regulation of Dark Patterns, 2023, and that the website was found to be free of the dark patterns listed in them.</p>
<p>Date: <strong>{esc(AUDIT_APPROVED_ON)}</strong>. This is our own self-audit, not a government approval. We repeat it every year.</p>"""),
            ("checks", "What we checked", f"<table><tbody>{rows}</tbody></table>"),
            ("report", "Seen something misleading?", """
<p>Please tell our <a href="/terms/#grievance">Grievance Officer</a>.</p>"""),
        ])
