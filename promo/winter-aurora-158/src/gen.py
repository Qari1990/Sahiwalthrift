"""158 'Aurora night' category carousels: ALL unsold winter stock in 5 carousels."""
import json, html as H
IT = {x["sku"]: x for x in json.load(open('/tmp/w4/items.json'))}
NICE = {"PARAGONA": "Paragona", "MIPHA": "Mipha", "RECEL": "Recel", "SIGGI WORKWEAR": "SIGGI", "NORTHVILLE": "Northville",
        "jodi by Kim Dong Su": "jodi", "American Eagle Outfitters": "American Eagle", "BERSHKA": "Bershka", "DASSY": "Dassy",
        "TOM TOMPSON": "Tom Tompson", "BRICE": "Brice", "Explorer Outdoor Garments": "Explorer", "Milano Italiano Fashion": "Milano",
        "ORCHESTRA": "Orchestra", "KIABI": "Kiabi", "TAPE A L'OEIL": "Tape à l'œil", "ABCThrift Select": "ABCThrift Select", "Okaïdi": "Okaïdi"}
TAG = {"ST-PUF-0047", "ST-COA-0066", "ST-COA-0046", "ST-COA-0043", "ST-HOO-0033", "ST-SWE-0057", "ST-KID-0056", "ST-PUF-0060", "ST-JAC-0061", "ST-JAC-0063", "ST-KID-0065"}
KIND = {"Puffer Jacket": "Puffer jacket", "Coat": "Winter jacket", "Jacket": "Jacket", "Hoodie": "Hoodie", "Sweatshirt": "Sweatshirt",
        "Kids Wear": "Jacket", "Polo": "Polo sweatshirt", "Leather Jacket": "Leather jacket", "Denim Jacket": "Puffer jacket"}
OVR = {"ST-PUF-0060": "Puffer vest", "ST-PUF-0041": "Puffer vest", "ST-PUF-0019": "Puffer vest", "ST-PUF-0018": "Utility vest",
       "ST-COA-0020": "Reversible fleece vest", "ST-HOO-0033": "Softshell jacket", "ST-PUF-0053": "Hoodie", "ST-PUF-0049": "Fleece sweater",
       "ST-COA-0022": "Sherpa corduroy jacket", "ST-COA-0038": "Hooded jacket", "ST-PUF-0013": "Hoodie", "ST-PUF-0037": "Fur-hood puffer"}
G = {"for men": "Men", "for women": "Women", "for kids": "Kids", "unisex": "Unisex"}
rs = lambda p: f"Rs {p:,}"
def info(s):
    x = IT[s]; b = NICE.get(x["brand"], x["brand"]); k = OVR.get(s, KIND.get(x["cat"], x["cat"]))
    return b, f'{G.get(x["gender"], "")} · {k}', x["size"], x["price"]
CAT = [
 ("jackets", "Men's", "Winter Jackets", ["ST-PUF-0047", "ST-PUF-0011", "ST-PUF-0001", "ST-PUF-0002", "ST-DEN-0004", "ST-PUF-0044", "ST-JAC-0063", "ST-COA-0038", "ST-COA-0022"], "single"),
 ("ladies", "Ladies", "Coats & Jackets", ["ST-COA-0066", "ST-COA-0046", "ST-COA-0043", "ST-JAC-0061", "ST-PUF-0021", "ST-PUF-0009"], "single"),
 ("vests", "Vests,", "Softshell & Leather", ["ST-PUF-0060", "ST-PUF-0041", "ST-PUF-0019", "ST-PUF-0018", "ST-COA-0020", "ST-HOO-0033", "ST-LEA-0016"], "single"),
 ("hoodies", "Hoodies &", "Sweatshirts", ["ST-SWE-0050", "ST-HOO-0062", "ST-PUF-0053", "ST-HOO-0052", "ST-SWE-0039", "ST-SWE-0031", "ST-SWE-0030", "ST-SWE-0017", "ST-SWE-0048", "ST-SWE-0051", "ST-PUF-0049", "ST-POL-0032"], "duo"),
 ("kids", "Kids", "Winter Wear", ["ST-KID-0065", "ST-KID-0064", "ST-KID-0056", "ST-PUF-0037", "ST-SWE-0057", "ST-PUF-0013", "ST-SWE-0058", "ST-SWE-0054", "ST-SWE-0036", "ST-SWE-0035", "ST-SWE-0029", "ST-SWE-0028", "ST-SWE-0027", "ST-SWE-0025", "ST-SWE-0024", "ST-SWE-0023", "ST-SWE-0015", "ST-SWE-0014", "ST-HOO-0012"], "quad"),
]
HEAD = '''<!doctype html><html><head><meta charset=utf-8><base href="file:///tmp/w4/">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Sora:wght@400;500;600;700&display=block" rel=stylesheet>
<style>*{margin:0;padding:0;box-sizing:border-box}
.c{position:relative;overflow:hidden;width:1080px;height:1350px;background:#070b18;color:#fff;font-family:Sora,sans-serif}
.au{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55}
.grain{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.05) 1px,transparent 1.3px);background-size:6px 6px}
.sy{font-family:Syne,sans-serif;letter-spacing:-.02em}
.fr{position:absolute;overflow:hidden;border-radius:30px;background:#ddd;box-shadow:0 30px 60px rgba(0,0,0,.5),0 0 0 1.5px rgba(255,255,255,.22)}
.fr img{width:100%;height:100%;object-fit:cover;object-position:50% 42%}
.gl{position:absolute;background:rgba(9,13,32,.74);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);border:1.5px solid rgba(255,255,255,.2);border-radius:26px}
.pill{display:inline-block;background:#fff;color:#070b18;font-family:Syne,sans-serif;font-weight:800;border-radius:60px;letter-spacing:-.01em}
.sz{display:inline-block;border:2px solid rgba(255,255,255,.55);border-radius:40px;font-weight:600}
.k{font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:#8ef0dc}
.top{position:absolute;left:50px;right:50px;top:40px;display:flex;justify-content:space-between;align-items:center;font-size:21px}
</style></head><body>'''
def bg(seed=0):
    p = [((-120, -160), (620, 520), '#1fb6a6'), ((640, 120), (560, 560), '#6d3df5'), ((300, 980), (700, 520), '#1d4ed8')]
    if seed % 2: p = [((560, -200), (640, 540), '#1fb6a6'), ((-200, 300), (600, 600), '#6d3df5'), ((500, 1000), (700, 520), '#0e7490')]
    return ''.join(f'<div class=au style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>' for (x, y), (w, h), c in p) + '<div class=grain></div>'
def top(label, i, n):
    return f'<div class=top><span class=k>❄ {label}</span><span class=sy style="font-weight:800;font-size:26px">ABC<span style="color:#8ef0dc">Thrift</span> <span style="font-family:Sora;font-weight:500;font-size:19px;opacity:.7;margin-left:10px">{i}/{n}</span></span></div>'
def single(s, label, i, n, seed):
    b, line, sz, p = info(s); bs = 84 if len(b) <= 9 else (66 if len(b) <= 13 else 54)
    tag = f'''<div class=fr style="right:70px;top:640px;width:220px;height:220px;border-radius:22px;border:6px solid #fff"><img src="tagc/{s}.jpg"></div>
<div class=k style="position:absolute;right:70px;top:874px;width:220px;text-align:center;font-size:15px;color:#fff;text-shadow:0 2px 8px #000">Real brand tag</div>''' if s in TAG else ''
    lab = "Original brand · 1 of 1" if "ABCThrift" not in b else "Handpicked · 1 of 1"
    return f'''<div class=c>{bg(seed)}{top(label, i, n)}
<div class=fr style="left:50px;top:100px;width:980px;height:850px"><img src="ph/{s}.jpg"></div>{tag}
<div class=gl style="left:50px;right:50px;top:900px;height:400px;padding:44px 50px">
<div class=k style="font-size:19px">{lab}</div>
<div class=sy style="font-weight:800;font-size:{bs}px;line-height:1.02;margin-top:14px">{H.escape(b)}</div>
<div style="font-size:30px;font-weight:500;opacity:.85;margin-top:10px">{line}</div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:30px"><span class=sz style="font-size:30px;padding:10px 26px">Size {sz}</span><span class=pill style="font-size:62px;padding:12px 40px">{rs(p)}</span></div>
</div></div>'''
def cell(s, x, y, w, h, small=False):
    b, line, sz, p = info(s); fs = (40 if len(b) <= 10 else 30) if not small else (32 if len(b) <= 10 else 25)
    tagb = '<div class=k style="font-size:13px;margin-bottom:6px">✓ Real tag</div>' if s in TAG else ''
    ih = 190 if not small else 165
    return f'''<div class=fr style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="ph/{s}.jpg"></div>
<div class=gl style="left:{x+14}px;top:{y+h-ih-14}px;width:{w-28}px;height:{ih}px;padding:16px 20px;border-radius:20px">{tagb}
<div class=sy style="font-weight:800;font-size:{fs}px;line-height:1.05;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{H.escape(b)}</div>
<div style="font-size:{19 if not small else 16}px;opacity:.8;margin-top:4px;white-space:nowrap">{line}</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px"><span class=sz style="font-size:{20 if not small else 17}px;padding:4px 14px">{sz}</span><span class=pill style="font-size:{34 if not small else 28}px;padding:6px 18px">{rs(p)}</span></div></div>'''
def duo(ss, label, i, n, seed):
    return f'<div class=c>{bg(seed)}{top(label, i, n)}' + ''.join(cell(s, 50 + k * 500, 110, 480, 1190) for k, s in enumerate(ss)) + '</div>'
def quad(ss, label, i, n, seed):
    out = f'<div class=c>{bg(seed)}{top(label, i, n)}'
    for k in range(4):
        x, y = 50 + (k % 2) * 500, 105 + (k // 2) * 615
        if k < len(ss): out += cell(ss[k], x, y, 480, 600, True)
        else: out += f'''<div class=gl style="left:{x}px;top:{y}px;width:480px;height:600px;padding:46px;border-radius:30px"><div class=sy style="font-weight:800;font-size:56px;line-height:1">More<br>daily.</div>
<div style="font-size:24px;opacity:.85;margin-top:24px;line-height:1.5">New pieces every week. WhatsApp for size &amp; photos.</div><div class=pill style="font-size:32px;padding:12px 24px;margin-top:34px;background:#25d366;color:#fff">0322 4631990</div></div>'''
    return out + '</div>'
def hook(t1, t2, ss, label, n, seed):
    mn = min(IT[s]["price"] for s in ss); k = len(ss)
    sub = "original brands" if not any("ABCThrift" in IT[s]["brand"] for s in ss) else "branded &amp; handpicked"
    cols = 3 if k <= 9 else (4 if k <= 12 else 5); w = (980 - (cols - 1) * 14) // cols
    rows = (k + cols - 1) // cols; h = min(int(w * 1.22), (810 - (rows - 1) * 14) // rows)
    g = ''.join(f'<div class=fr style="left:{50 + (j % cols) * (w + 14)}px;top:{390 + (j // cols) * (h + 14)}px;width:{w}px;height:{h}px;border-radius:18px"><img src="ph/{s}.jpg"></div>' for j, s in enumerate(ss))
    return f'''<div class=c>{bg(seed)}{top(label, 1, n)}
<div class=sy style="position:absolute;left:46px;top:108px;font-weight:800;font-size:{min(94, int(960 / (max(len(t1), len(t2)) * 0.82)))}px;line-height:.98;white-space:nowrap">{t1}<br><span style="background:linear-gradient(90deg,#8ef0dc,#a78bfa);-webkit-background-clip:text;color:transparent">{t2}</span></div>
<div style="position:absolute;left:50px;top:318px;font-size:30px;font-weight:500;opacity:.9">{k} pieces · {sub} · <b class=sy style="font-size:36px">from {rs(mn)}</b></div>
{g}
<div class=gl style="left:50px;right:50px;bottom:40px;height:78px;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:600;border-radius:40px">Swipe →  ·  Cash on delivery  ·  7-day returns  ·  WhatsApp 0322 4631990</div>
</div>'''
if __name__ == "__main__":
    pages = {}
    for ci, (slug, t1, t2, ss, mode) in enumerate(CAT):
        label = f"{t1} {t2}".replace(",", "")
        if mode == "single": cards = [[s] for s in ss]
        elif mode == "duo": cards = [ss[i:i + 2] for i in range(0, len(ss), 2)]
        else: cards = [ss[i:i + 4] for i in range(0, len(ss), 4)]
        n = len(cards) + 1
        pages[f"{slug}/00-hook"] = hook(t1, t2, ss, label, n, ci)
        for j, c in enumerate(cards, 2):
            f = single(c[0], label, j, n, ci + j) if mode == "single" else (duo(c, label, j, n, ci + j) if mode == "duo" else quad(c, label, j, n, ci + j))
            pages[f"{slug}/{j-1:02d}"] = f
    import os
    for k, v in pages.items():
        os.makedirs(os.path.dirname(f'/tmp/w4/html/{k}'), exist_ok=True)
        open(f'/tmp/w4/html/{k}.html', 'w').write(HEAD + v + '</body></html>')
    json.dump(list(pages), open('/tmp/w4/pages.json', 'w'))
    print(len(pages), sum(len(c[3]) for c in CAT))
