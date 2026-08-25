#!/usr/bin/env python3
"""Teste direto dos embeds (sem depender da página hospedeira)."""
import asyncio
from playwright.async_api import async_playwright

BASE = "/home/max/aula-mm/_site/docs"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1280, "height": 950})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))

        # ---- mapa ----
        await pg.goto(f"file://{BASE}/mapa-mental/embed.html", wait_until="networkidle")
        nodes = len(await pg.query_selector_all(".node"))
        await pg.click(".mm-btn[data-b='cpu']")
        lit = len(await pg.query_selector_all(".node.lit"))
        await pg.screenshot(path="/home/max/aula-mm/scratch/qa_mapa.png")
        print(f"MAPA: nodes={nodes} | clique CPU -> lit={lit}")

        # clicar num node (navegação) — verificar href handler sem navegar de fato
        # ---- simulador ----
        await pg.goto(f"file://{BASE}/14-diagnostico-casos/embed.html", wait_until="networkidle")
        sint = (await pg.text_content("#sim-sintomo") or "").strip()
        opts = len(await pg.query_selector_all(".sim-opt"))
        await pg.click(".sim-opt")
        fb = (await pg.text_content("#sim-feedback") or "").strip()
        nxt = await pg.is_visible("#sim-next")
        # responder o caso completo clicando sempre na opção correta (d=true)
        # extrair do JS quais são as corretas: mais simples — clicar next até fim usando d flags
        await pg.screenshot(path="/home/max/aula-mm/scratch/qa_sim.png")
        print(f"SIM: opcoes={opts} | feedback={fb[:60]!r} | next visivel={nxt}")
        print("   sintoma:", sint[:70])
        print("erros JS:", errs if errs else "nenhum")
        await b.close()

asyncio.run(main())
