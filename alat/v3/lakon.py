"""Short lakon 9:16 (dua tokoh flat + balon dialog) untuk @latih_nalar, sistem desain v3.

Masukan JSON: dur, turns [{who, t0, t1, text, mood}], props [{id, at}], end {t0, html}.
Keluaran MP4 1080x1920 30fps; suara dialog digabung di vidIQ compose.
Pakai: python3 lakon.py lakon.json keluaran.mp4
"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
from tema import BASE, BG, BG2, INK, MUTED, LIME, CORAL, MONO, SANS
from short_narasi import pad

W, H, FPS = 1080, 1920, 30
SKIN = ["#F2C6A0", "#D9A07A"]

def tokoh(id_, x, rambut, baju, skin, cewek=False):
    hair = (f'<path d="M-92,-10 Q-100,-120 0,-125 Q100,-120 92,-10 L92,70 Q70,40 70,-20 Q0,-60 -70,-20 Q-70,40 -92,70Z" fill="{rambut}"/>'
            if cewek else f'<path d="M-88,-20 Q-90,-118 0,-118 Q90,-118 88,-20 Q60,-75 0,-72 Q-60,-75 -88,-20Z" fill="{rambut}"/>')
    return f"""
<g id="{id_}" transform="translate({x},1180) scale(1.25)">
 <ellipse cx="0" cy="250" rx="150" ry="22" fill="rgba(0,0,0,.25)"/>
 <g class="body">
  <rect x="-120" y="60" width="240" height="200" rx="90" fill="{baju}"/>
  <g class="armL"><rect x="-150" y="80" width="52" height="150" rx="26" fill="{baju}"/><circle cx="-124" cy="232" r="26" fill="{skin}"/></g>
  <g class="armR"><rect x="98" y="80" width="52" height="150" rx="26" fill="{baju}"/><circle cx="124" cy="232" r="26" fill="{skin}"/></g>
  <g class="head">
   <circle cx="0" cy="-20" r="100" fill="{skin}"/>
   {hair}
   <g class="eyes"><ellipse cx="-36" cy="-18" rx="11" ry="14" fill="{BG}"/><ellipse cx="36" cy="-18" rx="11" ry="14" fill="{BG}"/></g>
   <path class="brow" d="M-54,-46 L-20,-50 M20,-50 L54,-46" stroke="{BG}" stroke-width="7" stroke-linecap="round" fill="none"/>
   <ellipse class="mouth" cx="0" cy="30" rx="22" ry="6" fill="#7A2E2A"/>
   <circle cx="-62" cy="12" r="12" fill="rgba(255,107,87,.25)"/><circle cx="62" cy="12" r="12" fill="rgba(255,107,87,.25)"/>
  </g>
 </g>
</g>"""

CSS = BASE + f"""
body{{width:{W}px;height:{H}px}}
#logo{{position:absolute;left:72px;top:232px}}
#kick{{position:absolute;left:72px;top:300px}}
svg#st{{position:absolute;left:0;top:0}}
.bub{{position:absolute;top:470px;width:600px;background:{INK};color:{BG};border-radius:34px;padding:30px 36px;
  font:800 46px/1.18 {SANS};letter-spacing:-1px;opacity:0}}
.bub:after{{content:"";position:absolute;bottom:-26px;width:0;height:0;border:26px solid transparent;border-top-color:{INK};border-bottom:0}}
#bR{{left:72px}} #bR:after{{left:110px}}
#bN{{right:150px}} #bN:after{{right:110px}}
.lab{{position:absolute;top:1540px;width:400px;text-align:center;font:700 30px/1.3 {MONO};color:{MUTED}}}
.lab b{{display:block;font:800 44px/1.1 {SANS};color:{INK};letter-spacing:-1px;margin-bottom:6px}}
#lR{{left:60px}} #lN{{left:560px}}
.prop{{position:absolute;opacity:0;font:800 34px/1 {MONO};padding:16px 20px;border-radius:16px}}
#end{{position:absolute;inset:0;background:{BG};opacity:0;padding:420px 150px 600px 72px;display:flex;flex-direction:column;justify-content:center;gap:34px}}
.big{{font:800 96px/1.02 {SANS};letter-spacing:-3px}} .mid{{font:800 64px/1.08 {SANS};letter-spacing:-1.5px}}
.l{{color:{LIME}}} .c{{color:{CORAL}}} .m{{color:{MUTED}}}
.el{{opacity:0}}
"""

JS = r"""
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
let D;
function setup(d){D=d;}
function g(id){return document.getElementById(id);}
function pose(id,t,talking,mood,phase){
  const el=g(id); const bob=Math.sin(t*2.4+phase)*4;
  const talkBounce=talking?Math.abs(Math.sin(t*9))*6:0;
  let headRot=talking?Math.sin(t*3.1+phase)*3:0, slump=0;
  if(mood==='sad'){headRot=8*(id==='R'?1:-1); slump=14;}
  el.querySelector('.body').setAttribute('transform',`translate(0,${bob-talkBounce+slump})`);
  el.querySelector('.head').setAttribute('transform',`rotate(${headRot} 0 -20)`);
  const m=el.querySelector('.mouth');
  let ry=6, rx=22;
  if(talking){ry=6+Math.abs(Math.sin(t*17+phase))*16*(0.6+0.4*Math.abs(Math.sin(t*5)));}
  if(mood==='happy'&&!talking){ry=10; rx=30;}
  if(mood==='sad'){rx=18; ry=talking?ry*0.6:4;}
  m.setAttribute('ry',ry); m.setAttribute('rx',rx);
  const blink=((t+phase)%3.7)<0.12; el.querySelector('.eyes').setAttribute('transform',blink?'translate(0,-18) scale(1,0.15) translate(0,18)':'');
  const br=el.querySelector('.brow');
  br.setAttribute('transform', mood==='excited'?'translate(0,-10)':(mood==='sad'?'translate(0,6)':''));
  const arm=el.querySelector(id==='R'?'.armR':'.armL');
  const wave=(talking&&mood==='excited')?-60-Math.sin(t*8)*15:(talking?-20-Math.sin(t*4)*10:0);
  arm.setAttribute('transform',`rotate(${id==='R'?wave:-wave} ${id==='R'?124:-124} 90)`);
}
function render(t){
  let cur=null; D.turns.forEach(x=>{if(t>=x.t0&&t<x.t1+0.25) cur=x;});
  const moodOf=w=>{let m='';D.turns.forEach(x=>{if(x.who===w&&t>=x.t0) m=x.mood||'';}); return m;};
  pose('R',t,cur&&cur.who==='R'&&t<cur.t1,moodOf('R'),0);
  pose('N',t,cur&&cur.who==='N'&&t<cur.t1,moodOf('N'),1.3);
  ['R','N'].forEach(w=>{
    const b=g('b'+w);
    if(cur&&cur.who===w){const p=ease((t-cur.t0)/0.25); b.style.opacity=p; b.style.transform=`translateY(${(1-p)*30}px) scale(${0.92+0.08*p})`; b.textContent=cur.text;}
    else b.style.opacity=0;
  });
  D.props.forEach(p=>{const e=g(p.id); const q=ease((t-p.at)/0.35); e.style.opacity=q; e.style.transform=`translateY(${(1-q)*30}px)`;});
  const e=g('end'); const q=ease((t-D.end.t0)/0.4); e.style.opacity=q;
  e.querySelectorAll('.el').forEach(x=>{const r=ease((t-parseFloat(x.dataset.at))/0.4); x.style.opacity=r; x.style.transform=`translateY(${(1-r)*30}px)`;});
}
"""

async def main(src, out):
    s = json.load(open(src))
    stage = f"""<svg id="st" width="{W}" height="{H}">
 <rect x="0" y="1488" width="{W}" height="4" fill="rgba(234,247,228,.12)"/>
 {tokoh("R", 280, '#2B2B2B', '#3D7DD8', SKIN[0])}
 {tokoh("N", 770, '#5A3A2A', '#E0A43A', SKIN[1], cewek=True)}
</svg>"""
    props = "".join(f'<div id="{p["id"]}" class="prop" style="{p["style"]}">{p["html"]}</div>' for p in s["props"])
    html = f"""<html><head><style>{CSS}</style></head><body><div class="grid"></div>
<div id="logo" class="logo">nalar<i></i></div><div id="kick" class="kick">{s['kick']}</div>
{stage}<div id="bR" class="bub"></div><div id="bN" class="bub"></div>
<div id="lR" class="lab">{s['labR']}</div><div id="lN" class="lab">{s['labN']}</div>{props}
<div id="end">{s['end']['html']}</div><script>{JS}</script></body></html>"""
    wav = out.replace(".mp4", "-pad.wav"); pad(s["dur"], wav, vol=0.03)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.set_content(html); await pg.evaluate("document.fonts.ready")
        await pg.evaluate("d=>setup(d)", s)
        n = int(s["dur"] * FPS)
        for f in range(n):
            await pg.evaluate(f"render({f / FPS})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await b.close()
    ff.stdin.close(); ff.wait(); print("selesai", out)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
