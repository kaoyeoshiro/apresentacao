"""Junta os PNGs em apresentacao.pdf, uma página 16:9 por imagem (16 x 9 polegadas a 300 dpi).

Uso: ~/.venvs/apresentacao/bin/python decks/pipeline-ia/fluxograma/pdf.py
"""
from pathlib import Path

from PIL import Image

PASTA = Path(__file__).resolve().parent
ORDEM = ["capa", "fluxograma", "council", "instrucoes", "skills"]

paginas = [Image.open(PASTA / f"{nome}.png").convert("RGB") for nome in ORDEM]
destino = PASTA / "apresentacao.pdf"
paginas[0].save(destino, save_all=True, append_images=paginas[1:], resolution=300, quality=92,
                title="Como trabalho com IA", author="Laboratório PGE-MS")
print(destino)
