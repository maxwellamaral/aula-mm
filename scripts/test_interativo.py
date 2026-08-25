#!/usr/bin/env python3
"""Teste funcional dos recursos interativos (mapa mental + simulador)."""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1280, "height": 900})
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))

        # ---- mapa mental ----
        await pg.goto("file:///home/max/aula-mm/_site/docs/mapa-mental/index.html",
                      wait_until="networkidle")
        nodes = len(await pg.query_selector_all("#mindmap .node"))
        btns = len(await pg.query_selector_all(".mm-btn[data-b]"))
        await pg.click(".mm-btn[data-b='cpu']")
        lit = await pg.eval_on_selector_all("#mindmap .node.lit", "els=>els.length")
        dim = await pg.evaluate("document.getElementById('mindmap').classList.contains('dim')")
        await pg.screenshot(path="scratch/qa_mapa.png")
        print(f"MAPA: nodes={nodes} botoes={btns} | clique CPU -> lit={lit} dim={dim}")

        # ---- simulador ----
        await pg.goto("file:///home/max/aula-mm/_site/docs/14-diagnostico-casos/index.html",
                      wait_until="networkidle")
        sint = await pg.text_content("#sim-sintomo")
        ops = len(await pg.query_selector_all(".sim-opt"))
        await pg.click(".sim-opt")
        fb = await pg.text_content("#sim-feedback")
        nxt_visivel = await pg.is_visible("#sim-next")
        await pg.screenshot(path="scratch/qa_sim.png")
        print(f"SIM: sintoma={sint.strip()[:55]!r} | opcoes={ops} | "
              f"feedback={fb.strip()[:55]!r} | next visivel={nxt_visivel}")
        print("erros JS:", erros if erros else "nenhum")
        await b.close()

asyncio.run(main())
