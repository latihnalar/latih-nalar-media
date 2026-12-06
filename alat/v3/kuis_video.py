"""Render video kuis 9:16 (1080x1920, 30fps, ~21 detik) frame demi frame, deterministik."""
import asyncio, os, sys, math, wave, struct, shutil, subprocess
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
from tema import *
from kuis_data import KUIS

FPS = 30
T_CD0, T_CD1 = 1.6, 11.6     # hitung mundur 10 detik
T_TRAP, T_ANS, T_END, T_TOT = 11.8, 14.0, 18.4, 21.5
OUT = os.path.join(os.path.dirname(__file__), "out")

def html(k):
    tkp = k.get("tkp")
    opts = "".join(
        f"<div class='opt' id='o{i}'><div class='k'>{'ABCDE'[i]}</div><div class='tx'>{o}</div>"
        + (f"<div class='s'>{k['skor'][i]}</div>" if tkp else "") + "</div>"
        for i, o in enumerate(k["opsi"]))
    return f"""<html><head><style>{BASE}
body{{width:1080px;height:1920px}}
.wrap{{position:absolute;left:72px;right:150px;top:200px}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.timer{{font:800 40px/1 {MONO};color:{BG};background:{LIME};border-radius:999px;padding:14px 24px;min-width:120px;text-align:center}}
.h{{font-size:84px;margin-top:40px}}
.q{{margin-top:40px;font:600 46px/1.36 {SANS};color:{INK}}} .q b{{color:{LIME}}}
.opts{{margin-top:26px}}
.opt{{font-size:{34 if tkp else 44}px;min-height:{108 if tkp else 118}px;padding:16px 26px;margin-top:16px}}
.opt .k{{flex:0 0 66px;height:66px;font-size:32px}}
.opt .s{{opacity:0}}
.bar{{margin-top:30px;height:14px;border-radius:7px;background:{BG2};overflow:hidden}} .bar i{{display:block;height:100%;width:100%;background:{LIME};transform-origin:left}}
.hint{{margin-top:22px;font:600 32px/1.3 {MONO};color:{MUTED}}}
.note{{margin-top:28px;border-radius:24px;padding:30px 34px;font:500 38px/1.4 {SANS};opacity:0}}
.note b{{font-weight:800}}
#trap{{background:rgba(255,107,87,.12);border:3px solid {CORAL};color:{INK}}} #trap b{{color:{CORAL}}}
#ans{{background:rgba(182,242,62,.10);border:3px solid {LIME};color:{INK};font-size:42px}} #ans b{{color:{LIME}}}
.tagline{{margin-bottom:14px}}
#end{{position:absolute;inset:0;background:{BG};opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 150px 260px 72px}}
#end .big{{font:800 150px/1 {SANS};letter-spacing:-5px}} #end .big i{{display:inline-block;width:110px;height:22px;background:{LIME};margin-left:10px}}
#end .h{{font-size:70px;margin-top:70px}}
#end .p{{margin-top:36px}}
#end .disc{{margin-top:60px;font:500 24px/1.4 {MONO};color:{MUTED}}}
</style></head><body><div class='grid'></div>
<div class='wrap'>
 <div class='top'><div class='kick'>Soal {k['sub']} <b>· SKD CPNS 2027</b></div><div class='timer' id='tm'>10</div></div>
 <div class='h' id='hook'>{k['hook']}</div>
 <div class='q'>{k['q']}</div>
 <div class='opts'>{opts}</div>
 <div id='cd'><div class='bar'><i id='bar'></i></div><div class='hint'>Jawab di komentar sebelum waktu habis</div></div>
 <div class='note' id='trap'><div class='tag bad tagline'>JEBAKAN</div><div>{k['jebak_txt']}</div></div>
 <div class='note' id='ans'><div class='tag ok tagline'>JAWABAN: {'ABCDE'[k['kunci']]}</div><div>{k['bahas']}</div></div>
</div>
<div id='end'>
 <div class='big'>nalar<i></i></div>
 <div class='h'>Kirim ke teman yang lagi <span class='l'>persiapan CPNS 2027</span></div>
 <div class='p'>Latihan SKD 110 soal + pembahasan.<br><b>Link di bio @latih_nalar</b></div>
 <div class='disc'>Latihan mandiri. Tidak berafiliasi dengan BKN/KemenPANRB.</div>
</div>
<script>
(()=>{{const TKP={str(bool(tkp)).lower()}, K={k['kunci']}, J={k['jebak']};
const T_TRAP={T_TRAP},T_ANS={T_ANS},T_END={T_END},T_CD0={T_CD0},T_CD1={T_CD1};
const cl=(x)=>Math.max(0,Math.min(1,x)), e=(x)=>1-Math.pow(1-cl(x),3);
window.setT=function(t){{
  for(let i=0;i<5;i++){{const o=document.getElementById('o'+i);
    const a=1; o.style.opacity=a; o.style.transform=`translateX(${{(1-a)*40}}px)`;
    o.classList.remove('ok','bad','dim');
    if(t>=T_TRAP && i===J) o.classList.add('bad');
    if(t>=T_ANS){{ if(i===K) o.classList.add('ok'); else if(i!==J) o.classList.add('dim'); }}
    const s=o.querySelector('.s'); if(s) s.style.opacity=t>=T_ANS?1:0;
    if(!TKP && t>=T_ANS && i!==K && i!==J){{ const c=e((t-T_ANS)/0.4); o.style.maxHeight=(1-c)*130+'px'; o.style.minHeight='0px'; o.style.marginTop=(1-c)*14+'px'; o.style.paddingTop=o.style.paddingBottom=(1-c)*16+'px'; o.style.overflow='hidden'; o.style.opacity=Math.min(o.style.opacity,1-c);}}
  }}
  const p=cl((t-T_CD0)/(T_CD1-T_CD0));
  document.getElementById('bar').style.transform=`scaleX(${{1-p}})`;
  document.getElementById('tm').style.visibility= t<T_TRAP?'visible':'hidden';
  document.getElementById('tm').textContent= t<T_CD1 ? Math.min(10,Math.ceil(10-(t-T_CD0)))+'' : '0';
  document.getElementById('cd').style.display= t<T_TRAP ? 'block':'none';
  const tr=document.getElementById('trap'); tr.style.display= t>=T_TRAP ? 'block':'none'; tr.style.opacity=e((t-T_TRAP)/0.35);
  const an=document.getElementById('ans'); an.style.display= t>=T_ANS ? 'block':'none'; an.style.opacity=e((t-T_ANS-0.25)/0.35);
  if(TKP && t>=T_ANS) tr.style.display='none';
  const hk=document.getElementById('hook');
  if(TKP){{const c=e((t-T_ANS)/0.4); hk.style.maxHeight=(1-c)*400+'px'; hk.style.opacity=1-c; hk.style.marginTop=(1-c)*40+'px'; hk.style.overflow='hidden';}}
  document.getElementById('end').style.opacity=e((t-T_END)/0.45);
}}
}})();
</script></body></html>"""

def audio(path):
    sr = 44100; n = int(T_TOT * sr); buf = [0.0] * n
    def tone(t0, f, d, a):
        for j in range(int(d * sr)):
            idx = int(t0 * sr) + j
            if idx < n: buf[idx] += a * math.sin(2 * math.pi * f * j / sr) * math.exp(-j / (sr * d / 4))
    for s in range(10): tone(T_CD0 + s, 880 if s < 7 else 1175, 0.08, 0.25)
    tone(T_TRAP, 330, 0.35, 0.35); tone(T_TRAP + 0.12, 262, 0.4, 0.3)
    for i, f in enumerate([784, 988, 1319]): tone(T_ANS + 0.25 + i * 0.09, f, 0.5, 0.25)
    tone(T_END, 523, 0.6, 0.18); tone(T_END + 0.1, 784, 0.7, 0.18)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 30000)) for x in buf))

async def main(ids):
    os.makedirs(OUT, exist_ok=True)
    wav = os.path.join(OUT, "sfx.wav"); audio(wav)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for k in KUIS:
            if ids and k["id"] not in ids: continue
            fr = f"/tmp/fr_{k['id']}"; shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
            await pg.set_content(html(k)); await pg.wait_for_timeout(300)
            for f in ([] if os.environ.get("STILL") else range(int(T_TOT * FPS))):
                await pg.evaluate(f"setT({f / FPS})")
                await pg.screenshot(path=f"{fr}/{f:04d}.jpg", type="jpeg", quality=92)
            for name, t in [("cover", 0.0), ("trap", T_TRAP + 1), ("ans", T_ANS + 1.5), ("end", T_TOT - 0.5)]:
                await pg.evaluate(f"setT({t})"); await pg.screenshot(path=f"{OUT}/{k['id']}-{name}.png")
            if os.environ.get("STILL"): continue
            mp4 = f"{OUT}/{k['id']}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{fr}/%04d.jpg", "-i", wav,
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                            "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", mp4], check=True)
            shutil.rmtree(fr); print("ok", mp4)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
