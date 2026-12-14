#!/usr/bin/env python3
"""Add a Google Map (keyless embed) + 'photos and directions' button to single-hospital guide pages.

Data: maps.tsv next to this file (slug, label, embed query, link query, place_id).
Idempotent: removes the old <!--map-->...<!--/map--> block before inserting.
Run:  python3 apply_maps.py   then   python3 ../build.py
"""
import os, re, html, urllib.parse, csv

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDES = "/mnt/project-files/website/public/guides"
CSS_MARK = "/* hospital maps */"
CSS = (CSS_MARK + "\n"
       ".hmap{margin:18px 0 24px;border-radius:14px;overflow:hidden;border:1px solid var(--line);"
       "border-bottom:4px solid var(--gold);background:var(--gb)}"
       ".hmap iframe{display:block;width:100%;height:300px;border:0}"
       ".hmap p{margin:0;padding:10px 14px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;"
       "justify-content:space-between;font-size:15px}"
       ".hmap .hm-n{font-weight:700}"
       ".hmap a.hm-b{display:inline-block;background:linear-gradient(#1d7a52,#145a3c);color:#fff;"
       "text-decoration:none;font-weight:700;padding:9px 16px;border-radius:10px}"
       ".hmap a.hm-b:hover{color:var(--gold)}"
       "@media(max-width:600px){.hmap iframe{height:240px}.hmap a.hm-b{width:100%;text-align:center}}\n")


def block(label, embed_q, link_q, pid):
    q = urllib.parse.quote_plus
    src = f"https://maps.google.com/maps?q={q(embed_q)}&z=16&hl=en&output=embed"
    href = f"https://www.google.com/maps/search/?api=1&query={q(link_q)}"
    if pid:
        href += f"&query_place_id={pid}"
    L = html.escape(label)
    return (f'<!--map--><div class="hmap"><iframe src="{html.escape(src)}" title="Map: {L}" '
            f'loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'
            f'<p><span class="hm-n">&#128205; {L}</span>'
            f'<a class="hm-b" href="{html.escape(href)}" target="_blank" rel="noopener nofollow">'
            f'Google Maps par tasveerein aur rasta dekhein</a></p></div><!--/map-->\n')


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "maps.tsv"), encoding="utf-8"), delimiter="\t"))
    done = []
    for r in rows:
        p = os.path.join(GUIDES, r["slug"] + ".html")
        h = open(p, encoding="utf-8").read()
        h = re.sub(r"<!--map-->.*?<!--/map-->\n?", "", h, flags=re.S)
        b = block(r["label"], r["embed"], r["link"], r.get("place_id", "").strip())
        m = re.search(r'<figure class="hero">.*?</figure>\n?', h, flags=re.S)
        if m:
            i = m.end()
            if h[i - 1] != "\n":
                b = "\n" + b
        else:
            k = h.find("<!--/en:byline-->")
            if k < 0:
                print("SKIP no anchor:", r["slug"]); continue
            # after the byline paragraph that the marker closes
            i = k + len("<!--/en:byline-->")
        h = h[:i] + b + h[i:]
        open(p, "w", encoding="utf-8").write(h)
        done.append(r["slug"])
    css = os.path.join(GUIDES, "guide.css")
    c = open(css, encoding="utf-8").read()
    c = re.sub(re.escape(CSS_MARK) + r"\n.*?\n", "", c, flags=re.S)
    # keep it above enrich.py's marker so a re-run of enrich.py does not drop it
    em = "\n/* en: enrich.py additions */"
    c = c.replace(em, "\n" + CSS + em, 1) if em in c else c.rstrip("\n") + "\n" + CSS
    open(css, "w", encoding="utf-8").write(c)
    print(len(done), "pages got a map:", ", ".join(done))


if __name__ == "__main__":
    main()
