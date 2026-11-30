"""Renderiza fluxograma.html em PNG de 4800x2700 (quadro de 2400x1350 em escala 2).

Uso: ~/.venvs/apresentacao/bin/python decks/pipeline-ia/fluxograma/render.py
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

PASTA = Path(__file__).resolve().parent

with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page(viewport={"width": 2400, "height": 1350}, device_scale_factor=2)
    pagina.goto((PASTA / "fluxograma.html").as_uri())
    pagina.evaluate("document.fonts.ready")
    pagina.locator("#q").screenshot(path=str(PASTA / "fluxograma.png"))
    navegador.close()
print(PASTA / "fluxograma.png")
