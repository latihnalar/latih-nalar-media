# Panduan Desain @latih_nalar — dokumen hidup

Versi saat ini: **v3** (8 Des 2026, disetujui pemilik 9 Des 2026). Setiap konten baru mengikuti versi terbaru.
Fokus belajar: **teori warna** (palet, rasio, kontras, harmoni) — prinsip desain lain menyusul.

## A. Identitas utama: "nalar_" (dipakai di hampir semua konten)
Kode gaya: `alat/v3/tema.py` (+ `carousel.py`, `carousel2.py`, `kuis_video.py`).

| Peran | Warna | Porsi | Kontras terhadap latar `#0F2A22` |
|---|---|---|---|
| Latar (dominan) | hijau tua `#0F2A22`, kartu `#143A2F` | 60% | — |
| Teks utama | putih mint `#EAF7E4` | 30% | 13,8:1 |
| Teks sekunder | `#8FB3A3` | (bagian 30%) | 6,7:1 |
| Aksen tunggal | lime `#B6F23E` | 10% | 11,5:1 |
| Penanda salah / jebakan | koral `#FF6B57` | sangat sedikit, hanya untuk arti "salah" | 5,5:1 |

- Lime = jawaban benar, kata kunci, CTA. Koral TIDAK dipakai untuk hiasan.
- Font identitas: Inter Display (judul 800, isi 500) + mono untuk label/kategori. Maksimal 2 font.
- Logo "nalar_" (garis lime) selalu ada.

## B. Palet alternatif (sesekali)
Boleh untuk seri/tema khusus supaya feed tidak monoton. Syarat agar tetap dikenali sebagai @latih_nalar:
1. Tetap 60-30-10 dengan **satu** aksen; tanpa gradasi warna-warni.
2. Lolos uji kontras (aturan C) sebelum dipakai.
3. Logo "nalar_", posisi header/footer, dan grid tetap sama; yang berganti hanya palet (dan boleh font judul).
4. Palet baru dicatat di tabel ini dengan alasannya.

| Nama | Latar 60% | 30% | Aksen 10% | Kode | Catatan |
|---|---|---|---|---|---|
| Kertas | krem `#F6F1E7` | navy `#14274A` | per topik: TWK `#E8523F`, TIU `#F2A516`, TKP `#3FA37C` | `alat/render2.py` | Font Anton + Inter. Aksen hanya sebagai blok stabilo / garis, BUKAN teks di atas krem (TIU 1,8:1, TKP 2,8:1 gagal). |

## C. Aturan warna & kontras (berlaku untuk semua palet)
1. **60-30-10.** 60% warna dominan (latar), 30% warna kedua (teks/kartu), 10% aksen. Dominan dan kedua harus kontras (terang vs gelap).
2. **Rasio kontras minimal.** Teks isi ≥ 4,5:1, judul besar ≥ 3:1 terhadap latarnya. Hitung dengan `rasio()` / `cek_palet()` (ada di `alat/v3/tema.py` dan `alat/render2.py`); palet yang gagal ditolak otomatis.
3. **Uji abu-abu.** Turunkan saturasi ke nol (render otomatis menyimpan `*-abu.png`). Kata kunci dan jawaban harus tetap jadi hal pertama yang terlihat; kalau hilang, kontrasnya kurang.
4. **Aksen terang di latar terang = jangan jadi teks.** Pakai sebagai blok stabilo di belakang teks gelap, atau garis tebal.
5. **Kontras harus signifikan.** Beda ukuran/warna dibuat jelas: judul ≥ 3× ukuran isi; satu fokus kontras per slide.
6. **Psikologi warna.** Hijau tua = tenang, tumbuh, fokus belajar; lime = energi/"benar"; navy = stabil, terpercaya; merah/koral = peringatan.

## D. Tata letak (semua palet)
1. **Hierarki.** Urutan baca: kategori → judul → kartu isi → sumber/penjelasan.
2. **White space seragam.** Jarak kelipatan 8px; tidak ada area jomplang. Kanvas 4:5 margin 96px; kanvas 9:16 pakai zona aman (kiri 72, kanan 150, atas 220, bawah 420).
3. **Grid & rule of thirds.** Satu kolom rata kiri; judul di sekitar garis sepertiga atas; header dan footer selalu di posisi sama.
4. **Anatomi carousel.** Slide 1 hook; satu poin per slide; slide terakhir CTA; footer di semua slide.

## Riwayat kalibrasi
- **v2 → v3 (8 Des 2026).** Sumber: Contrast (SbbIIEkdN_E), Kontras & Keterbacaan (mPumOauoIkE), Font Pairing (ocH_EgFssm8). Alasan: uji saturasi-nol menunjukkan teks aksen TIU/TKP di atas krem hampir tak terbaca. Perubahan: stabilo untuk kata kunci, angka besar navy + garis aksen, uji abu-abu & rasio kontras otomatis, maksimal 2 font (display + sans aman). Keputusan pemilik: identitas utama = "nalar_" hijau tua + lime (lolos semua uji kontras); krem + navy jadi palet alternatif "Kertas"; fokus belajar dialihkan ke teori warna. Disetujui pemilik pada 9 Des 2026.
- **v1 → v2 (6 Des 2026).** Sumber: 9 video Felicya Loe (DKV From Zero). Blob gradasi dihapus, font Anton + Inter, 60-30-10, margin seragam, rule of thirds, header/footer tetap.

## Sumber yang sudah dipelajari (YouTube @felicyaloeID)
- Warna: aMO9HBhPFJo (60-30-10), Xd9zRQYLe3E (psikologi warna)
- Komposisi: QBIreOPN_qA (anatomi poster), xJbknjeuPuY (rule of third), xKk7giwrbYU (balance), ziemCUayKKA (grid)
- Spasi: qw76gE16qzE (white space), pKiXN7YPvGI (white space balance)
- Hierarki: fO5hW5o0SgM (hirarki visual)
- Kontras & tipografi (v3): SbbIIEkdN_E (Contrast), mPumOauoIkE (Kontras dan Keterbacaan), ocH_EgFssm8 (Font Pairing)

## Antrean belajar (2–3 per minggu, warna dulu)
1. **Warna:** pmpICVeMU9I Arti Istilah dalam Color Theory · 1FDR-Hqql3c Primary, Secondary, Tertiary Colors · SpCEpBHlpXQ Color Wheel sampai Munsell · mjrivzFAlvQ Makna Warna dari Sisi Budaya · QHEavJaZuOQ Asal Usul dan Definisi Warna · sumber luar tentang harmoni warna (komplementer, analog, triadik) dan cara membuat palet.
2. **Prinsip lain:** EVX-yde4C-o Alignment · YC7ICFP0mPA KISS · WbAoawoB-tE STOP Doing this · Qtu96sTAWp8 Proximity · VB2fvkynMNI Similarity · cuPYJQl8ehU Repetition · -trTOz0tlfY Movement · 7uPkRo6qaho Visual Hierarchy (poster) · OLeJfGmNjxw Meaningful Visuals · GU5N4pWxP3s Designing for Placement · gArfIZPSFac Golden Ratio · Instagram @felicyaloe · sumber lain dari pemilik akun.

## Prosedur kalibrasi mingguan
1. Pelajari 2–3 sumber teratas dari antrean (warna diprioritaskan).
2. Ubah aturan hanya bila insight konkret dan bisa diterapkan; naikkan versi dan catat alasannya.
3. Bila ada insight warna, usulkan juga satu palet alternatif baru yang lolos aturan C.
4. Render contoh sebelum/sesudah dalam satu gambar (identitas utama, plus palet alternatif bila ada) untuk disetujui pemilik sebelum dipakai.
