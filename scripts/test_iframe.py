#!/usr/bin/env python3
"""Teste funcional dos widgets via iframe (mapa mental + simulador)."""
import asyncio
from playwright.async_api import async_playwright

BASE = "/home/max/aula-mm/_site"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1280, "height": 950})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)[:200]))

        # ---- mapa mental ----
        await pg.goto(f"file://{BASE}/docs/mapa-mental/index.html", wait_until="networkidle")
        frame = pg.frames[1] if len(pg.frames) > 1 else None
        if frame:
            nodes = await frame.query_selector_all(".node")
            await frame.click(".mm-btn[data-b='cpu']")
            lit = len(await frame.query_selector_all(".node.lit"))
            print(f"MAPA(iframe): nodes={len(nodes)} | clique CPU -> lit={lit}")
            await pg.screenshot(path="/home/max/aula-mm/scratch/qa_mapa.png")
        else:
            print("MAPA: iframe não encontrado; frames:", [f.url for f in pg.frames])

        # ---- simulador ----
        await pg.goto(f"{BASE.replace('/', chr(47))}/../{''}".join([]) or
                      f"file://{BASE}/docs/14-diagnostico-casos/index.html",
                      wait_until="networkidle")
        frames = pg.frames
        sim_frame = next((f for f in frames if "embed" in f.url), None)
        if sim_frame:
            sint = await sim_frame.text_content("#sim-sintomo")
            opts = len(await sim_frame.query_selector_all(".sim-opt"))
            await sim_frame.click(".sim-opt")
            fb = await sim_frame.text_content("#sim-feedback")
            nxt = await sim_frame.is_visible("#sim-next")
            print(f"SIM(iframe): opcoes={opts} | feedback={fb.strip()[:60]!r} | next={nxt}")
            print("   sintoma:", sint.strip()[:70])
            await pg.screenshot(path="/home/max/aula-mm/scratch/qa_sim.png")
        else:
            print("SIM: iframe não encontrado; frames:", [f.url[-40:] for f in frames])
        print("erros JS:", errs if errs else "nenhum")
        await b.close()

asyncio.run(main())
