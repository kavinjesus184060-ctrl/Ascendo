"""Build ASCENDO inner pages, sitemap.xml and robots.txt.
Usage (from the website folder):  python _src/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from layout import SITE, UPDATED_ISO
import policies, blog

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
for p in blog.POSTS:
    url, html = blog.article(p)
    pages[url] = html

for path, html in pages.items():
    write(path, html)

# sitemap + robots
urls = ["/"] + list(pages.keys())
prio = {"/": "1.0", "/blog/": "0.7"}
items = "\n".join(
    f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED_ISO}</lastmod><priority>{prio.get(u, '0.6' if u.startswith('/blog/') else '0.4')}</priority></url>"
    for u in urls)
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f"User-agent: *\nAllow: /\nDisallow: /_src/\nDisallow: /suvar/\n\nSitemap: {SITE}/sitemap.xml\n")
print("wrote sitemap.xml, robots.txt")
