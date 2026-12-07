"""Sistem desain v3 @latih_nalar (insight Felicya Loe).
v2: 60-30-10, hierarki, white space seragam, grid, rule of thirds.
v3: kontras & keterbacaan — kata kunci judul pakai blok stabilo (teks navy di atas aksen),
    angka besar navy + garis aksen, uji grayscale & rasio kontras otomatis, pasangan font tetap 2 (Anton + Inter).
"""
import asyncio
from playwright.async_api import async_playwright
# 60% kertas, 30% navy, 10% satu aksen per topik
BG="#F6F1E7"; NAVY="#14274A"; INK="#14274A"; MUTED="#5B6478"
ACC={"twk":"#E8523F","tiu":"#F2A516","tkp":"#3FA37C","skd":"#F2A516"}
M=96  # margin seragam di 4 sisi (kelipatan 8)
CSS=f"""
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:{BG};font-family:'Inter',sans-serif;color:{INK};position:relative;overflow:hidden}}
.grain{{position:absolute;inset:0;opacity:.25;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/></filter><rect width='160' height='160' filter='url(%23n)' opacity='.35'/></svg>")}}
.top{{position:absolute;left:{M}px;right:{M}px;top:{M}px;display:flex;justify-content:space-between;align-items:center}}
.kicker{{font:700 24px/1 'Inter';letter-spacing:4px;text-transform:uppercase;color:{NAVY}}}
.kicker i{{display:inline-block;width:14px;height:14px;border-radius:50%;background:var(--a);margin-right:14px;vertical-align:middle}}
.num{{font:700 24px/1 'Inter';color:{MUTED}}}
.body{{position:absolute;left:{M}px;right:{M}px;top:var(--t,400px)}}
.h1{{font:400 132px/0.98 'Anton';text-transform:uppercase;color:{NAVY};letter-spacing:1px}}
.h2{{font:400 96px/1 'Anton';text-transform:uppercase;color:{NAVY}}}
.hl{{background:linear-gradient(var(--a),var(--a)) 0 54%/100% 74% no-repeat;color:{NAVY};padding:0 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.lead{{font:500 38px/1.45 'Inter';color:{MUTED};margin-top:40px;max-width:820px}}
.card{{background:{NAVY};color:#F6F1E7;border-radius:24px;padding:48px;margin-top:48px;font:500 36px/1.5 'Inter'}}
.card b{{color:var(--a);font-weight:800}}
.row{{display:flex;gap:24px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(246,241,231,.15);font:500 31px/1.35 'Inter'}} .row:last-child{{border:0}}
.pt{{flex:0 0 64px;height:64px;border-radius:16px;display:flex;align-items:center;justify-content:center;font:400 40px/1 'Anton';color:{NAVY};background:#F6F1E7}}
.pt.best{{background:var(--a);color:{NAVY}}}
.big{{font:400 220px/1 'Anton';color:{NAVY};display:inline-block;border-bottom:24px solid var(--a);padding-bottom:8px}}
.foot{{position:absolute;left:{M}px;right:{M}px;bottom:{M}px;display:flex;justify-content:space-between;align-items:center;font:700 24px/1 'Inter';color:{NAVY}}}
.dots span{{display:inline-block;width:10px;height:10px;border-radius:5px;background:#C9C2B3;margin-left:8px}} .dots span.on{{width:34px;background:var(--a)}}
.src{{font:500 24px/1.3 'Inter';color:{MUTED};margin-top:24px}}
.cta{{display:inline-block;background:var(--a);color:{NAVY};font:800 36px/1 'Inter';padding:28px 44px;border-radius:999px;margin-top:56px}}
"""
def page(body,topic,i,n,kicker,t=400):
    dots="".join(f"<span class='{ 'on' if k==i else ''}'></span>" for k in range(1,n+1))
    return f"""<html><head><style>{CSS}</style></head><body style='--a:{ACC[topic]};--t:{t}px'><div class='grain'></div>
<div class='top'><div class='kicker'><i></i>{kicker}</div><div class='num'>{i:02d}/{n:02d}</div></div>
<div class='body'>{body}</div>
<div class='foot'><span>@latih_nalar</span><span class='dots'>{dots}</span></div></body></html>"""
async def render(jobs, uji=True):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); pg=await b.new_page(viewport={"width":1080,"height":1350})
        for html,out in jobs:
            await pg.set_content(html); await pg.wait_for_timeout(150); await pg.screenshot(path=out)
            if uji: uji_grayscale(out)
        await b.close()

# --- Uji kontras (aturan 7) ---
def _lum(h):
    c=[int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def rasio(a,b):
    """Rasio kontras WCAG antara dua warna hex."""
    x,y=sorted([_lum(a),_lum(b)],reverse=True); return (x+0.05)/(y+0.05)
def cek_palet():
    """Pasangan teks/latar yang dipakai CSS harus >= 3:1 (teks besar) / 4.5:1 (isi)."""
    pasangan=[("isi muted di kertas",MUTED,BG,4.5),("teks kertas di kartu navy","#F6F1E7",NAVY,4.5)]
    for k,a in ACC.items():
        pasangan+= [(f"navy di stabilo {k}",NAVY,a,3.0),(f"aksen {k} di kartu navy",a,NAVY,3.0)]
    gagal=[(n,round(rasio(a,b),2)) for n,a,b,m in pasangan if rasio(a,b)<m]
    assert not gagal, f"Kontras kurang: {gagal}"
    return True
def uji_grayscale(path):
    """Simpan versi abu-abu (<nama>-abu.png) untuk dicek mata: kata kunci harus tetap menonjol."""
    from PIL import Image
    Image.open(path).convert("L").save(path.rsplit('.',1)[0]+"-abu.png")
cek_palet()
