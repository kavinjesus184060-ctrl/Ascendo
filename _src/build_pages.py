"""Build ASCENDO inner pages, sitemap.xml and robots.txt.
Usage (from the website folder):  python _src/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import re
from layout import SITE, UPDATED_ISO, CERT_LINK
from business import CERT_READY, CERT_PATH
import policies, blog, catalog, local
from posters_data import POSTERS

def write(path, content):
    full = os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", os.path.relpath(full, ROOT))

pages = {
    "/shipping/": policies.shipping(),
    "/refunds/": policies.refunds(),
    "/privacy/": policies.privacy(),
    "/terms/": policies.terms(),
    "/contact/": policies.contact(),
    "/blog/": blog.index(),
}
if CERT_READY:
    pages[CERT_PATH] = policies.certificate()
for p in blog.POSTS:
    url, html = blog.article(p)
    pages[url] = html

# catalogue: categories, all posters, custom, one page per poster
for fn in (lambda: catalog.category("motivation"), lambda: catalog.category("money"), lambda: catalog.category("trading"), lambda: catalog.category("cars"), catalog.all_posters, catalog.custom, local.chennai):
    url, html = fn()
    pages[url] = html
for p in POSTERS:
    url, html = catalog.poster(p)
    pages[url] = html

for path, html in pages.items():
    write(path, html)

# certificate link in the hand-written home page footer
home = os.path.join(ROOT, "index.html")
with open(home, encoding="utf-8", newline="") as f: h = f.read()
h2 = re.sub(r"<!--cert-->.*?<!--/cert-->", lambda m: f"<!--cert-->{CERT_LINK}<!--/cert-->", h, flags=re.S)
if h2 != h:
    with open(home, "w", encoding="utf-8", newline="") as f: f.write(h2)

# shop data for the home page
with open(os.path.join(ROOT, "js", "posters.js"), "w", encoding="utf-8", newline="\n") as f:
    f.write(catalog.posters_js())
print("wrote js/posters.js")

# sitemap + robots
urls = ["/"] + list(pages.keys())
def priority(u):
    if u == "/": return "1.0"
    if u in ("/motivational-posters/", "/money-posters/", "/trading-chart-posters/", "/car-posters/", "/custom-posters/", "/posters/", "/wall-posters-chennai/"): return "0.9"
    if u.startswith("/posters/"): return "0.8"
    if u.startswith("/blog/"): return "0.6"
    return "0.4"
items = "\n".join(
    f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED_ISO}</lastmod><priority>{priority(u)}</priority></url>"
    for u in urls)
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
    ai = ["GPTBot", "ChatGPT-User", "CCBot", "Google-Extended", "anthropic-ai", "ClaudeBot", "PerplexityBot", "Bytespider", "Applebot-Extended", "meta-externalagent", "Amazonbot", "Diffbot", "img2dataset"]
    blocks = "".join(f"User-agent: {b}\nDisallow: /\n\n" for b in ai)
    f.write(f"# AI scrapers and dataset builders: not allowed to copy our designs\n{blocks}User-agent: *\nAllow: /\nDisallow: /_src/\nDisallow: /suvar/\n\nSitemap: {SITE}/sitemap.xml\n")
print("wrote sitemap.xml, robots.txt")
