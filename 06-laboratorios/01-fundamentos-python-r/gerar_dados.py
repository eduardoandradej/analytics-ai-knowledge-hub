"""Gera a série SINTÉTICA usada no laboratório 01.

Os dados são fictícios: regiões, populações e contagens não representam
nenhum lugar ou ocorrência real. A semente fixa garante reprodutibilidade.
Uso: python gerar_dados.py
"""
import csv
import math
import random
from pathlib import Path

SEMENTE = 2026
REGIOES = {"Regiao A": 850_000, "Regiao B": 420_000, "Regiao C": 1_300_000}
MESES = [f"{ano}-{mes:02d}" for ano in (2024, 2025) for mes in range(1, 13)]


def gerar(semente: int = SEMENTE) -> list[dict]:
    rng = random.Random(semente)
    linhas = []
    for regiao, populacao in REGIOES.items():
        base = populacao / 100_000 * rng.uniform(8, 14)  # taxa-base fictícia por 100 mil
        for i, mes in enumerate(MESES):
            sazonal = 1 + 0.15 * math.sin(2 * math.pi * i / 12)
            tendencia = 1 - 0.01 * i
            esperado = base * sazonal * tendencia
            ocorrencias = max(0, round(rng.gauss(esperado, math.sqrt(esperado))))
            linhas.append({"mes": mes, "regiao": regiao, "populacao": populacao, "ocorrencias": ocorrencias})
    # Um valor ausente proposital para exercitar o tratamento de NA.
    linhas[5]["ocorrencias"] = ""
    return linhas


if __name__ == "__main__":
    destino = Path(__file__).resolve().parent / "dados" / "serie_sintetica.csv"
    with destino.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["mes", "regiao", "populacao", "ocorrencias"], lineterminator="\n")
        w.writeheader()
        w.writerows(gerar())
    print(f"Gerado: {destino}")
