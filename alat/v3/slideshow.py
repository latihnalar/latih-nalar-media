"""Reel slideshow 9:16 dari slide carousel: zoom halus, transisi geser+fade, audio pad lembut asli."""
import glob, os, subprocess, sys, wave
import numpy as np
from PIL import Image

FPS = 30; W, H = 1080, 1920; TR = 0.3
OUT = os.path.join(os.path.dirname(__file__), "out")

def durs(n):
    return [2.2] + [3.0] * (n - 2) + [3.2]

def audio(ds, path):
    sr = 44100; total = sum(ds); t = np.arange(int(total * sr)) / sr
    y = np.zeros_like(t)
    chords = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
    start = 0.0
    for i, d in enumerate(ds):
        m = (t >= start) & (t < start + d + 0.4)
        tt = t[m] - start
        env = np.minimum(1, tt / 0.6) * np.exp(-tt / (d * 1.4))
        for f in chords[i % 4]:
            y[m] += 0.06 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt))
        if i:  # bunyi "pop" lembut saat ganti slide
            p = (t >= start) & (t < start + 0.12); tp = t[p] - start
            y[p] += 0.18 * np.sin(2 * np.pi * 1046 * tp) * np.exp(-tp / 0.025)
        start += d
    y *= np.minimum(1, (total - t) / 0.8)
    y = np.clip(y, -1, 1)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((y * 30000).astype("<i2").tobytes())

def frame(img, p):
    s = 1.0 + 0.02 * p
    nw, nh = int(W * s), int(H * s)
    im = img.resize((nw, nh), Image.BICUBIC)
    l, t = (nw - W) // 2, (nh - H) // 2
    return im.crop((l, t, l + W, t + H))

def build(cid):
    files = sorted(glob.glob(f"{OUT}/{cid}-tt-*.jpg"))
    imgs = [Image.open(f).convert("RGB") for f in files]
    ds = durs(len(imgs)); wav = f"/tmp/{cid}.wav"; audio(ds, wav)
    mp4 = f"{OUT}/{cid}-reel.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", mp4],
                          stdin=subprocess.PIPE)
    for i, (img, d) in enumerate(zip(imgs, ds)):
        n = int(round(d * FPS))
        for k in range(n):
            cur = frame(img, k / n)
            tin = k / FPS
            if i and tin < TR:  # transisi "dip": slide lama memudar ke latar, slide baru naik sedikit sambil muncul
                bg = Image.new("RGB", (W, H), (15, 42, 34)); h2 = TR / 2
                if tin < h2:
                    cur = Image.blend(frame(imgs[i - 1], 1.0), bg, tin / h2)
                else:
                    a = (tin - h2) / h2; a = 1 - (1 - a) ** 3
                    sh = Image.new("RGB", (W, H), (15, 42, 34)); sh.paste(cur, (0, int((1 - a) * 60)))
                    cur = Image.blend(bg, sh, a)
            ff.stdin.write(cur.tobytes())
    ff.stdin.close(); ff.wait()
    print("ok", mp4, round(sum(ds), 1), "detik")

if __name__ == "__main__":
    for cid in sys.argv[1:]:
        build(cid)
