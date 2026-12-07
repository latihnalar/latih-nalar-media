"""Sistem desain v3 @latih_nalar: identitas "nalar_" (hijau tua + lime), selaras foto profil.
Aturan: 60% hijau tua, 30% putih mint, 10% lime. Merah koral hanya untuk 'jebakan/salah'.
Zona aman 9:16 (UI TikTok/Reels): kiri 72, kanan 150, atas 220, bawah 420.
"""
BG = "#0F2A22"      # 60%
BG2 = "#143A2F"     # kartu
INK = "#EAF7E4"     # 30% teks
MUTED = "#8FB3A3"
LIME = "#B6F23E"    # 10% aksen
CORAL = "#FF6B57"   # salah / jebakan
MONO = "'DejaVu Sans Mono', monospace"
SANS = "'Inter Display','Inter',sans-serif"

BASE = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:{BG};color:{INK};font-family:{SANS};position:relative;overflow:hidden}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(234,247,228,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(234,247,228,.045) 1px,transparent 1px);background-size:72px 72px}}
.logo{{font:800 34px/1 {SANS};letter-spacing:-1px;color:{INK}}}
.logo i{{display:inline-block;width:26px;height:6px;background:{LIME};margin-left:4px;vertical-align:baseline}}
.kick{{font:700 26px/1 {MONO};letter-spacing:2px;color:{LIME};text-transform:uppercase}}
.kick b{{color:{INK};font-weight:700}}
.h{{font:800 92px/1.02 {SANS};letter-spacing:-2.5px}}
.h .l{{color:{LIME}}}
.h .c{{color:{CORAL}}}
.p{{font:500 38px/1.42 {SANS};color:{MUTED}}}
.p b{{color:{INK};font-weight:700}}
.card{{background:{BG2};border:2px solid rgba(234,247,228,.08);border-radius:28px;padding:40px 44px}}
.opt{{display:flex;align-items:center;gap:26px;padding:22px 28px;border-radius:22px;background:{BG2};border:3px solid transparent;font:600 38px/1.25 {SANS};margin-top:16px}}
.opt .k{{flex:0 0 64px;height:64px;border-radius:50%;border:4px solid {MUTED};display:flex;align-items:center;justify-content:center;font:800 32px/1 {SANS};color:{MUTED}}}
.opt.ok{{border-color:{LIME};background:rgba(182,242,62,.12)}} .opt.ok .k{{background:{LIME};border-color:{LIME};color:{BG}}}
.opt.bad{{border-color:{CORAL};background:rgba(255,107,87,.10)}} .opt.bad .k{{background:{CORAL};border-color:{CORAL};color:{BG}}}
.opt.dim{{opacity:.35}}
.opt .s{{margin-left:auto;font:800 34px/1 {MONO};color:{LIME}}}
.tag{{display:inline-block;font:800 26px/1 {MONO};padding:12px 18px;border-radius:10px;letter-spacing:1px}}
.tag.bad{{background:{CORAL};color:{BG}}} .tag.ok{{background:{LIME};color:{BG}}}
.cta{{display:inline-flex;align-items:center;gap:18px;background:{LIME};color:{BG};font:800 40px/1 {SANS};padding:30px 42px;border-radius:999px}}
"""

# --- Uji kontras (Panduan v3, aturan C) ---
def _lum(h):
    c = [int(h.lstrip('#')[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def rasio(a, b):
    """Rasio kontras WCAG antara dua warna hex."""
    x, y = sorted([_lum(a), _lum(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)

def cek_palet(pasangan=None):
    """Tolak palet bila teks isi < 4.5:1 atau judul/aksen < 3:1."""
    pasangan = pasangan or [
        ("teks di latar", INK, BG, 4.5), ("teks sekunder di latar", MUTED, BG, 4.5),
        ("teks sekunder di kartu", MUTED, BG2, 4.5), ("lime di latar", LIME, BG, 3.0),
        ("koral di kartu", CORAL, BG2, 3.0), ("latar di tombol lime", BG, LIME, 4.5),
    ]
    gagal = [(n, round(rasio(a, b), 2)) for n, a, b, m in pasangan if rasio(a, b) < m]
    assert not gagal, f"Kontras kurang: {gagal}"
    return True

cek_palet()
