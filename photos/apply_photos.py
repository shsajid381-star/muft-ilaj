#!/usr/bin/env python3
"""Add hospital photos: make webp files, insert hero figures in guide pages, extend index PH list."""
import os, re, sys, html
from PIL import Image, ImageOps
SRC = sys.argv[1]                       # folder with muftilaj-<key>.jpg/png
PUB = "/mnt/project-files/website/public"
IMG = PUB + "/img"
CF = "https://commons.wikimedia.org/wiki/File:"
LIC = {"CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
       "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
       "Public domain": None}
# key: commons file, author, licence, caption, pages
P = {
 "lrh": ("Lady Reading Hospital Peshawar.JPG","Khalid Mahmood","CC BY-SA 3.0","Lady Reading Hospital, Peshawar",
         ["lady-reading-hospital-peshawar-contact-number","government-hospital-in-peshawar","free-hospital-in-peshawar"]),
 "nishtar": ("Nishtar Hospital Multan Close View.jpg","QamarHafeez","CC BY-SA 4.0","Nishtar Hospital, Multan",
         ["nishtar-hospital-multan-contact-number","government-hospital-in-multan"]),
 "services": ("New Outpatient Department of Services Hospital.jpg","S.M. Samee","CC BY-SA 4.0","OPD block of Services Hospital, Lahore (2015 photo)",
         ["services-hospital-lahore-phone-number"]),
 "szh": ("Shaikh Zayed Hospital.jpg","Szmc","CC BY-SA 4.0","Main building of Shaikh Zayed Hospital, Lahore",
         ["shaikh-zayed-hospital-lahore"]),
 "siut": ("Siut karachi - panoramio.jpg","yasirmasood","CC BY-SA 3.0","SIUT, Karachi (2010 photo)",
         ["siut-hospital-karachi","kidney-hospital-karachi"]),
 "hfh": ("Holy family hospital Rawalpindi.png","Fahads1982","CC BY-SA 4.0","Holy Family Hospital, Rawalpindi",
         ["holy-family-hospital-rawalpindi-phone-number","government-hospital-in-rawalpindi","free-hospital-in-rawalpindi"]),
 "bbh": ("Benazir Bhutto hospital Rawalpindi.png","Fahads1982","CC BY-SA 4.0","Sign board of Benazir Bhutto Hospital, Rawalpindi",
         ["benazir-bhutto-hospital-rawalpindi"]),
 "ric": ("Rawalpindi institute of cardiology.png","Fahads1982","CC BY-SA 4.0","Sign board of Rawalpindi Institute of Cardiology",
         ["heart-hospital-rawalpindi"]),
 "jhl": ("Aimc008.jpg","PrinceA","CC BY-SA 3.0","Jinnah Hospital Lahore, outpatient department (2007 photo)",
         ["jinnah-hospital-lahore-contact-number"]),
 "jhelum": ("DHQ Jhelum.JPG","Talha","CC BY-SA 3.0","DHQ Hospital Jhelum",["government-hospital-in-jhelum"]),
 "layyah": ("District hospital layyah.jpg","Nadir.baloach","CC BY-SA 3.0","District hospital, Layyah",["government-hospital-in-layyah"]),
 "swat": ("Saidu Sharif Hospital-001.JPG","Isruma","CC BY-SA 3.0","Saidu Sharif hospital, Swat",["government-hospital-in-swat"]),
 "okara": ("District Headquarter Hospital Out Patients Department new building - panoramio.jpg","Sunni Person","CC BY-SA 3.0",
           "OPD building of DHQ Hospital Okara (2009 photo)",["government-hospital-in-okara"]),
 "bhakkar": ("THQ Hospital Mankera.jpg","Ghallu","CC BY-SA 4.0","THQ Hospital Mankera, Bhakkar district",["government-hospital-in-bhakkar"]),
 "sukkur": ("Children Hospital.jpg","Munawar2019","CC BY-SA 4.0","Child Healthcare Institute, Sukkur, from the air",["government-hospital-in-sukkur"]),
}
# photos already on the site (wide 1280x471 versions exist)
OLD = {
 "pims": ("Pims.jpg","imrankhan","Public domain","Pakistan Institute of Medical Sciences (PIMS), Islamabad",
          ["pims-hospital-islamabad-contact-number","government-hospital-in-islamabad","free-hospital-in-islamabad"]),
 "sgrh": ("Fatima_Jinah_Medical_College_-_Sir_Ganga_Ram_Hospital.jpg","Tahir mq","CC BY-SA 4.0","Sir Ganga Ram Hospital, Lahore",
          ["ganga-ram-hospital-lahore-contact-number","government-hospital-in-lahore","free-hospital-in-lahore"]),
 "pic": ("Tower_of_Punjab_Institute_of_Cardiology.jpg","S.M. Samee","CC BY-SA 4.0","Punjab Institute of Cardiology, Lahore",
          ["punjab-institute-of-cardiology"]),
 "bvh": ("BahawalVictoriaHospital.JPG","Ammarkh","CC BY-SA 3.0","Bahawal Victoria Hospital, Bahawalpur",
          ["bahawal-victoria-hospital-bahawalpur","government-hospital-in-bahawalpur"]),
}
def fit(im, w, h):
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.5))
sizes = {}
for k in P:
    fn = next(f for f in os.listdir(SRC) if f.startswith(f"muftilaj-{k}."))
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, fn))).convert("RGB")
    W, H = im.size
    hw = min(960, W); hh = round(hw * 9 / 16)
    hero = fit(im, hw, hh)
    hero.save(f"{IMG}/{k}-h.webp", "WEBP", quality=72, method=6)
    fit(im, 480, 270).save(f"{IMG}/{k}-hs.webp", "WEBP", quality=70, method=6)
    fit(im, 352, 220).save(f"{IMG}/{k}.webp", "WEBP", quality=74, method=6)
    sizes[k] = (hw, hh)
    if W >= 1000:   # good enough for the home page slider
        fit(im, 1280, 471).save(f"{IMG}/{k}-wide.webp", "WEBP", quality=70, method=6)
        fit(im, 640, 236).save(f"{IMG}/{k}-wide-s.webp", "WEBP", quality=68, method=6)
    print(k, (W, H), "->", sizes[k], os.path.getsize(f"{IMG}/{k}-h.webp") // 1024, "KB")

def credit(file, author, lic):
    l = LIC.get(lic)
    lt = f'<a href="{l}" rel="nofollow noopener" target="_blank">{lic}</a>' if l else lic
    return (f'Photo: <a href="{CF}{html.escape(file.replace(" ", "_"))}" rel="nofollow noopener" target="_blank">'
            f'{html.escape(author)}</a>, {lt}, via Wikimedia Commons')

def figure(src, srcs, w, h, cap, cr, sw):
    alt = html.escape(cap.split(" (")[0])
    return (f'<figure class="hero"><img src="{src}" srcset="{srcs} {sw}w, {src} {w}w" '
            f'sizes="(max-width: 860px) 92vw, 800px" width="{w}" height="{h}" alt="{alt}" decoding="async" fetchpriority="high">'
            f'<figcaption>{html.escape(cap)}. <span class="pcr">{cr}</span></figcaption></figure>\n')

done = []
def insert(page, fig):
    p = f"{PUB}/guides/{page}.html"
    h = open(p, encoding="utf-8").read()
    h = re.sub(r'<figure class="hero">.*?</figure>\n', "", h, flags=re.S)  # idempotent
    anchor = "<!--/en:byline-->"
    if anchor not in h:
        anchor_m = re.search(r"</h1>\n?", h); i = anchor_m.end()
    else:
        i = h.index(anchor) + len(anchor)
    h = h[:i] + fig + h[i:]
    open(p, "w", encoding="utf-8").write(h); done.append(page)

for k, (f, a, lic, cap, pages) in P.items():
    w, hh = sizes[k]
    fig = figure(f"../img/{k}-h.webp", f"../img/{k}-hs.webp", w, hh, cap, credit(f, a, lic), 480)
    for pg in pages: insert(pg, fig)
for k, (f, a, lic, cap, pages) in OLD.items():
    fig = figure(f"../img/{k}-wide.webp", f"../img/{k}-wide-s.webp", 1280, 471, cap, credit(f, a, lic), 640)
    for pg in pages: insert(pg, fig)

# guide.css: hero style (once)
css = f"{PUB}/guides/guide.css"; c = open(css, encoding="utf-8").read()
if ".hero" not in c:
    c += ("\n/* hospital photos */\n.hero{margin:18px 0 22px}.hero img{display:block;width:100%;height:auto;border-radius:14px;"
          "box-shadow:0 24px 50px -30px rgba(15,74,49,.6);border-bottom:4px solid var(--gold);background:var(--gb)}"
          ".hero figcaption{font-size:13px;color:var(--mut);margin-top:6px;line-height:1.45}.hero .pcr{opacity:.85}"
          ".hero .pcr a{color:inherit}\n")
    open(css, "w", encoding="utf-8").write(c)

# index.html: add new big photos to the PH list (slider + featured cards + credits)
NEWPH = [
 ("nishtar", ["نشتر ہسپتال","Nishtar Hospital","Nishtar Hospital"], ["ملتان","Multan","Multan"], "PNJ", "Multan", "Nishtar Hospital"),
 ("services", ["سروسز ہسپتال","Services Hospital","Services Hospital"], ["لاہور","Lahore","Lahore"], "PNJ", "Lahore", "Services Hospital"),
 ("szh", ["شیخ زاید ہسپتال","Shaikh Zayed Hospital","Shaikh Zayed Hospital"], ["لاہور","Lahore","Lahore"], "PNJ", "Lahore", "Shaikh Zayed"),
 ("siut", ["ایس آئی یو ٹی — سندھ انسٹیٹیوٹ آف یورولوجی اینڈ ٹرانسپلانٹیشن","SIUT — Sindh Institute of Urology & Transplantation","SIUT — Sindh Institute of Urology & Transplantation"], ["کراچی","Karachi","Karachi"], "SND", "Karachi", "SIUT"),
]
ix = f"{PUB}/index.html"; h = open(ix, encoding="utf-8").read()
end = h.index("}];", h.index("const PH=[")) + 1
add = ""
for k, n, c3, p, d, q in NEWPH:
    if f"img/{k}-wide.webp" in h or not os.path.exists(f"{IMG}/{k}-wide.webp"): continue
    f, a, lic, cap, _ = P[k]
    add += (f",\n {{f:'img/{k}.webp',w:'img/{k}-wide.webp',ws:'img/{k}-wide-s.webp',n:{n!r},c:{c3!r},p:'{p}',d:'{d}',q:'{q}',"
            f"cr:'{a}, {lic}',u:'{CF}{f.replace(' ', '_')}'}}")
h = h[:end] + add + h[end:]
open(ix, "w", encoding="utf-8").write(h)
print("pages:", len(done))
