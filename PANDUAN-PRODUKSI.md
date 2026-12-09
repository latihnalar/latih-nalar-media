# Panduan Agen Produksi @latih_nalar (MVP, 9 Des 2026)

Dibaca oleh tugas terjadwal "Agen Produksi". Semua alat ada di `alat/v3/`. Desain mengikuti `PANDUAN-DESAIN.md` (v3: hijau tua + lime).

## Masukan
Dokumen `produksi/<id>` di Papan Kerja (slug `43afff2b-42cd-46b6-b1f0-c77e879df7f2`):
- `judul`, `topik`, `naskah` (final, disetujui pemilik), `gaya` (`otomatis` | `narasi` | `lakon`), `buku` (link Lynk yang ditempel pemilik, boleh kosong)
- `format`: objek berisi `youtube`, `reels`, `slide`, `affiliate`, masing-masing `{status, hasil, catatan}`. Kerjakan format yang berstatus `belum`.

## Menentukan gaya short
- `lakon` bila `gaya` = lakon, atau `gaya` = otomatis dan naskah berisi baris berawalan `Raka:` / `Nadia:`.
- Selain itu `narasi`.

## Suara (vidIQ)
- Narator: Cahaya `iWydkXKoiVtvdn4vLKp9`.
- Lakon: Raka = Putra `RWiGLY9uXI70QL540WNd`, Nadia = Cahaya `iWydkXKoiVtvdn4vLKp9`.
- Narasi: `vidiq_voiceover_generate` (script), lalu `vidiq_edit_media` op `transcribe_media` pada audioUrl untuk waktu per kata (field `words`).
- Lakon: `vidiq_voiceover_generate` dengan `dialogue`; hasilnya memberi `turns` (startSeconds, durationSeconds) per giliran.
- Tag emosi boleh di suara (`[excited]`, `[sighs]`), tapi JANGAN ditulis di teks layar.
- Workspace tidak bisa mengunduh audio dari vidIQ; penggabungan suara dilakukan di vidIQ (lihat bawah).

## Render
- Narasi: tulis `produksi/<id>/adegan.json` = `{dur, words, scenes:[{t0,t1,html}]}`. `words` = string transkrip ("detik kata detik-detik kata ..."). Adegan berganti tiap 4-10 detik mengikuti kalimat; elemen muncul dengan `class="el" data-at="<detik>"`. Kelas yang tersedia: `kick`, `big`, `mid`, `item` (+ `<span class="d">`), `q`, `tag ok|bad`, `cta`, warna `l` (lime), `c` (koral), `m` (redup). Contoh: `produksi/uji-01/adegan.json`.
  `python3 alat/v3/short_narasi.py produksi/<id>/adegan.json produksi/<id>/<id>-short.mp4`
- Lakon: tulis `produksi/<id>/lakon.json` = `{dur, kick, labR, labN, turns:[{who:"R"|"N", t0, t1, text, mood}], props:[{id,at,style,html}], end:{t0, html}}`. `mood`: excited | happy | sad | "". `dur` = akhir suara + 4-5 detik kartu penutup. Contoh: `produksi/uji-02/lakon.json`.
  `python3 alat/v3/lakon.py produksi/<id>/lakon.json produksi/<id>/<id>-short.mp4`
- Slide IG: tulis `produksi/<id>/slide.json` = `{id, kick, slides:[html,...]}` 5-8 slide (sampul + isi + penutup "Simpan, lalu kirim ke teman..."). Konten investasi/keuangan: tambahkan `<div class='disc'>Konten edukasi, bukan nasihat keuangan pribadi.</div>` di slide terakhir. Contoh: `produksi/uji-03/spec.json`.
  `python3 alat/v3/slide_ig.py produksi/<id>/slide.json produksi/<id>`
- Cek 3-6 frame/slide secara visual (ffmpeg ambil frame, lalu lihat gambarnya) sebelum lanjut: teks tidak terpotong, tidak menumpuk.

## Menggabungkan suara (vidIQ)
1. `git add` hasil, commit, `git push` ke `latihnalar/latih-nalar-media` (repo publik).
2. `vidiq_video_upload` url = `https://raw.githubusercontent.com/latihnalar/latih-nalar-media/main/produksi/<id>/<id>-short.mp4`.
3. `vidiq_compose` format vertical, satu scene video (duration = dur, keepNativeAudio true), voiceover.audioUrl = mcpJobId suara, captions `{style:"none"}`. Poll `vidiq_job_poll` sampai completed. `videoUrl` (assets.vidiq.com) adalah hasil akhir.

## Caption & affiliate
- Tulis `produksi/<id>/caption.md`: caption IG/Reels (hook 1 baris, 2-4 kalimat isi, ajakan simpan/kirim, 3-5 tagar) dan judul + deskripsi YouTube Shorts.
- Bila `buku` berisi link https, pasang di caption ("Bukunya: <link>") dan isi format `affiliate` hasil = link itu. Bila kosong padahal format affiliate diminta: status `macet`, catatan "Tempel link Lynk di form produksi".

## Biaya kredit vidIQ (perkiraan)
- Narasi 60 detik: suara ~14 + transkrip 1 + gabung ~15 = ~30.
- Lakon 20-30 detik: suara dialog ~3 + gabung ~6-8 = ~10.
- Cek `vidiq_balance` dulu. Bila kredit kurang dari perkiraan, jangan mulai: status `macet`, catatan "Kredit vidIQ kurang".

## Batasan
- Jangan memposting atau menjadwalkan ke platform mana pun. Hasil berhenti di status "Butuh kamu" untuk ditonton pemilik.
- Jangan mengubah isi naskah selain memecahnya jadi adegan; angka dan fakta mengikuti naskah.
