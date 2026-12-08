import json, subprocess, os
I=[ # sku, brand, line, size, price, front, back, tagkind
("ST-PUF-0060","Prospecs","Men · Hooded quilted puffer vest","3XL",1499,"ST-PUF-0060-front-342240.jpg","ST-PUF-0060-back-342241.jpg","tag"),
("ST-JAC-0061","Jennyfer","Women · Maroon bomber jacket","S",1199,"ST-JAC-0061-front-342244.jpg","ST-JAC-0061-back-342245.jpg","tag"),
("ST-JAC-0063","F&amp;F","Men · Navy bomber jacket","L",1499,"ST-JAC-0063-front-342253.jpg","ST-JAC-0063-back-342254.jpg","tag"),
("ST-COA-0066","Ellen Rose","Women · Fur-lined winter jacket","6XL",1999,"ST-COA-0066-front-x5453.jpg","ST-COA-0066-back-xc66d.jpg","tag"),
("ST-HOO-0062","Geek Lighting","Men · Zip-up hoodie","L",999,"ST-HOO-0062-front-342247.jpg","ST-HOO-0062-back-342252.jpg","back"),
("ST-KID-0065","LH","Kids · Olive bomber jacket","14Y",999,"ST-KID-0065-front-342263.jpg","ST-KID-0065-back-xdb6e.jpg","tag"),
("ST-KID-0064","C360","Kids · Navy cotton jacket","3-4Y",799,"ST-KID-0064-front-342261.jpg","ST-KID-0064-back-342262.jpg","back"),
]
def rs(p): return f"Rs {p:,}"
HEAD='''<!doctype html><html><head><meta charset=utf-8><base href="file:///tmp/w/dd/">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,500;1,9..144,700&family=Space+Grotesk:wght@400;500;700&display=block" rel=stylesheet>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#d5dfe6;--ink:#14223b;--cr:#b3263e;--paper:#f4f1ea}
body{background:#888}
.c{position:relative;overflow:hidden;background:var(--bg);color:var(--ink);font-family:'Space Grotesk',sans-serif}
.c::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at 15% 8%,rgba(255,255,255,.55),transparent 40%),radial-gradient(circle at 90% 95%,rgba(20,34,59,.10),transparent 45%)}
.top{position:absolute;left:60px;right:60px;top:44px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.22em;font-weight:700;text-transform:uppercase}
.top i{font-style:normal;color:var(--cr)}
.ph{position:absolute;border-radius:34px;overflow:hidden;background:#eee;box-shadow:0 20px 50px rgba(20,34,59,.25)}
.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.tag{position:absolute;border-radius:50%;overflow:hidden;border:9px solid var(--paper);box-shadow:0 14px 34px rgba(20,34,59,.35)}
.tag img{width:100%;height:100%;object-fit:cover}
.tl{position:absolute;background:var(--ink);color:var(--paper);font-weight:700;font-size:20px;letter-spacing:.16em;padding:9px 16px;border-radius:40px;text-transform:uppercase;white-space:nowrap}
.brand{font-family:'Fraunces',serif;font-style:italic;font-weight:700;line-height:.95;letter-spacing:-.01em}
.meta{font-size:30px;font-weight:500}
.size{display:inline-block;border:3px solid var(--ink);border-radius:40px;padding:6px 20px;font-weight:700;font-size:30px;margin-top:14px}
.stamp{position:absolute;border-radius:50%;background:var(--cr);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(-9deg);box-shadow:0 12px 30px rgba(179,38,62,.4)}
.stamp b{font-family:'Fraunces',serif;font-weight:600;line-height:1}
.stamp small{font-size:18px;letter-spacing:.18em;font-weight:700;opacity:.9}
.snow{position:absolute;color:#fff;opacity:.9;font-size:40px}
</style></head><body>'''
def card(i,n,it,W=1080,H=1350):
    sku,b,line,size,p,fr,bk,tk=it
    ins=f"tagc/{sku}.jpg" if tk=="tag" else f"clean/{bk}"
    lab="Real brand tag" if tk=="tag" else "Back view"
    orig='<div style="font-size:22px;letter-spacing:.2em;font-weight:700;color:var(--cr);margin-bottom:10px">ORIGINAL BRAND · 1 PIECE</div>' if tk=="tag" else '<div style="font-size:22px;letter-spacing:.2em;font-weight:700;color:var(--cr);margin-bottom:10px">HANDPICKED · 1 PIECE</div>'
    bs=96 if len(b)<9 else 76
    return f'''<div class=c style="width:{W}px;height:{H}px">
<div class=top><span>December <i>Drop</i></span><span>{i:02d} / {n:02d}</span></div>
<div class=ph style="left:60px;top:110px;width:960px;height:880px"><img src="clean/{fr}"></div>
<div class=tag style="right:84px;top:700px;width:270px;height:270px"><img src="{ins}"></div>
<div class=tl style="right:110px;top:950px">{lab}</div>
<div style="position:absolute;left:66px;top:1030px;width:640px">{orig}<div class=brand style="font-size:{bs}px">{b}</div>
<div class=meta style="margin-top:12px">{line}</div><div class=size>Size {size}</div></div>
<div class=stamp style="right:70px;top:1060px;width:230px;height:230px"><small>ONLY</small><b style="font-size:52px">{rs(p)}</b><small style="margin-top:6px">COD</small></div>
</div>'''
def cover(W=1080,H=1350):
    g=''.join(f'<div class=ph style="left:{60+(k%2)*490}px;top:{330+(k//2)*400}px;width:470px;height:380px;border-radius:26px"><img src="clean/{I[k][5]}"></div>' for k in range(4))
    return f'''<div class=c style="width:{W}px;height:{H}px">
<div class=top><span>ABCThrift · Sahiwal</span><span>Swipe <i>→</i></span></div>
<div style="position:absolute;left:60px;top:110px"><div class=brand style="font-size:150px">December</div><div style="font-size:52px;font-weight:700;letter-spacing:.3em;margin-top:6px">DROP · <span style="color:var(--cr)">7 NEW</span></div></div>
{g}
<div style="position:absolute;left:60px;bottom:56px;right:60px;display:flex;justify-content:space-between;align-items:center"><div class=meta style="font-size:34px;line-height:1.3">Original brands · winter jackets<br><b>From Rs 799</b> · Cash on delivery</div></div>
<div class=stamp style="right:70px;bottom:40px;width:220px;height:220px"><small>FREE</small><b style="font-size:40px">Delivery</b><small style="margin-top:6px">RS 1,999+</small></div>
</div>'''
def end(W=1080,H=1350):
    return f'''<div class=c style="width:{W}px;height:{H}px;background:var(--ink);color:var(--paper)">
<div class=top style="color:var(--paper)"><span>December <i>Drop</i></span><span>ABCThrift</span></div>
<div style="position:absolute;left:70px;top:{H*0.22}px;right:70px">
<div class=brand style="font-size:120px">1 piece each.</div><div class=brand style="font-size:120px;color:#f08a9b">Gone is gone.</div>
<div style="font-size:38px;margin-top:60px;line-height:1.6">WhatsApp to order<br><b style="font-size:72px;letter-spacing:.02em">0322 4631990</b></div>
<div style="font-size:30px;margin-top:40px;line-height:1.7;opacity:.9">Cash on delivery all over Pakistan<br>Free delivery on Rs 1,999+ · 7-day returns<br><b>abcthrift.store</b></div></div></div>'''
def feed(W=1080,H=1350):
    g=''
    for k in range(4):
        it=I[k]; x=50+(k%2)*500; y=230+(k//2)*540
        g+=f'''<div class=ph style="left:{x}px;top:{y}px;width:480px;height:440px;border-radius:26px"><img src="clean/{it[5]}"></div>
<div class=tag style="left:{x+340}px;top:{y+300}px;width:130px;height:130px;border-width:6px"><img src="tagc/{it[0]}.jpg"></div>
<div style="position:absolute;left:{x+4}px;top:{y+450}px"><span class=brand style="font-size:40px">{it[1]}</span><span style="font-size:24px;font-weight:700;margin-left:12px">{it[3]} · <span style="color:var(--cr)">{rs(it[4])}</span></span></div>'''
    return f'''<div class=c style="width:{W}px;height:{H}px">
<div class=top><span>December <i>Drop</i></span><span>Real brand tags</span></div>
<div class=brand style="position:absolute;left:50px;top:95px;font-size:100px">Just landed.</div>
{g}
<div style="position:absolute;left:50px;bottom:40px;font-size:30px;font-weight:700">WhatsApp 0322 4631990 · COD · abcthrift.store</div></div>'''
def story(W=1080,H=1920):
    g=''
    for k in range(6):
        it=I[k]; x=50+(k%2)*500; y=420+(k//2)*400
        g+=f'''<div class=ph style="left:{x}px;top:{y}px;width:480px;height:330px;border-radius:24px"><img src="clean/{it[5]}"></div>
<div style="position:absolute;left:{x+4}px;top:{y+336}px"><span class=brand style="font-size:36px">{it[1]}</span><span style="font-size:24px;font-weight:700;margin-left:10px">{it[3]} · <span style="color:var(--cr)">{rs(it[4])}</span></span></div>'''
    return f'''<div class=c style="width:{W}px;height:{H}px">
<div class=top style="top:150px"><span>ABCThrift</span><span>1 piece each</span></div>
<div style="position:absolute;left:50px;top:210px"><span class=brand style="font-size:140px">December</span><span style="font-size:56px;font-weight:700;letter-spacing:.25em;margin-left:20px;color:var(--cr)">DROP</span></div>
{g}
<div style="position:absolute;left:50px;right:50px;top:1640px;background:var(--ink);color:var(--paper);border-radius:30px;padding:30px 40px;font-size:34px;line-height:1.4"><b style="font-size:48px">WhatsApp 0322 4631990</b><br>COD · Free delivery Rs 1,999+ · 7-day returns</div></div>'''
def reelcard(it,mode,W=1080,H=1920):
    sku,b,line,size,p,fr,bk,tk=it
    if mode=="front": img=f"clean/{fr}"; lab=""
    elif mode=="back": img=f"clean/{bk}"; lab="Back"
    else: img=f"tagc/{sku}.jpg"; lab="Real brand tag"
    chip=f'<div class=tl style="left:80px;top:230px;font-size:28px">{lab}</div>' if lab else ''
    return f'''<div class=c style="width:{W}px;height:{H}px">
<div class=top style="top:150px"><span>December <i>Drop</i></span><span>ABCThrift</span></div>
<div class=ph style="left:50px;top:210px;width:980px;height:1260px"><img src="{img}" style="object-position:50% {'50%' if mode=='tag' else '45%'}"></div>{chip}
<div style="position:absolute;left:66px;top:1510px;width:680px"><div class=brand style="font-size:{100 if len(b)<9 else 80}px">{b}</div><div class=meta>{line}</div><div class=size>Size {size}</div></div>
<div class=stamp style="right:60px;top:1500px;width:250px;height:250px"><small>ONLY</small><b style="font-size:56px">{rs(p)}</b><small style="margin-top:6px">COD</small></div></div>'''
def reelhook(W=1080,H=1920):
    return f'''<div class=c style="width:{W}px;height:{H}px"><div style="position:absolute;left:70px;top:560px;right:70px">
<div style="font-size:40px;font-weight:700;letter-spacing:.3em;color:var(--cr)">NEW STOCK</div>
<div class=brand style="font-size:200px;margin-top:20px">December<br>Drop</div>
<div class=meta style="font-size:48px;margin-top:40px">7 branded winter pieces<br><b>from Rs 799</b></div></div></div>'''
pages={}
n=len(I)
pages['153-carousel/01-cover']=(cover(),1080,1350)
for k,it in enumerate(I): pages[f'153-carousel/{k+2:02d}-{it[0]}']=(card(k+1,n,it),1080,1350)
pages['153-carousel/09-order']=(end(),1080,1350)
pages['154-feed']=(feed(),1080,1350)
pages['155-story']=(story(),1080,1920)
pages['reel/00-hook']=(reelhook(),1080,1920)
for k,it in enumerate(I):
    for m in (['front','tag'] if it[7]=='tag' else ['front','back']):
        pages[f'reel/{k+1}-{m}']=(reelcard(it,m),1080,1920)
pages['reel/99-end']=(end(1080,1920),1080,1920)
json.dump({k:[v[1],v[2]] for k,v in pages.items()},open('pages.json','w'))
os.makedirs('html',exist_ok=True)
for k,(h,w,hh) in pages.items():
    open('html/'+k.replace('/','__')+'.html','w').write(HEAD+h+'</body></html>')
