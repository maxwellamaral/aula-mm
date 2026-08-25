# aula-mm — Manutenção e Montagem de Computadores

Site didático da disciplina **Manutenção e Montagem de Computadores (M&M)**,
construído com [Quarto](https://quarto.org) e publicado no GitHub Pages.

## Estrutura

```text
_quarto.yml              # configuração do site Quarto
index.qmd                # página inicial
about.qmd                # sobre a disciplina e o professor
docs/
  index.qmd              # índice de aulas (listing)
  <unidade>/             # uma pasta por aula/unidade
    index.qmd            # material escrito do aluno
    _content.qmd         # conteúdo compartilhado (incluído pelo index)
    slides.qmd           # apresentação Reveal.js
assets/
  css/styles.css         # estilos do site
  css/slides.css         # estilos dos slides
  js/                    # scripts auxiliares
  images/<unidade>/      # imagens por unidade
scripts/
  audit_slides.py        # auditoria visual de slides (Playwright)
  check_site.py          # QA estático: páginas, imagens e conteúdo-chave
```

## Desenvolvimento

```bash
quarto preview     # servidor local com recarga
quarto render      # gera _site/
python3 scripts/check_site.py   # QA estático pós-render
```

## Publicação

Renderizado em `_site/` e publicado via branch `gh-pages`
(`quarto publish gh-pages`) ou via GitHub Actions.

## Proveniência do conteúdo

Material derivado das aulas e apresentações originais do professor
(Plano de Aulas 2025.1 + decks PPTX), preservando a estrutura pedagógica
original. Conteúdo existente no site antigo (`maxwellamaral.github.io`)
não é alterado — este repositório é o ambiente novo da disciplina.
