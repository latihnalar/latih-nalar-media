import asyncio, base64, os, sys
from playwright.async_api import async_playwright
async def main(folder, times):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror', lambda e: print('[err]', e))
        await pg.goto('file://'+os.path.abspath(folder)+'/web/index.html')
        await pg.evaluate("async()=>{await document.fonts.load('700 40px Poppins')}")
        print('frames', await pg.evaluate('window.TOTAL_FRAMES'))
        os.makedirs(folder+'/stills', exist_ok=True)
        for t in times:
            d = await pg.evaluate("f=>{renderFrame(f);return grab(.85)}", round(t*30))
            open(f'{folder}/stills/s_{t:.2f}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(main(sys.argv[1], [float(x) for x in sys.argv[2].split(',')]))
