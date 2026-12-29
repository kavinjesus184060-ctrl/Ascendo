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

All poster details live in one file: `_src/posters_data.py` (title, line, category, description, meaning, best rooms, colours, style and 3 matching posters).

1. Save the full-size PNG in `Documents\Ascendo Wall Posters`, then run `python _src/make_images.py`. It makes the watermarked 720 px and 360 px web images (with copyright info inside) in `assets/posters/`. Never upload the full-size originals.
2. Add an entry to `_src/posters_data.py`.
3. Run `python _src/build_pages.py`. This updates the shop (`js/posters.js`), the category pages, the poster's own page at `/posters/<slug>/` and the sitemap.

Car posters: files are listed in `CAR_IDS` in `_src/make_images.py`; run `python _src/make_images.py --cars`. A split set has `pieces=3` or `pieces=5` in `_src/posters_data.py`. Set prices are `setPrices` in `js/config.js` and `SET_PRICES` in `_src/catalog.py` (change both, and the Orders dashboard).

Claude can do all of this for you: just send the new poster files.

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

This rewrites the policy pages, `contact/`, `blog/`, the catalogue pages (`motivational-posters/`, `money-posters/`, `trading-chart-posters/`, `custom-posters/`, `posters/` and every `posters/<slug>/`), `js/posters.js`, `sitemap.xml` and `robots.txt`.
Prices, WhatsApp and Instagram on these pages come from `js/config.js` automatically.

After changing anything in `css/` or `js/`, raise `ASSET_V` in `_src/layout.py` and the `?v=` numbers in `index.html`, then rebuild. Phones then load the new files instead of an old cached copy.

## SEO after going live

1. Open Google Search Console (search.google.com/search-console), add `ascendoposters.in` and verify it.
2. Submit `https://ascendoposters.in/sitemap.xml`.
3. Create a free Google Business Profile for ASCENDO (service area: Tamil Nadu) and link the website.

Every poster has its own page, e.g. `https://ascendoposters.in/posters/dont-follow-the-crowd/`, which is the best link to share on Instagram.

## Image protection

- Website images carry a full stock-photo style watermark (large see-through ASCENDO logo across the middle plus an ID strip at the bottom), are only 720 px wide (too small for a sharp A4 print) and carry copyright data.
- Right-click save, drag-and-drop and long-press save are blocked on images.
- `robots.txt` blocks AI scrapers (GPTBot, CCBot, ClaudeBot, Google-Extended and others). Normal Google Search and Google Images are still allowed.
- The footer and Terms state that the designs are copyrighted.
- Nothing can stop a screenshot. If you find a copy being sold, report it to the platform (Instagram, Amazon, Meesho and others have copyright report forms) with a link to your original poster page.

## Business details and yearly self-audit

Legal name, address, email and the dark-pattern audit date live in `_src/business.py`. Only the owner fills them in. Empty values stay hidden, and the certificate page is built only after the audit date and legal name are added. Rebuild after editing, and repeat the audit every year.

## Wall view

`js/wall.js` hangs the posters on a room wall at true A4 size: on the home page, category pages and every poster page. Tap a poster to zoom in, then go through them one by one. New posters appear on the walls automatically after a rebuild.

- Room pictures: `assets/rooms/` (study = motivation, money, trading). They are our own 3D scenes, each showing exactly 180 × 150 cm of wall.
- To change a room: edit `_src/rooms/scene.js`, run `python _src/rooms/server.py`, open `http://127.0.0.1:8770/?room=study&w=1800&n=160&all=1`, then run `python _src/make_rooms.py _src/rooms` and delete the PNG files.

## Home page offer banners

The sliding banners are in `index.html` (`<section class="promo">`), one `<article class="slide">` per offer. Prices come from `js/config.js`; the "any 3" and "6 charts" banners disappear by themselves when that offer is set to 0.
