"""Render reel stickman (folder reel) ke silent.mp4 dengan Playwright Python, paralel per rentang frame.
Pakai: python3 render_py.py <folder_reel> [workers]"""
import asyncio, base64, os, subprocess, sys
from playwright.async_api import async_playwright

async def part(folder, f0, f1, out):
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', out], stdin=subprocess.PIPE)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + os.path.abspath(folder) + '/web/index.html')
        await pg.evaluate("async()=>{await document.fonts.load('700 40px Poppins')}")
        for f in range(f0, f1):
            d = await pg.evaluate("f=>{renderFrame(f);return grab(.92)}", f)
            ff.stdin.write(base64.b64decode(d.split(',')[1]))
        await b.close()
    ff.stdin.close(); ff.wait()

async def main(folder, workers):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + os.path.abspath(folder) + '/web/index.html')
        total = await pg.evaluate('window.TOTAL_FRAMES'); await b.close()
    os.makedirs(folder + '/seg', exist_ok=True)
    step = -(-total // workers); outs = []
    tasks = []
    for w in range(workers):
        f0, f1 = w * step, min(total, (w + 1) * step)
        if f0 >= f1: break
        o = f'{folder}/seg/p{w}.mp4'; outs.append(o); tasks.append(part(folder, f0, f1, o))
    await asyncio.gather(*tasks)
    open(folder + '/seg/list.txt', 'w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in outs))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', folder + '/seg/list.txt', '-c', 'copy', folder + '/silent.mp4'], check=True)
    print('silent.mp4', total, 'frames')

asyncio.run(main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 4))
