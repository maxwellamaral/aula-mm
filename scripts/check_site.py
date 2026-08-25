#!/usr/bin/env python3
"""QA estático do site M&M: páginas renderizadas, imagens referenciadas
e conteúdo-chave por página. Complemento leve de `audit_slides.py`
(a auditoria visual com Playwright roda separadamente).

Uso: python3 scripts/check_site.py [--site _site]
"""
import argparse
import os
import re
import sys

DEFAULT_CHECKS = {
    "index.html": ["Manutenção e Montagem", "Materiais"],
    "about.html": ["Maxwell Anderson", "IFPB"],
    "docs/index.html": ["Aula 13", "Aula 14", "Aula 16", "Memória RAM", "Barramentos", "Montagem", "Setup"],
    "docs/01-placa-mae/index.html": [
        "chipset", "Ponte norte", "HWiNFO",
        "Gerenciador de Dispositivos", "GA-945GCM-S2L",
    ],
    "docs/01-placa-mae/slides.html": ["reveal", "chalkboard"],
    "docs/02-processadores/index.html": [
        "ULA", "mesa epitaxial", "Core i7", "LGA 775", "thread director",
    ],
    "docs/02-processadores/slides.html": ["slideNumber", "chalkboard"],
    "docs/03-discos-secundarios/index.html": [
        "RAMAC", "Winchester", "512 bytes", "MiB", "NVMe", "SMART",
    ],
    "docs/03-discos-secundarios/slides.html": ["slideNumber", "chalkboard"],
    "docs/04-memoria-ram/index.html": [
        "flip-flop", "refresh", "DDR5", "PC3-12800", "Dual Channel", "swap",
    ],
    "docs/04-memoria-ram/slides.html": ["slideNumber", "chalkboard"],
    "docs/05-barramentos/index.html": [
        "ISA", "AGP", "PCIe", "IRQ", "Plug and Play", "SATA",
    ],
    "docs/05-barramentos/slides.html": ["slideNumber", "chalkboard"],
    "docs/06-montagem-manutencao/index.html": [
        "ESD", "T15", "pasta térmica", "110V/220V", "Agendador", "desfragmentação",
    ],
    "docs/06-montagem-manutencao/slides.html": ["slideNumber", "chalkboard"],
    "docs/07-setup/index.html": [
        "CMOS", "CR2032", "AMI", "Phoenix", "Secure Boot", "Flashback",
    ],
    "docs/07-setup/slides.html": ["slideNumber", "chalkboard"],
    "docs/08-metodos-estudo/index.html": ["Buzan", "PARA", "Zettelkasten", "Cornell", "palavra-chave"],
    "docs/08-metodos-estudo/slides.html": ["slideNumber", "chalkboard"],
    "docs/09-funcionamento-basico/index.html": [
        "ENTRADA", "hierarquia", "Registradores", "fetch", "POST",
    ],
    "docs/09-funcionamento-basico/slides.html": ["slideNumber", "chalkboard"],
    "docs/10-particionamento/index.html": [
        "MBR", "GPT", "FAT32", "NTFS", "ext4", "journaling", "mkfs",
    ],
    "docs/10-particionamento/slides.html": ["slideNumber", "chalkboard"],
    "docs/11-instalacao-windows/index.html": [
        "Media Creation Tool", "Rufus", "Ventoy", "OOBE", "ABNT2", "EFI",
    ],
    "docs/11-instalacao-windows/slides.html": ["slideNumber", "chalkboard"],
    "docs/12-drivers-aplicativos/index.html": [
        "VEN_", "Windows Update", "DDU", "Gerenciador de Dispositivos", "bundles",
    ],
    "docs/12-drivers-aplicativos/slides.html": ["slideNumber", "chalkboard"],
    "docs/13-diagnostico-software/index.html": [
        "eventvwr", "sfc /scannow", "DISM", "chkdsk", "MEMORY_MANAGEMENT", "resmon",
    ],
    "docs/13-diagnostico-software/slides.html": ["slideNumber", "chalkboard"],
    "docs/mapa-mental/index.html": ["iframe", "embed.html"],
    "docs/mapa-mental/embed.html": ["mindmap", "PLACA-MÃE", "FONTE", "barramento local", "mm-btn"],
    "docs/14-diagnostico-casos/index.html": ["iframe", "embed.html"],
    "docs/14-diagnostico-casos/embed.html": ["SINTOMA", "MEMORY_MANAGEMENT", "sim-opt", "CASOS"],
}

IMG_RE = re.compile(r'(?:src|href)="([^"]+\.(?:png|jpe?g|gif|svg))"', re.I)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="_site")
    args = ap.parse_args()

    failures = []

    # 1. Páginas esperadas existem
    pages = list(DEFAULT_CHECKS)
    for page in pages:
        path = os.path.join(args.site, page)
        if not os.path.exists(path):
            failures.append(f"Página ausente: {page}")

    # 2. Conteúdo-chave presente em cada página
    for page, keys in DEFAULT_CHECKS.items():
        path = os.path.join(args.site, page)
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        for key in keys:
            if key.lower() not in html.lower():
                failures.append(f"'{key}' não encontrado em {page}")

    # 3. Toda imagem referenciada existe no disco
    n_imgs = 0
    for page in pages:
        path = os.path.join(args.site, page)
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        for ref in IMG_RE.findall(html):
            if re.match(r"https?://", ref):
                continue
            n_imgs += 1
            target = os.path.normpath(
                os.path.join(os.path.dirname(path), ref)
            )
            if not os.path.exists(target):
                failures.append(f"Imagem quebrada em {page}: {ref}")

    # 4. Slides: opções Reveal essenciais
    slides_path = os.path.join(args.site, "docs/01-placa-mae/slides.html")
    if os.path.exists(slides_path):
        html = open(slides_path, encoding="utf-8").read()
        for opt in ["slideNumber", "chalkboard"]:
            if opt not in html:
                failures.append(f"Opção Reveal '{opt}' ausente nos slides")

    print(f"Páginas verificadas: {len(pages)} | refs de imagem locais: {n_imgs}")
    if failures:
        print("\nFALHAS:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("QA estático: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
