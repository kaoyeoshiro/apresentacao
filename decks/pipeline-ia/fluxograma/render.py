"""Renderiza cada quadro HTML desta pasta em PNG de 4800x2700 (quadro de 2400x1350 em escala 2).

Uso: ~/.venvs/apresentacao/bin/python decks/pipeline-ia/fluxograma/render.py [nome ...]
Sem nome, renderiza as cinco imagens do PDF.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PASTA = Path(__file__).resolve().parent
NOMES = sys.argv[1:] or ["capa", "fluxograma", "council", "instrucoes", "skills"]

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page(viewport={"width": 2400, "height": 1350}, device_scale_factor=2)
    for nome in NOMES:
        pagina.goto((PASTA / f"{nome}.html").as_uri())
        pagina.evaluate("document.fonts.ready")
        pagina.locator("#q").screenshot(path=str(PASTA / f"{nome}.png"))
        print(PASTA / f"{nome}.png")
    navegador.close()
