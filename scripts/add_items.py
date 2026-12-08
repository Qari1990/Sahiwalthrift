"""Add new items to the live store without exporting the whole Landa Lister database.

Usage: python3 scripts/add_items.py <new_items_dir> <assets_dir>
  new_items_dir  Landa Lister-style JSON, one file per NEW SKU (same format build.py reads)
  assets_dir     photos for those items, named <asset id>.jpg

Every item already on the site is read back from public/ (items.json, the product
pages, the sitemap and size_overrides.json), so the rebuild keeps them exactly as
they are and keeps their photos. Then build.py runs as usual with old + new items.
Use build.py directly when you do have a full export from Landa Lister.
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build  # noqa: E402

PUB = build.OUT
txt = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def one(rx, s, default=""):
    m = re.search(rx, s, re.S)
    return m.group(1) if m else default


def site_items():
    listed = json.loads((PUB / "items.json").read_text())
    lastmod = dict(re.findall(r"<loc>[^<]*/p/([^<]+)\.html</loc><lastmod>([^<]+)</lastmod>", (PUB / "sitemap.xml").read_text()))
    created = {}
    for f in [PUB / "index.html", *PUB.glob("*.html")]:
        for sku, new in re.findall(r'<article class="card[^"]*" data-sku="([^"]+)"[^>]*?data-new="([^"]*)"', f.read_text()):
            created.setdefault(sku, html.unescape(new))
    out = []
    for row in listed:
        sku = row["sku"]; s = (PUB / "p" / f"{sku}.html").read_text()
        bag = json.loads(html.unescape(one(r'data-wish="([^"]+)"', s)))
        dl = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", one(r"<summary>Details</summary><dl>(.*?)</dl>", s))
        dl = [(txt(k), txt(v)) for k, v in dl if txt(k) != "Item code"]
        HEAD = ("Brand", "Brand origin", "Category", "For", "Size", "Colour")
        head, specs = {k: v for k, v in dl if k in HEAD}, [{"label": k, "value": v} for k, v in dl if k not in HEAD]
        pdesc = one(r'<section class="pdesc">(.*?)</section>', s)
        muted = re.findall(r'<p class="muted">(.*?)</p>', pdesc)
        save = one(r'<p class="save">Retail abroad ~\$(\d+)\. You save Rs ([\d,]+)\.</p>', s, None)
        usd, saved = (re.search(r'~\$(\d+)\. You save Rs ([\d,]+)', s).groups() if save is not None else (0, "0"))
        price = row["price"]
        o = build.OVERRIDES.get(sku, {})
        title, cat = row["title"], head.get("Category", "")
        meas = {k: v for k, v in (o.get("meas") or {}).items() if k in build.MEAS_KEYS and v and not (k == "sleeve" and build.SLEEVELESS.search(f"{cat} {title}"))}
        out.append({
            "sku": sku, "status": row["status"], "price": price,
            "retailPkr": int(saved.replace(",", "")) + price if int(saved.replace(",", "")) else 0, "retailUsd": int(usd),
            "title": title, "brand": txt(one(r'<span class="pbrand">(.*?)</span>', s)), "name": txt(one(r'<h1 class="pname">(.*?)</h1>', s)),
            "origin": head.get("Brand origin", ""), "hl": [txt(x) for x in re.findall(r"<li>(.*?)</li>", one(r'<ul class="hl">(.*?)</ul>', pdesc))],
            "category": cat, "gender": head.get("For", ""), "size": bag["s"], "color": head.get("Colour", ""),
            "cond": txt(one(r'class="tag ok"[^>]*>✓ (.*?)</a>', s)), "fix": txt(muted[1]) if len(muted) > 1 else "",
            "desc": txt(one(r'<p class="lead">(.*?)</p>', pdesc)), "specs": specs, "meas": meas, "fits": (o.get("fitsLike") or "").strip(),
            "images": ["site"], "kinds": {}, "created": created.get(sku, ""), "updated": lastmod.get(sku, ""),
            "material": next((x["value"] for x in specs if re.match(r"(?i)^(material|shell|fabric)$", x["label"])), ""),
        })
    return out


if __name__ == "__main__":
    new_dir, assets = sys.argv[1:3]
    load_new = build.load_items
    old = site_items()
    def merged(d):
        new = load_new(d); skus = {i["sku"] for i in new}
        return sorted([i for i in old if i["sku"] not in skus] + new, key=lambda i: i["created"], reverse=True)
    build.load_items = merged
    build.main(new_dir, assets)
