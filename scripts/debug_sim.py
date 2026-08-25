#!/usr/bin/env python3
"""Teste decisivo do simulador: DOM + erros, com espera por domcontentloaded."""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
        url = "file:///home/max/aula-mm/_site/docs/14-diagnostico-casos/index.html"
        await pg.goto(url, wait_until="domcontentloaded")
        await pg.wait_for_timeout(2000)
        card = await pg.evaluate("!!document.getElementById('sim-card')")
        prog = await pg.evaluate("!!document.getElementById('sim-progress')")
        opts = await pg.evaluate("document.querySelectorAll('.sim-opt').length")
        sint = await pg.evaluate(
            "document.getElementById('sim-sintomo')?.textContent?.slice(0,60) || 'NULL'")
        print(f"card={card} progress={prog} opcoes={opts}")
        print("sintoma:", sint)
        print("erros pageerror:", errs if errs else "nenhum")
        await b.close()

asyncio.run(main())
