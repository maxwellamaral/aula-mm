#!/usr/bin/env python3
"""Captura console/erros das páginas interativas."""
import asyncio
from playwright.async_api import async_playwright

PAGES = [
    "file:///home/max/aula-mm/_site/docs/mapa-mental/index.html",
    "file:///home/max/aula-mm/_site/docs/14-diagnostico-casos/index.html",
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        msgs = []
        pg.on("console", lambda m: msgs.append(f"[{m.type}] {m.text[:150]}"))
        pg.on("pageerror", lambda e: msgs.append(f"[PAGEERROR] {str(e)[:200]}"))
        for url in PAGES:
            msgs.clear()
            await pg.goto(url, wait_until="networkidle")
            await pg.wait_for_timeout(1200)
            print(f"=== {url.rsplit('/',2)[-2]} ===")
            if not msgs:
                print("  (sem mensagens de console)")
            for m in msgs[:12]:
                print(" ", m)
        await b.close()

asyncio.run(main())
