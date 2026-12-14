#!/usr/bin/env python3
"""Build the Hostinger upload package for Muft Ilaj.

Domain badalna ho to SIRF yeh ek line badlein, phir:  python3 build.py
"""
BASE_URL = "https://memorable-darkred-ostrich-95.hostingersite.com"   # <-- the one setting (no trailing slash)
OLD_URL  = ""   # later: put the old temp domain here to 301-redirect it to BASE_URL

import os, re, shutil, sys, datetime, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(HERE, "..", "website", "public")
OUT  = os.path.join(HERE, "site")
ZIP  = os.path.join(HERE, "muft-ilaj-hostinger.zip")
BASE = BASE_URL.rstrip("/")

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns("README*", "*.md", ".DS_Store"))

def page_url(rel):
    rel = rel.replace(os.sep, "/")
    return BASE + "/" if rel == "index.html" else BASE + "/" + rel

def tag_page(path, rel):
    h = open(path, encoding="utf-8").read()
    h = re.sub(r'\s*<link rel="canonical"[^>]*>', "", h)
    h = re.sub(r'\s*<meta property="og:url"[^>]*>', "", h)
    u = page_url(rel)
    tags = f'\n<link rel="canonical" href="{u}">\n<meta property="og:url" content="{u}">'
    h = re.sub(r'\s*<meta property="og:image"[^>]*>', "", h)
    m = re.search(r'<figure class="hero"><img src="\.\./(img/[^"]+)"', h)
    if m:  # hospital photo -> share preview image (WhatsApp/Facebook)
        tags += f'\n<meta property="og:image" content="{BASE}/{m.group(1)}">'
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + tags, 1)
    # safety: no absolute links to the old artifact / temp domains in static links
    open(path, "w", encoding="utf-8").write(h)

pages = []
for root, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f); rel = os.path.relpath(p, OUT)
            tag_page(p, rel); pages.append((rel, p))

# 404 page (absolute "/" links on purpose: it can be shown at any depth)
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Page not found | Muft Ilaj</title>
<link rel="stylesheet" href="/guides/guide.css"></head><body>
<div class="gtop"><a href="/">&larr; Muft Ilaj: free hospitals of Pakistan</a></div>
<article><h1>Page not found / صفحہ نہیں ملا</h1>
<p>Yeh safha mojood nahin. <a href="/">Home page</a> par jayein ya <a href="/#faq">guides</a> dekhein.</p></article></body></html>""")

# sitemap.xml
def lastmod(p):  # date of the source file, not of this build
    src = os.path.join(SRC, os.path.relpath(p, OUT))
    t = os.path.getmtime(src if os.path.exists(src) else p)
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%Y-%m-%d")
skip = {"404.html"}
rows = []
for rel, p in sorted(pages, key=lambda x: (x[0] != "index.html", x[0])):
    if os.path.basename(rel) in skip: continue
    pr = "1.0" if rel == "index.html" else "0.7"
    rows.append(f"  <url><loc>{page_url(rel)}</loc><lastmod>{lastmod(p)}</lastmod><priority>{pr}</priority></url>")
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(rows) + "\n</urlset>\n")

open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {BASE}/sitemap.xml\n")

redirect = ""
if OLD_URL:
    oh = re.sub(r"^https?://", "", OLD_URL).rstrip("/").replace(".", r"\.")
    redirect = f"""
# Old temporary domain -> new domain (301, keeps Google ranking)
RewriteCond %{{HTTP_HOST}} ^(www\\.)?{oh}$ [NC]
RewriteRule ^(.*)$ {BASE}/$1 [R=301,L]
"""
open(os.path.join(OUT, ".htaccess"), "w").write(f"""# Muft Ilaj - Hostinger (Apache/LiteSpeed)
DirectoryIndex index.html
AddDefaultCharset UTF-8
AddType image/webp .webp
ErrorDocument 404 /404.html
Options -Indexes

RewriteEngine On
{redirect}
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/xml text/xml text/plain image/svg+xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 30 days"
ExpiresByType text/css "access plus 7 days"
ExpiresByType text/html "access plus 1 hour"
</IfModule>
""")

if os.path.exists(ZIP): os.remove(ZIP)
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(OUT):
        for f in files:
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, OUT))
print(f"BASE_URL={BASE}  pages={len(rows)}  zip={ZIP} ({os.path.getsize(ZIP)//1024} KB)")
