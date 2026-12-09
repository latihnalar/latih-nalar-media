"""Short 9:16 bernarasi (Agen Video) untuk @latih_nalar, sistem desain v3.

Masukan: berkas JSON adegan + kata bertimestamp (dari transkrip suara).
Keluaran: MP4 1080x1920 30fps tanpa suara narasi (narasi digabung di vidIQ compose),
dengan subtitle kata-per-kata dan latar musik pad yang sangat pelan.

Pakai: python3 short_narasi.py adegan.json keluaran.mp4
"""
import asyncio, json, subprocess, sys, wave
import numpy as np
from playwright.async_api import async_playwright
sys.path.insert(0, __import__("os").path.dirname(__file__))
from tema import BASE, BG, BG2, INK, MUTED, LIME, CORAL, MONO, SANS

W, H, FPS = 1080, 1920, 30

CSS = BASE + f"""
body{{width:{W}px;height:{H}px}}
#logo{{position:absolute;left:72px;top:232px}}
#prog{{position:absolute;left:72px;right:150px;top:296px;height:6px;background:rgba(234,247,228,.08);border-radius:3px}}
#prog i{{display:block;height:100%;background:{LIME};border-radius:3px;width:0}}
.sc{{position:absolute;left:72px;right:150px;top:360px;bottom:600px;display:flex;flex-direction:column;justify-content:center;gap:30px}}
.el{{opacity:0;will-change:transform,opacity}}
.big{{font:800 104px/1.0 {SANS};letter-spacing:-3px}}
.mid{{font:800 74px/1.06 {SANS};letter-spacing:-2px}}
.l{{color:{LIME}}} .c{{color:{CORAL}}} .m{{color:{MUTED}}}
.row{{display:flex;gap:24px}}
.who{{flex:1;background:{BG2};border-radius:28px;padding:34px 30px;border:3px solid transparent}}
.who .n{{font:700 28px/1 {MONO};color:{MUTED};letter-spacing:1px}}
.who .v{{font:800 52px/1.05 {SANS};margin-top:22px}}
.who .a{{font:800 90px/1 {SANS};margin-top:10px}}
.who.up{{border-color:{LIME}}} .who.dn{{border-color:{CORAL}}}
.item{{display:flex;align-items:center;gap:24px;background:{BG2};border-radius:22px;padding:26px 30px;font:700 44px/1.15 {SANS}}}
.item .d{{flex:0 0 22px;height:22px;border-radius:50%}}
.q{{background:{BG2};border-left:10px solid {LIME};border-radius:20px;padding:38px 40px;font:800 60px/1.12 {SANS};letter-spacing:-1.5px}}
#sub{{position:absolute;left:72px;right:150px;top:1330px;height:180px;display:flex;align-items:center;justify-content:center;text-align:center;
  font:800 58px/1.18 {SANS};letter-spacing:-1px;color:{INK}}}
#sub span{{padding:0 6px;border-radius:10px}}
#sub span.on{{color:{BG};background:{LIME}}}
"""

JS = r"""
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
let D=null;
function setup(data){
  D=data;
  const root=document.getElementById('scenes');
  data.scenes.forEach((s,i)=>{
    const d=document.createElement('div'); d.className='sc'; d.id='sc'+i; d.style.opacity=0;
    d.innerHTML=s.html; root.appendChild(d);
  });
}
function render(t){
  document.querySelector('#prog i').style.width=(100*t/D.dur)+'%';
  D.scenes.forEach((s,i)=>{
    const d=document.getElementById('sc'+i);
    const fin=ease((t-s.t0)/0.35), fout=1-ease((t-(s.t1-0.25))/0.25);
    const vis=(t>=s.t0-0.01&&t<s.t1+0.01)?Math.min(fin,fout):0;
    d.style.opacity=vis; d.style.transform=`translateY(${(1-fin)*40}px)`;
    if(!vis) return;
    d.querySelectorAll('.el').forEach(e=>{
      const at=parseFloat(e.dataset.at||s.t0); const p=ease((t-at)/0.4);
      e.style.opacity=p; e.style.transform=`translateY(${(1-p)*36}px) scale(${0.96+0.04*p})`;
    });
  });
  // subtitle: potongan kata, kata yang sedang diucapkan disorot
  const w=D.words; let k=-1;
  for(let i=0;i<w.length;i++){ if(w[i].s<=t) k=i; }
  const sub=document.getElementById('sub');
  if(k<0||t>w[w.length-1].e+0.3){ sub.innerHTML=''; return; }
  const c=w[k].c; const ws=w.filter(x=>x.c===c);
  sub.innerHTML=ws.map(x=>`<span class="${x===w[k]&&t<=x.e+0.05?'on':''}">${x.w}</span>`).join(' ');
}
"""

def kata(trans):
    """Ubah teks 'detik kata detik-detik kata.' jadi daftar {w,s,e,c} dengan potongan maks 4 kata."""
    tok = trans.split(); ws = []
    for i in range(0, len(tok), 2):
        t, w = tok[i], tok[i + 1]
        s, e = (map(float, t.split("-")) if "-" in t else (float(t), None))
        ws.append({"w": w, "s": s, "e": e})
    for i, x in enumerate(ws):
        if x["e"] is None:
            x["e"] = ws[i + 1]["s"] if i + 1 < len(ws) else x["s"] + 0.5
    c = n = 0
    for x in ws:
        x["c"] = c; n += 1
        if n >= 4 or x["w"][-1] in ".,?!":
            c += 1; n = 0
    return ws

def pad(dur, path, vol=0.035):
    sr = 44100; t = np.arange(int(dur * sr)) / sr; y = np.zeros_like(t)
    chords = [[220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7], [164.8, 207.7, 246.9]]
    seg = 7.2
    for i in range(int(dur / seg) + 1):
        m = (t >= i * seg) & (t < i * seg + seg + 1.5); tt = t[m] - i * seg
        env = np.minimum(1, tt / 1.5) * np.minimum(1, np.maximum(0, (seg + 1.5 - tt) / 1.5))
        for f in chords[i % 4]:
            y[m] += vol * env * np.sin(2 * np.pi * f * tt)
    y *= np.minimum(1, (dur - t) / 1.0) * np.minimum(1, t / 1.0)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 30000).astype("<i2").tobytes())

async def main(src, out):
    spec = json.load(open(src))
    words = kata(spec["words"])
    dur = spec["dur"]
    html = f"""<html><head><style>{CSS}</style></head><body><div class="grid"></div>
<div id="logo" class="logo">nalar<i></i></div><div id="prog"><i></i></div>
<div id="scenes"></div><div id="sub"></div><script>{JS}</script></body></html>"""
    wav = out.replace(".mp4", "-pad.wav"); pad(dur, wav)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.set_content(html); await pg.evaluate("document.fonts.ready")
        await pg.evaluate("d=>setup(d)", {"scenes": spec["scenes"], "words": words, "dur": dur})
        n = int(dur * FPS)
        for f in range(n):
            await pg.evaluate(f"render({f / FPS})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            if f % 300 == 0: print(f"frame {f}/{n}", flush=True)
        await b.close()
    ff.stdin.close(); ff.wait()
    print("selesai", out)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
