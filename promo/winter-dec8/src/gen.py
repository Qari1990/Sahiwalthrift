import json, re, sys, html as H
PUB = '/home/user/sahiwalthrift/public'
# sku, photo, inset(kind,file) , line
ITEMS = {
 "ST-PUF-0040": ("ST-PUF-0040-2.jpg", ("back", "ST-PUF-0040-1.jpg"), "Men · Quilted puffer jacket"),
 "ST-PUF-0047": ("ST-PUF-0047-2.jpg", ("tag", "ST-PUF-0047.jpg"), "Men · Quilted puffer jacket"),
 "ST-COA-0066": ("ST-COA-0066.jpg", ("tag", "ST-COA-0066.jpg"), "Women · Fur-lined winter jacket"),
 "ST-COA-0046": ("ST-COA-0046-2.jpg", ("tag", "ST-COA-0046.jpg"), "Women · Hooded parka, faux fur"),
 "ST-COA-0043": ("ST-COA-0043-3.jpg", ("tag", "ST-COA-0043.jpg"), "Women · Quilted padded coat"),
 "ST-COA-0038": ("ST-COA-0038-1.jpg", ("back", "ST-COA-0038-2.jpg"), "Unisex · Hooded jacket"),
 "ST-JAC-0063": ("ST-JAC-0063.jpg", ("tag", "ST-JAC-0063.jpg"), "Men · Navy bomber jacket"),
 "ST-PUF-0060": ("ST-PUF-0060.jpg", ("tag", "ST-PUF-0060.jpg"), "Men · Hooded puffer vest"),
 "ST-HOO-0033": ("ST-HOO-0033-1.jpg", ("tag", "ST-HOO-0033.jpg"), "Unisex · Softshell hooded jacket"),
 "ST-COA-0022": ("ST-COA-0022-2.jpg", None, "Men · Sherpa-lined corduroy jacket"),
 "ST-JAC-0061": ("ST-JAC-0061.jpg", ("tag", "ST-JAC-0061.jpg"), "Women · Maroon bomber jacket"),
 "ST-HOO-0062": ("ST-HOO-0062.jpg", ("back", "ST-HOO-0062-b.jpg"), "Men · Zip-up hoodie"),
 "ST-KID-0065": ("ST-KID-0065.jpg", ("tag", "ST-KID-0065.jpg"), "Kids · Olive bomber jacket"),
 "ST-KID-0064": ("ST-KID-0064.jpg", ("back", "ST-KID-0064-b.jpg"), "Kids · Navy cotton jacket"),
 "ST-SWE-0057": ("ST-SWE-0057-1.jpg", ("tag", "ST-SWE-0057.jpg"), "Kids · Naruto sweatshirt"),
 "ST-KID-0056": ("ST-KID-0056-1.jpg", ("tag", "ST-KID-0056.jpg"), "Kids · Windproof jacket"),
}
items = {x["sku"]: x for x in json.load(open(f'{PUB}/items.json'))}
def meta(sku):
    h = open(f'{PUB}/p/{sku}.html').read()
    b = H.unescape(re.search(r'product:brand" content="([^"]*)', h).group(1))
    s = re.search(r' size ([^,]+), ', re.search(r'og:description" content="([^"]*)', h).group(1)).group(1)
    return b, s
NICE = {"PARAGONA": "Paragona", "MIPHA": "Mipha", "RECEL": "Recel", "SIGGI WORKWEAR": "SIGGI", "NORTHVILLE": "Northville", "jodi by Kim Dong Su": "jodi", "Naruto": "Naruto"}
rs = lambda p: f"Rs {p:,}"
HEAD = '''<!doctype html><html><head><meta charset=utf-8><base href="file:///tmp/w3/">
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;800;900&family=Manrope:wght@500;700;800&display=block" rel=stylesheet>
<style>*{margin:0;padding:0;box-sizing:border-box}
:root{--oat:#ece3d3;--ch:#2a1a12;--or:#d4622f;--tan:#c9b394;--cream:#f7f1e6}
.c{position:relative;overflow:hidden;background:var(--oat);color:var(--ch);font-family:Manrope,sans-serif}
.knit{position:absolute;inset:0;opacity:.35;background-image:radial-gradient(rgba(42,26,18,.10) 1.2px,transparent 1.6px);background-size:14px 14px}
.ph{position:absolute;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.ub{font-family:Unbounded,sans-serif;letter-spacing:-.02em}
.chip{position:absolute;background:var(--ch);color:var(--cream);font-weight:800;font-size:22px;letter-spacing:.14em;padding:12px 20px;border-radius:40px;text-transform:uppercase}
.pol{position:absolute;background:#fff;padding:14px 14px 0;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.pol img{display:block;width:100%;object-fit:cover}
.pol div{font-weight:800;font-size:19px;letter-spacing:.16em;text-align:center;padding:10px 0 12px;color:var(--ch)}
.size{display:inline-block;border:3px solid var(--tan);color:var(--cream);border-radius:40px;padding:8px 22px;font-weight:800;font-size:30px}
</style></head><body>'''
def card(sku, W=1080, Hh=1350, num=None):
    ph, ins, line = ITEMS[sku]; b, s = meta(sku); p = items[sku]["price"]
    b = NICE.get(b, b); bs = 92 if len(b) <= 8 else (74 if len(b) <= 11 else 60)
    pol = ''
    if ins:
        k, f = ins
        src = f"tagc/{f}" if k == "tag" else f"ph/{f}"
        lab = "REAL BRAND TAG" if k == "tag" else "BACK VIEW"
        pol = f'<div class=pol style="right:56px;top:850px;width:290px;transform:rotate(4deg)"><img src="{src}" style="height:262px"><div>{lab}</div></div>'
    top = "Original brand · 1 piece" if ins and ins[0] == "tag" else "Handpicked · 1 piece"
    return f'''<div class=c style="width:{W}px;height:{Hh}px">
<div class=ph style="left:0;top:0;width:{W}px;height:1000px"><img src="ph/{ph}"></div>
<div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(rgba(0,0,0,.35),transparent)"></div>
<div class=chip style="left:44px;top:40px">❄ Winter stock</div>
<div class=ub style="position:absolute;right:44px;top:40px;background:var(--ch);color:var(--cream);font-weight:800;font-size:24px;padding:12px 20px;border-radius:40px">ABC<span style="color:var(--or)">Thrift</span></div>
<div style="position:absolute;left:0;right:0;top:1000px;bottom:0;background:var(--ch)"></div>
<div style="position:absolute;left:52px;top:1036px;width:{'640' if ins else '980'}px">
<div style="color:var(--or);font-weight:800;font-size:21px;letter-spacing:.18em;text-transform:uppercase">{top}</div>
<div class=ub style="color:var(--cream);font-weight:800;font-size:{bs}px;line-height:1.02;margin-top:10px">{H.escape(b)}</div>
<div style="color:var(--tan);font-weight:700;font-size:29px;margin-top:8px">{line}</div>
<div style="display:flex;align-items:center;gap:26px;margin-top:20px"><span class=size>Size {s}</span><span class=ub style="color:var(--or);font-weight:900;font-size:66px">{rs(p)}</span></div>
</div>{pol}</div>'''
def hook(skus, W=1080, Hh=1350):
    g = ''
    for k, sku in enumerate(skus[:6]):
        x = 44 + (k % 3) * 336; y = 430 + (k // 3) * 420
        g += f'''<div class=ph style="left:{x}px;top:{y}px;width:320px;height:400px;border-radius:22px"><img src="ph/{ITEMS[sku][0]}"></div>
<div class=ub style="position:absolute;left:{x+14}px;top:{y+340}px;background:var(--ch);color:var(--cream);font-weight:800;font-size:24px;padding:8px 14px;border-radius:30px">{rs(items[sku]["price"])}</div>'''
    mn = min(items[s]["price"] for s in ITEMS if items[s]["status"] == "Listed")
    return f'''<div class=c style="width:{W}px;height:{Hh}px"><div class=knit></div>
<div style="position:absolute;left:48px;top:46px;font-weight:800;font-size:24px;letter-spacing:.2em">ABCTHRIFT · SAHIWAL</div>
<div style="position:absolute;right:48px;top:46px;font-weight:800;font-size:24px;letter-spacing:.2em;color:var(--or)">SWIPE →</div>
<div class=ub style="position:absolute;left:44px;top:100px;font-weight:900;font-size:128px;line-height:.95">Winter<br>is <span style="color:var(--or)">here.</span></div>
<div style="position:absolute;right:48px;top:150px;width:360px;text-align:right;font-weight:700;font-size:29px;line-height:1.3">Original-brand jackets, coats &amp; kids wear<br><b class=ub style="font-size:44px;color:var(--or);white-space:nowrap">from {rs(mn)}</b></div>
{g}
<div style="position:absolute;left:0;right:0;bottom:0;height:62px;background:var(--ch);color:var(--cream);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:24px;letter-spacing:.06em">Cash on delivery · 7-day returns · WhatsApp 0322 4631990</div>
</div>'''
def end(W=1080, Hh=1350):
    return f'''<div class=c style="width:{W}px;height:{Hh}px;background:var(--ch);color:var(--cream)">
<div class=ub style="position:absolute;left:64px;top:110px;font-weight:900;font-size:120px;line-height:.98">Liked a<br><span style="color:var(--or)">piece?</span></div>
<div style="position:absolute;left:64px;top:400px;font-weight:700;font-size:38px;line-height:1.4;color:var(--tan)">Send the photo on WhatsApp.<br>Every piece is 1 of 1.</div>
<div class=ub style="position:absolute;left:64px;top:560px;background:#25d366;color:#fff;font-weight:800;font-size:70px;padding:24px 40px;border-radius:70px">0322 4631990</div>
<div style="position:absolute;left:64px;top:780px;font-weight:800;font-size:36px;line-height:1.75">✓ Cash on delivery all over Pakistan<br>✓ 7-day easy returns<br>✓ Free delivery on Rs 1,999+</div>
<div class=ub style="position:absolute;left:64px;bottom:80px;font-weight:800;font-size:46px">abcthrift<span style="color:var(--or)">.store</span></div>
</div>'''
if __name__ == "__main__":
    para = sys.argv[1]  # unsold Paragona sku or "none"
    order = [para] if para != "none" else []
    order += ["ST-COA-0066", "ST-COA-0046", "ST-COA-0038", "ST-JAC-0063", "ST-PUF-0060", "ST-HOO-0033", "ST-COA-0043", "ST-COA-0022", "ST-JAC-0061", "ST-HOO-0062", "ST-KID-0065", "ST-KID-0064", "ST-SWE-0057", "ST-KID-0056"]
    order = [s for s in order if items[s]["status"] == "Listed"]
    hk = [order[0], "ST-COA-0066", "ST-JAC-0063", "ST-COA-0046", "ST-KID-0065", "ST-HOO-0033"] if para != "none" else ["ST-COA-0038", "ST-COA-0066", "ST-JAC-0063", "ST-COA-0046", "ST-KID-0065", "ST-HOO-0033"]
    pages = {"00-hook": hook(hk)}
    for i, s in enumerate(order, 1): pages[f"{i:02d}-{s}"] = card(s)
    pages[f"{len(order)+1:02d}-end"] = end()
    for k, v in pages.items(): open(f'/tmp/w3/html/{k}.html', 'w').write(HEAD + v + '</body></html>')
    json.dump(list(pages), open('/tmp/w3/pages.json', 'w'))
    print(order)
