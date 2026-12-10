# Mesin stickman (Lakon Sketsa v2)

Mesin animasi stickman berbasis canvas dari skill **/stick-figure** karya **Artem Novitckii**
(lisensi MIT, lihat `LICENSE`; repo asli: https://github.com/artemnovitckii/claude-animation-skills),
diterima lewat paket Windows berbahasa Indonesia. Disimpan di sini untuk dipakai Agen Produksi @latih_nalar di cloud.

Perbedaan dengan cara pakai aslinya:
- Render memakai Playwright Python (`stills.py`, renderer segmen menyusul), tanpa npm.
- Suara: narasi bahasa Indonesia dari vidIQ (Cahaya) atau rekaman pemilik, bukan Kokoro (hanya Inggris).
- Waktu per kata: dari `vidiq_edit_media transcribe_media`, diubah ke format `audio/words_ref.json` ({w,s,e,line}), bukan aligner parakeet (Inggris).
- Installer Windows dan model suara tidak dipakai.
