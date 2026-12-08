"""Carousel minggu 2b (IG 4:5): label SKD CPNS 2026/2027."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from carousel import page, pola, tangga, OUT, SIZES
from tema import *
from playwright.async_api import async_playwright

def end2(h, p):
    return f"""<div class='h'>{h}</div><div class='p' style='margin-top:36px'>{p}</div>
<div style='margin-top:56px'><span class='cta'>Mini tryout gratis · link di bio</span></div>
<div class='disc'>Latihan mandiri. Tidak berafiliasi dengan BKN/KemenPANRB. Cek jadwal resmi di SSCASN.</div>"""

def item(no, judul, isi):
    return f"""<div class='badge'>{no}</div><div class='h' style='margin-top:30px'>{judul}</div><div class='p' style='margin-top:28px'>{isi}</div>"""

def deret(no, nama, soal, jawab, cara):
    return f"""<div class='badge'>POLA {no}</div><div class='h' style='margin-top:30px'>{nama}</div>
<div class='formula'>{soal} <span class='r'>→ {jawab}</span></div><div class='ex'><div class='lbl'>CARA</div>{cara}</div>"""

RENCANA = dict(id="c3-rencana8", kick="SKD <b>· CPNS 2026/2027</b>", slides=[
 """<div class='h xl'>8 minggu ke SKD. <span class='l'>Ini urutannya.</span></div>
<div class='p' style='margin-top:40px'>SKD CPNS 2026 dijadwalkan <b>2–21 Februari 2027</b>. Mulai minggu ini, satu fokus per minggu.</div><div class='swipe'>GESER →</div>""",
 item("MINGGU 1", "Ukur posisi dulu.", "Kerjakan satu tryout penuh 110 soal. Catat subtes yang paling jauh dari ambang batas: itu prioritasmu."),
 item("MINGGU 2–3", "TIU numerik.", "Deret angka, perbandingan, soal cerita. Bagian ini paling cepat naik kalau dilatih tiap hari <b>20–30 soal</b>."),
 item("MINGGU 4", "TIU verbal & figural.", "Silogisme, analogi, penalaran analitis. Hafalkan pola, bukan soal."),
 item("MINGGU 5", "TWK.", "Pancasila, UUD 1945, NKRI, Bhinneka Tunggal Ika. Fokus pada pasal yang sering ditukar: MA atau MK, MPR atau DPR."),
 item("MINGGU 6", "TKP.", "Latih memilih opsi bernilai 5: proaktif, tuntas, sesuai aturan. Targetkan rata-rata di atas 3,7 per soal."),
 item("MINGGU 7–8", "Simulasi penuh.", "Dua kali seminggu, 100 menit, tanpa jeda. Setelahnya, ulas setiap soal yang salah. Dua hari terakhir: istirahat."),
 end2("Simpan, lalu <span class='l'>kirim ke teman</span> yang satu angkatan SKD.",
      "Mulai minggu 1 dengan mini tryout gratis 10 soal, atau simulasi 110 soal lengkap di simulator Latih Nalar."),
])

AMBANG = dict(id="c4-ambang", kick="SKD <b>· Ambang batas</b>", slides=[
 """<div class='h xl'>65 · 80 · 166. <span class='l'>Artinya berapa soal?</span></div>
<div class='p' style='margin-top:40px'>Ambang batas SKD diterjemahkan ke jumlah jawaban benar, supaya targetmu jelas.</div><div class='swipe'>GESER →</div>""",
 f"""<div class='badge'>TWK · 30 SOAL</div><div class='score'>13</div><div class='h' style='margin-top:20px'>jawaban benar = <span class='l'>65</span></div>
<div class='p' style='margin-top:28px'>Benar bernilai 5, salah 0. Ambang 65 berarti minimal <b>13 dari 30</b> soal.</div>""",
 f"""<div class='badge'>TIU · 35 SOAL</div><div class='score'>16</div><div class='h' style='margin-top:20px'>jawaban benar = <span class='l'>80</span></div>
<div class='p' style='margin-top:28px'>Ambang 80 berarti minimal <b>16 dari 35</b> soal. Sisanya bisa jadi tabungan nilai total.</div>""",
 f"""<div class='badge'>TKP · 45 SOAL</div><div class='score'>3,7</div><div class='h' style='margin-top:20px'>poin rata-rata per soal untuk <span class='l'>166</span></div>
<div class='p' style='margin-top:28px'>Tiap opsi bernilai 1–5, nilai maksimal 225. Ambang 166 berarti rata-rata sekitar <b>3,7 per soal</b>.</div>""",
 """<div class='badge'>CEK CEPAT</div><div class='h' style='margin-top:36px'>Lolos ambang <span class='c'>belum tentu</span> lolos SKD.</div>
<div class='p' style='margin-top:36px'>Ketiga ambang wajib terpenuhi sekaligus, lalu peserta diurutkan dari <b>nilai total</b>. Kejar nilai setinggi mungkin, bukan sekadar lewat ambang.</div>""",
 end2("Simpan, lalu <span class='l'>kirim ke teman</span> yang masih bingung hitungannya.",
      "Simulator Latih Nalar menghitung nilai dan status ambang tiap subtes secara otomatis, seperti format SKD."),
])

DERET = dict(id="c5-deret", kick="TIU <b>· Deret angka</b>", slides=[
 """<div class='h xl'>Deret angka? Cek <span class='l'>5 pola</span> ini dulu.</div>
<div class='p' style='margin-top:40px'>Urutan cek ini menyelesaikan sebagian besar soal deret tanpa menebak.</div><div class='swipe'>GESER →</div>""",
 deret(1, "Selisih tetap", "4, 9, 14, 19, …", "24", "Selisihnya selalu <b>+5</b>."),
 deret(2, "Selisih bertingkat", "3, 5, 9, 15, 23, …", "33", "Selisihnya 2, 4, 6, 8, lalu <b>10</b>. Tulis selisih di bawah deret."),
 deret(3, "Dikali", "2, 6, 18, 54, …", "162", "Selisihnya membesar cepat? Cek rasio: selalu <b>×3</b>."),
 deret(4, "Selang-seling", "2, 10, 4, 20, 6, 30, …", "8", "Pisahkan posisi ganjil (2, 4, 6) dan genap (10, 20, 30). Suku ke-7 ikut posisi ganjil: <b>8</b>."),
 deret(5, "Kuadrat", "2, 5, 10, 17, …", "26", "Angkanya dekat bilangan kuadrat: 1+1, 4+1, 9+1, 16+1, <b>25+1</b>."),
 end2("Simpan, lalu <span class='l'>kirim ke teman</span> yang selalu lama di deret angka.",
      "Latih kelima pola ini di ratusan soal TIU lengkap dengan pembahasan di simulator Latih Nalar."),
])

SILA = dict(id="c6-sila", kick="TWK <b>· Pancasila</b>", slides=[
 """<div class='h xl'>Soal kasus Pancasila? <span class='l'>Cocokkan kata kuncinya.</span></div>
<div class='p' style='margin-top:40px'>Banyak soal TWK menanyakan perilaku sesuai sila ke berapa. Ini peta cepatnya.</div><div class='swipe'>GESER →</div>""",
 item("SILA 1 · BINTANG", "Ketuhanan Yang Maha Esa", "Kata kunci: <b>toleransi beragama</b>, menghormati ibadah, kebebasan memeluk agama."),
 item("SILA 2 · RANTAI", "Kemanusiaan yang adil dan beradab", "Kata kunci: <b>hak asasi</b>, tenggang rasa, membela kebenaran, tidak semena-mena."),
 item("SILA 3 · POHON BERINGIN", "Persatuan Indonesia", "Kata kunci: <b>cinta tanah air</b>, rela berkorban demi bangsa, mengutamakan persatuan."),
 item("SILA 4 · KEPALA BANTENG", "Kerakyatan dan musyawarah", "Kerakyatan yang dipimpin oleh hikmat kebijaksanaan dalam permusyawaratan/perwakilan. Kata kunci: <b>musyawarah untuk mufakat</b>, tidak memaksakan kehendak, menghormati keputusan bersama."),
 item("SILA 5 · PADI DAN KAPAS", "Keadilan sosial bagi seluruh rakyat Indonesia", "Kata kunci: <b>gotong royong</b>, kerja keras, adil, menghargai hasil karya orang lain."),
 end2("Simpan, lalu <span class='l'>kirim ke teman</span> yang sering tertukar sila 4 dan 5.",
      "Uji pemahamanmu di 300 soal TWK lengkap dengan dasar pasal dan pembahasan di simulator Latih Nalar."),
])

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for size in sys.argv[1:] or ["ig"]:
            w, h, *_ = SIZES[size]
            pg = await br.new_page(viewport={"width": w, "height": h})
            for c in (RENCANA, AMBANG, DERET, SILA):
                n = len(c["slides"])
                for i, body in enumerate(c["slides"], 1):
                    await pg.set_content(page(body, c["kick"], i, n, size)); await pg.wait_for_timeout(120)
                    await pg.screenshot(path=f"{OUT}/{c['id']}-{size}-{i:02d}.jpg", type="jpeg", quality=93)
            await pg.close()
        await br.close()

if __name__ == "__main__":
    asyncio.run(main())
