# Panduan Desain @latih_nalar — dokumen hidup

Versi saat ini: **v3** (8 Des 2026, menunggu persetujuan pemilik). Setiap konten baru mengikuti versi terbaru. Kode gaya: `alat/render2.py`.

## Aturan aktif
1. **Warna 60-30-10.** 60% kertas krem `#F6F1E7`, 30% navy `#14274A` (judul, kartu isi), 10% SATU aksen per topik: TWK `#E8523F`, TIU `#F2A516`, TKP `#3FA37C`, SKD `#F2A516`. Tanpa gradasi warna-warni. Warna utama & kedua kontras (latar terang, isi gelap).
2. **Hierarki.** Judul: Anton, huruf kapital, 96–132px; kata kunci diberi warna aksen. Isi: Inter 31–38px. Urutan baca: kategori → judul → kartu isi → sumber.
3. **White space seragam.** Margin 96px di 4 sisi; jarak antarelemen kelipatan 8px; tidak ada area yang jomplang. Kalau isi panjang, judul naik (body top 260px), margin tidak diperkecil.
4. **Grid & rule of thirds.** Satu kolom rata kiri; judul mulai di garis sepertiga atas (±400px pada kanvas 1080×1350); header (kategori + nomor slide) dan footer (akun + indikator slide) selalu di posisi sama.
5. **Anatomi carousel.** Slide 1 primary hook; slide isi satu poin per slide (judul + kartu); elemen pendukung = sumber/pasal; slide terakhir CTA; footer di semua slide.
6. **Psikologi warna.** Navy = stabil dan terpercaya (cocok untuk pendidikan); aksen sesuai suasana topik.
7. **Kontras & keterbacaan (v3).** Warna aksen TIDAK dipakai sebagai warna teks di atas kertas krem (TIU kuning 1,8:1, TKP hijau 2,8:1 — hilang saat diuji abu-abu). Kata kunci judul = blok stabilo: teks navy di atas aksen (≥4:1). Angka/jawaban besar = navy + garis aksen tebal di bawahnya. Aksen sebagai teks hanya di atas kartu navy (≥4:1). Minimal 3:1 untuk judul, 4,5:1 untuk isi; `cek_palet()` di `alat/render2.py` menolak palet yang gagal.
8. **Uji abu-abu.** Setiap render otomatis menyimpan versi grayscale (`*-abu.png`); kata kunci dan angka jawaban harus tetap jadi hal pertama yang terlihat.
9. **Kontras harus signifikan.** Perbedaan ukuran/warna/bentuk dibuat jelas, bukan setengah-setengah: judul ≥3× ukuran isi; satu fokus kontras (stabilo atau angka besar) per slide.
10. **Pasangan font.** Hanya dua font: Anton (display) + Inter (sans) — pasangan display + sans yang aman. Variasi di dalam Inter lewat ketebalan dan tracking (label kategori kapital, spasi huruf 4px), bukan font ketiga.

## Riwayat kalibrasi
- **v2 → v3 (8 Des 2026).** Sumber: Contrast (SbbIIEkdN_E), Kontras & Keterbacaan (mPumOauoIkE), Font Pairing (ocH_EgFssm8). Alasan: uji saturasi-nol dari video Kontras & Keterbacaan menunjukkan teks aksen TIU/TKP di atas krem hampir tak terbaca. Perubahan: stabilo untuk kata kunci, angka besar navy + garis aksen, uji abu-abu & rasio kontras otomatis, aturan pasangan font dikunci di Anton + Inter. Catatan: folder `alat/v3/` berisi identitas "nalar_" (hijau tua + lime) dari minggu 2 yang belum tercatat di panduan ini; perlu keputusan pemilik mana yang jadi acuan.
- **v1 → v2 (6 Des 2026).** Sumber: 9 video Felicya Loe (DKV From Zero). Blob gradasi dihapus, font Anton + Inter, 60-30-10, margin seragam, rule of thirds, header/footer tetap.

## Sumber yang sudah dipelajari (YouTube @felicyaloeID)
- Warna: aMO9HBhPFJo (60-30-10), Xd9zRQYLe3E (psikologi warna)
- Komposisi: QBIreOPN_qA (anatomi poster), xJbknjeuPuY (rule of third), xKk7giwrbYU (balance), ziemCUayKKA (grid)
- Spasi: qw76gE16qzE (white space), pKiXN7YPvGI (white space balance)
- Hierarki: fO5hW5o0SgM (hirarki visual)
- Kontras & tipografi (v3): SbbIIEkdN_E (Contrast), mPumOauoIkE (Kontras dan Keterbacaan), ocH_EgFssm8 (Font Pairing)

## Antrean belajar (2–3 per minggu)
EVX-yde4C-o Alignment · YC7ICFP0mPA KISS · WbAoawoB-tE STOP Doing this · Qtu96sTAWp8 Proximity · VB2fvkynMNI Similarity · cuPYJQl8ehU Repetition · -trTOz0tlfY Movement · 7uPkRo6qaho Visual Hierarchy (poster) · OLeJfGmNjxw Meaningful Visuals · GU5N4pWxP3s Designing for Placement · gArfIZPSFac Golden Ratio · pmpICVeMU9I Color Theory Terms · Instagram @felicyaloe · sumber lain dari pemilik akun.

## Prosedur kalibrasi mingguan
1. Pelajari 2–3 sumber teratas dari antrean.
2. Ubah aturan hanya bila insight konkret dan bisa diterapkan; naikkan versi dan catat alasannya.
3. Render 2 slide contoh sebelum/sesudah dalam satu gambar untuk disetujui pemilik sebelum dipakai.
