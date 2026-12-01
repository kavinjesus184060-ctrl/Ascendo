# ASCENDO website

A one-page poster shop. Customers add posters to a cart, pay by UPI, and send the order to you on WhatsApp. No server, no monthly fee.

## 1. Before going live (must do)

Open `js/config.js` in Notepad and change:

| Setting | What to put |
|---|---|
| `whatsappNumber` | Your WhatsApp number with 91 in front, no spaces. Example: `919876543210` |
| `upiId` | Your UPI ID. Example: `ascendo@okhdfcbank` |
| `instagram` | Your Instagram handle without @ |

Poster price, the "any 3 for ₹399" offer, delivery charge and how many posters get free delivery are in the same file, and the website text updates itself (`bundleQty: 0` turns the bundle off).

Tip: a UPI **business/merchant** ID works best. Some UPI apps limit "pay" links to personal UPI IDs, but the QR code always works.

## 2. Add or change posters

1. Make two WebP images of the poster and put them in `assets/posters/`:
   `my-poster.webp` (720 px wide) and `my-poster-sm.webp` (360 px wide).
2. Add one line to `js/posters.js`:
   `{ id: "my-poster", title: "My Poster.", line: "Supporting line.", cat: "motivation" },`
   (`cat` is `"motivation"` or `"money"`. Add `featured: true` to show it in the New Drop section.)

Claude can do this for you: just send the new poster files.

## 3. Logo files

- `assets/logo.webp` / `assets/logo.png`: transparent logo used in the header and footer
- `assets/brand/logo-full.png`: full-size transparent logo (packaging, stickers, print)
- `assets/brand/mark-square.png`, `icon-180.png`, `icon-48.png`: the gold-tipped "A" on black (browser tab icon, Instagram/WhatsApp profile picture)
- `assets/brand/logo-original-black.webp`: the original logo as supplied

To change the logo, replace `assets/logo.webp` and `assets/logo.png` with a new transparent version (same names).

## 4. Put it online for free (Netlify)

1. Go to https://app.netlify.com/drop and sign up (free).
2. Drag this whole `ASCENDO Website` folder onto the page. You get a free link like `ascendo-xyz.netlify.app`.
3. In Netlify: **Domain management → Add a domain → `ascendoposters.in`**. Netlify shows the DNS records to add.
4. In GoDaddy: **My Products → ascendoposters.in → DNS** and add those records. It goes live within a few hours, with free HTTPS.

To update the site later, drag the folder onto Netlify again (Deploys → drag and drop).

## 5. When an order comes in

1. The customer's WhatsApp message shows the order ID (e.g. `ASC-261201-AB12`), posters, total and address.
2. Check your UPI app for a payment of that exact amount (and the UTR if they added it).
3. Reply to confirm, print, pack flat, deliver.

## Files

- `index.html`: page content and text
- `css/style.css`: design (colours at the top)
- `js/config.js`: your settings
- `js/posters.js`: poster list
- `js/app.js`: cart and checkout logic
- `assets/posters/`: web-size poster images (the full-size originals stay in `Documents\Ascendo Wall Posters`)

## Policy, contact and blog pages

These pages are generated from the files in `_src/`:

- `_src/policies.py`: Shipping, Refunds & Replacement, Privacy, Terms and Contact wording
- `_src/blog.py`: blog articles (add a new entry to `POSTS` to publish one)
- `_src/layout.py`: shared header, footer and page template

After editing, rebuild from this folder:

    python _src/build_pages.py

This rewrites `shipping/`, `refunds/`, `privacy/`, `terms/`, `contact/`, `blog/`, `sitemap.xml` and `robots.txt`.
Prices, WhatsApp and Instagram on these pages come from `js/config.js` automatically.

## SEO after going live

1. Open Google Search Console (search.google.com/search-console), add `ascendoposters.in` and verify it.
2. Submit `https://ascendoposters.in/sitemap.xml`.
3. Create a free Google Business Profile for ASCENDO (service area: Chennai) and link the website.

Shareable poster links: `https://ascendoposters.in/#<poster-id>` opens that poster (ids are in `js/posters.js`).
