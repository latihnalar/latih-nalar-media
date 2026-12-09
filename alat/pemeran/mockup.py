"""Mockup v1 pemeran Lakon Sketsa @latih_nalar: 4 tokoh x 3 ekspresi (SVG -> PNG)."""
import asyncio, sys
from playwright.async_api import async_playwright

OL = "#2B201A"  # warna garis tepi

def mata(ex, kulit):
    if ex == "senang":
        return f'<path d="M-50,-12 q16,-18 32,0 M18,-12 q16,-18 32,0" stroke="{OL}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    if ex == "kaget":
        return (f'<circle cx="-34" cy="-14" r="19" fill="#fff" stroke="{OL}" stroke-width="5"/><circle cx="34" cy="-14" r="19" fill="#fff" stroke="{OL}" stroke-width="5"/>'
                f'<circle cx="-34" cy="-12" r="6" fill="{OL}"/><circle cx="34" cy="-12" r="6" fill="{OL}"/>')
    # sedih
    return (f'<ellipse cx="-34" cy="-8" rx="12" ry="14" fill="{OL}"/><ellipse cx="34" cy="-8" rx="12" ry="14" fill="{OL}"/>'
            f'<circle cx="-30" cy="-12" r="4" fill="#fff"/><circle cx="38" cy="-12" r="4" fill="#fff"/>'
            f'<path d="M-50,-22 L-18,-26 M18,-26 L50,-22" stroke="{kulit}" stroke-width="14"/>'
            f'<path d="M-30,10 q-4,14 0,20 q4,-6 0,-20" fill="#7EC8F0"/>')

def alis(ex):
    if ex == "kaget":
        return f'<path d="M-54,-48 q20,-14 38,-4 M16,-52 q20,-10 38,4" stroke="{OL}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    if ex == "sedih":
        return f'<path d="M-52,-34 L-18,-44 M18,-44 L52,-34" stroke="{OL}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return f'<path d="M-52,-40 q16,-8 32,-2 M20,-42 q16,-6 32,2" stroke="{OL}" stroke-width="7" fill="none" stroke-linecap="round"/>'

def mulut(ex):
    if ex == "senang":
        return f'<path d="M-26,22 q26,40 52,0 z" fill="#8E2F2A" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><path d="M-12,40 q12,8 24,0 q-12,-10 -24,0" fill="#E46A5E"/>'
    if ex == "kaget":
        return f'<ellipse cx="0" cy="34" rx="14" ry="18" fill="#8E2F2A" stroke="{OL}" stroke-width="5"/>'
    return f'<path d="M-22,40 q11,-12 22,0 q11,12 22,0" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'

def efek(ex):
    if ex == "kaget":
        return (f'<path d="M78,-70 q-10,22 0,30 q10,-8 0,-30" fill="#7EC8F0" stroke="{OL}" stroke-width="3"/>'
                f'<path d="M-96,-96 l-16,-16 M-84,-110 l-6,-20 M96,-104 l16,-14" stroke="#FFD34D" stroke-width="7" stroke-linecap="round"/>')
    if ex == "senang":
        return f'<path d="M92,-92 l6,-16 l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6z" fill="#FFD34D"/>'
    return f'<path d="M-40,-92 q10,-8 20,0 q10,8 20,0 q10,-8 20,0" stroke="#7EA6C8" stroke-width="5" fill="none"/>'

def lengan(ex, baju, kulit):
    st = f'stroke="{baju}" stroke-width="34" fill="none" stroke-linecap="round"'
    ol = f'stroke="{OL}" stroke-width="44" fill="none" stroke-linecap="round"'
    if ex == "senang":
        p = ["M-62,120 Q-98,170 -88,214", "M62,118 Q110,80 120,30"]; h = [(-88, 218), (122, 24)]
    elif ex == "kaget":
        p = ["M-62,118 Q-104,90 -70,40", "M62,118 Q104,90 70,40"]; h = [(-66, 36), (66, 36)]
    else:
        p = ["M-62,124 Q-80,180 -70,224", "M62,124 Q80,180 70,224"]; h = [(-70, 228), (70, 228)]
    s = "".join(f'<path d="{d}" {ol}/>' for d in p) + "".join(f'<path d="{d}" {st}/>' for d in p)
    s += "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="{kulit}" stroke="{OL}" stroke-width="5"/>' for x, y in h)
    return s

def tokoh(t, ex):
    k, b = t["kulit"], t["baju"]
    turun = 10 if ex == "sedih" else 0
    tubuh = (f'<path d="M-70,110 Q-74,240 -60,262 L60,262 Q74,240 70,110 Q0,84 -70,110z" fill="{b}" stroke="{OL}" stroke-width="5"/>'
             + t.get("bajuX", "") + f'<rect x="-46" y="258" width="38" height="30" rx="10" fill="#3A3A48" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="8" y="258" width="38" height="30" rx="10" fill="#3A3A48" stroke="{OL}" stroke-width="5"/>')
    kepala = (t.get("belakang", "") +
              f'<ellipse cx="0" cy="0" rx="{t.get("rx", 92)}" ry="{t.get("ry", 86)}" fill="{k}" stroke="{OL}" stroke-width="5"/>' +
              t.get("rambut", "") + f'<circle cx="-58" cy="20" r="13" fill="#F28B7A" opacity=".45"/><circle cx="58" cy="20" r="13" fill="#F28B7A" opacity=".45"/>' +
              alis(ex) + mata(ex, k) + mulut(ex) + t.get("depan", "") + efek(ex))
    rot = 6 if ex == "sedih" else (-4 if ex == "senang" else 0)
    return (f'<g transform="translate(0,{turun})">{lengan(ex, b, k)}{tubuh}'
            f'<g transform="translate(0,6) rotate({rot})">{kepala}</g></g>')

T = [
 dict(nama="Raka", peran="Karyawan muda, 27", sifat="Gampang tergoda cicilan & gengsi. Niatnya baik, hitungannya kurang.",
      kulit="#F1C29A", baju="#6FA8DC",
      bajuX=f'<path d="M-18,104 L0,150 L18,104" fill="#fff" stroke="{OL}" stroke-width="4"/><path d="M-30,104 Q-6,190 -8,200" stroke="#D94F4F" stroke-width="6" fill="none"/><rect x="-24" y="196" width="34" height="42" rx="6" fill="#fff" stroke="{OL}" stroke-width="4"/><rect x="-18" y="204" width="22" height="8" fill="#6FA8DC"/>',
      rambut=f'<path d="M-92,-6 Q-100,-96 -20,-100 L-8,-120 L8,-98 L30,-118 L40,-96 Q100,-92 92,-6 Q70,-56 40,-62 L30,-46 L16,-64 Q-10,-50 -30,-66 L-40,-44 Q-70,-50 -92,-6z" fill="#23232B" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'),
 dict(nama="Nadia", peran="Pemilik usaha kue, 28", sifat="Teliti berhitung. Sering jadi penjelas tanpa menggurui.",
      kulit="#E8B48A", baju="#F4EAD8", rx=80, ry=82,
      belakang=f'<path d="M-112,0 Q-116,-120 0,-124 Q116,-120 112,0 Q116,96 70,118 L-70,118 Q-116,96 -112,0z" fill="#D9A23A" stroke="{OL}" stroke-width="5"/>',
      depan=f'<path d="M-82,-30 Q0,-118 82,-30 Q60,-96 0,-100 Q-60,-96 -82,-30z" fill="#D9A23A" stroke="{OL}" stroke-width="4"/>',
      bajuX=f'<path d="M-46,120 L46,120 L52,250 L-52,250z" fill="#2F7D5B" stroke="{OL}" stroke-width="4"/><circle cx="0" cy="176" r="18" fill="#F4EAD8"/><path d="M-10,176 q10,-16 20,0z" fill="#E46A5E"/>'),
 dict(nama="Bu Sari", peran="Pemilik warung, 55", sifat="Bijak dan hangat. Memberi petunjuk lewat pertanyaan, bukan ceramah.",
      kulit="#D9A27A", baju="#B5563A",
      rambut=f'<circle cx="0" cy="-104" r="34" fill="#5B5450" stroke="{OL}" stroke-width="5"/><path d="M-92,0 Q-98,-90 0,-94 Q98,-90 92,0 Q80,-60 0,-62 Q-80,-60 -92,0z" fill="#5B5450" stroke="{OL}" stroke-width="5"/><path d="M-30,-86 q20,-6 40,4" stroke="#A9A3A0" stroke-width="6" fill="none"/>',
      depan=f'<circle cx="-34" cy="-12" r="24" fill="none" stroke="#8A5A2B" stroke-width="5"/><circle cx="34" cy="-12" r="24" fill="none" stroke="#8A5A2B" stroke-width="5"/><path d="M-10,-12 h20" stroke="#8A5A2B" stroke-width="5"/>',
      bajuX=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#F2C14E"/>' for x in (-40, -10, 20, 50) for y in (140, 190, 236)) + f'<path d="M-30,104 Q0,130 30,104" fill="none" stroke="{OL}" stroke-width="4"/>'),
 dict(nama="Dimas", peran="Teman yang suka pamer, 28", sifat="Gaya hidup tinggi, cicilan di mana-mana. Bahan twist cerita.",
      kulit="#F3CDA6", baju="#6B4BD8",
      rambut=f'<path d="M-90,-10 Q-96,-80 -40,-96 Q-20,-150 50,-136 Q110,-118 96,-40 Q92,-20 90,-10 Q70,-70 10,-74 Q-50,-70 -90,-10z" fill="#6B3E26" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
      depan=f'<path d="M-66,-60 h52 q4,22 -20,26 q-26,0 -32,-26z M14,-60 h52 q-2,24 -26,26 q-24,0 -26,-26z M-14,-56 h28" fill="#20202A" stroke="{OL}" stroke-width="3"/>',
      bajuX=f'<path d="M-22,104 L-30,262 M22,104 L30,262" stroke="#4A32A8" stroke-width="8"/><path d="M-20,106 L20,106 L24,262 L-24,262z" fill="#fff" stroke="{OL}" stroke-width="3"/>'),
]

LIME, SCR = "#B6F23E", "#0F2A22"
def robot(ex):
    if ex == "senang":
        face = f'<path d="M-44,-14 q14,-18 28,0 M16,-14 q14,-18 28,0" stroke="{LIME}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-22,14 q22,24 44,0" stroke="{LIME}" stroke-width="8" fill="none" stroke-linecap="round"/>'
        arms = '<path d="M-70,110 q-40,-10 -50,-60" /><path d="M70,110 q40,-10 50,-60"/>'
        extra = f'<path d="M92,-92 l6,-16 l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6z" fill="{LIME}"/>'
    elif ex == "kaget":
        face = f'<circle cx="-30" cy="-10" r="16" fill="none" stroke="{LIME}" stroke-width="8"/><circle cx="30" cy="-10" r="16" fill="none" stroke="{LIME}" stroke-width="8"/><rect x="-10" y="18" width="20" height="20" rx="6" fill="{LIME}"/>'
        arms = '<path d="M-70,110 q-50,-20 -40,-80"/><path d="M70,110 q50,-20 40,-80"/>'
        extra = f'<text x="84" y="-70" font-family="Inter Display" font-weight="800" font-size="64" fill="#FFD34D" stroke="{OL}" stroke-width="3">!</text>'
    else:
        face = f'<path d="M-46,-2 l30,-8 M16,-10 l30,8" stroke="{LIME}" stroke-width="8" stroke-linecap="round"/><path d="M-20,26 q20,-14 40,0" stroke="{LIME}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-60,-36 h18 M50,30 h14 M-56,34 h10" stroke="#FF6B57" stroke-width="5"/>'
        arms = '<path d="M-70,110 q-30,40 -20,90"/><path d="M70,110 q30,40 20,90"/>'
        extra = f'<text x="80" y="-74" font-family="Inter Display" font-weight="800" font-size="56" fill="#7EC8F0" stroke="{OL}" stroke-width="3">?</text>'
    arm_ol = arms.replace('<path ', f'<path stroke="{OL}" stroke-width="34" fill="none" stroke-linecap="round" ')
    arm_in = arms.replace('<path ', f'<path stroke="#DDEFE3" stroke-width="24" fill="none" stroke-linecap="round" ')
    return (f'<ellipse cx="0" cy="282" rx="70" ry="12" fill="rgba(0,0,0,.15)"/>'
            f'<g transform="translate(0,-6)">{arm_ol}{arm_in}'
            f'<path d="M-74,104 Q-80,236 0,250 Q80,236 74,104 Q0,84 -74,104z" fill="#DDEFE3" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="170" r="24" fill="{SCR}" stroke="{OL}" stroke-width="4"/><path d="M-10,170 l7,7 l14,-16" stroke="{LIME}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M0,-86 v-34" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="-126" r="13" fill="{LIME}" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-100" y="-88" width="200" height="170" rx="56" fill="#DDEFE3" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-78" y="-66" width="156" height="126" rx="38" fill="{SCR}"/>{face}'
            f'<rect x="-112" y="-20" width="14" height="44" rx="7" fill="{LIME}" stroke="{OL}" stroke-width="4"/><rect x="98" y="-20" width="14" height="44" rx="7" fill="{LIME}" stroke="{OL}" stroke-width="4"/>'
            f'{extra}</g>')

T_AI = [
 dict(nama="Nalo", peran="Asisten AI (maskot)", sifat="Robot asisten berlayar wajah. Mewakili tools AI secara umum, tanpa merek.", robot=True),
 dict(nama="Bima", peran="Kreator & tech enthusiast, 25", sifat="Selalu coba tools baru. Pembawa resep AI: gabung tools, kerja jadi cepat.",
      kulit="#E6B088", baju="#1F6F78",
      rambut=f'<path d="M-92,-4 Q-104,-70 -60,-96 Q-30,-122 10,-110 Q60,-126 86,-86 Q104,-56 92,-4 Q84,-52 50,-58 Q20,-48 0,-62 Q-30,-46 -56,-60 Q-84,-50 -92,-4z" fill="#2D1E17" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
      depan=f'<rect x="-62" y="-36" width="52" height="40" rx="10" fill="none" stroke="{OL}" stroke-width="6"/><rect x="10" y="-36" width="52" height="40" rx="10" fill="none" stroke="{OL}" stroke-width="6"/><path d="M-10,-18 h20" stroke="{OL}" stroke-width="6"/>',
      bajuX=f'<path d="M-64,104 Q0,150 64,104 Q72,92 60,86 Q0,120 -60,86 Q-72,92 -64,104z" fill="#2B2B36" stroke="{OL}" stroke-width="4"/><circle cx="-62" cy="100" r="18" fill="#2B2B36" stroke="{OL}" stroke-width="4"/><circle cx="62" cy="100" r="18" fill="#2B2B36" stroke="{OL}" stroke-width="4"/><path d="M-16,140 v40 M16,140 v40" stroke="#EAF7E4" stroke-width="5" stroke-linecap="round"/><rect x="-30" y="196" width="60" height="34" rx="8" fill="#17555C" stroke="{OL}" stroke-width="4"/>'),
 dict(nama="Laras", peran="Pekerja kantoran, 30", sifat="Kewalahan laporan & rapat. Belajar memakai AI pelan-pelan, lalu ketagihan.",
      kulit="#F0C3A0", baju="#8C8FA6",
      belakang=f'<path d="M-104,40 Q-112,-110 0,-112 Q112,-110 104,40 Q96,70 70,64 L-70,64 Q-96,70 -104,40z" fill="#4A2C22" stroke="{OL}" stroke-width="5"/>',
      rambut=f'<path d="M-90,-6 Q-90,-96 0,-98 Q90,-96 90,-6 Q70,-70 10,-66 Q-20,-46 -60,-58 Q-80,-40 -90,-6z" fill="#4A2C22" stroke="{OL}" stroke-width="5"/>',
      bajuX=f'<path d="M-22,104 L0,160 L22,104z" fill="#fff" stroke="{OL}" stroke-width="4"/><path d="M-22,104 L-40,170 M22,104 L40,170" stroke="{OL}" stroke-width="4"/><rect x="26" y="180" width="26" height="8" rx="3" fill="#B6F23E"/>'),
 dict(nama="Pak Hendra", peran="Pemilik usaha konveksi, 52", sifat="Skeptis dan gaptek: 'AI itu buat anak muda.' Sering jadi tokoh yang diyakinkan.",
      kulit="#D49A6A", baju="#5E7A3A",
      rambut=f'<path d="M-92,10 Q-98,-50 -70,-66 Q-60,-30 -66,10z M92,10 Q98,-50 70,-66 Q60,-30 66,10z" fill="#7A746E" stroke="{OL}" stroke-width="5"/><path d="M-30,-84 q30,-8 60,0" stroke="#C98E60" stroke-width="5" fill="none"/>',
      depan=f'<path d="M-34,20 q17,-12 34,0 q17,-12 34,0 q-4,14 -34,8 q-30,6 -34,-8z" fill="#5B5450" stroke="{OL}" stroke-width="3"/>',
      bajuX=f'<path d="M-24,104 L0,140 L24,104" fill="#4C6530" stroke="{OL}" stroke-width="4"/><circle cx="0" cy="152" r="5" fill="#EAF7E4"/><circle cx="0" cy="172" r="5" fill="#EAF7E4"/>'),
]

EX = [("senang", "Senang"), ("kaget", "Kaget"), ("sedih", "Sedih / pusing")]

def html(L=None, judul="Pemeran Lakon Sketsa", sub="Mockup v1 · gaya kartun 2D vektor, kepala besar, ekspresi tegas · acuan untuk gambar AI"):
    rows = ""
    for t in (L or T):
        figs = "".join(f'<div class="fig"><svg viewBox="-150 -170 300 470" width="250" height="392">{robot(e) if t.get('robot') else tokoh(t, e)}</svg><span>{lbl}</span></div>' for e, lbl in EX)
        rows += f'<div class="row"><div class="info"><b>{t["nama"]}</b><i>{t["peran"]}</i><p>{t["sifat"]}</p></div>{figs}</div>'
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1400px;background:#0F2A22;font-family:'Inter Display','Inter',sans-serif;color:#EAF7E4;padding:56px}}
h1{{font:800 46px/1.1 'Inter Display';letter-spacing:-1.5px}} h1 em{{color:#B6F23E;font-style:normal}}
.sub{{font:500 22px/1.4 'Inter';color:#8FB3A3;margin:12px 0 34px}}
.row{{display:flex;align-items:center;gap:18px;background:#143A2F;border-radius:28px;padding:20px 28px;margin-bottom:22px}}
.info{{width:300px}} .info b{{display:block;font:800 40px/1 'Inter Display';letter-spacing:-1px}}
.info i{{display:block;font:700 18px/1.3 'DejaVu Sans Mono';color:#B6F23E;font-style:normal;margin:10px 0 12px}}
.info p{{font:500 19px/1.4 'Inter';color:#8FB3A3}}
.fig{{flex:1;display:flex;flex-direction:column;align-items:center;background:#F6EEDC;border-radius:22px;padding:8px 0 12px}}
.fig span{{font:700 16px/1 'DejaVu Sans Mono';color:#2B201A;letter-spacing:1px;text-transform:uppercase}}
</style></head><body><h1>{judul} <em>nalar_</em></h1>
<div class="sub">{sub}</div>{rows}</body></html>"""

async def main(out, ai=False):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1400, "height": 800})
        await pg.set_content(html(T_AI, 'Pemeran tema AI &amp; Teknologi', 'Mockup v1 · gaya sama dengan pemeran ekonomi, bisa tampil bersama dalam satu cerita') if ai else html()); await pg.wait_for_timeout(300)
        await pg.screenshot(path=out, full_page=True); await b.close()

asyncio.run(main(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == 'ai'))
