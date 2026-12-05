"""Sistem desain v2 @latih_nalar (insight Felicya Loe: 60-30-10, hierarki, white space seragam, grid, rule of thirds)."""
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
.hl{{color:var(--a)}}
.lead{{font:500 38px/1.45 'Inter';color:{MUTED};margin-top:40px;max-width:820px}}
.card{{background:{NAVY};color:#F6F1E7;border-radius:24px;padding:48px;margin-top:48px;font:500 36px/1.5 'Inter'}}
.card b{{color:var(--a);font-weight:800}}
.row{{display:flex;gap:24px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(246,241,231,.15);font:500 31px/1.35 'Inter'}} .row:last-child{{border:0}}
.pt{{flex:0 0 64px;height:64px;border-radius:16px;display:flex;align-items:center;justify-content:center;font:400 40px/1 'Anton';color:{NAVY};background:#F6F1E7}}
.pt.best{{background:var(--a);color:{NAVY}}}
.big{{font:400 220px/1 'Anton';color:var(--a)}}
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
async def render(jobs):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); pg=await b.new_page(viewport={"width":1080,"height":1350})
        for html,out in jobs:
            await pg.set_content(html); await pg.wait_for_timeout(150); await pg.screenshot(path=out)
        await b.close()
