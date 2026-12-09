"""Agen Slide IG (MVP): render carousel 4:5 dari spesifikasi JSON, desain v3.

JSON: {"id": "...", "kick": "EKONOMI <b>· Pribadi</b>", "slides": ["<html isi slide>", ...]}
Pakai: python3 slide_ig.py spec.json folder_keluaran
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from carousel import page
from playwright.async_api import async_playwright

async def main(src, out):
    c = json.load(open(src)); os.makedirs(out, exist_ok=True)
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); pg = await br.new_page(viewport={"width": 1080, "height": 1350})
        n = len(c["slides"])
        for i, body in enumerate(c["slides"], 1):
            await pg.set_content(page(body, c["kick"], i, n, "ig")); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"{out}/{c['id']}-{i:02d}.jpg", type="jpeg", quality=93)
        await br.close()
    print("selesai", n, "slide")

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
