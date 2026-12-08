"""Carousel v3: satu isi, dua ukuran (TikTok Photo Mode 1080x1920, IG 1080x1350)."""
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
from tema import *

OUT = os.path.join(os.path.dirname(__file__), "out")
SIZES = {"tt": (1080, 1920, 72, 150, 230, 440), "ig": (1080, 1350, 96, 96, 96, 96)}  # w,h,kiri,kanan,atas,bawah

CSS = BASE + f"""
.frame{{position:absolute;display:flex;flex-direction:column}}
.hd{{display:flex;justify-content:space-between;align-items:center}}
.pg{{font:700 26px/1 {MONO};color:{MUTED}}}
.bd{{flex:1;display:flex;flex-direction:column;justify-content:center}}
.ft{{display:flex;justify-content:space-between;align-items:center}}
.ft .p{{font-size:26px}}
.h.xl{{font-size:104px}}
.badge{{font:800 30px/1 {MONO};color:{BG};background:{LIME};display:inline-block;padding:14px 20px;border-radius:12px;align-self:flex-start}}
.formula{{font:700 44px/1.6 {MONO};color:{INK};margin-top:36px}}
.formula .r{{color:{LIME}}} .formula .x{{color:{CORAL}}}
.ex{{margin-top:36px;font:500 34px/1.45 {SANS};color:{MUTED}}} .ex b{{color:{INK}}}
.lbl{{font:700 24px/1 {MONO};color:{MUTED};letter-spacing:2px;margin-bottom:16px}}
.swipe{{margin-top:56px;font:700 30px/1 {MONO};color:{LIME}}}
.score{{font:800 240px/0.9 {SANS};color:{LIME};letter-spacing:-8px}} .score.c{{color:{CORAL}}} .score.m{{color:{MUTED}}}
.kw{{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}} .kw span{{font:700 28px/1 {MONO};padding:14px 18px;border-radius:10px;background:{BG2};color:{INK}}}
.tt .h{{font-size:104px}} .tt .h.xl{{font-size:120px}} .tt .formula{{font-size:50px}} .tt .swipe{{display:none}} .tt .ex{{font-size:42px}} .tt .p{{font-size:44px}} .tt .ft .p{{font-size:28px}} .tt .score{{font-size:300px}} .tt .kw span{{font-size:32px}} .tt .badge{{font-size:34px}}
.disc{{font:500 22px/1.4 {MONO};color:{MUTED};margin-top:40px}}
"""

def page(body, kick, i, n, size):
    w, h, l, r, t, b = SIZES[size]
    return f"""<html><head><style>{CSS} body{{width:{w}px;height:{h}px}} .frame{{left:{l}px;right:{r}px;top:{t}px;bottom:{b}px}}</style></head>
<body class='{size}'><div class='grid'></div><div class='frame'>
<div class='hd'><div class='kick'>{kick}</div><div class='pg'>{i:02d}/{n:02d}</div></div>
<div class='bd'>{body}</div>
<div class='ft'><div class='logo'>nalar<i></i></div><div class='p'>@latih_nalar</div></div>
</div></body></html>"""

def end(txt_h, txt_p):
    return f"""<div class='h'>{txt_h}</div><div class='p' style='margin-top:36px'>{txt_p}</div>
<div style='margin-top:56px'><span class='cta'>Link di bio @latih_nalar</span></div>
<div class='disc'>Latihan mandiri. Tidak berafiliasi dengan BKN/KemenPANRB.</div>"""

def pola(no, f, ex, note=""):
    return f"""<div class='badge'>POLA {no}</div><div class='formula'>{f}</div>
<div class='ex'><div class='lbl'>CONTOH</div>{ex}</div>{f"<div class='p' style='margin-top:30px'>{note}</div>" if note else ""}"""

SILO = dict(id="c1-silogisme", kick="TIU <b>· Silogisme</b>", slides=[
 """<div class='h xl'>Silogisme cuma punya <span class='l'>5&nbsp;pola.</span></div>
<div class='p' style='margin-top:40px'>Hafalkan polanya, jawab tanpa menggambar diagram. <b>Simpan buat H-7 SKD.</b></div><div class='swipe'>GESER →</div>""",
 """<div class='badge'>LANGKAH PERTAMA</div><div class='h' style='margin-top:36px'>Cari kata yang muncul <span class='l'>di kedua premis.</span></div>
<div class='p' style='margin-top:36px'>Itu <b>penghubung</b>. Coret, lalu sisanya jadi kesimpulan. Bentuk kesimpulannya ikut pola di slide berikut.</div>""",
 pola(1, "Semua A = B<br>Semua C = A<br><span class='r'>→ Semua C = B</span>",
      "Semua pegawai ikut pelatihan. Semua staf baru adalah pegawai.<br><b>→ Semua staf baru ikut pelatihan.</b>"),
 pola(2, "Semua A = B<br>Sebagian C = A<br><span class='r'>→ Sebagian C = B</span>",
      "Semua petugas lapangan punya SIM. Sebagian pegawai kontrak adalah petugas lapangan.<br><b>→ Sebagian pegawai kontrak punya SIM.</b>"),
 pola(3, "Tidak ada A = B<br>Semua C = A<br><span class='r'>→ Tidak ada C = B</span>",
      "Tidak ada anggota klub yang atlet nasional. Semua pelari anggota klub.<br><b>→ Tidak ada pelari yang atlet nasional.</b>"),
 pola(4, "Semua A = B<br>Semua A = C<br><span class='r'>→ Sebagian B = C</span>",
      "Semua dokter puskesmas relawan. Semua dokter puskesmas peserta seminar.<br><b>→ Sebagian relawan adalah peserta seminar.</b>",
      "Penghubung jadi <b>subjek</b> dua kali → kesimpulan pakai <b>sebagian</b>."),
 pola(5, "Semua A = B<br>Semua C = B<br><span class='x'>→ Tidak dapat disimpulkan</span>",
      "Semua pedagang pasar anggota koperasi. Semua pemilik toko daring anggota koperasi.<br><b>→ Tidak dapat ditarik kesimpulan.</b>",
      "Penghubung jadi <b>predikat</b> dua kali → jebakan favorit pembuat soal."),
 end("Simpan, lalu <span class='l'>kirim ke teman</span> seperjuangan CPNS 2027.",
     "Uji kelima pola ini di <b>80 soal silogisme</b> lengkap dengan pembahasan di simulator Latih Nalar."),
])

def tangga(n, cls, judul, isi, kws):
    return f"""<div class='score {cls}'>{n}</div><div class='h' style='margin-top:30px'>{judul}</div>
<div class='p' style='margin-top:28px'>{isi}</div><div class='kw'>{''.join(f'<span>{k}</span>' for k in kws)}</div>"""

TKP = dict(id="c2-tkp-tangga", kick="TKP <b>· Cara menilai</b>", slides=[
 """<div class='h xl'>Jawaban TKP itu <span class='l'>tangga</span>, bukan benar-salah.</div>
<div class='p' style='margin-top:40px'>Tiap opsi bernilai 1 sampai 5. Kenali ciri tiap anak tangga supaya <b>ambang 166</b> lebih realistis.</div><div class='swipe'>GESER →</div>""",
 tangga(5, "", "Proaktif, tuntas, sesuai aturan.", "Bertindak sendiri tanpa disuruh, menyelesaikan masalah sampai beres, dan tetap di jalur resmi.",
        ["segera", "memperbaiki", "berkoordinasi", "sesuai prosedur"]),
 tangga(4, "", "Baik, tapi kurang tuntas.", "Sikapnya benar, tapi berhenti di tengah jalan atau menunggu inisiatif orang lain.",
        ["menerima", "bersedia", "meski", "mencoba"]),
 tangga(3, "m", "Netral dan pasif.", "Sesuai prosedur, tapi tidak ada usaha lebih. Aman, namun nilainya tanggung.",
        ["diam", "menunggu", "sesuai arahan saja"]),
 tangga(2, "c", "Menghindar.", "Melempar tanggung jawab ke orang lain atau menunda masalah.",
        ["menyerahkan ke", "membiarkan", "nanti saja"]),
 tangga(1, "c", "Melanggar.", "Melanggar etika atau aturan, atau merugikan orang lain. Sering terlihat tegas, padahal emosional.",
        ["membalas", "memaksa", "mengabaikan aturan"]),
 """<div class='badge'>CEK CEPAT</div><div class='h' style='margin-top:36px'>Jawaban terpanjang <span class='c'>belum tentu</span> bernilai 5.</div>
<div class='p' style='margin-top:36px'>Yang dicari adalah <b>aksi nyata</b> yang menyelesaikan masalah. Kata kunci tadi hanya petunjuk awal, bukan rumus pasti.</div>""",
 end("Simpan, lalu <span class='l'>kirim ke teman</span> yang masih bingung TKP.",
     "Latih di <b>225 soal TKP</b> dengan nilai 1–5 per opsi dan alasannya di simulator Latih Nalar."),
])

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for size, (w, h, *_) in SIZES.items():
            pg = await br.new_page(viewport={"width": w, "height": h})
            for c in (SILO, TKP):
                n = len(c["slides"])
                for i, body in enumerate(c["slides"], 1):
                    await pg.set_content(page(body, c["kick"], i, n, size)); await pg.wait_for_timeout(120)
                    await pg.screenshot(path=f"{OUT}/{c['id']}-{size}-{i:02d}.jpg", type="jpeg", quality=93)
            await pg.close()
        await br.close()

if __name__ == "__main__":
    asyncio.run(main())
